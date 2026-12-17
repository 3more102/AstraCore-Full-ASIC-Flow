PYTHON ?= python3
BUILD := build
RTL := rtl/astra_core.sv rtl/uart_tx.sv rtl/astra_chip.sv

.PHONY: all preflight asm model regress isa-test random-regress periph-asm sim periph-sim lint synth formal equiv openlane manifest sdc-audit qor qor-strict release release-audit full-flow clean
all: preflight sdc-audit isa-test regress random-regress

preflight:
	$(PYTHON) scripts/preflight.py

sdc-audit:
	$(PYTHON) scripts/sdc_audit.py

isa-test:
	$(PYTHON) tests/test_isa_encoding.py
	$(PYTHON) -m unittest discover -s tests -p test_assembler_cli.py

asm:
	mkdir -p $(BUILD)
	$(PYTHON) tools/assembler.py sw/demo.asm $(BUILD)/demo.hex

periph-asm:
	mkdir -p $(BUILD)
	$(PYTHON) tools/assembler.py tests/programs/peripherals.asm $(BUILD)/peripherals.hex

model: asm
	$(PYTHON) tools/emulator.py $(BUILD)/demo.hex

regress:
	$(PYTHON) tests/run_regression.py

random-regress:
	$(PYTHON) tests/random_isa_regression.py --programs 100 --instructions 40

sim: asm
	@command -v iverilog >/dev/null || (echo 'iverilog not installed' && exit 2)
	iverilog -g2012 -s tb_astra_chip -o $(BUILD)/tb.vvp $(RTL) tb/tb_astra_chip.sv
	vvp $(BUILD)/tb.vvp

periph-sim: periph-asm
	@command -v iverilog >/dev/null || (echo 'iverilog not installed' && exit 2)
	iverilog -g2012 -s tb_astra_peripherals -o $(BUILD)/tb_peripherals.vvp $(RTL) tb/tb_astra_peripherals.sv
	vvp $(BUILD)/tb_peripherals.vvp

lint:
	@command -v verilator >/dev/null || (echo 'verilator not installed' && exit 2)
	verilator --lint-only -Wall -Wno-fatal --timing -f verification/lint/verilator.f

synth:
	@command -v yosys >/dev/null || (echo 'yosys not installed' && exit 2)
	mkdir -p $(BUILD)
	yosys -s synth/yosys/synth_generic.ys | tee $(BUILD)/yosys.log

formal:
	@command -v sby >/dev/null || (echo 'SymbiYosys not installed' && exit 2)
	sby -f formal/astra_core.sby

equiv:
	@command -v eqy >/dev/null || (echo 'EQY not installed' && exit 2)
	eqy -f formal/equivalence.eqy

openlane:
	@command -v openlane >/dev/null || (echo 'OpenLane CLI not installed' && exit 2)
	openlane pnr/openlane/config.json

manifest:
	$(PYTHON) scripts/validate_flow_manifest.py

qor:
	$(PYTHON) scripts/collect_qor.py reports -o reports/qor_metrics.json
	$(PYTHON) scripts/qor_gate.py reports/qor_metrics.json

qor-strict:
	$(PYTHON) scripts/collect_qor.py reports -o reports/qor_metrics.json
	$(PYTHON) scripts/qor_gate.py reports/qor_metrics.json --require-all

release:
	$(PYTHON) scripts/release_pack.py

release-audit: release
	$(PYTHON) scripts/audit_release.py

full-flow:
	bash flow/run_full_asic_flow.sh

clean:
	rm -rf $(BUILD) astra_core formal/astra_core formal/equivalence
