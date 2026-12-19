import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[1]
FUNCTIONAL = "constraints/modes/functional.sdc"
VALID = (
    "create_clock -period 10 [get_ports clk_i]\n"
    "set_input_delay 1 -clock clk_i [all_inputs]\n"
    "set_output_delay 1 -clock clk_i [all_outputs]\n"
    "set_false_path -from [get_ports rst_ni]\n"
)
PATHS = ("constraints/astra_chip.sdc", FUNCTIONAL,
         "constraints/modes/scan_capture.sdc", "constraints/modes/scan_shift.sdc")


class SdcAuditTests(unittest.TestCase):
    def audit(self, functional):
        with tempfile.TemporaryDirectory() as temp:
            root = pathlib.Path(temp)
            script = root / "scripts/sdc_audit.py"
            script.parent.mkdir()
            shutil.copyfile(ROOT / "scripts/sdc_audit.py", script)
            for name in PATHS:
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(functional if name == FUNCTIONAL else VALID)
            return subprocess.run([sys.executable, "-B", str(script)], cwd=root,
                                  capture_output=True, text=True, check=False)

    def assert_audit_fails(self, source, diagnostic):
        result = self.audit(source)
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn(diagnostic, result.stdout)

    def test_commented_or_quoted_declarations_do_not_count(self):
        commented = "\n".join("# " + row for row in VALID.splitlines())
        self.assert_audit_fails(commented, "missing create_clock")
        self.assert_audit_fails('puts "create_clock -period 10"\n' + VALID.split("\n", 1)[1],
                                "missing create_clock")

    def test_clock_cannot_borrow_period_from_another_line(self):
        edited = VALID.replace("create_clock -period 10", "create_clock")
        self.assert_audit_fails(edited + "puts { -period 10 }\n", "clock period on create_clock")

    def test_period_must_be_positive_finite_and_complete(self):
        for token in ("0", "1e309", "10ps"):
            with self.subTest(token=token):
                self.assert_audit_fails(VALID.replace("-period 10", f"-period {token}"),
                                        "clock period on create_clock")

    def test_reset_source_must_be_the_actual_port(self):
        self.assert_audit_fails(VALID.replace("rst_ni", "rst_ni_backup"),
                                "missing reset exception from rst_ni")
        self.assert_audit_fails(VALID.replace(" -from ", " -to "),
                                "missing reset exception from rst_ni")

    def test_continuation_and_braced_reset_remain_supported(self):
        edited = VALID.replace("-period 10", "\\\n  -period 1e1").replace(
            "get_ports rst_ni", "get_ports {rst_ni}")
        result = self.audit(edited)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
