#!/usr/bin/env bash
set -euo pipefail
make all
command -v iverilog >/dev/null && make sim || echo '[skip] iverilog unavailable'
command -v yosys >/dev/null && make synth || echo '[skip] yosys unavailable'
command -v sby >/dev/null && make formal || echo '[skip] SymbiYosys unavailable'
command -v openlane >/dev/null && echo 'OpenLane available: run `make openlane` explicitly with a configured PDK.' || echo '[skip] OpenLane unavailable'
