import unittest
from collections import Counter

from demo import CATALOG, cosine, recommend


class SimilarityTest(unittest.TestCase):
    def test_unit_and_orthogonal(self):
        a = Counter("aaab")
        self.assertEqual(cosine(a, Counter("cd")), 0)
        self.assertAlmostEqual(cosine(a, a), 1)
        self.assertAlmostEqual(cosine(a, Counter("aabb")), cosine(Counter("aabb"), a))

    def test_cold_start(self):
        self.assertEqual(recommend([]), [])
        self.assertEqual(recommend(["sketch"], [["camera"]]), [])

    def test_repeated_title_gets_one_vote(self):
        result = recommend(["ink"], [["ink", "color", "color"]])
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0][0], "color")
        self.assertAlmostEqual(result[0][1], 1 / (5 ** 0.5))

    def test_ties_break_by_title_id(self):
        result = recommend(["a"], [["a", "z"], ["a", "b"]])
        self.assertEqual([k for k, _ in result], ["b", "z"])

    def test_watched_titles_are_excluded(self):
        results = recommend(["ink", "sketch"])
        self.assertEqual(results[0][0], "color")
        self.assertFalse({"ink", "sketch"} & dict(results).keys())
        self.assertEqual(recommend(list(CATALOG)), [])


if __name__ == "__main__":
    unittest.main()
