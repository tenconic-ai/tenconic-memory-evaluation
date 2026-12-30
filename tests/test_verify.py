import copy
import json
import unittest

from verify import ROOT, build_boards, check_published, load_data, panel_scores


class AggregateVerificationTests(unittest.TestCase):
    def test_all_published_boards(self):
        boards = build_boards(load_data())
        expected = json.loads((ROOT / "results" / "published-standings.json").read_text(encoding="utf-8"))["boards"]
        check_published(boards, expected)
        self.assertEqual(len(boards), 8)
        self.assertEqual(len(boards["questions"]), 12)
        self.assertEqual(len(boards["equal"]), 12)

    def test_partial_peers_do_not_enter_composites(self):
        boards = build_boards(load_data())
        self.assertIn("MemoryLake", [row[0] for row in boards["locomo"]])
        self.assertNotIn("MemoryLake", [row[0] for row in boards["questions"]])

    def test_rejects_invalid_panel_sum(self):
        data = copy.deepcopy(load_data())
        data["panels"][0]["sum"] = data["panels"][0]["n"] + 1
        with self.assertRaises(ValueError):
            panel_scores(data)


if __name__ == "__main__":
    unittest.main()
