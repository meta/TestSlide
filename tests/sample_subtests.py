# Copyright (c) Facebook, Inc. and its affiliates.
#
# This source code is licensed under the MIT license found in the
# LICENSE file in the root directory of this source tree.

import unittest


class SubTestsTestCase(unittest.TestCase):
    def test_passing_subtests(self):
        with self.subTest("first"):
            pass
        with self.subTest("second"):
            pass

    def test_skipped(self):
        self.skipTest("skipped test")

    def test_passing_and_skipped_subtests(self):
        with self.subTest("passing"):
            pass
        with self.subTest("skipped"):
            self.skipTest("skipped subtest")

    def test_skipped_and_passing_subtests(self):
        with self.subTest("skipped"):
            self.skipTest("skipped subtest")
        with self.subTest("passing"):
            pass

    def test_skipped_subtests(self):
        with self.subTest("first"):
            self.skipTest("skipped subtest")
        with self.subTest("second"):
            self.skipTest("skipped subtest")

    def test_failing_and_skipped_subtests(self):
        with self.subTest("failing"):
            self.fail("failing subtest")
        with self.subTest("skipped"):
            self.skipTest("skipped subtest")

    def test_skipped_and_failing_subtests(self):
        with self.subTest("skipped"):
            self.skipTest("skipped subtest")
        with self.subTest("failing"):
            self.fail("failing subtest")

    def test_failing_and_skipped_nested_subtests(self):
        with self.subTest("outer"):
            with self.subTest("failing"):
                self.fail("failing nested subtest")
            with self.subTest("skipped"):
                self.skipTest("skipped nested subtest")

    def test_failing_subtest_and_skipped_test(self):
        with self.subTest("failing"):
            self.fail("failing subtest")
        self.skipTest("skipped test")
