#! /usr/bin/env python3

import unittest

from path_counting import *


class TestPathCounting(unittest.TestCase):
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
        expected = [3, 6, 3, 3, 1, 2, 1, 2, 1, 1, 1]
        received = num_leaf_paths(adjlist)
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
        expected = 6
        received = num_leaf_paths_from(adjlist, 1)
        self.assertEqual(received, expected)


if __name__ == '__main__':
    unittest.main()
