#! /usr/bin/env python3

import unittest

from longest_paths import *


class TestLongestPaths(unittest.TestCase):
    def test_example(self):
        adjlist = [
            [2],
            [3, 5, 6],
            [4, 5],
            [6, 7],
            [8],
            [8, 9],
            [9],
            [9, 10],
            [],
            [],
            [],
        ]
        expected = [3, 3, 2, 2, 1, 1, 1, 1, 0, 0, 0]
        received = longest_paths(adjlist)
        self.assertEqual(received, expected)

    def test_example_from(self):
        adjlist = [
            [2],
            [3, 5, 6],
            [4, 5],
            [6, 7],
            [8],
            [8, 9],
            [9],
            [9, 10],
            [],
            [],
            [],
        ]
        expected = 3
        received = longest_path_from(adjlist, 1)
        self.assertEqual(received, expected)


if __name__ == '__main__':
    unittest.main()
