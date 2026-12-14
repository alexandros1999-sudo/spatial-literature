import unittest
from report import summarise
from unittest.mock import patch
from trends import collect


class TrendTests(unittest.TestCase):
    def test_overlap_denominator(self):
        self.assertEqual(summarise([2020, 1000, 10, 20, 3]), (2020, 10000, 20000, 30))

    def test_empty(self):
        self.assertIsNone(summarise([2020, 1000, 0, 20, 0])[-1])

    def test_inconsistent(self):
        with self.assertRaises(ValueError):
            summarise([2020, 100, 90, 80, 1])

    @patch("trends.count", side_effect=[100, 10, 20, 4])
    def test_query(self, mock):
        self.assertEqual(collect(2022), [2022, 100, 10, 20, 4])
        self.assertIn("SRC:MED AND PUB_YEAR:2022", mock.call_args.args[0])
        self.assertEqual(mock.call_args.args[0].count("TITLE_ABS"), 2)
