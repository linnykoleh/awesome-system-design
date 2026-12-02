import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

import fixture
import build


class BuildTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = fixture.make_repo(tmp.name)

    def read(self, rel):
        return (self.root / rel).read_text(encoding="utf-8")

    def test_second_run_changes_nothing(self):
        first = build.run(self.root)
        self.assertIn(self.root / "README.MD", first)
        self.assertIn(self.root / "fundamentals/caching.md", first)
        self.assertEqual(build.run(self.root), [])
        self.assertEqual(build.run(self.root, check=True), [])

    def test_check_mode_reports_edits_inside_blocks_and_writes_nothing(self):
        build.run(self.root)
        page = self.root / "solutions/README.md"
        edited = page.read_text(encoding="utf-8").replace("Ticketmaster</b>", "Ticketmaster edited</b>")
        page.write_text(edited, encoding="utf-8")
        self.assertEqual(build.run(self.root, check=True), [page])
        self.assertEqual(page.read_text(encoding="utf-8"), edited)
        self.assertEqual(build.run(self.root), [page])

    def test_check_mode_before_first_build_lists_files(self):
        before = self.read("README.MD")
        self.assertIn(self.root / "README.MD", build.run(self.root, check=True))
        self.assertEqual(self.read("README.MD"), before)

    def test_nav_follows_folder_index(self):
        build.run(self.root)
        framework = self.read("playbook/framework.md")
        tradeoffs = self.read("playbook/tradeoffs.md")
        self.assertIn("---\n\n[Interview playbook](README.md) · [Common trade-offs](tradeoffs.md) →\n", framework)
        self.assertIn("---\n\n← [Interview framework](framework.md) · [Interview playbook](README.md)\n", tradeoffs)
        self.assertTrue(tradeoffs.endswith("<!-- END GENERATED: nav -->\n"))

    def test_solution_nav_uses_category_order_then_title(self):
        build.run(self.root)
        self.assertIn("[Solutions](README.md) · [Ticketmaster](ticketmaster.md) →", self.read("solutions/url-shortener.md"))
        self.assertIn("← [URL Shortener](url-shortener.md) · [Solutions](README.md)\n", self.read("solutions/ticketmaster.md"))

    def test_breadcrumbs(self):
        build.run(self.root)
        self.assertIn("[Home](../README.MD) › [Solutions](README.md) › Ticketmaster\n",
                      self.read("solutions/ticketmaster.md"))
        self.assertTrue(self.read("solutions/ticketmaster.md").startswith(
            "<!--\ntitle: Design Ticketmaster\n"))
        self.assertTrue(self.read("fundamentals/databases/sql.md").startswith(
            "<!-- BEGIN GENERATED: breadcrumb -->\n\n"
            "[Home](../../README.MD) › [Fundamentals](../README.md) › [Databases](README.md) › SQL databases\n"))
        self.assertIn("[Home](../../README.MD) › [Fundamentals](../README.md) › Databases\n",
                      self.read("fundamentals/databases/README.md"))
        self.assertIn("[Home](../README.MD) › Interview playbook\n", self.read("playbook/README.md"))
        self.assertIn("[Home](README.MD) › Resources\n", self.read("resources.md"))
        framework = self.read("playbook/framework.md")
        self.assertTrue(framework.startswith("<!-- origin: own -->\n<!-- BEGIN GENERATED: breadcrumb -->\n"))
        self.assertNotIn("nav", self.read("playbook/README.md"))

    def test_gallery_index_boards_and_badges(self):
        build.run(self.root)
        readme = self.read("README.MD")
        self.assertIn("2 problems, grouped by the kind of system.", readme)
        self.assertLess(readme.index("### Infrastructure & platform"), readme.index("### Marketplaces & booking"))
        self.assertNotIn("### Social & content", readme)
        self.assertIn('<a href="solutions/ticketmaster.md"><img src="excalidraw/thumbnails/ticketmaster.jpg" '
                      'width="240" alt="Ticketmaster diagram"></a><br>', readme)
        self.assertIn("<sub>distributed lock · two-phase reservation (reserve -&gt; confirm) · "
                      "virtual waiting queue</sub>", readme)
        self.assertIn("| distributed lock | 2 | [URL Shortener](solutions/url-shortener.md), "
                      "[Ticketmaster](solutions/ticketmaster.md) |", readme)
        self.assertNotIn("| read replicas |", readme)
        self.assertIn("https://img.shields.io/badge/solutions-2-blue.svg", readme)
        self.assertIn("CC%20BY%204.0", readme)
        index = self.read("solutions/README.md")
        self.assertIn('<a href="ticketmaster.md"><img src="../excalidraw/thumbnails/ticketmaster.jpg"', index)
        self.assertIn("| read replicas | 1 | [URL Shortener](url-shortener.md) |", index)
        boards = self.read("excalidraw/README.md")
        url = ("https://excalidraw.com/#url=https%3A%2F%2Fraw.githubusercontent.com%2Flinnykoleh%2F"
               "awesome-system-design%2FHEAD%2Fexcalidraw%2Fticketmaster.excalidraw")
        self.assertEqual(build.excalidraw_url("ticketmaster"), url)
        self.assertIn("| Board | Diagram | Page | Edit |", boards)
        self.assertIn(f"| [ticketmaster.excalidraw](ticketmaster.excalidraw) | [PNG](images/ticketmaster.png) | "
                      f"[Ticketmaster](../solutions/ticketmaster.md) | [Open in Excalidraw]({url}) |", boards)
        self.assertIn("| [online_auction.excalidraw](online_auction.excalidraw) | [PNG](images/online_auction.png) | "
                      "— |", boards)

    def test_unknown_category_and_block_fail(self):
        page = self.root / "solutions/ticketmaster.md"
        page.write_text(page.read_text(encoding="utf-8").replace("marketplaces", "nope"), encoding="utf-8")
        with self.assertRaisesRegex(build.BuildError, "nope"):
            build.run(self.root)
        page.write_text(page.read_text(encoding="utf-8").replace("nope", "marketplaces"), encoding="utf-8")
        fixture.write(self.root, "notes.md", fixture.block("mystery") + "\n")
        with self.assertRaisesRegex(build.BuildError, "mystery"):
            build.run(self.root)
        fixture.write(self.root, "notes.md", fixture.block("nav") + "\n")
        with self.assertRaisesRegex(build.BuildError, "notes.md:1: .*section"):
            build.run(self.root)

    def test_unpaired_markers_fail(self):
        build.run(self.root)
        page = self.root / "fundamentals/caching.md"
        text = page.read_text(encoding="utf-8")
        page.write_text(text.replace("<!-- END GENERATED: breadcrumb -->", "", 1), encoding="utf-8")
        with self.assertRaisesRegex(build.BuildError, "fundamentals/caching.md:1: .*'breadcrumb' has no END"):
            build.run(self.root)
        self.assertNotIn("Text.\n\n<!-- BEGIN GENERATED: breadcrumb", page.read_text(encoding="utf-8"))
        page.write_text(text.replace("<!-- BEGIN GENERATED: nav -->", "", 1), encoding="utf-8")
        with self.assertRaisesRegex(build.BuildError, "fundamentals/caching.md:\\d+: END marker .*'nav'"):
            build.run(self.root, check=True)
        readme = self.root / "README.MD"
        readme.write_text(readme.read_text(encoding="utf-8").replace("<!-- END GENERATED: solutions-gallery -->", ""),
                          encoding="utf-8")
        page.write_text(text, encoding="utf-8")
        with self.assertRaisesRegex(build.BuildError, "README.MD:\\d+: .*'solutions-gallery' has no END"):
            build.run(self.root, check=True)

    def test_git_ignored_files_are_skipped(self):
        if shutil.which("git") is None:
            self.skipTest("git is not installed")
        subprocess.run(["git", "init", "-q", str(self.root)], check=True)
        fixture.write(self.root, ".gitignore", "notes/\n")
        fixture.write(self.root, "notes/local.md", "<!-- BEGIN GENERATED: mystery -->\n")
        files = build.markdown_files(self.root)
        self.assertNotIn("notes/local.md", files)
        self.assertIn("README.MD", files)
        build.run(self.root)


if __name__ == "__main__":
    unittest.main()
