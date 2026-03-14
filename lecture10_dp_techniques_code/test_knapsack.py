#! /usr/bin/env python3

import unittest

from knapsack import *


class TestKnapsack(unittest.TestCase):
    def test_example(self):
        capacity = 8
        items = [(1, 2), (3, 4), (5, 7), (7, 10)]
        expected = 12
        received = knapsack(capacity, items)
        self.assertEqual(received, expected)

    def test_opt_example(self):
        capacity = 8
        items = [(1, 2), (3, 4), (5, 7), (7, 10)]
        expected = 12
        received = knapsack_opt(capacity, items)
        self.assertEqual(received, expected)


if __name__ == '__main__':
    unittest.main()
