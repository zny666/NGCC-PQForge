"""Ensure an explicit CPU request never silently becomes an unpinned benchmark."""
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from benchmark_ngcc import prepare_cpu_binding


class AffinityTest(unittest.TestCase):
    def test_unsupported_host_refuses_explicit_binding(self):
        with patch("benchmark_ngcc.os", spec=[]):
            with self.assertRaisesRegex(ValueError, "unavailable"):
                prepare_cpu_binding(0)
            self.assertIsNone(prepare_cpu_binding(None))

    def test_child_verifies_single_cpu_mask(self):
        with patch("benchmark_ngcc.os.sched_getaffinity", create=True,
                   side_effect=[{2, 3}, {3}]), patch(
                "benchmark_ngcc.os.sched_setaffinity", create=True) as setter:
            prepare_cpu_binding(3)()
            setter.assert_called_once_with(0, {3})

    def test_disallowed_cpu_and_failed_binding_are_rejected(self):
        with patch("benchmark_ngcc.os.sched_getaffinity", create=True,
                   return_value={2}), patch("benchmark_ngcc.os.sched_setaffinity", create=True):
            with self.assertRaisesRegex(ValueError, "allowed affinity mask"):
                prepare_cpu_binding(3)
        with patch("benchmark_ngcc.os.sched_getaffinity", create=True,
                   return_value={2, 3}), patch("benchmark_ngcc.os.sched_setaffinity", create=True):
            with self.assertRaisesRegex(RuntimeError, "verification failed"):
                prepare_cpu_binding(3)()


if __name__ == "__main__":
    unittest.main()
