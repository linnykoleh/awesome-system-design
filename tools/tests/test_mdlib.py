import unittest

import fixture  # noqa: F401  (puts tools/ on sys.path)
from mdlib import anchors_for, heading_plain_text, iter_links, marker_errors, read_meta, replace_block, slugify


class SlugifyTest(unittest.TestCase):
    def test_github_slugs(self):
        self.assertEqual(slugify("Design Ticketmaster"), "design-ticketmaster")
        self.assertEqual(slugify("📈 Resources:"), "-resources")
        self.assertEqual(slugify("A  -  B"), "a-----b")
        self.assertEqual(slugify("Привіт Світе"), "привіт-світе")
        self.assertEqual(slugify("⚙️ Tech Blogs:"), "️-tech-blogs")
        self.assertEqual(slugify("!!! ACID relates to transactions"), "-acid-relates-to-transactions")

    def test_inline_markup_is_removed(self):
        self.assertEqual(slugify(heading_plain_text("`code` and **bold**")), "code-and-bold")
        self.assertEqual(slugify(heading_plain_text(":rocket: Launch")), "rocket-launch")
        self.assertEqual(heading_plain_text("[Link](x.md) and _it_ and snake_case"), "Link and it and snake_case")
        self.assertEqual(heading_plain_text("A &amp; B <sub>x</sub>"), "A & B x")


class AnchorsTest(unittest.TestCase):
    def test_duplicates_get_numbers(self):
        text = "# Hello World\n# Hello World\n# Hello World\n# Hello-World\n"
        self.assertEqual(anchors_for(text), {"hello-world", "hello-world-1", "hello-world-2", "hello-world-3"})

    def test_headings_in_code_fences_are_ignored(self):
        text = "# Real\n\n```\n# Fake\n```\n\n~~~~python\n## Also fake\n~~~~\n"
        self.assertEqual(anchors_for(text), {"real"})

    def test_html_anchors_count(self):
        text = '# Page\n\n<a name="old-x"></a>\n<p id="other">x</p>\n'
        self.assertEqual(anchors_for(text), {"page", "old-x", "other"})

    def test_every_html_anchor_attribute_counts(self):
        text = '<a name="two" id="three"></a>\n<a data-id="no" title="id=no" name=bare></a>\n'
        self.assertEqual(anchors_for(text), {"two", "three", "bare"})

    def test_indented_fences_in_list_items_are_code(self):
        text = "# Real\n\n- item\n\n    ```sh\n    # comment\n    [x](inside.md)\n    ```\n"
        self.assertEqual(anchors_for(text), {"real"})
        self.assertEqual(list(iter_links(text)), [])

    def test_closing_hashes_and_indent(self):
        self.assertEqual(anchors_for("  ## Title ##\n#NoSpace\n"), {"title"})


class LinksTest(unittest.TestCase):
    def test_markdown_and_html_links(self):
        text = (
            "Intro [a](a.md) and ![img](i.png \"title\")\n"
            "[![thumb](t.jpg)](page.md#x)\n"
            '<a href="h.md"><img src="s.png" width="240"></a>\n'
            "`[not](code.md)`\n"
            "```\n[not](fenced.md)\n```\n"
            "<!-- [not](comment.md) -->\n"
            "[spaced](<with space.md>)\n"
        )
        found = [(link.target, link.line, link.kind) for link in iter_links(text)]
        self.assertEqual(found, [
            ("a.md", 1, "link"),
            ("i.png", 1, "image"),
            ("page.md#x", 2, "link"),
            ("t.jpg", 2, "image"),
            ("h.md", 3, "href"),
            ("s.png", 3, "src"),
            ("with space.md", 9, "link"),
        ])

    def test_every_html_url_attribute_counts(self):
        found = [(link.target, link.kind) for link in iter_links('<img src="a.png" srcset="b.png 2x, c.png 3x">\n'
                                                                  '<img src=noquote.png alt="src=no.png">\n')]
        self.assertEqual(found, [("a.png", "src"), ("b.png", "src"), ("c.png", "src"), ("noquote.png", "src")])

    def test_reference_definitions(self):
        found = [(link.target, link.line) for link in iter_links("Text\n\n[ref]: https://example.com/x\n")]
        self.assertEqual(found, [("https://example.com/x", 3)])


class MetaTest(unittest.TestCase):
    def test_leading_comment(self):
        text = "<!--\ntitle: Design X\nshort: X\npatterns: a; b (c -> d)\n-->\n# Design X\n"
        self.assertEqual(read_meta(text), {"title": "Design X", "short": "X", "patterns": "a; b (c -> d)"})

    def test_single_line_and_missing(self):
        self.assertEqual(read_meta("<!-- origin: own -->\n# T\n"), {"origin": "own"})
        self.assertEqual(read_meta("# T\n<!--\nk: v\n-->\n"), {})
        self.assertEqual(read_meta("<!-- BEGIN GENERATED: nav -->\n"), {})


class ReplaceBlockTest(unittest.TestCase):
    def test_replaces_only_the_named_block(self):
        text = ("a\n<!-- BEGIN GENERATED: x -->\nold\n<!-- END GENERATED: x -->\n"
                "<!-- BEGIN GENERATED: y -->\nkeep\n<!-- END GENERATED: y -->\n")
        out = replace_block(text, "x", "new")
        self.assertEqual(out, ("a\n<!-- BEGIN GENERATED: x -->\n\nnew\n\n<!-- END GENERATED: x -->\n"
                               "<!-- BEGIN GENERATED: y -->\nkeep\n<!-- END GENERATED: y -->\n"))
        self.assertEqual(replace_block(out, "x", "new"), out)

    def test_unpaired_markers_are_reported(self):
        begin, end = "<!-- BEGIN GENERATED: a -->", "<!-- END GENERATED: a -->"
        self.assertEqual(marker_errors(f"{begin}\nx\n{end}\n`{end}`\n"), [])
        self.assertEqual(marker_errors(f"x\n{begin}\nx\n"), [(2, "generated block 'a' has no END marker")])
        self.assertEqual(marker_errors(f"x\n\n{end}\n"), [(3, "END marker of generated block 'a' has no BEGIN marker")])
        self.assertEqual(len(marker_errors(f"{begin}\n<!-- BEGIN GENERATED: b -->\n<!-- END GENERATED: b -->\n")), 1)

    def test_missing_markers(self):
        with self.assertRaises(KeyError):
            replace_block("no markers\n", "x", "body")
        with self.assertRaises(KeyError):
            replace_block("<!-- BEGIN GENERATED: x -->\n", "x", "body")


if __name__ == "__main__":
    unittest.main()
