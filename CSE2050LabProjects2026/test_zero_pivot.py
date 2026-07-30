# Name: Alondra Martinez 
#Lab partner: Isabella Thomas
#Lab 7

import unittest
from zero_pivot import find_zero, bubble_sort_negative, quick_sort_positive, sort_zero_pivoted

class TestZeroPivot(unittest.TestCase):
    """Test cases for zero_pivot functions."""

    def test_find_zero(self):
        # basic test
        self.assertEqual(find_zero([-5, -8, -2, 0, 4, 1, 7, 3]), 3)
        # zero at beginning
        self.assertEqual(find_zero([0, 1, 2, 3]), 0)
        # zero at end
        self.assertEqual(find_zero([-5, -4, -3, 0]), 3)
        # only zero
        self.assertEqual(find_zero([0]), 0)

    def test_bubble_sort_negative(self):
        nums = [-5, -8, -2, 0, 4, 1, 7, 3]
        bubble_sort_negative(nums, 3)
        self.assertEqual(nums, [-8, -5, -2, 0, 4, 1, 7, 3])

    def test_quick_sort_positive(self):
        nums = [-5, -8, -2, 0, 4, 1, 7, 3]
        quick_sort_positive(nums, 3)
        self.assertEqual(nums, [-5, -8, -2, 0, 1, 3, 4, 7])

    def test_sort_zero_pivoted(self):
        nums = [-5, -8, -2, 0, 4, 1, 7, 3]
        self.assertEqual(sort_zero_pivoted(nums), [-8, -5, -2, 0, 1, 3, 4, 7])

if __name__ == "__main__":
    unittest.main()