#!/usr/bin/env python3
"""Deterministic randomized straight-line ISA regression.

The expected register state is calculated independently while assembly text is
constructed. The generated program is then assembled and executed by the
architectural emulator; final register values are observed through stores.
"""
from pathlib import Path
import argparse, random, sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
from assembler import assemble
from emulator import run

OPS=('ADD','SUB','AND','OR','XOR','MUL','SHL','SHR','ADDI')

def u16(x): return x & 0xFFFF

def one(rng, instructions):
    regs=[0]*8
    lines=[]
    # Initialize all writable registers with small signed values using real ISA instructions.
    for rd in range(1,8):
        val=rng.randint(-31,31)
        lines.append(f'ADDI r{rd},r0,{val}')
        regs[rd]=u16(val)

    for _ in range(instructions):
        op=rng.choice(OPS)
        rd=rng.randint(1,7)
        rs1=rng.randint(0,7)
        if op=='ADDI':
            imm=rng.randint(-32,31)
            lines.append(f'ADDI r{rd},r{rs1},{imm}')
            regs[rd]=u16(regs[rs1]+imm)
            continue
        rs2=rng.randint(0,7)
        a,b=regs[rs1],regs[rs2]
        lines.append(f'{op} r{rd},r{rs1},r{rs2}')
        if op=='ADD': v=a+b
        elif op=='SUB': v=a-b
        elif op=='AND': v=a&b
        elif op=='OR': v=a|b
        elif op=='XOR': v=a^b
        elif op=='MUL': v=a*b
        elif op=='SHL': v=a << (b & 0xF)
        elif op=='SHR': v=a >> (b & 0xF)
        regs[rd]=u16(v)
        regs[0]=0

    for r in range(1,8):
        lines.append(f'ST r{r},[r0+{r-1}]')
    lines.append('HALT')
    state=run(assemble('\n'.join(lines)+'\n'), max_cycles=10000)
    assert state['halted'], 'random program did not halt'
    for r in range(1,8):
        got=state['dmem'][r-1]
        assert got==regs[r], f'r{r}: got 0x{got:04x}, expected 0x{regs[r]:04x}'

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--seed',type=int,default=0xA57A)
    ap.add_argument('--programs',type=int,default=100)
    ap.add_argument('--instructions',type=int,default=40)
    a=ap.parse_args()
    rng=random.Random(a.seed)
    for _ in range(a.programs): one(rng,a.instructions)
    print(f'random ISA regression PASS: {a.programs} programs x {a.instructions} random ALU instructions, seed={a.seed}')
if __name__=='__main__': main()
