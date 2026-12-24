# Copyright (c) Facebook, Inc. and its affiliates.
#
# This source code is licensed under the MIT license found in the
# LICENSE file in the root directory of this source tree.

import unittest


class Outer:
    class Selected(unittest.TestCase):
        def __init__(self, methodName="runTest"):
            super().__init__(methodName)
            self.value = None

        def test_selected(self):
            self.assertIn(self.value, (42, 43))

        def test_unselected(self):
            self.fail("load_tests selected only test_selected")


class Unselected(unittest.TestCase):
    def test_must_not_run(self):
        self.fail("load_tests selected no tests from this class")


def load_tests(loader, tests, pattern):
    first = Outer.Selected("test_selected")
    first.value = 42
    second = Outer.Selected("test_selected")
    second.value = 43
    return unittest.TestSuite([unittest.TestSuite([first, second])])
