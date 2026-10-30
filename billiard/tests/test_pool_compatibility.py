from __future__ import absolute_import

import unittest

from billiard.pool import Pool


class PoolCompatibilityTests(unittest.TestCase):
    def test_empty_pool_has_no_inactive_workers(self):
        pool = Pool.__new__(Pool)
        pool._pool = []
        self.assertEqual(list(pool._iterinactive()), [])

    def test_process_pool_returns_results_and_shuts_down(self):
        pool = Pool(2)
        try:
            self.assertEqual(pool.map(abs, [-3, -1, 2]), [3, 1, 2])
        finally:
            pool.close()
            pool.join()
