#!/usr/bin/env python3
import sys, tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
from assembler import assemble
from emulator import run

def one(path, checks):
    words=assemble(path.read_text())
    s=run(words)
    assert s['halted'], f"{path.name}: did not halt"
    for idx,exp in checks.items():
        got=s['dmem'][idx]
        assert got==exp, f"{path.name}: dmem[{idx}] got {got}, expected {exp}"
    print(f"PASS {path.name}: cycles={s['cycles']}")

one(ROOT/'sw/demo.asm',{0:6,1:42})
one(ROOT/'tests/programs/alu.asm',{0:12,1:6,2:1,3:11,4:10})
one(ROOT/'tests/programs/branch.asm',{0:4})
print('architectural regression PASS: 3/3 programs')
