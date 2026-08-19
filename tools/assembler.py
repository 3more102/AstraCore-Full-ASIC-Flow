#!/usr/bin/env python3
import re, sys
from pathlib import Path
OPS={'NOP':0x0,'ADD':0x1,'SUB':0x2,'AND':0x3,'OR':0x4,'XOR':0x5,'ADDI':0x6,'LD':0x7,'ST':0x8,'BEQ':0x9,'JAL':0xA,'LUI':0xB,'MUL':0xC,'SHL':0xD,'SHR':0xE,'HALT':0xF}

def reg(x):
    m=re.fullmatch(r'r([0-7])',x.strip().lower())
    if not m: raise ValueError(f'bad register {x}')
    return int(m.group(1))
def imm(x,bits):
    v=int(x,0); lo=-(1<<(bits-1)); hi=(1<<(bits-1))-1
    if not lo<=v<=hi: raise ValueError(f'immediate {v} out of signed {bits}-bit range')
    return v & ((1<<bits)-1)
def clean(line): return line.split('#',1)[0].strip()
def splitargs(s): return [x.strip() for x in s.split(',') if x.strip()]
def parse_mem(s):
    m=re.fullmatch(r'\[(r[0-7])\s*([+-])\s*(\d+)\]',s.strip(),re.I)
    if not m: raise ValueError(f'bad memory operand {s}; use [rN+imm]')
    base=reg(m.group(1)); v=int(m.group(3));
    if m.group(2)=='-': v=-v
    return base,v

def assemble(text):
    labels={}; lines=[]; pc=0
    for raw in text.splitlines():
        s=clean(raw)
        if not s: continue
        if s.endswith(':'):
            labels[s[:-1].strip()]=pc; continue
        lines.append((pc,s)); pc+=1
    out=[]
    for pc,s in lines:
        parts=s.split(None,1); op=parts[0].upper(); args=splitargs(parts[1]) if len(parts)>1 else []
        if op not in OPS: raise ValueError(f'unknown opcode {op}')
        o=OPS[op]
        if op in ('NOP','HALT'): w=o<<12
        elif op in ('ADD','SUB','AND','OR','XOR','MUL','SHL','SHR'):
            rd,rs1,rs2=map(reg,args); w=(o<<12)|(rd<<9)|(rs1<<6)|(rs2<<3)
        elif op=='ADDI':
            rd,rs1=reg(args[0]),reg(args[1]); w=(o<<12)|(rd<<9)|(rs1<<6)|imm(args[2],6)
        elif op=='LD':
            rd=reg(args[0]); base,off=parse_mem(args[1]); w=(o<<12)|(rd<<9)|(base<<6)|imm(str(off),6)
        elif op=='ST':
            rs=reg(args[0]); base,off=parse_mem(args[1]); w=(o<<12)|(rs<<9)|(base<<6)|imm(str(off),6)
        elif op=='BEQ':
            r1,r2=reg(args[0]),reg(args[1]); target=labels.get(args[2],None)
            off=(target-(pc+1)) if target is not None else int(args[2],0)
            w=(o<<12)|(r1<<9)|(r2<<6)|imm(str(off),6)
        elif op=='JAL':
            rd=reg(args[0]); target=labels.get(args[1],None); off=(target-(pc+1)) if target is not None else int(args[1],0)
            w=(o<<12)|(rd<<9)|imm(str(off),9)
        elif op=='LUI':
            rd=reg(args[0]); v=int(args[1],0)
            if not 0<=v<512: raise ValueError('LUI immediate must be 0..511')
            w=(o<<12)|(rd<<9)|v
        out.append(w)
    return out

def main():
    if len(sys.argv)!=3: raise SystemExit('usage: assembler.py input.asm output.hex')
    words=assemble(Path(sys.argv[1]).read_text())
    Path(sys.argv[2]).parent.mkdir(parents=True,exist_ok=True)
    Path(sys.argv[2]).write_text(''.join(f'{w:04x}\n' for w in words))
    print(f'assembled {len(words)} words -> {sys.argv[2]}')
if __name__=='__main__': main()
