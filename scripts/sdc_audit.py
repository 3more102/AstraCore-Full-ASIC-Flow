#!/usr/bin/env python3
from pathlib import Path
import re, sys
ROOT=Path(__file__).resolve().parents[1]
files=[ROOT/'constraints/astra_chip.sdc', ROOT/'constraints/modes/functional.sdc', ROOT/'constraints/modes/scan_shift.sdc', ROOT/'constraints/modes/scan_capture.sdc']
failed=[]
for p in files:
    if not p.exists():
        failed.append(f'missing {p.relative_to(ROOT)}'); continue
    t=p.read_text()
    checks={
        'create_clock': r'\bcreate_clock\b',
        'clock period': r'-period\s+\d',
    }
    for name,pat in checks.items():
        if not re.search(pat,t): failed.append(f'{p.relative_to(ROOT)}: missing {name}')
    if 'functional' in p.name or p.name=='astra_chip.sdc':
        for name,pat in {
            'input delay':r'\bset_input_delay\b',
            'output delay':r'\bset_output_delay\b',
            'reset exception':r'\bset_false_path\b[^\n]*rst_ni',
        }.items():
            if not re.search(pat,t): failed.append(f'{p.relative_to(ROOT)}: missing {name}')
if failed:
    print('SDC AUDIT FAIL')
    for x in failed: print(' -',x)
    sys.exit(1)
print(f'SDC audit PASS: {len(files)} constraint files checked')
