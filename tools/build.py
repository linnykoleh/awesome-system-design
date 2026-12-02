#!/usr/bin/env python3
"""Rewrite the generated blocks of the repository's Markdown files.

Generated text sits between `<!-- BEGIN GENERATED: <name> -->` and
`<!-- END GENERATED: <name> -->`; everything else is left alone. Blocks:
breadcrumb, nav, solutions-gallery, patterns-index, boards, badges. Pages in a
section folder get breadcrumb and nav markers added when they have none, and
folder indexes get a breadcrumb.

Usage: python3 tools/build.py [--check]
  --check  change nothing; exit 1 when a file would change.
"""
import argparse
import html
import os
import posixpath
import re
import subprocess
import sys
import urllib.parse
from pathlib import Path

import mdlib

CATEGORIES = [
    ("infrastructure", "Infrastructure & platform"),
    ("analytics", "Search & analytics"),
    ("social", "Social & content"),
    ("messaging", "Messaging & real-time"),
    ("collaboration", "Collaboration & files"),
    ("marketplaces", "Marketplaces & booking"),
]
RAW_BASE = "https://raw.githubusercontent.com/linnykoleh/awesome-system-design/HEAD/"
SECTIONS = ["solutions", "playbook", "fundamentals", "fundamentals/databases", "patterns", "case-studies"]
INDEX_FOLDERS = SECTIONS + ["excalidraw", "images"]
ROOT_README = "README.MD"
CATEGORY_KEYS = [key for key, _ in CATEGORIES]


class BuildError(ValueError):
    """The repository data cannot be turned into generated blocks."""


def excalidraw_url(board: str) -> str:
    """Link that opens a board of this repository on excalidraw.com."""
    return "https://excalidraw.com/#url=" + urllib.parse.quote(f"{RAW_BASE}excalidraw/{board}.excalidraw", safe="")


def md_text(text: str) -> str:
    """Escape plain text for use as Markdown inline text (intraword '_' needs no escape)."""
    return re.sub(r"([\\`*\[\]<|])", r"\\\1", text)


def patterns_line(markdown: str) -> list[str]:
    """Entries of the '**Patterns:**' line of a solution page (comments dropped)."""
    for line in mdlib.mask_code(markdown).split("\n"):
        if line.startswith("**Patterns:**"):
            return [p.strip() for p in line[len("**Patterns:**"):].split(" · ") if p.strip()]
    return []


def markdown_files(root: Path) -> list[str]:
    """Repository-relative POSIX paths of all Markdown files, hidden folders skipped.

    In a git checkout, files that git ignores (local notes) are left out, so local runs match CI.
    """
    found = []
    for folder, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if not d.startswith(".") and d != "__pycache__")
        for name in sorted(files):
            if name.lower().endswith(".md"):
                found.append(Path(folder, name).relative_to(root).as_posix())
    known = git_files(root)
    return [rel for rel in found if rel in known] if known is not None else found


def git_files(root: Path) -> set[str] | None:
    """Tracked and untracked-but-not-ignored files of a git checkout at `root`, or None outside one."""
    if not (root / ".git").exists():
        return None
    try:
        result = subprocess.run(["git", "-C", str(root), "ls-files", "-z", "-co", "--exclude-standard"],
                                capture_output=True, check=True)
    except (OSError, subprocess.CalledProcessError):
        return None
    return set(result.stdout.decode("utf-8").split("\0")) - {""}


def folder_pages(files: list[str], folder: str) -> list[str]:
    """Markdown pages directly in `folder`, its README.md excluded."""
    return [rel for rel in files if posixpath.dirname(rel) == folder and posixpath.basename(rel) != "README.md"]


def index_order(index: str, folder: str, pages: list[str]) -> list[str]:
    """Pages of `folder` in the order of their first links in its index, generated blocks ignored."""
    order = []
    for item in mdlib.iter_links(mdlib.strip_blocks(index)):
        parts = urllib.parse.urlsplit(item.target)
        if parts.scheme or parts.netloc or not parts.path:
            continue
        target = posixpath.normpath(posixpath.join(folder, urllib.parse.unquote(parts.path)))
        if target in pages and target not in order:
            order.append(target)
    return order


def link(page: str, target: str) -> str:
    """Relative URL from repository file `page` to repository path `target`."""
    rel = posixpath.relpath(target, posixpath.dirname(page) or ".")
    return urllib.parse.quote(rel, safe="/#")


class Repo:
    """The Markdown files of a repository plus the data derived from them."""

    def __init__(self, root: Path):
        self.root = root
        self.files = markdown_files(root)
        self.text = {rel: (root / rel).read_text(encoding="utf-8") for rel in self.files}
        self.solutions = self._load_solutions()

    def _load_solutions(self) -> list[dict]:
        found = []
        for rel in folder_pages(self.files, "solutions"):
            meta = mdlib.read_meta(self.text[rel])
            missing = [k for k in ("title", "category", "board") if not meta.get(k)]
            if missing:
                raise BuildError(f"{rel}:1: meta comment lacks {', '.join(missing)}")
            if meta["category"] not in CATEGORY_KEYS:
                raise BuildError(f"{rel}:1: unknown category {meta['category']!r}, "
                                 f"use one of {', '.join(CATEGORY_KEYS)}")
            found.append({
                "path": rel,
                "title": meta["title"],
                "short": meta.get("short") or meta["title"],
                "category": meta["category"],
                "board": meta["board"],
                "key_patterns": [p.strip() for p in meta.get("patterns", "").split(";") if p.strip()],
                "patterns": patterns_line(self.text[rel]),
            })
        found.sort(key=lambda s: (CATEGORY_KEYS.index(s["category"]), s["short"].casefold(), s["path"]))
        return found

    def page_title(self, rel: str) -> str:
        """The `short` meta value, else the H1, else the file name."""
        text = self.text.get(rel, "")
        return mdlib.read_meta(text).get("short") or mdlib.first_h1(text) or posixpath.basename(rel)

    def section_title(self, folder: str) -> str:
        """H1 of the folder's README.md, else the folder name."""
        return mdlib.first_h1(self.text.get(f"{folder}/README.md", "")) or posixpath.basename(folder)

    def section_order(self, folder: str) -> list[str]:
        """Page order for prev/next links: solutions by category and title, others by the folder index."""
        if folder == "solutions":
            return [s["path"] for s in self.solutions]
        pages = folder_pages(self.files, folder)
        listed = index_order(self.text.get(f"{folder}/README.md", ""), folder, pages)
        return listed + [p for p in pages if p not in listed]


# ---- blocks -----------------------------------------------------------------

def breadcrumb(repo: Repo, page: str) -> str:
    """`[Home](…README.MD) › [Section](…README.md) › Title`; a folder index ends with its own title."""
    folders = page.split("/")[:-1]
    is_index = posixpath.basename(page) == "README.md" and bool(folders)
    crumbs = [f"[Home]({link(page, ROOT_README)})"]
    for i in range(1, len(folders) + 1):
        folder = "/".join(folders[:i])
        title = md_text(repo.section_title(folder))
        crumbs.append(title if is_index and i == len(folders) else f"[{title}]({link(page, folder + '/README.md')})")
    if not is_index:
        crumbs.append(md_text(repo.page_title(page)))
    return " › ".join(crumbs)


def nav(repo: Repo, page: str) -> str:
    """`---` and `← prev · Section · next →` in the order of the folder index."""
    folder = posixpath.dirname(page)
    if folder not in SECTIONS or posixpath.basename(page) == "README.md":
        raise BuildError(f"{page}:1: the nav block works only on pages of the section folders {', '.join(SECTIONS)}")
    order = repo.section_order(folder)
    at = order.index(page)
    items = [f"[{md_text(repo.section_title(folder))}](README.md)"]
    if at > 0:
        items.insert(0, f"← [{md_text(repo.page_title(order[at - 1]))}]({link(page, order[at - 1])})")
    if at + 1 < len(order):
        items.append(f"[{md_text(repo.page_title(order[at + 1]))}]({link(page, order[at + 1])}) →")
    return "---\n\n" + " · ".join(items)


def gallery(repo: Repo, page: str) -> str:
    """Count sentence, then per category a heading and a 3-column table of thumbnail cards."""
    count = len(repo.solutions)
    out = [f"{count} problem{'' if count == 1 else 's'}, grouped by the kind of system.", ""]
    for key, name in CATEGORIES:
        items = [s for s in repo.solutions if s["category"] == key]
        if not items:
            continue
        out += [f"### {name}", "", "<table>"]
        for row in range(0, len(items), 3):
            cells = items[row:row + 3]
            out.append("<tr>")
            for s in cells:
                href = html.escape(link(page, s["path"]))
                slug = posixpath.basename(s["path"])[:-3]
                thumb = html.escape(link(page, f"excalidraw/thumbnails/{slug}.jpg"))
                short = html.escape(s["short"])
                cell = (f'<td align="center" valign="top" width="33%">'
                        f'<a href="{href}"><img src="{thumb}" width="240" alt="{short} diagram"></a><br>'
                        f'<a href="{href}"><b>{short}</b></a>')
                if s["key_patterns"]:
                    cell += "<br><sub>" + html.escape(" · ".join(s["key_patterns"]), quote=False) + "</sub>"
                out.append(cell + "</td>")
            out += ['<td width="33%"></td>'] * (3 - len(cells))
            out.append("</tr>")
        out += ["</table>", ""]
    return "\n".join(out)


def patterns_index(repo: Repo, page: str) -> str:
    """Table pattern → solutions; the root README lists shared patterns only."""
    uses: dict[str, tuple[str, list[dict]]] = {}
    for s in repo.solutions:
        for p in s["patterns"]:
            _, users = uses.setdefault(p.casefold(), (p, []))
            if s not in users:
                users.append(s)
    entries = sorted(uses.values(), key=lambda e: (-len(e[1]), e[0].casefold()))
    shared = [e for e in entries if len(e[1]) > 1]
    single = [e for e in entries if len(e[1]) == 1]

    def table(rows):
        lines = ["| Pattern | Used in | Solutions |", "| --- | --- | --- |"]
        for name, users in rows:
            cells = ", ".join(f"[{md_text(s['short'])}]({link(page, s['path'])})" for s in users)
            escaped = name.replace("|", "\\|")
            lines.append(f"| {escaped} | {len(users)} | {cells} |")
        return "\n".join(lines)

    out = [table(shared) if shared else "No pattern is shared by two solutions yet."]
    if page == ROOT_README:
        if single:
            out.append(f"Patterns used by a single solution are listed in "
                       f"[solutions/README.md]({link(page, 'solutions/README.md')}).")
    elif single:
        out.append(f"<details>\n<summary>Patterns used by a single solution ({len(single)})</summary>\n\n"
                   f"{table(single)}\n\n</details>")
    return "\n\n".join(out)


def boards(repo: Repo, page: str) -> str:
    """Table of every excalidraw/*.excalidraw file with its PNG, solution page and editor link."""
    folder = repo.root / "excalidraw"
    names = sorted(p.name[:-len(".excalidraw")] for p in folder.glob("*.excalidraw")) if folder.is_dir() else []
    pngs = set(os.listdir(folder / "images")) if (folder / "images").is_dir() else set()
    by_board = {s["board"]: s for s in repo.solutions}
    lines = ["| Board | Diagram | Page | Edit |", "| --- | --- | --- | --- |"]
    for board in names:
        source = link(page, f"excalidraw/{board}.excalidraw")
        png = f"[PNG]({link(page, f'excalidraw/images/{board}.png')})" if f"{board}.png" in pngs else "—"
        s = by_board.get(board)
        solution = f"[{md_text(s['short'])}]({link(page, s['path'])})" if s else "—"
        lines.append(f"| [{md_text(board)}.excalidraw]({source}) | {png} | {solution} | "
                     f"[Open in Excalidraw]({excalidraw_url(board)}) |")
    return "\n".join(lines)


def badges(repo: Repo, page: str) -> str:
    """License and solution-count badges."""
    count = len(repo.solutions)
    return "\n".join([
        '<p align="center">',
        f'  <a href="{link(page, "LICENSE")}"><img src="https://img.shields.io/badge/license-CC%20BY%204.0-lightgrey.svg" '
        'alt="License: CC BY 4.0"></a>',
        f'  <a href="{link(page, "solutions/README.md")}"><img src="https://img.shields.io/badge/solutions-{count}-blue.svg" '
        f'alt="Solutions: {count}"></a>',
        "</p>",
    ])


BLOCKS = {
    "breadcrumb": breadcrumb,
    "nav": nav,
    "solutions-gallery": gallery,
    "patterns-index": patterns_index,
    "boards": boards,
    "badges": badges,
}


# ---- pages ------------------------------------------------------------------

def empty_block(name: str) -> str:
    return mdlib.BEGIN.format(name) + "\n" + mdlib.END.format(name)


def ensure_blocks(page: str, text: str) -> str:
    """Add breadcrumb markers to section pages and folder indexes, nav markers to section pages."""
    folder, name = posixpath.split(page)
    is_page = folder in SECTIONS and name != "README.md"
    is_index = folder in INDEX_FOLDERS and name == "README.md"
    names = mdlib.block_names(text)
    if (is_page or is_index) and "breadcrumb" not in names:
        at = mdlib.meta_end(text)
        head, rest = text[:at], text[at:].lstrip("\n")
        text = (head + "\n" if head else "") + empty_block("breadcrumb") + "\n\n" + rest
    if is_page and "nav" not in names:
        text = text.rstrip("\n") + "\n\n" + empty_block("nav") + "\n"
    return text


def render(repo: Repo, page: str) -> str:
    """The page with its generated blocks filled in."""
    for line, message in mdlib.marker_errors(repo.text[page]):
        raise BuildError(f"{page}:{line}: {message}")
    text = ensure_blocks(page, repo.text[page])
    names = mdlib.block_names(text)
    for name in names:
        if name not in BLOCKS:
            raise BuildError(f"{page}:1: unknown generated block {name!r}")
        if names.count(name) > 1:
            raise BuildError(f"{page}:1: generated block {name!r} appears more than once")
        text = mdlib.replace_block(text, name, BLOCKS[name](repo, page))
    return text


def run(root: Path, check: bool = False) -> list[Path]:
    """Rebuild every generated block; return the files that changed (or would change with check=True)."""
    root = Path(root)
    repo = Repo(root)
    changed = []
    for page in repo.files:
        new = render(repo, page)
        if new != repo.text[page]:
            changed.append(root / page)
            if not check:
                (root / page).write_text(new, encoding="utf-8")
    return changed


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Rewrite the generated blocks of the Markdown files.")
    parser.add_argument("--check", action="store_true", help="change nothing; exit 1 if a file would change")
    args = parser.parse_args(argv)
    root = Path(__file__).resolve().parent.parent
    try:
        changed = run(root, check=args.check)
    except BuildError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    for path in changed:
        print(("out of date: " if args.check else "updated: ") + path.relative_to(root).as_posix())
    if args.check and changed:
        print("Run python3 tools/build.py and commit the result.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
