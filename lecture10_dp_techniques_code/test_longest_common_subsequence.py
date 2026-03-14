#! /usr/bin/env python3

import unittest

from longest_common_subsequence import *


class TestLongestCommonSubsequence(unittest.TestCase):
    def test_lcs_len_example(self):
        X = 'BDCABA'
        Y = 'ABCBDAB'
        expected = 4
        received = lcs_len(X, Y)
        self.assertEqual(received, expected)

    def test_lcs_example(self):
        X = 'BDCABA'
        Y = 'ABCBDAB'
        result = lcs(X, Y)
        self.assertEqual(len(result), 4)
        self.assertTrue(is_subseq(result, X))
        self.assertTrue(is_subseq(result, Y))


def is_subseq(lhs, rhs):
    it = iter(rhs)
    return all(c in it for c in lhs)


if __name__ == '__main__':
    unittest.main()
