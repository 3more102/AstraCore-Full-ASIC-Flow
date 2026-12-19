"""Exercise the timing reporting CLI using real report and JSON files."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "collect_qor.py"


def collect(inputs):
    with tempfile.TemporaryDirectory() as tmp:
        directory = Path(tmp)
        for name, contents in inputs.items():
            (directory / name).write_text(contents, encoding="utf-8")
        cmd = [sys.executable, str(SCRIPT), *inputs, "-o", "out.json"]
        subprocess.run(cmd, cwd=directory, check=True, capture_output=True, text=True)
        return json.loads((directory / "out.json").read_text(encoding="utf-8"))


class TimingReportTests(unittest.TestCase):
    def test_hold_only_does_not_supply_setup_values(self):
        report = collect({"hold.rpt": "Hold WNS: -0.25\nHold TNS: -5\n"})
        self.assertEqual(report["metrics"], {"hold_wns_ns": -0.25, "hold_tns_ns": -5})

    def test_explicit_setup_beats_earlier_generic_report(self):
        report = collect({
            "summary.rpt": "WNS: 0.2\nTNS: 0\n",
            "setup.rpt": "Setup WNS: -0.1\nSetup TNS: -1.2\n",
        })
        self.assertEqual(report["metrics"], {"setup_wns_ns": -0.1, "setup_tns_ns": -1.2})
        self.assertEqual(set(report["sources"].values()), {"setup.rpt"})

    def test_float_notation_and_truncated_rows(self):
        report = collect({"setup.rpt": "Setup WNS=-2.5e-03\nSetup TNS:\n123\n"})
        self.assertEqual(report["metrics"], {"setup_wns_ns": -0.0025})

    def test_unqualified_setup_and_non_timing_metrics_still_collected(self):
        report = collect({"summary.rpt": "WNS -0.2\nTNS 0\nDRC errors: 3\n"})
        self.assertEqual(report["metrics"], {"setup_wns_ns": -0.2, "setup_tns_ns": 0,
                                              "drc_errors": 3})

    def test_text_referencing_a_metric_is_not_a_timing_row(self):
        report = collect({"summary.rpt": "Limits for WNS: -1\nLog: prior TNS was 0\n"})
        self.assertEqual(report["metrics"], {})


if __name__ == "__main__":
    unittest.main()
