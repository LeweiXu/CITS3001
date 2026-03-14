#! /usr/bin/env python3

import unittest

from fractional_knapsack import *


class TestFractionalKnapsack(unittest.TestCase):
    def test_example(self):
        capacity = 10
        items = [(3, 10), (3, 15), (4, 8), (2, 10), (5, 12), (1, 8)]
        expected = 8 + 15 + 10 + 10 + Fraction(1, 5) * 12
        received = frac_knapsack(capacity, items)
        self.assertEqual(received, expected)


if __name__ == '__main__':
    unittest.main()
