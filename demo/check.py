"""Checks the three ZESTA banners: size, weight, local files only, and when the button appears. Run: python demo/check.py"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).parent
SIZES = [(300, 250), (300, 600), (728, 90)]
MAX_BYTES = 600_000   # my limit for one banner, pictures included
LATEST_BUTTON = 2.0   # seconds


class Banners(unittest.TestCase):
    def each(self):
        for w, h in SIZES:
            folder = ROOT / f"{w}x{h}"
            with self.subTest(size=folder.name):
                yield w, h, folder, (folder / "index.html").read_text(encoding="utf-8")

    def test_declared_size(self):
        for w, h, _, html in self.each():
            self.assertIn(f'content="width={w},height={h}"', html)
            self.assertIn(f"html,body{{width:{w}px;height:{h}px", html)

    def test_weight(self):
        for _, _, folder, _ in self.each():
            self.assertLess(sum(f.stat().st_size for f in folder.iterdir()), MAX_BYTES)

    def test_local_files_only(self):
        for _, _, folder, html in self.each():
            self.assertNotRegex(html, r"https?://")
            for src in re.findall(r'(?:src|href)="(?!javascript)([^"]+)"', html):
                self.assertTrue((folder / src).exists(), src)

    def test_one_click_exit(self):
        for _, _, _, html in self.each():
            self.assertEqual(html.count("window.clickTag"), 1)

    def test_button_arrives_in_time(self):
        for _, _, _, html in self.each():
            length, delay = re.search(r"\.cta\{[^}]*animation:up ([\d.]+)s [^}]*?\) ([\d.]+)s both", html).groups()
            self.assertLessEqual(float(length) + float(delay), LATEST_BUTTON)

    def test_still_version(self):
        for _, _, _, html in self.each():
            self.assertIn("prefers-reduced-motion:reduce", html)


if __name__ == "__main__":
    unittest.main()
