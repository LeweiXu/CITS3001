#! /usr/bin/env python3

import unittest

from dfs import *


class TestDFS(unittest.TestCase):
    def test_cycle(self):
        adjlist = [[1], [2], [3], [4], [5], [6], [7], [0]]
        received = dfs(adjlist, 6)
        expected = [6, 7, 0, 1, 2, 3, 4, 5]
        self.assertEqual(received, expected)

    def test_path_graph(self):
        adjlist = [[1], [2], [3], [], [5], [6], [7], [0]]
        received = dfs(adjlist, root=6)
        expected = [6, 7, 0, 1, 2, 3]
        self.assertEqual(received, expected)

    def test_tree_graph(self):
        # Build a heap-indexed binary tree
        num_verts = 300
        adjlist = [[] for _ in range(num_verts)]
        for i in range(1, num_verts):
            p = (i - 1) // 2
            adjlist[p].append(i)
        # Everything should be reachable from the root
        order = dfs(adjlist)
        self.assertEqual(len(order), num_verts)
        # Each subtree should be a subarray of the root order
        for i in range(1, num_verts):
            suborder = dfs(adjlist, root=i)
            lwr = order.index(i)
            upr = lwr + len(suborder)
            self.assertEqual(suborder, order[lwr:upr])


if __name__ == '__main__':
    unittest.main()
