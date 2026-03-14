#! /usr/bin/env python3

import unittest

from quickselect import *

from random import Random

SEED = 3001
RUNS = 100
SIZE = 1000
RANGE = 1000


class TestQuickselect(unittest.TestCase):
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

    def test_quickselect_iterative(self):
        random = Random(SEED)
        for i in range(RUNS):
            seed = random.getrandbits(64)
            random = Random(seed)
            xs = [random.randint(0, RANGE) for _ in range(SIZE)]
            i = random.randint(1, len(xs))
            expected = sorted(xs.copy())[i-1]
            received = quickselect_iterative(xs.copy(), i)
            msg = f'quickselect_iterative failed on run {i} with seed={seed}'
            self.assertEqual(received, expected, msg=msg)


if __name__ == '__main__':
    unittest.main()
