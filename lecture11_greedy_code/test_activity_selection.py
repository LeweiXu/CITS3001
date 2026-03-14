#! /usr/bin/env python3

import unittest

from activity_selection import *


class TestActivitySelection(unittest.TestCase):
    def test_example(self):
        activities = [(6, 9), (1, 10), (2, 4), (1, 7),
                      (5, 6), (8, 11), (9, 11)]
        result = activity_selection(activities)
        self.assertEqual(len(result), 4)
        for i in range(len(result)):
            ai = result[i]
            self.assertTrue(result[i] in activities)
            (si, fi) = ai
            for j in range(i+1, len(result)):
                aj = result[j]
                (sj, fj) = aj
                msg = f'{ai} intersects {aj}'
                self.assertTrue(fi <= sj or fj <= si, msg=msg)


if __name__ == '__main__':
    unittest.main()
