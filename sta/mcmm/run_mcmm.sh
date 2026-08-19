#!/usr/bin/env bash
set -euo pipefail
: "${PT_SHELL:=pt_shell}"
: "${NETLIST:?Set NETLIST}"
: "${FUNC_SS_LIBS:?Set FUNC_SS_LIBS}"
: "${FUNC_FF_LIBS:?Set FUNC_FF_LIBS}"
OUT_DIR=${OUT_DIR:-build/mcmm}
mkdir -p "$OUT_DIR"
run_pt () {
  local scenario=$1 libs=$2 sdc=$3 spef=${4:-}
  SCENARIO="$scenario" LINK_LIBS="$libs" SDC="$sdc" SPEF="$spef" OUT_DIR="$OUT_DIR" NETLIST="$NETLIST" \
    "$PT_SHELL" -f sta/primetime/run_scenario.tcl | tee "$OUT_DIR/${scenario}.log"
}
run_pt func_setup "$FUNC_SS_LIBS" constraints/modes/functional.sdc "${SPEF_WORST:-}"
run_pt func_hold  "$FUNC_FF_LIBS" constraints/modes/functional.sdc "${SPEF_BEST:-}"
# Scan scenarios are enabled only when a scan netlist/libs are supplied.
if [[ -n "${SCAN_NETLIST:-}" && -n "${SCAN_SS_LIBS:-}" && -n "${SCAN_FF_LIBS:-}" ]]; then
  NETLIST="$SCAN_NETLIST" run_pt scan_shift_setup "$SCAN_SS_LIBS" constraints/modes/scan_shift.sdc "${SPEF_WORST:-}"
  NETLIST="$SCAN_NETLIST" run_pt scan_shift_hold  "$SCAN_FF_LIBS" constraints/modes/scan_shift.sdc "${SPEF_BEST:-}"
  NETLIST="$SCAN_NETLIST" run_pt scan_capture_setup "$SCAN_SS_LIBS" constraints/modes/scan_capture.sdc "${SPEF_WORST:-}"
  NETLIST="$SCAN_NETLIST" run_pt scan_capture_hold  "$SCAN_FF_LIBS" constraints/modes/scan_capture.sdc "${SPEF_BEST:-}"
fi
