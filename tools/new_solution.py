#!/usr/bin/env python3
"""Create a solution page for an Excalidraw board.

Usage: python3 tools/new_solution.py <board> --category <key> [--title ...] [--short ...] [--force]

<board> is the name of excalidraw/<board>.excalidraw; its PNG export is expected at
excalidraw/images/<board>.png. The page is written to solutions/<slug>.md (slug =
board with '_' replaced by '-'). Fill it in, then run tools/build.py and tools/check.py.
"""
import argparse
import re
import sys
from pathlib import Path

import build

TEMPLATE = """\
<!--
title: {title}
short: {short}
category: {category}
board: {board}
patterns:
-->
<!-- BEGIN GENERATED: breadcrumb -->
<!-- END GENERATED: breadcrumb -->

# {title}

<!-- One or two sentences: what the system does and what makes it hard. -->

**Patterns:** <!-- every pattern on the board, separated by " · "; put the three key ones in the meta comment above, separated by ";" -->

[![{short} architecture diagram](../excalidraw/images/{board}.png)](../excalidraw/images/{board}.png)

[Open in Excalidraw]({url}) · [Download .excalidraw](../excalidraw/{board}.excalidraw)

## Functional requirements

<!-- bullet list -->

## Out of scope

<!-- bullet list -->

## Non-functional requirements

<!-- bullet list -->

## Estimates

<!-- back-of-the-envelope numbers from the board -->

## Core entities

<!-- bullet list -->

## API

<!-- | Method | Path | Description | -->

## Data model

<!-- | Entity | Fields | Storage | -->

## Architecture

<!-- components and flows as drawn on the board -->

## Deep dives & trade-offs

<!-- per topic: the decision and the reasons written on the board -->

<!-- BEGIN GENERATED: nav -->
<!-- END GENERATED: nav -->
"""


def default_title(board: str) -> str:
    """'online_auction' -> 'Design Online Auction'."""
    words = re.split(r"[-_\s]+", board.strip("-_ "))
    return "Design " + " ".join(w[:1].upper() + w[1:] for w in words)


def create(root: Path, board: str, category: str, title: str | None, short: str | None,
           force: bool = False) -> Path:
    """Write solutions/<slug>.md for excalidraw/<board>.excalidraw and return its path."""
    root = Path(root)
    if category not in build.CATEGORY_KEYS:
        raise ValueError(f"unknown category {category!r}, use one of {', '.join(build.CATEGORY_KEYS)}")
    if not (root / "excalidraw" / f"{board}.excalidraw").is_file():
        raise FileNotFoundError(f"excalidraw/{board}.excalidraw does not exist")
    page = root / "solutions" / f"{board.replace('_', '-')}.md"
    if page.exists() and not force:
        raise FileExistsError(f"{page.relative_to(root)} exists; pass --force to overwrite it")
    title = title or default_title(board)
    short = short or re.sub(r"^Design (an? )?", "", title)
    page.parent.mkdir(parents=True, exist_ok=True)
    page.write_text(TEMPLATE.format(title=title, short=short, category=category, board=board,
                                    url=build.excalidraw_url(board)), encoding="utf-8")
    return page


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Create a solution page for an Excalidraw board.")
    parser.add_argument("board", help="name of excalidraw/<board>.excalidraw, without the extension")
    parser.add_argument("--category", required=True, choices=build.CATEGORY_KEYS)
    parser.add_argument("--title", help='page title, e.g. "Design a URL Shortener"')
    parser.add_argument("--short", help="short name for cards and navigation, e.g. \"URL Shortener\"")
    parser.add_argument("--force", action="store_true", help="overwrite an existing page")
    args = parser.parse_args(argv)
    root = Path(__file__).resolve().parent.parent
    try:
        page = create(root, args.board, args.category, args.title, args.short, args.force)
    except (ValueError, FileNotFoundError, FileExistsError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    print(f"Created {page.relative_to(root)}. Fill it in, then run python3 tools/build.py and python3 tools/check.py.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
