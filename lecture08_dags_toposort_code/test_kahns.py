#! /usr/bin/env python3

import unittest

import copy

from kahns import *


class TestKahns(unittest.TestCase):
    def assertIsToposort(self, toposort, adjlist):
        verts = set(range(len(adjlist)))
        msg = 'toposort must contain each vertex exactly once'
        self.assertEqual(set(toposort), verts, msg=msg)
        for j in range(len(toposort)):
            for i in range(j):
                u = toposort[i]
                v = toposort[j]
                msg = f'{v} -> {u} in {toposort}'
                self.assertFalse(u in adjlist[v], msg=msg)

    def test_example(self):
        # Example from slides with randomized labels
        adjlist = [
            [3, 2],      # f
            [10, 4],     # d
            [],          # j
            [],          # i
            [2, 8],      # h
            [6],         # a
            [1, 0, 10],  # b
            [3],         # e
            [],          # k
            [7, 0],      # c
            [2],         # g
        ]
        received = kahns(copy.deepcopy(adjlist))
        self.assertIsToposort(received, adjlist)


if __name__ == '__main__':
    unittest.main()
