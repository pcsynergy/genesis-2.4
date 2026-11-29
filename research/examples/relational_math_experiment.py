"""Run finite-dimensional relational mathematics checks."""
from pathlib import Path
import sys
import unittest
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from research.tests.test_relational_math import RelationalMathematicsTests

if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(RelationalMathematicsTests)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    if not result.wasSuccessful():
        raise SystemExit(1)
    print("Relational mathematics checks passed.")
