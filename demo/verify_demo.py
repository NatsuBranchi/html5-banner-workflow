from pathlib import Path
import re
import unittest
from zipfile import ZipFile
ROOT = Path(__file__).parent
SIZES = [(300,250), (300,600), (728,90)]

class DemoChecks(unittest.TestCase):
    def test_offline_preview_is_local_and_nonclickable(self):
        for width, height in SIZES:
            key = f"{width}x{height}"
            with self.subTest(key=key):
                folder = ROOT / key
                html = (folder / "index.html").read_text(encoding="utf-8")
                self.assertIn(f"width={width},height={height}", html)
                self.assertTrue((folder / "img.jpg").read_bytes().startswith(b"\xff\xd8"))
                self.assertNotRegex(html, r"https?://")
                self.assertNotIn("javascript:", html)

    def test_original_demo_archives(self):
        for width, height in SIZES:
            key = f"{width}x{height}"
            archive = ROOT / "exports" / f"Verdelume_Limone_{key}_DEMO.zip"
            with self.subTest(key=key), ZipFile(archive) as z:
                self.assertEqual(sorted(z.namelist()), ["img.jpg", "index.html"])
                self.assertLess(archive.stat().st_size, 600_000)
                html = z.read("index.html").decode("utf-8")
                self.assertIn(f"width={width},height={height}", html)
                self.assertRegex(html, r'var clickTag\s*=\s*""')
if __name__ == "__main__":
    unittest.main(verbosity=2)
