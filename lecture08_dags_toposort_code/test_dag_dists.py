#! /usr/bin/env python3

import unittest

import copy

from dag_dists import *


class TestDagDists(unittest.TestCase):
    def test_example(self):
        # Example from slides
        adjlist = [
            [(2, 3)],                  # a
            [(3, 1), (5, 5), (6, 4)],  # b
            [(4, 2), (5, 4)],          # c
            [(6, 2), (7, 1)],          # d
            [(8, 2)],                  # e
            [(8, 1), (9, 2)],          # f
            [(9, 1)],                  # g
            [(9, 3), (10, 5)],         # h
            [],                        # i
            [],                        # j
            [],                        # k
        ]
        expected = [None, 0, None, 1, None, 5, 3, 2, 6, 4, 7]
        received = dag_dists(copy.deepcopy(adjlist), 1)
        self.assertEqual(expected, received)


if __name__ == '__main__':
    unittest.main()
