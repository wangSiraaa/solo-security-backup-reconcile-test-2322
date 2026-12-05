"""A released sample volume is recoverable only within the grace period."""

# A file invocation uses this checkout, just like the module entry point.
if not __package__:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from pathlib import Path
import sys
import unittest

source = Path(__file__).resolve().parents[1] / "src"
sys.path.insert(0, str(source))
from unittest_isolation import RetentionTest

test = RetentionTest("test_grace_period_restore_then_expire")
result = unittest.TextTestRunner(verbosity=2).run(unittest.TestSuite([test]))
raise SystemExit(not result.wasSuccessful())
