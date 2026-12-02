"""Small fake repositories for the tests, written into temporary directories."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))


def block(name):
    """Empty generated block markers."""
    return f"<!-- BEGIN GENERATED: {name} -->\n<!-- END GENERATED: {name} -->"


def write(root, rel, text):
    """Write a text file, creating parent folders."""
    path = Path(root) / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def solution(title, short, category, board, patterns):
    """A filled solution page with meta, generated blocks and a Patterns line."""
    return (
        "<!--\n"
        f"title: {title}\n"
        f"short: {short}\n"
        f"category: {category}\n"
        f"board: {board}\n"
        f"patterns: {'; '.join(patterns)}\n"
        "-->\n"
        f"{block('breadcrumb')}\n\n"
        f"# {title}\n\n"
        "A summary.\n\n"
        f"**Patterns:** {' · '.join(patterns)}\n\n"
        f"[![{short}](../excalidraw/images/{board}.png)](../excalidraw/images/{board}.png)\n\n"
        f"[Download .excalidraw](../excalidraw/{board}.excalidraw)\n\n"
        f"{block('nav')}\n"
    )


def make_repo(root):
    """A repository with every section kind and every generated block; returns its root."""
    root = Path(root)
    write(root, "README.MD",
          "<h1 align=\"center\">Awesome System Design</h1>\n\n"
          f"{block('badges')}\n\n"
          "## Solutions\n\n"
          f"{block('solutions-gallery')}\n\n"
          "<details>\n<summary>Patterns</summary>\n\n"
          f"{block('patterns-index')}\n\n"
          "</details>\n\n"
          "## What else is inside\n\n"
          "- [Playbook](playbook/README.md)\n"
          "- [Fundamentals](fundamentals/README.md)\n"
          "- [Boards](excalidraw/README.md)\n")
    write(root, "solutions/README.md",
          f"{block('breadcrumb')}\n\n# Solutions\n\n"
          f"{block('solutions-gallery')}\n\n## Patterns\n\n{block('patterns-index')}\n")
    write(root, "solutions/ticketmaster.md", solution(
        "Design Ticketmaster", "Ticketmaster", "marketplaces", "ticketmaster",
        ["distributed lock", "two-phase reservation (reserve -> confirm)", "virtual waiting queue"]))
    write(root, "solutions/url-shortener.md", solution(
        "Design a URL Shortener", "URL Shortener", "infrastructure", "url_shortener",
        ["read replicas", "distributed lock", "global counter"]))
    write(root, "excalidraw/README.md",
          f"{block('breadcrumb')}\n\n# Excalidraw boards\n\nEditable sources.\n\n{block('boards')}\n")
    for board in ("ticketmaster", "url_shortener", "online_auction"):
        write(root, f"excalidraw/{board}.excalidraw", '{"type": "excalidraw", "elements": []}\n')
        write(root, f"excalidraw/images/{board}.png", "png")
    for slug in ("ticketmaster", "url-shortener"):
        write(root, f"excalidraw/thumbnails/{slug}.jpg", "jpg")
    write(root, "playbook/README.md",
          f"{block('breadcrumb')}\n\n# Interview playbook\n\nHow to run the interview.\n\n"
          "| Page | What's inside |\n| --- | --- |\n"
          "| [Framework](framework.md) | Steps |\n"
          "| [Trade-offs](tradeoffs.md) | Choices |\n"
          "| [Framework again](framework.md) | Repeated link |\n")
    write(root, "playbook/tradeoffs.md", "# Common trade-offs\n\nText.\n")
    write(root, "playbook/framework.md", "<!-- origin: own -->\n# Interview framework\n\nText.\n")
    write(root, "fundamentals/README.md",
          "# Fundamentals\n\n- [Caching](caching.md)\n- [Databases](databases/README.md)\n")
    write(root, "fundamentals/caching.md", "# Caching\n\nText.\n")
    write(root, "fundamentals/databases/README.md", "# Databases\n\n- [SQL](sql.md)\n")
    write(root, "fundamentals/databases/sql.md", "# SQL databases\n\nText.\n")
    write(root, "resources.md", f"{block('breadcrumb')}\n\n# Resources\n\n- [Home](README.MD)\n")
    write(root, "LICENSE", "license\n")
    return root
