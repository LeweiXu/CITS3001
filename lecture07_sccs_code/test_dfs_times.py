#! /usr/bin/env python3

import unittest

from dfs_times import *


class TestDFSTimes(unittest.TestCase):
    def test_cycle(self):
        adjlist = [[1], [2], [3], [4], [5], [6], [7], [0]]
        expected = ([2, 3, 4, 5, 6, 7, 0, 1], [13, 12, 11, 10, 9, 8, 15, 14])
        received = dfs_times(adjlist, root=6)
        msg = 'dfs_times failed'
        self.assertEqual(received, expected, msg=msg)
        received = dfs_times_iterative(adjlist, root=6)
        msg = 'dfs_times_iterative failed'
        self.assertEqual(received, expected, msg=msg)

    def test_path_graph(self):
        adjlist = [[1], [2], [3], [], [5], [6], [7], [0]]
        expected = ([2, 3, 4, 5, None, None, 0, 1], [
                    9, 8, 7, 6, None, None, 11, 10])
        received = dfs_times(adjlist, root=6)
        msg = 'dfs_times failed'
        self.assertEqual(received, expected, msg=msg)
        received = dfs_times_iterative(adjlist, root=6)
        msg = 'dfs_times_iterative failed'
        self.assertEqual(received, expected, msg=msg)

    def test_tree_graph(self):
        # Build a heap-indexed binary tree
        num_verts = 300
        adjlist = [[] for _ in range(num_verts)]
        for i in range(1, num_verts):
            p = (i - 1) // 2
            adjlist[p].append(i)
        # Everything should be reachable from the root
        (discovery, finishing) = dfs_times(adjlist)
        self.assertFalse(None in discovery)
        self.assertFalse(None in finishing)
        # The time spent in a subtree should be the same
        for i in range(1, num_verts):
            (subdis, subfin) = dfs_times(adjlist, root=i)
            msg = 'dfs_times failed'
            self.assertEqual(subfin[i]-subdis[i],
                             finishing[i]-discovery[i], msg=msg)
            (subdis, subfin) = dfs_times_iterative(adjlist, root=i)
            msg = 'dfs_times_iterative failed'
            self.assertEqual(subfin[i]-subdis[i],
                             finishing[i]-discovery[i], msg=msg)


if __name__ == '__main__':
    unittest.main()
