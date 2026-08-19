#!/usr/bin/env python3
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
from assembler import assemble

CASES = {
    'NOP': 0x0000,
    'ADD r1,r2,r3': 0x1298,
    'SUB r7,r0,r1': 0x2E08,
    'AND r4,r5,r6': 0x3970,
    'OR r2,r3,r4': 0x44E0,
    'XOR r6,r1,r7': 0x5C78,
    'ADDI r3,r2,-1': 0x66BF,
    'LD r5,[r2+7]': 0x7A87,
    'ST r4,[r3-8]': 0x88F8,
    'JAL r2,5': 0xA405,
    'LUI r3,341': 0xB755,
    'MUL r1,r2,r3': 0xC298,
    'SHL r2,r3,r4': 0xD4E0,
    'SHR r6,r1,r7': 0xEC78,
    'HALT': 0xF000,
}

for asm, expected in CASES.items():
    got=assemble(asm+'\n')[0]
    assert got == expected, f'{asm}: got 0x{got:04X}, expected 0x{expected:04X}'

branch = assemble('start:\n  BEQ r1,r2,target\n  NOP\ntarget:\n  HALT\n')[0]
# opcode=9, compare r1/r2, offset=+1
assert branch == 0x9281, f'BEQ label encoding got 0x{branch:04X}, expected 0x9281'
print(f'ISA encoding PASS: {len(CASES)+1} checks')
