import unittest
from app import load_incidents, visible_case, score_diagnosis

class TestDemo(unittest.TestCase):
    def setUp(self):
        self.cases = load_incidents()
    def test_dataset_has_six_unique_cases(self):
        self.assertEqual(len(self.cases), 6)
        self.assertEqual(len({c["id"] for c in self.cases}), 6)
    def test_conditions_do_not_leak_answer(self):
        for case in self.cases:
            for condition in ("A", "B", "C"):
                view = visible_case(case, condition)
                self.assertNotIn("ground_truth", view)
                self.assertNotIn("mock_recommendation", view)
    def test_same_recommendation_in_b_and_c(self):
        for case in self.cases:
            b, c = visible_case(case, "B"), visible_case(case, "C")
            self.assertEqual(b["recommendation"], c["recommendation"])
            self.assertEqual(b["logs"], c["logs"])
            self.assertNotIn("evidence_ids", b)
            self.assertIn("evidence_ids", c)
    def test_a_has_no_recommendation(self):
        self.assertNotIn("recommendation", visible_case(self.cases[0], "A"))
    def test_mock_has_two_intentionally_wrong_suggestions(self):
        wrong = [c for c in self.cases if c["mock_recommendation"]["cause"] != c["ground_truth"]]
        self.assertEqual(len(wrong), 2)
    def test_scoring(self):
        for case in self.cases:
            self.assertTrue(score_diagnosis(case, case["ground_truth"]))
    def test_invalid_condition(self):
        with self.assertRaises(ValueError):
            visible_case(self.cases[0], "D")

if __name__ == "__main__":
    unittest.main()
