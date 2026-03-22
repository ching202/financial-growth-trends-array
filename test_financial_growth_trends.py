import unittest
from financial_growth_trends import sorted_squared_growth


class TestFinancialGrowthTrends(unittest.TestCase):

    # ---------- Normal Cases ----------

    def test_mixed_negative_and_positive_values(self):
        arr = [-5, -2, 0, 3, 10]
        expected = [0, 4, 9, 25, 100]
        self.assertEqual(sorted_squared_growth(arr), expected)

    def test_another_mixed_case(self):
        arr = [-8, -3, 2, 4, 12]
        expected = [4, 9, 16, 64, 144]
        self.assertEqual(sorted_squared_growth(arr), expected)

    def test_all_positive_values(self):
        arr = [1, 2, 3, 4]
        expected = [1, 4, 9, 16]
        self.assertEqual(sorted_squared_growth(arr), expected)

    # ---------- Edge Cases ----------

    def test_empty_array(self):
        arr = []
        expected = []
        self.assertEqual(sorted_squared_growth(arr), expected)

    def test_single_element(self):
        arr = [-7]
        expected = [49]
        self.assertEqual(sorted_squared_growth(arr), expected)

    def test_all_negative_values(self):
        arr = [-9, -5, -3, -1]
        expected = [1, 9, 25, 81]
        self.assertEqual(sorted_squared_growth(arr), expected)

    # Optional extra edge case
    def test_all_zeroes(self):
        arr = [0, 0, 0]
        expected = [0, 0, 0]
        self.assertEqual(sorted_squared_growth(arr), expected)


if __name__ == "__main__":
    unittest.main()