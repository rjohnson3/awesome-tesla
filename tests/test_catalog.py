import json
import pathlib
import sys
import unittest
from html.parser import HTMLParser
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build

class Structure(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = []
        self.cards = []
        self.assets = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"): self.ids.append(a["id"])
        if tag == "article" and a.get("class") == "resource": self.cards.append(a)
        if tag in {"script", "link"}:
            asset = a.get("src", a.get("href"))
            if asset and not asset.startswith("http"): self.assets.append(asset)

class CatalogTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = build.load_catalog()
        cls.rs = cls.data["resources"]

    def test_outputs_in_sync(self):
        for path, expected in build.outputs(self.data).items():
            self.assertEqual(path.read_text(encoding="utf-8"), expected, str(path))

    def test_all_entries_in_static_html(self):
        parser = Structure()
        parser.feed((ROOT / "docs/index.html").read_text(encoding="utf-8"))
        self.assertEqual(len(parser.cards), len(self.rs))
        self.assertEqual(set(c["id"] for c in parser.cards), {"resource-" + r["id"] for r in self.rs})
        self.assertEqual(len(parser.ids), len(set(parser.ids)))
        self.assertEqual(Counter(c["data-category"] for c in parser.cards), Counter(r["category"] for r in self.rs))
        for asset in parser.assets: self.assertTrue((ROOT / "docs" / asset).is_file(), asset)

    def test_generated_readme_navigation(self):
        text=(ROOT/"README.md").read_text(encoding="utf-8")
        for category in self.data["categories"]:
            self.assertIn("## " + category["name"], text)
            self.assertIn("(#" + build.category_link(category["name"]) + ")", text)
        for r in self.rs:
            self.assertIn(f"({build.url_md(r['url'])})", text)

    def test_no_external_awesome_directory(self):
        self.assertNotIn("awesome.re/", (ROOT/"README.md").read_text())
        self.assertNotIn("sindresorhus/awesome", (ROOT/"README.md").read_text())

    def test_entertainment_and_review_status(self):
        for r in self.rs:
            if r["category"] == "browser":
                self.assertIn("Parked only", r["cautions"])
            if r["review"]["status"] == "existing-listing":
                self.assertIsNone(r["review"]["date"])
            else:
                self.assertTrue(r["review"]["date"])
                self.assertTrue(r["review"]["sources"])

if __name__ == "__main__":
    unittest.main()
