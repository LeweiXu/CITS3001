#! /usr/bin/env python3

import unittest

from median_of_medians_duplicates import *

from random import Random

SEED = 3001
RUNS = 100
SIZE = 1000
RANGE = 1000


class TestMedianOfMediansDuplicates(unittest.TestCase):
    def test_median_of_medians(self):
        random = Random(SEED)
        for i in range(RUNS):
            seed = random.getrandbits(64)
            random = Random(seed)
            xs = [random.randint(0, RANGE) for _ in range(SIZE)]
            length = random.randint(1, len(xs))
            upr = random.randint(length, len(xs))
            lwr = upr - length
            pivot = median_of_medians(xs.copy(), lwr, upr)
            below = sum(x <= pivot for x in xs[lwr:upr])
            above = sum(x >= pivot for x in xs[lwr:upr])
            worst = min(below, above)
            groups = length // 5
            limit = 3 * 5 * groups // 10
            msg = (
                f'median_of_medians failed on run {i} with seed={seed}: '
                f'only removed {worst} / {length} elements instead of {limit}'
            )
            self.assertGreaterEqual(worst, limit, msg=msg)

    def test_quickselect(self):
        random = Random(SEED)
        for i in range(RUNS):
            seed = random.getrandbits(64)
            random = Random(seed)
            xs = [random.randint(0, RANGE) for _ in range(SIZE)]
            i = random.randint(1, len(xs))
            expected = sorted(xs.copy())[i-1]
            received = quickselect(xs.copy(), i)
            msg = f'quickselect failed on run {i} with seed={seed}'
            self.assertEqual(received, expected, msg=msg)

    def test_quicksort(self):
        random = Random(SEED)
        for i in range(RUNS):
            seed = random.getrandbits(64)
            random = Random(seed)
            xs = [random.randint(0, RANGE) for _ in range(SIZE)]
            expected = sorted(xs.copy())
            received = quicksort(xs.copy())
            msg = f'quicksort failed on run {i} with seed={seed}'
            self.assertEqual(received, expected, msg=msg)


if __name__ == '__main__':
    unittest.main()
