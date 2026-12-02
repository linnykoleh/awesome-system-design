#!/usr/bin/env python3
"""Check the repository: links, anchors, sources, image sizes and generated blocks.

Every problem is printed as `path:line: message`. Checks:
- relative links and images resolve, with the exact letter case GitHub needs,
  never to a bare folder, and their '#anchors' exist;
- a page that embeds a figure from images/ has a `Source:` note or `<!-- origin: own -->`;
- no affiliate `tag=` parameters in URLs and no YAML front matter;
- images are at most 4 MB, thumbnails at most 100 KB;
- section indexes list every page of their folder; solution pages list their patterns;
- generated blocks are up to date (tools/build.py --check).

Usage: python3 tools/check.py   (exit 1 when anything is reported)
"""
import os
import posixpath
import re
import sys
import urllib.parse
from pathlib import Path

import build
import mdlib

IMAGE_LIMIT = 4 * 1024 * 1024
THUMB_LIMIT = 100 * 1024
IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg"}
THUMB_FOLDER = "excalidraw/thumbnails"
SOURCE_RE = re.compile(r"^[ \t]*(?:>[ \t]*)*(?:\*\*|_)?Sources?(?:\*\*|_)?:", re.M)
OWN_MARKER = "<!-- origin: own -->"
AFFILIATE_RE = re.compile(r"https?://[^\s<>\"')\]]*[?&]tag=")


class Checker:
    """Collects the problems of one repository."""

    def __init__(self, root: Path):
        self.root = root
        self.files = build.markdown_files(root)
        self.text = {rel: (root / rel).read_text(encoding="utf-8") for rel in self.files}
        self.errors: list[str] = []
        self._dirs: dict[str, frozenset[str]] = {}
        self._anchors: dict[str, set[str]] = {}

    def error(self, path: str, line: int, message: str) -> None:
        self.errors.append(f"{path}:{line}: {message}")

    def listdir(self, folder: str) -> frozenset[str]:
        """Exact names in a repository folder (cached)."""
        if folder not in self._dirs:
            path = self.root / folder
            self._dirs[folder] = frozenset(os.listdir(path)) if path.is_dir() else frozenset()
        return self._dirs[folder]

    def exists(self, rel: str) -> bool:
        """Whether a repository path exists with exactly this letter case (macOS ignores case, GitHub does not)."""
        folder = ""
        for part in rel.split("/"):
            if part not in self.listdir(folder):
                return False
            folder = posixpath.join(folder, part)
        return True

    def anchors(self, rel: str) -> set[str]:
        """Anchors of a Markdown file (cached)."""
        if rel not in self._anchors:
            self._anchors[rel] = mdlib.anchors_for(self.text[rel])
        return self._anchors[rel]

    # ---- checks ----

    def check_page(self, page: str) -> None:
        """Front matter, affiliate tags, links and the Source rule of one Markdown file."""
        text = self.text[page]
        if text.startswith(("---\n", "---\r\n")):
            self.error(page, 1, "YAML front matter is not allowed (GitHub shows it as a table)")
        masked = mdlib.mask_code(text)
        for m in AFFILIATE_RE.finditer(masked):
            self.error(page, masked.count("\n", 0, m.start()) + 1, f"affiliate parameter tag= in {m.group(0)}…")
        borrowed = None
        for item in mdlib.iter_links(text):
            target = self.check_link(page, item)
            if target and item.kind in ("image", "src") and target.startswith("images/") and borrowed is None:
                borrowed = (item.line, target)
        if borrowed and OWN_MARKER not in mdlib.mask_code(text, comments=False) and not SOURCE_RE.search(masked):
            self.error(page, borrowed[0], f"embeds {borrowed[1]} but has no 'Source:' note or {OWN_MARKER} marker")

    def check_link(self, page: str, item: mdlib.Link) -> str | None:
        """Report a broken relative link; return the repository path it points to."""
        parts = urllib.parse.urlsplit(item.target)
        if parts.scheme or parts.netloc:
            return None
        path = urllib.parse.unquote(parts.path)
        if not path:
            target = page
        else:
            base = "" if path.startswith("/") else posixpath.dirname(page)
            target = posixpath.normpath(posixpath.join(base, path.lstrip("/")))
            if target == ".." or target.startswith("../"):
                self.error(page, item.line, f"{item.target} points outside the repository")
                return None
            if not self.exists(target):
                hint = " (letter case differs from the file name)" if (self.root / target).exists() else ""
                self.error(page, item.line, f"broken link {item.target}{hint}")
                return None
            if (self.root / target).is_dir():
                self.error(page, item.line, f"{item.target} links to a folder; link to a file such as its README.md")
                return None
        fragment = urllib.parse.unquote(parts.fragment)
        if fragment and target in self.text and fragment not in self.anchors(target):
            self.error(page, item.line, f"missing anchor #{fragment} in {target}")
        return target

    def check_images(self) -> None:
        """Size budgets of every image file."""
        for folder, dirs, files in os.walk(self.root):
            dirs[:] = sorted(d for d in dirs if not d.startswith("."))
            for name in sorted(files):
                path = Path(folder, name)
                rel = path.relative_to(self.root).as_posix()
                if path.suffix.lower() not in IMAGE_EXTENSIONS:
                    continue
                size = path.stat().st_size
                if size > IMAGE_LIMIT:
                    self.error(rel, 1, f"image is {size / 1024 / 1024:.1f} MB, over the 4 MB limit")
                elif rel.startswith(THUMB_FOLDER + "/") and size > THUMB_LIMIT:
                    self.error(rel, 1, f"thumbnail is {size // 1024} KB, over the 100 KB limit")

    def check_sections(self) -> None:
        """Folder indexes list their pages; solution pages name their patterns."""
        for folder in build.SECTIONS:
            pages = build.folder_pages(self.files, folder)
            index = f"{folder}/README.md"
            if not pages:
                continue
            if index not in self.text:
                self.error(index, 1, "folder index is missing")
                continue
            if folder == "solutions":
                for page in pages:
                    if not mdlib.read_meta(self.text[page]).get("patterns"):
                        self.error(page, 1, "meta comment has no 'patterns' (the key patterns for the gallery card)")
                    if not build.patterns_line(self.text[page]):
                        self.error(page, 1, "the '**Patterns:**' line is missing or empty")
                continue
            listed = build.index_order(self.text[index], folder, pages)
            for page in pages:
                if page not in listed:
                    self.error(index, 1, f"does not link to {posixpath.basename(page)}")

    def check_generated(self) -> None:
        """Generated blocks match what build.py would write."""
        try:
            stale = build.run(self.root, check=True)
        except build.BuildError as error:
            self.errors.append(str(error))
            return
        for path in stale:
            self.error(path.relative_to(self.root).as_posix(), 1,
                       "generated blocks are out of date; run python3 tools/build.py")


def run(root: Path) -> list[str]:
    """All problems found in the repository at `root`, as `path:line: message` strings."""
    checker = Checker(Path(root))
    for page in checker.files:
        checker.check_page(page)
    checker.check_images()
    checker.check_sections()
    checker.check_generated()
    return checker.errors


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    errors = run(root)
    for error in errors:
        print(error)
    print(f"{len(errors)} problem(s) found" if errors else "No problems found.", file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
