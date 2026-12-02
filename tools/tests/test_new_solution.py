import tempfile
import unittest

import fixture
import build
import new_solution
from mdlib import read_meta


class NewSolutionTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = fixture.make_repo(tmp.name)
        build.run(self.root)

    def test_creates_page_and_build_adds_card_row_and_nav(self):
        page = new_solution.create(self.root, "online_auction", "marketplaces", "Design an Online Auction", None)
        self.assertEqual(page, self.root / "solutions/online-auction.md")
        text = page.read_text(encoding="utf-8")
        meta = read_meta(text)
        self.assertEqual(meta["title"], "Design an Online Auction")
        self.assertEqual(meta["short"], "Online Auction")
        self.assertEqual(meta["category"], "marketplaces")
        self.assertEqual(meta["board"], "online_auction")
        self.assertIn("\n**Patterns:** <!--", text)
        self.assertIn(f"[Open in Excalidraw]({build.excalidraw_url('online_auction')})", text)
        self.assertIn("(../excalidraw/images/online_auction.png)", text)
        self.assertIn("[Download .excalidraw](../excalidraw/online_auction.excalidraw)", text)

        self.assertIn(page, build.run(self.root))
        self.assertIn('<a href="solutions/online-auction.md">', (self.root / "README.MD").read_text(encoding="utf-8"))
        self.assertIn('<a href="online-auction.md">', (self.root / "solutions/README.md").read_text(encoding="utf-8"))
        boards = (self.root / "excalidraw/README.md").read_text(encoding="utf-8")
        self.assertIn("| [Online Auction](../solutions/online-auction.md) |", boards)
        text = page.read_text(encoding="utf-8")
        self.assertIn("[Home](../README.MD) › [Solutions](README.md) › Online Auction\n", text)
        self.assertIn("← [URL Shortener](url-shortener.md) · [Solutions](README.md) · "
                      "[Ticketmaster](ticketmaster.md) →\n", text)
        self.assertEqual(build.run(self.root), [])

    def test_default_title_and_guards(self):
        page = new_solution.create(self.root, "online_auction", "marketplaces", None, None)
        self.assertEqual(read_meta(page.read_text(encoding="utf-8"))["title"], "Design Online Auction")
        with self.assertRaises(FileExistsError):
            new_solution.create(self.root, "online_auction", "marketplaces", None, None)
        new_solution.create(self.root, "online_auction", "social", "Design eBay", "eBay", force=True)
        self.assertEqual(read_meta(page.read_text(encoding="utf-8"))["short"], "eBay")
        with self.assertRaises(ValueError):
            new_solution.create(self.root, "online_auction", "nope", None, None, force=True)
        with self.assertRaises(FileNotFoundError):
            new_solution.create(self.root, "no_such_board", "social", None, None)


if __name__ == "__main__":
    unittest.main()
