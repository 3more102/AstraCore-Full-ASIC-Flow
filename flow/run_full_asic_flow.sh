#!/usr/bin/env bash
set -euo pipefail
ROOT=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
cd "$ROOT"

say(){ printf '\n==== %s ====\n' "$*"; }
has(){ command -v "$1" >/dev/null 2>&1; }

say "Repository + constraints preflight"
python3 scripts/preflight.py
python3 scripts/sdc_audit.py

say "Flow manifest validation"
python3 scripts/validate_flow_manifest.py

say "ISA encoding + directed + randomized architectural regression"
python3 tests/test_isa_encoding.py
python3 tests/run_regression.py
python3 tests/random_isa_regression.py --programs 100 --instructions 40

if has verilator; then
  say "RTL lint"
  make lint
else
  echo "SKIP: verilator not installed"
fi

if has iverilog; then
  say "RTL simulations"
  make sim
  make periph-sim
else
  echo "SKIP: iverilog not installed"
fi

if has sby; then
  say "Formal"
  make formal
else
  echo "SKIP: sby not installed"
fi

if has yosys; then
  say "Generic synthesis"
  make synth
else
  echo "SKIP: yosys not installed"
fi

if has openlane; then
  say "OpenLane RTL-to-GDS flow"
  make openlane
else
  echo "SKIP: openlane not installed"
fi

say "Flow status summary"
python3 scripts/report_summary.py || true

echo "Completed every stage supported by tools installed in this environment."
