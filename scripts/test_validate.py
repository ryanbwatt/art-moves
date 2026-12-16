#!/usr/bin/env python3
"""Checks that validate.py rejects known-bad rows. Run: python3 scripts/test_validate.py"""
import copy, pathlib, sys, unittest
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from validate import check_row

GOOD = {
    "id": "2026-12-09-sothebys-rembrandt-man-dishevelled-hair", "issue": 4, "featured": True,
    "house": "sothebys", "location": "London", "sale_name": "Old Master & 19th Century Paintings Evening Auction",
    "sale_date": "2026-12-09", "category": "fine_art", "maker": "Rembrandt van Rijn",
    "title": "Study of a man with dishevelled hair, bust-length", "year_made": "1635",
    "currency": "GBP", "price_basis": "with_premium", "price_hammer": 16000000, "price_with_premium": 18910000,
    "estimate_low": 6000000, "estimate_high": 8000000, "vs_estimate": "above",
    "fx_rate_to_usd": 1.3047, "fx_date": "2026-12-09", "fx_source": "ECB reference rate via Frankfurter",
    "price_usd": 24671877, "guarantee": "none", "buyer_status": "anonymous", "buyer_name": None,
    "buyer_attribution": None, "price_source": "press", "confidence": "medium",
    "bidding_notes": "Mostly telephone bidding.",
    "why_it_matters": "Attribution is the whole asset here.",
    "sources": [{"url": "https://www.theartnewspaper.com/x", "publisher": "The Art Newspaper", "type": "press", "accessed": "2026-12-15"}],
}

def bad(**changes):
    r = copy.deepcopy(GOOD)
    r.update(changes)
    return r

class ValidateTest(unittest.TestCase):
    def test_good_row_passes(self):
        self.assertEqual(check_row(copy.deepcopy(GOOD), set()), [])

    def test_bad_rows_fail(self):
        cases = {
            "guarantee unknown but notes mention one": bad(guarantee="unknown", financing_notes="Third-party guarantee in place."),
            "price_usd does not match fx": bad(price_usd=20000000),
            "vs_estimate wrong": bad(vs_estimate="within"),
            "anonymous row with a buyer name": bad(buyer_name="Someone"),
            "house price with no primary source": bad(price_source="house"),
            "http source": bad(sources=[{"url": "http://example.com", "publisher": "X", "type": "press"}]),
        }
        for name, row in cases.items():
            with self.subTest(name):
                self.assertNotEqual(check_row(row, set()), [])

if __name__ == "__main__":
    unittest.main()
