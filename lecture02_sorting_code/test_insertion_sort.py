#! /usr/bin/env python3

import unittest

from insertion_sort import *

from random import Random

SEED = 3001
RUNS = 100
SIZE = 1000
RANGE = 1000


class TestInsertionSort(unittest.TestCase):
    def test_insertion_sort(self):
        random = Random(SEED)
        for _ in range(RUNS):
            seed = random.getrandbits(64)
            random = Random(seed)
            xs = [random.randint(0, RANGE) for _ in range(SIZE)]
            expected = sorted(xs.copy())
            received = insertion_sort(xs.copy())
            msg = f'insertion_sort failed with seed={seed}'
            self.assertEqual(received, expected, msg=msg)


if __name__ == '__main__':
    unittest.main()
