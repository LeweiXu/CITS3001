#! /usr/bin/env python3

import unittest

from kosarajus import *


class TestKosarajus(unittest.TestCase):
    def test_cycle(self):
        adjlist = [[1], [2], [3], [4], [5], [6], [7], [0]]
        expected = [[0, 1, 2, 3, 4, 5, 6, 7]]
        received = kosarajus(adjlist)
        received = sorted(map(sorted, received))
        self.assertEqual(received, expected)

    def test_path_graph(self):
        adjlist = [[1], [2], [3], [], [5], [6], [7], [0]]
        expected = [[0], [1], [2], [3], [4], [5], [6], [7]]
        received = kosarajus(adjlist)
        received = sorted(map(sorted, received))
        self.assertEqual(received, expected)

    def test_example(self):
        adjlist = [
            [1, 4],
            [0, 5],
            [6, 7],
            [2],
            [0, 5],
            [6],
            [5],
            [3],
        ]
        expected = [[0, 1, 4], [2, 3, 7], [5, 6]]
        received = kosarajus(adjlist)
        received = sorted(map(sorted, received))
        self.assertEqual(received, expected)


if __name__ == '__main__':
    unittest.main()
