# Copyright (c) Facebook, Inc. and its affiliates.
#
# This source code is licensed under the MIT license found in the
# LICENSE file in the root directory of this source tree.

import unittest


class Outer:
    class Helper(unittest.TestCase):
        def test_must_not_run(self):
            self.fail("Nested helper is not a module-level test case")

    class Exposed(unittest.TestCase):
        def test_passes(self):
            pass


Exposed = Outer.Exposed
SecondAlias = Exposed


class Regular(unittest.TestCase):
    def test_passes(self):
        pass

    def ftest_focused(self):
        pass

    def xtest_skipped(self):
        self.fail("Skipped test ran")
