"""The assembler CLI must not silently change malformed source."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ASSEMBLER = Path(__file__).resolve().parents[1] / "tools/assembler.py"


class AssemblerCLI(unittest.TestCase):
    def invoke(self, text, previous=None):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            src, dest = root / "program.asm", root / "program.hex"
            src.write_text(text, encoding="utf-8")
            if previous is not None:
                dest.write_text(previous, encoding="utf-8")
            run = subprocess.run([sys.executable, str(ASSEMBLER), str(src), str(dest)],
                                 check=False, capture_output=True, text=True)
            return run, dest.read_text(encoding="utf-8") if dest.exists() else None

    def rejects(self, text, diagnostic):
        result, out = self.invoke(text, "cafe\n")
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn(diagnostic, result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        self.assertEqual(out, "cafe\n")

    def test_duplicate_label_does_not_retarget_branch(self):
        self.rejects("BEQ r0,r0,target\ntarget:\nNOP\ntarget:\nHALT\n",
                     "line 4: duplicate label 'target' (first defined on line 2)")

    def test_extra_operands_are_never_ignored(self):
        for instruction in ("HALT r1", "ADDI r1,r0,7,r2", "ST r1,[r0+0],r2",
                            "BEQ r0,r0,0,r2", "JAL r2,0,r1", "LUI r1,1,2"):
            with self.subTest(instruction=instruction):
                self.rejects(instruction + "\n", "line 1:")

    def test_empty_operand_slots_are_never_discarded(self):
        for instruction in ("ADDI r1,,r0,7", "ADD r1,r2,r3,", "LD r1,,[r0+0]"):
            with self.subTest(instruction=instruction):
                self.rejects(instruction + "\n", "line 1:")

    def test_missing_operand_gives_clear_diagnostic(self):
        self.rejects("# header\n\nADDI r1,r0\n", "line 3: ADDI requires 3 operands")

    def test_valid_spacing_comments_and_forward_label_keep_same_words(self):
        process, out = self.invoke("entry:\n BEQ r1, r2, target # skip\n NOP\n target:\n HALT\n")
        self.assertEqual(process.returncode, 0, process.stderr)
        self.assertEqual(out, "9281\n0000\nf000\n")


if __name__ == "__main__":
    unittest.main()
