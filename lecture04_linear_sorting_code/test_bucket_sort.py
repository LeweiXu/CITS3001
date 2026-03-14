#! /usr/bin/env python3

import unittest

from bucket_sort import *

from random import Random

SEED = 3001
RUNS = 100
SIZE = 1000
RANGE = 1.0


class TestBucketSort(unittest.TestCase):
    def test_bucket_sort(self):
        random = Random(SEED)
        for i in range(RUNS):
            seed = random.getrandbits(64)
            random = Random(seed)
            xs = [random.uniform(0.0, RANGE) for _ in range(SIZE)]
            expected = sorted(xs.copy())
            received = bucket_sort(xs.copy(), upr=RANGE+RANGE*1e-6)
            msg = f'bucket_sort failed on run {i} with seed={seed}'
            self.assertEqual(received, expected, msg=msg)


if __name__ == '__main__':
    unittest.main()
