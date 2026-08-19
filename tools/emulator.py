#!/usr/bin/env python3
import sys
from pathlib import Path

def sx(v,b): return v-(1<<b) if v&(1<<(b-1)) else v

def run(words,max_cycles=1000):
    r=[0]*8; d=[0]*256; pc=0; halted=False; cycles=0
    while not halted and cycles<max_cycles:
        w=words[pc] if 0<=pc<len(words) else 0
        op=(w>>12)&0xF; rd=(w>>9)&7; rs1=(w>>6)&7; rs2=(w>>3)&7
        i6=sx(w&0x3F,6); i9=sx(w&0x1FF,9); npc=(pc+1)&0xFFFF; wb=None
        a=r[rs1]; b=r[rs2]
        if op==1: wb=(a+b)&0xFFFF
        elif op==2: wb=(a-b)&0xFFFF
        elif op==3: wb=a&b
        elif op==4: wb=a|b
        elif op==5: wb=a^b
        elif op==6: wb=(a+i6)&0xFFFF
        elif op==7: wb=d[(a+i6)&0xFF]
        elif op==8: d[(a+i6)&0xFF]=r[rd]
        elif op==9 and r[rd]==r[rs1]: npc=(pc+1+i6)&0xFFFF
        elif op==10: wb=(pc+1)&0xFFFF; npc=(pc+1+i9)&0xFFFF
        elif op==11: wb=((w&0x1FF)<<7)&0xFFFF
        elif op==12: wb=(a*b)&0xFFFF
        elif op==13: wb=(a<<(b&0xF))&0xFFFF
        elif op==14: wb=(a>>(b&0xF))&0xFFFF
        elif op==15: halted=True; npc=pc
        if wb is not None and rd!=0: r[rd]=wb
        r[0]=0; pc=npc; cycles+=1
    return {'halted':halted,'cycles':cycles,'regs':r,'dmem':d}

def main():
    words=[int(x,16) for x in Path(sys.argv[1]).read_text().split()]
    s=run(words); print(f"halted={s['halted']} cycles={s['cycles']} dmem0={s['dmem'][0]} dmem1={s['dmem'][1]}")
    if not s['halted'] or s['dmem'][0]!=6 or s['dmem'][1]!=42: raise SystemExit(1)
if __name__=='__main__': main()
