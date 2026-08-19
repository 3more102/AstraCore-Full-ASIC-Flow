#!/usr/bin/env python3
import hashlib, json, sys, tarfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
archive=ROOT/'release/astra_release.tar.gz'
manifest=ROOT/'release/astra_release.tar.gz.manifest.json'
REQUIRED={
 'README.md','LICENSE','Makefile','rtl/astra_chip.sv','rtl/astra_core.sv','rtl/uart_tx.sv',
 'tb/tb_astra_chip.sv','tb/tb_astra_peripherals.sv','tests/test_isa_encoding.py',
 'tests/random_isa_regression.py','docs/ISA.md','docs/VERIFICATION_PLAN.md','docs/SIGNOFF_MATRIX.md',
 'constraints/astra_chip.sdc','synth/yosys/synth_generic.ys','dft/synopsys/scan_insert.tcl',
 'pnr/openroad/full_flow.tcl','sta/primetime/run_pt.tcl','power/openroad/pdn_power.tcl',
 'signoff/release_checklist.md','flow/flow_manifest.json'
}

def sha256(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
    return h.hexdigest()

errors=[]
if not archive.exists(): errors.append('release archive missing')
if not manifest.exists(): errors.append('release manifest missing')
if not errors:
    m=json.loads(manifest.read_text())
    if sha256(archive)!=m.get('sha256'): errors.append('archive SHA-256 does not match manifest')
    with tarfile.open(archive,'r:gz') as tf: names=set(tf.getnames())
    missing=sorted(REQUIRED-names)
    if missing: errors.extend(f'archive missing {x}' for x in missing)
    for rel,digest in m.get('files',{}).items():
        p=ROOT/rel
        if not p.exists(): errors.append(f'manifest source missing {rel}'); continue
        if sha256(p)!=digest: errors.append(f'hash mismatch {rel}')
if errors:
    print('RELEASE AUDIT FAIL')
    for e in errors: print(' -',e)
    sys.exit(1)
print(f'RELEASE AUDIT PASS: archive contains {len(names)} files and manifest hashes are consistent')
