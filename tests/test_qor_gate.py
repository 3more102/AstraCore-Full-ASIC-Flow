"""Exercise the release gate CLI using temporary reports and limit files."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


GATE = Path(__file__).resolve().parents[1] / "scripts" / "qor_gate.py"


class QorGateTest(unittest.TestCase):
    def run_gate(self, metrics, required, *options):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            report = root / "metrics.json"
            limits = root / "limits.json"
            report.write_text(json.dumps({"metrics": metrics}))
            limits.write_text(json.dumps({"required": required}))
            return subprocess.run(
                [sys.executable, str(GATE), str(report), "--limits", str(limits), *options],
                check=False, text=True, capture_output=True,
            )

    def assert_rejected(self, result, key):
        self.assertEqual(result.returncode, 1, result)
        self.assertIn("QoR GATE FAIL", result.stdout)
        self.assertIn(key, result.stdout)
        self.assertNotIn("Traceback", result.stderr)

    def test_nonfinite_metrics_never_pass_release(self):
        for metric, value in (
            ("setup_wns_ns", float("nan")),
            ("setup_wns_ns", float("inf")),
            ("drc_errors", float("nan")),
            ("drc_errors", -float("inf")),
        ):
            with self.subTest(metric=metric, value=value):
                result = self.run_gate({metric: value}, {metric: 0}, "--require-all")
                self.assert_rejected(result, metric)

    def test_nonfinite_limits_never_disable_comparison(self):
        for metric, value in (
            ("hold_tns_ns", float("nan")),
            ("hold_tns_ns", -float("inf")),
            ("lvs_errors", float("inf")),
        ):
            with self.subTest(metric=metric, value=value):
                result = self.run_gate({metric: 0}, {metric: value}, "--require-all")
                self.assert_rejected(result, metric)

    def test_invalid_types_rejected_as_malformed_not_missing(self):
        for suspect in (False, True, None, "0", []):
            with self.subTest(value=suspect):
                self.assert_rejected(self.run_gate({"drc_errors": suspect}, {"drc_errors": 0}), "drc_errors")
                self.assert_rejected(self.run_gate({"drc_errors": 0}, {"drc_errors": suspect}), "drc_errors")

    def test_valid_finite_metrics_still_obey_limits_and_missing_policy(self):
        limits = {"setup_wns_ns": -0.1, "drc_errors": 0}
        self.assertEqual(self.run_gate({"setup_wns_ns": -0.1, "drc_errors": 0}, limits, "--require-all").returncode, 0)
        self.assert_rejected(self.run_gate({"setup_wns_ns": -0.2, "drc_errors": 0}, limits), "setup_wns_ns")
        self.assert_rejected(self.run_gate({"setup_wns_ns": 0.1, "drc_errors": 1}, limits), "drc_errors")
        self.assertEqual(self.run_gate({"drc_errors": 0}, limits).returncode, 0)
        self.assertEqual(self.run_gate({"drc_errors": 0}, limits, "--require-all").returncode, 2)


if __name__ == "__main__":
    unittest.main()
