import tempfile
import unittest
from pathlib import Path

import fixture
import build
import check


class CheckTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        fixture.write(self.root, "README.MD", "# Home\n\n- [Page](notes/page.md)\n")
        fixture.write(self.root, "notes/page.md", "# Page\n\n## Hello\n\nText.\n")

    def page(self, text):
        fixture.write(self.root, "notes/other.md", text)
        return check.run(self.root)

    def assertError(self, errors, *parts):
        self.assertTrue(any(all(p in e for p in parts) for e in errors), errors)

    def test_clean_fixture_has_no_errors(self):
        self.assertEqual(self.page("# Other\n\n[Page](page.md#hello) · [Home](../README.MD) · [Self](#other)\n"), [])

    def test_link_with_wrong_case_is_an_error(self):
        errors = self.page("# Other\n\nSee [home](../README.md).\n")
        self.assertError(errors, "notes/other.md:3:", "../README.md")

    def test_missing_file_folder_and_anchor(self):
        errors = self.page("# Other\n\n[a](page.md#missing)\n[b](nothing.md)\n[c](../notes)\n[d](#nope)\n")
        self.assertError(errors, "notes/other.md:3:", "missing anchor #missing in notes/page.md")
        self.assertError(errors, "notes/other.md:4:", "nothing.md")
        self.assertError(errors, "notes/other.md:5:", "folder")
        self.assertError(errors, "notes/other.md:6:", "missing anchor #nope in notes/other.md")
        self.assertEqual(len(errors), 4, errors)

    def test_image_over_4_mb_is_an_error(self):
        (self.root / "assets").mkdir()
        (self.root / "assets/big.png").write_bytes(b"0" * (4 * 1024 * 1024 + 1))
        (self.root / "assets/ok.png").write_bytes(b"0" * 1000)
        errors = check.run(self.root)
        self.assertError(errors, "assets/big.png", "4 MB")
        self.assertEqual(len(errors), 1, errors)

    def test_thumbnail_over_100_kb_is_an_error(self):
        thumbs = self.root / "excalidraw/thumbnails"
        thumbs.mkdir(parents=True)
        (thumbs / "x.jpg").write_bytes(b"0" * (100 * 1024 + 1))
        self.assertError(check.run(self.root), "excalidraw/thumbnails/x.jpg", "100 KB")

    def test_borrowed_image_needs_a_source(self):
        (self.root / "images").mkdir()
        (self.root / "images/x.png").write_bytes(b"png")
        body = "\n\n![figure](../images/x.png)\n"
        self.assertError(self.page("# Other" + body), "notes/other.md", "Source")
        self.assertEqual(self.page("# Other\n\n> [!NOTE]\n> Source: a book." + body), [])
        self.assertEqual(self.page("<!-- origin: own -->\n# Other" + body), [])
        quoted = self.page("# Other\n\nUse `<!-- origin: own -->` on own pages." + body)
        self.assertError(quoted, "notes/other.md", "Source")

    def test_affiliate_tag_is_an_error(self):
        errors = self.page("# Other\n\n[Book](https://www.amazon.com/dp/123?tag=abc)\n")
        self.assertError(errors, "notes/other.md:3:", "tag=")

    def test_front_matter_is_an_error(self):
        errors = self.page("---\ntitle: x\n---\n# Other\n")
        self.assertError(errors, "notes/other.md:1:", "front matter")

    def test_built_repository_is_clean_and_stale_blocks_are_reported(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = fixture.make_repo(tmp.name)
        self.assertTrue(check.run(root))
        build.run(root)
        self.assertEqual(check.run(root), [])
        readme = root / "README.MD"
        readme.write_text(readme.read_text(encoding="utf-8").replace("2 problems", "3 problems"), encoding="utf-8")
        errors = check.run(root)
        self.assertEqual(len(errors), 1, errors)
        self.assertError(errors, "README.MD", "build.py")

    def test_solution_without_patterns_and_unlisted_page(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = fixture.make_repo(tmp.name)
        page = root / "solutions/ticketmaster.md"
        text = page.read_text(encoding="utf-8")
        text = text.replace("**Patterns:** distributed lock", "**Patterns:** <!-- fill -->\n\nx: distributed lock")
        page.write_text(text, encoding="utf-8")
        fixture.write(root, "playbook/extra.md", "# Extra\n")
        build.run(root)
        errors = check.run(root)
        self.assertError(errors, "solutions/ticketmaster.md", "Patterns")
        self.assertError(errors, "playbook/README.md", "extra.md")
        self.assertEqual(len(errors), 2, errors)


if __name__ == "__main__":
    unittest.main()
