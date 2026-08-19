#!/usr/bin/env python3
from pathlib import Path
import re
root=Path('reports')
patterns={'WNS':r'WNS\s*[:=]?\s*(-?\d+\.\d+)','TNS':r'TNS\s*[:=]?\s*(-?\d+\.\d+)','Area':r'(?:Total cell area|Design area)\s*[:=]?\s*(\d+\.?\d*)'}
found={}
if root.exists():
    for p in root.rglob('*'):
        if p.is_file():
            try: txt=p.read_text(errors='ignore')
            except Exception: continue
            for k,pat in patterns.items():
                m=re.search(pat,txt,re.I)
                if m and k not in found: found[k]=(m.group(1),str(p))
if not found:
    print('No recognized implementation metrics found in reports/.')
else:
    for k,(v,p) in found.items(): print(f'{k}: {v} ({p})')
