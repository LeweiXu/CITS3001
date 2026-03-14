#! /usr/bin/env python3

import unittest

from bfs import *


class TestBFS(unittest.TestCase):
    def test_cycle(self):
        adjlist = [[1], [2], [3], [4], [5], [6], [7], [0]]
        received = bfs(adjlist, 6)
        expected = [6, 7, 0, 1, 2, 3, 4, 5]
        self.assertEqual(received, expected)

    def test_path_graph(self):
        adjlist = [[1], [2], [3], [], [5], [6], [7], [0]]
        received = bfs(adjlist, root=6)
        expected = [6, 7, 0, 1, 2, 3]
        self.assertEqual(received, expected)

    def test_tree_graph(self):
        # Build a heap-indexed binary tree
        num_verts = 300
        adjlist = [[] for _ in range(num_verts)]
        for i in range(1, num_verts):
            p = (i - 1) // 2
            adjlist[p].append(i)
        # BFS order should be index order
        received = bfs(adjlist)
        expected = list(range(num_verts))
        self.assertEqual(received, expected)



if __name__ == '__main__':
    unittest.main()
