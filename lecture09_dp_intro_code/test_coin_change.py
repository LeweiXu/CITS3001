#! /usr/bin/env python3

import unittest

from coin_change import *


class TestCoinChange(unittest.TestCase):
    def test_example_topdown(self):
        amount = 64
        coins = [2, 20, 50]
        expected = 5
        received = coin_change_topdown(amount, coins)
        self.assertEqual(received, expected)

    def test_example_bottomup(self):
        amount = 64
        coins = [2, 20, 50]
        expected = 5
        received = coin_change_bottomup(amount, coins)
        self.assertEqual(received, expected)

    def test_impossible_topdown(self):
        amount = 63
        coins = [2, 20, 50]
        expected = None
        received = coin_change_topdown(amount, coins)
        self.assertEqual(received, expected)

    def test_impossible_bottomup(self):
        amount = 63
        coins = [2, 20, 50]
        expected = None
        received = coin_change_bottomup(amount, coins)
        self.assertEqual(received, expected)


if __name__ == '__main__':
    unittest.main()
