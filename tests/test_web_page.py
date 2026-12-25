import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills" / "scam-check" / "scripts"))
from check_link import BRANDS  # noqa: E402


class WebPageTests(unittest.TestCase):
    def test_brand_lists_match(self):
        page = (ROOT / "index.html").read_text(encoding="utf-8")
        data = re.search(r'id="brands">(.*?)</script>', page, re.DOTALL).group(1)
        web = {brand: set(sites) for brand, sites in json.loads(data).items()}
        self.assertEqual(web, BRANDS)


if __name__ == "__main__":
    unittest.main()
