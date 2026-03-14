#! /usr/bin/env python3

import unittest

from radix_sort import *

from random import Random

SEED = 3001
RUNS = 100
SIZE = 1000
RANGE = 10**9


class TestRadixSort(unittest.TestCase):
    def test_radix_sort(self):
        random = Random(SEED)
        for i in range(RUNS):
            seed = random.getrandbits(64)
            random = Random(seed)
            xs = [str(random.randint(0, RANGE)) for _ in range(SIZE)]
            expected = sorted(xs.copy(), key=int)
            received = radix_sort(xs.copy())
            msg = f'radix_sort failed on run {i} with seed={seed}'
            self.assertEqual(received, expected, msg=msg)


if __name__ == '__main__':
    unittest.main()
