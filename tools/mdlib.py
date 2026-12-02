"""Markdown helpers shared by build.py, check.py and new_solution.py.

The parsing is line based and covers what this repository uses: ATX headings,
fenced code blocks, inline code, Markdown links and images, reference
definitions, HTML href/src/srcset attributes and HTML comments.
"""
import html
import re
import unicodedata
from typing import Iterator, NamedTuple

BEGIN = "<!-- BEGIN GENERATED: {} -->"
END = "<!-- END GENERATED: {} -->"
BLOCK_RE = re.compile(r"<!-- BEGIN GENERATED: ([\w-]+) -->(.*?)<!-- END GENERATED: \1 -->", re.S)

FENCE_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
HEADING_RE = re.compile(r"^ {0,3}(#{1,6})(?:[ \t]+(.*?))?(?:[ \t]+#+)?[ \t]*$")
CODE_SPAN_RE = re.compile(r"(?<!`)(`+)(?!`)((?:(?!\n[ \t]*\n).)+?)(?<!`)\1(?!`)", re.S)
COMMENT_RE = re.compile(r"<!--.*?-->", re.S)
HTML_ANCHOR_RE = re.compile(r"<[a-zA-Z][^>]*?\s(?:name|id)\s*=\s*[\"']([^\"']+)[\"']")
HTML_URL_RE = re.compile(r"<[a-zA-Z][^>]*?\s(href|src|srcset)\s*=\s*[\"']([^\"']*)[\"']")
INLINE_LINK_RE = re.compile(
    r"(!?)\[((?:[^\[\]\n]|\[[^\[\]\n]*\])*)\]"  # [text] with one level of nested brackets
    r"\(\s*(<[^<>\n]*>|(?:[^()\s]|\([^()\s]*\))*)"  # target, optionally in <...>
    r"(?:\s+(?:\"[^\"]*\"|'[^']*'|\([^()]*\)))?\s*\)"  # optional title
)
REF_DEF_RE = re.compile(r"^ {0,3}\[(?!\^)[^\]]+\]:\s*(<[^>]*>|\S+)", re.M)


class Link(NamedTuple):
    target: str
    line: int
    kind: str  # "link", "image" (Markdown), "href", "src" (HTML)


def slugify(text: str) -> str:
    """GitHub heading slug: keep letters, marks, digits, '_'-like and '-', spaces become '-'."""
    kept = []
    for ch in text.strip().lower():
        cat = unicodedata.category(ch)
        if ch in " -" or cat[0] in "LM" or cat in ("Nd", "Pc"):
            kept.append(ch)
    return "".join(kept).replace(" ", "-")


def heading_plain_text(raw: str) -> str:
    """Text of a heading as GitHub renders it: inline markup and HTML tags removed."""
    parts = []
    for i, piece in enumerate(CODE_SPAN_RE.split(raw)):
        # split() yields: text, backticks, code, text, backticks, code, ...
        if i % 3 == 2:
            parts.append(piece)
        elif i % 3 == 0:
            parts.append(_strip_inline(piece))
    return "".join(parts).strip()


def _strip_inline(text: str) -> str:
    text = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"(\*\*|__|~~)(.+?)\1", r"\2", text)
    text = re.sub(r"(?<!\w)([*_])(?!\s)(.+?)(?<!\s)\1(?!\w)", r"\2", text)
    text = re.sub(r"\\([!-/:-@\[-`{-~])", r"\1", text)
    return html.unescape(text)


def code_lines(lines: list[str]) -> list[bool]:
    """For each line, whether it belongs to a fenced code block (fence lines included)."""
    flags, fence = [], None
    for line in lines:
        m = FENCE_RE.match(line)
        if fence is None:
            if m and not (m.group(1)[0] == "`" and "`" in line[m.end():]):
                fence = m.group(1)
            flags.append(fence is not None)
        else:
            flags.append(True)
            if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence) and not line[m.end():].strip():
                fence = None
    return flags


def mask_code(markdown: str, comments: bool = True) -> str:
    """Blank out fenced code, inline code and (unless comments=False) HTML comments.

    Offsets and line breaks are kept, so positions in the result match the input.
    """
    lines = markdown.split("\n")
    flags = code_lines(lines)
    text = "\n".join(" " * len(line) if code else line for line, code in zip(lines, flags))
    blank = lambda m: re.sub(r"[^\n]", " ", m.group(0))  # noqa: E731
    text = CODE_SPAN_RE.sub(blank, text)
    return COMMENT_RE.sub(blank, text) if comments else text


def headings(markdown: str) -> list[tuple[int, str, int]]:
    """(level, raw text, line number) of ATX headings outside code fences."""
    lines = markdown.split("\n")
    found = []
    for number, (line, code) in enumerate(zip(lines, code_lines(lines)), 1):
        m = None if code else HEADING_RE.match(line)
        if m:
            found.append((len(m.group(1)), m.group(2) or "", number))
    return found


def first_h1(markdown: str) -> str | None:
    """Plain text of the first level-1 heading, or None."""
    return next((heading_plain_text(raw) for level, raw, _ in headings(markdown) if level == 1), None)


def anchors_for(markdown: str) -> set[str]:
    """Every '#fragment' a page offers: de-duplicated heading slugs plus HTML name/id attributes."""
    emitted, counts = set(), {}
    for _, raw, _ in headings(markdown):
        base = slugify(heading_plain_text(raw))
        slug = base
        if base in emitted:
            n = counts.get(base, 0) + 1
            while f"{base}-{n}" in emitted:
                n += 1
            counts[base] = n
            slug = f"{base}-{n}"
        emitted.add(slug)
    emitted.update(HTML_ANCHOR_RE.findall(mask_code(markdown)))
    return emitted


def iter_links(markdown: str) -> Iterator[Link]:
    """Links and images in Markdown and HTML, in document order, skipping code and comments."""
    text = mask_code(markdown)
    found = []

    def scan(start: int, end: int) -> None:
        for m in INLINE_LINK_RE.finditer(text, start, end):
            target = m.group(3)
            if target.startswith("<") and target.endswith(">"):
                target = target[1:-1]
            found.append((m.start(), target, "image" if m.group(1) else "link"))
            scan(m.start(2), m.end(2))  # e.g. an image inside a link

    scan(0, len(text))
    for m in REF_DEF_RE.finditer(text):
        found.append((m.start(1), m.group(1).strip("<>"), "link"))
    for m in HTML_URL_RE.finditer(text):
        attr, value = m.group(1), html.unescape(m.group(2))
        if attr == "srcset":
            for part in filter(None, (p.strip() for p in value.split(","))):
                found.append((m.start(2), part.split()[0], "src"))
        else:
            found.append((m.start(2), value, attr))
    for offset, target, kind in sorted(found, key=lambda f: f[0]):
        yield Link(target, text.count("\n", 0, offset) + 1, kind)


def _meta_comment(markdown: str) -> re.Match | None:
    m = re.match(r"\s*<!--(.*?)-->", markdown, re.S)
    if m and not m.group(0).lstrip().startswith(("<!-- BEGIN GENERATED", "<!-- END GENERATED")):
        return m
    return None


def read_meta(markdown: str) -> dict[str, str]:
    """'key: value' lines of an HTML comment that opens the file (generated markers excluded)."""
    m = _meta_comment(markdown)
    if not m:
        return {}
    meta = {}
    for line in m.group(1).strip().split("\n"):
        key, sep, value = line.partition(":")
        if sep and re.fullmatch(r"[\w-]+", key.strip()):
            meta[key.strip()] = value.strip()
    return meta


def meta_end(markdown: str) -> int:
    """Offset just after the opening meta comment, or 0 when the file has none."""
    m = _meta_comment(markdown)
    return m.end() if m and read_meta(markdown) else 0


def block_names(markdown: str) -> list[str]:
    """Names of the generated blocks in a file, in order (markers shown inside code do not count)."""
    return [m.group(1) for m in BLOCK_RE.finditer(mask_code(markdown, comments=False))]


def replace_block(text: str, name: str, body: str) -> str:
    """Replace the content between the markers of block `name`; KeyError when they are missing."""
    begin, end = BEGIN.format(name), END.format(name)
    masked = mask_code(text, comments=False)
    start = masked.find(begin)
    stop = masked.find(end, start + len(begin)) if start >= 0 else -1
    if start < 0 or stop < 0:
        raise KeyError(name)
    body = body.strip("\n")
    inner = f"\n\n{body}\n\n" if body else "\n"
    return text[:start + len(begin)] + inner + text[stop:]


def strip_blocks(markdown: str) -> str:
    """The text with every generated block blanked (line breaks kept)."""
    out = markdown
    for m in BLOCK_RE.finditer(mask_code(markdown, comments=False)):
        out = out[:m.start()] + re.sub(r"[^\n]", " ", m.group(0)) + out[m.end():]
    return out
