"""Run UPT-42: five numerical tests of homogeneous FLRW backreaction."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import unittest
from research.tests.test_upt42_flrw_five_tests import TestUPT42FiveFLRWTests

if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestUPT42FiveFLRWTests)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    if not result.wasSuccessful():
        raise SystemExit(1)
    print("UPT-42: all five homogeneous FLRW numerical tests passed.")
