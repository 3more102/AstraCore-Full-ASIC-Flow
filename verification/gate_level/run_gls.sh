#!/usr/bin/env bash
set -euo pipefail
: "${SIM:=iverilog}"
: "${NETLIST:?Set NETLIST to the synthesized/post-route Verilog netlist}"
: "${CELL_MODELS:?Set CELL_MODELS to whitespace-separated standard-cell Verilog models}"
mkdir -p build/gls
case "$SIM" in
  iverilog)
    iverilog -g2012 -s tb_astra_chip -o build/gls/tb_gls.vvp $CELL_MODELS "$NETLIST" tb/tb_astra_chip.sv
    vvp build/gls/tb_gls.vvp | tee build/gls/gls.log
    ;;
  *)
    echo "Simulator '$SIM' is not scripted here. Compile NETLIST + CELL_MODELS + tb/tb_astra_chip.sv using your simulator and optionally annotate SDF." >&2
    exit 2
    ;;
esac
