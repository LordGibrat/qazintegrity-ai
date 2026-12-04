import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "work"))
from qazintegrity_ai import read_records, score_records


def record(**changes):
    base = {"id": "1", "agency": "A", "supplier": "S", "bid_price": 100,
            "market_estimate": 100, "bid_count": 3, "amendments": 0}
    return {**base, **changes}


class ScoringTests(unittest.TestCase):
    def test_single_tender_is_not_a_recurring_winner(self):
        self.assertEqual(score_records([record()])[0]["score"], 0)

    def test_unknown_parties_are_not_treated_as_one_party(self):
        rows = [record(id=str(i), agency="Unknown agency", supplier="Unknown supplier") for i in range(3)]
        self.assertTrue(all(r["score"] == 0 for r in score_records(rows)))

    def test_price_and_single_bid_are_explained(self):
        row = score_records([record(bid_price=130, bid_count=1)])[0]
        self.assertEqual(row["score"], 55)
        self.assertEqual(len(row["reasons"]), 2)

    def test_demo_data_scores_in_range(self):
        self.assertTrue(all(0 <= r["score"] <= 100 for r in score_records(read_records())))


if __name__ == "__main__":
    unittest.main()
