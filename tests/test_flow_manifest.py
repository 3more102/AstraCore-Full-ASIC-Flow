"""Run the manifest validator against isolated flow contracts."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]


class FlowManifestTests(unittest.TestCase):
    def check(self, manifest):
        with tempfile.TemporaryDirectory() as directory:
            work = Path(directory)
            for name in ("scripts", "flow", "rtl"):
                (work / name).mkdir()
            script = work / "scripts" / "validate_flow_manifest.py"
            shutil.copyfile(ROOT / "scripts" / script.name, script)
            (work / "rtl" / "top.sv").write_text("module top; endmodule\n")
            (work / "flow" / "flow_manifest.json").write_text(json.dumps(manifest))
            return subprocess.run([sys.executable, script], capture_output=True,
                                  text=True, check=False)

    def test_manifest_requires_a_supported_schema(self):
        stage = {"id": "01", "name": "synth", "repo_inputs": ["rtl/top.sv"],
                 "runtime_outputs": ["mapped_netlist"]}
        for schema in (None, True, 1, 3):
            with self.subTest(schema=schema):
                manifest = {"stages": [stage]}
                if schema is not None:
                    manifest["schema"] = schema
                result = self.check(manifest)
                self.assertEqual(result.returncode, 1)
                self.assertIn("unsupported flow manifest schema", result.stdout)

    def test_stage_must_declare_unique_nonempty_outputs(self):
        for outputs in (None, [], "", [" "], ["netlist", "netlist"], ["netlist", 3]):
            with self.subTest(outputs=outputs):
                stage = {"id": "01", "name": "synth", "repo_inputs": ["rtl/top.sv"]}
                if outputs is not None:
                    stage["runtime_outputs"] = outputs
                result = self.check({"schema": 2, "stages": [stage]})
                self.assertEqual(result.returncode, 1)
                self.assertIn("01: runtime_outputs", result.stdout)

    def test_declared_outputs_are_not_required_on_disk(self):
        manifest = {"schema": 2, "stages": [
            {"id": "01", "name": "synth", "repo_inputs": ["rtl/top.sv"],
             "runtime_outputs": ["mapped_netlist", "timing_report"]}
        ]}
        result = self.check(manifest)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("PASS: 1 ordered stages", result.stdout)


if __name__ == "__main__":
    unittest.main()
