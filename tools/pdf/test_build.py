import tempfile
import unittest
from pathlib import Path

from bs4 import BeautifulSoup

from tools.pdf.build import make_sections


class MakeSectionsTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.site = Path(self.temp.name)
        (self.site / "guide").mkdir()
        (self.site / "assets").mkdir()
        (self.site / "assets" / "image.png").write_bytes(b"image")
        (self.site / "index.html").write_text(
            '<article class="md-content__inner"><h1 id="shared">Home</h1>'
            '<a href="guide/#shared">Guide</a>'
            '<img src="assets/image.png"></article>',
            encoding="utf-8",
        )
        (self.site / "guide" / "index.html").write_text(
            '<article class="md-content__inner"><h1 id="shared">Guide</h1>'
            '<a href="../#shared">Home</a><a href="#shared">Here</a></article>',
            encoding="utf-8",
        )
        self.nav = [{"Home": "index.md"}, {"Guide": "guide.md"}]

    def test_links_and_images_are_rewritten_for_combined_document(self):
        sections = make_sections(self.site, self.site, self.nav, "https://example.org/docs/")
        home, guide = [BeautifulSoup(str(article), "html.parser") for _, article in sections]
        self.assertEqual(home.h1["id"], "page-1--shared")
        self.assertEqual(guide.h1["id"], "page-2--shared")
        self.assertEqual(home.a["href"], "#page-2--shared")
        self.assertEqual([link["href"] for link in guide.select("a")],
                         ["#page-1--shared", "#page-2--shared"])
        self.assertEqual(home.img["src"], (self.site / "assets" / "image.png").as_uri())

    def test_missing_image_fails_instead_of_producing_incomplete_pdf(self):
        (self.site / "assets" / "image.png").unlink()
        with self.assertRaises(FileNotFoundError):
            make_sections(self.site, self.site, self.nav, "https://example.org/docs/")

    def test_unknown_internal_anchor_fails(self):
        path = self.site / "guide" / "index.html"
        path.write_text(path.read_text(encoding="utf-8").replace("../#shared", "../#missing"),
                        encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Unknown anchor"):
            make_sections(self.site, self.site, self.nav, "https://example.org/docs/")


if __name__ == "__main__":
    unittest.main()
