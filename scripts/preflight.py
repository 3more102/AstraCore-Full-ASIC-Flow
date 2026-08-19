#!/usr/bin/env python3
import json, sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
required=[
'rtl/astra_core.sv','rtl/uart_tx.sv','rtl/astra_chip.sv','tb/tb_astra_chip.sv','tb/tb_astra_peripherals.sv',
'constraints/astra_chip.sdc','constraints/modes/functional.sdc','constraints/modes/scan_shift.sdc','constraints/modes/scan_capture.sdc',
'pnr/openlane/config.json','pnr/openroad/full_flow.tcl','pnr/icc2/run_icc2.tcl',
'synth/yosys/synth_generic.ys','synth/synopsys/dc.tcl',
'dft/synopsys/scan_insert.tcl','dft/atpg/tmax.tcl',
'sta/primetime/run_pt.tcl','sta/primetime/run_scenario.tcl','sta/mcmm/run_mcmm.sh',
'power/openroad/pdn_power.tcl','power/primetime_px/run_ptpx.tcl','power_intent/astra_chip.upf',
'docs/FLOW.md','docs/ASIC_FLOW_CHECKLIST.md','docs/TAPEOUT_READINESS.md','signoff/release_checklist.md',
'tests/run_regression.py','tests/test_isa_encoding.py','tests/random_isa_regression.py','tests/programs/peripherals.asm','flow/run_full_asic_flow.sh',
'flow/flow_manifest.json','scripts/validate_flow_manifest.py','scripts/collect_qor.py','scripts/qor_gate.py','scripts/release_pack.py',
'config/corners.example.json','config/qor_limits.example.json','docs/MMMC_STRATEGY.md','docs/HIERARCHICAL_FLOW.md','docs/ECO_CLOSURE.md',
'pnr/openroad/qor_reports.tcl','signoff/erc/README.md','signoff/density_fill/README.md','signoff/waivers/README.md','silicon/BRINGUP.md',
'docs/ISA.md','docs/VERIFICATION_PLAN.md','docs/SIGNOFF_MATRIX.md','verification/lint/verilator.f','scripts/sdc_audit.py','scripts/audit_release.py']
missing=[p for p in required if not (root/p).exists()]
if missing:
    print('missing:',*missing,sep='\n - '); sys.exit(1)
try:
    cfg=json.load(open(root/'pnr/openlane/config.json'))
except Exception as e:
    print('invalid OpenLane JSON:',e); sys.exit(1)
for k in ('DESIGN_NAME','VERILOG_FILES','CLOCK_PORT','CLOCK_PERIOD','FP_CORE_UTIL'):
    if k not in cfg:
        print(f'OpenLane config missing {k}'); sys.exit(1)
import re
for p in root.rglob('*.sv'):
    t=p.read_text()
    t=re.sub(r'//.*?$|/\*.*?\*/','',t,flags=re.M|re.S)
    modules=len(re.findall(r'(?m)^\s*module\b',t))
    endmodules=len(re.findall(r'(?m)^\s*endmodule\b',t))
    if modules != endmodules:
        print(f'module/endmodule mismatch: {p} ({modules}!={endmodules})'); sys.exit(1)
# Validate the machine-readable stage manifest as part of preflight.
import subprocess
r=subprocess.run([sys.executable, str(root/'scripts/validate_flow_manifest.py')], cwd=root)
if r.returncode: sys.exit(r.returncode)
print(f'preflight PASS: {len(required)} required artifacts present; OpenLane JSON valid')
