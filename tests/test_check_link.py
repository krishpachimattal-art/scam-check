import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills" / "scam-check" / "scripts"))
from check_link import check  # noqa: E402


class CheckLinkTests(unittest.TestCase):
    def assert_warns(self, link, text):
        self.assertIn(text, " ".join(check(link)["warnings"]))

    def test_real_sites_have_no_warnings(self):
        for link in ("https://www.paypal.com/signin", "usps.com",
                     "https://www.amazon.co.uk/orders", "https://amazon.com.au",
                     "https://www.google.de", "https://pineapple.com"):
            self.assertEqual(check(link)["warnings"], [], link)

    def test_brand_in_subdomain(self):
        link = "https://paypal.com.secure-id.example/login"
        self.assertEqual(check(link)["site"], "secure-id.example")
        self.assert_warns(link, "Mentions paypal")

    def test_brand_with_hyphen(self):
        self.assert_warns("usps-parcel.top", "Mentions usps")

    def test_number_swaps(self):
        self.assert_warns("https://paypa1.com", "imitate the name paypal")
        self.assert_warns("https://g00gle.com", "imitate the name google")

    def test_at_sign(self):
        link = "https://google.com@evil.example/"
        self.assertEqual(check(link)["site"], "evil.example")
        self.assert_warns(link, "@ sign")

    def test_number_address_and_http(self):
        self.assert_warns("http://192.0.2.1/login", "raw number address")
        self.assert_warns("http://192.0.2.1/login", "not encrypted")

    def test_shortener(self):
        self.assert_warns("https://bit.ly/abc", "Shortened")

    def test_non_english_letters(self):
        self.assert_warns("https://p\u0430ypal.com", "non-English")
        self.assert_warns("https://xn--pypal-4ve.com", "non-English")

    def test_unreadable_input(self):
        for link in ("", "https://", "http://[broken"):
            self.assertIsNone(check(link)["site"], link)


if __name__ == "__main__":
    unittest.main()
