# AstraCore — Full ASIC Flow Project

A portfolio-grade **digital ASIC implementation project** built around a synthesizable 16-bit processor subsystem. The repository is organized to demonstrate the complete methodology from RTL/specification through implementation, signoff preparation, and GDS/OASIS release without fabricating PPA or signoff results.

## Current verified status

Validated in the generation environment:

- repository preflight: PASS
- assembler/golden emulator: PASS
- ISA encoding regression: **16/16 PASS**
- directed architectural regressions: **3/3 PASS**
  - main branch/multiply/store demo
  - ALU regression
  - branch-loop regression
- deterministic randomized ISA regression: **100/100 programs PASS** (40 random ALU instructions/program, seed `0xA57A`)
- expected demo result: `DMEM[0]=6`, `DMEM[1]=42`

The environment used to build this package does **not** contain Icarus, Verilator, Yosys, SymbiYosys, OpenROAD/OpenLane, a PDK, or commercial Synopsys tools, so timing/area/power/DRC/LVS/IR/EM/ATPG/GDS results are intentionally left as run-time deliverables.

## ASIC flow coverage

```text
01 Specification / architecture
02 RTL design
03 Lint + RTL simulation
04 Formal properties
05 Logic synthesis
06 RTL ↔ synthesized-netlist equivalence
07 DFT / scan insertion + DFT DRC
08 ATPG (stuck-at + transition)
09 Floorplan / macro plan / IO planning
10 Power distribution network
11 Placement + congestion optimization
12 Pre-CTS timing optimization
13 Clock-tree synthesis
14 Post-CTS setup/hold repair
15 Global + detailed routing
16 Parasitic extraction / SPEF
17 Post-route MCMM STA
18 Dynamic/leakage power
19 Static IR drop / EM
20 Antenna + DRC + LVS + density/fill
21 Gate-level / SDF checks where required
22 ECO timing/physical closure
23 GDSII/OASIS stream-out
24 Tapeout release archive
```

See `docs/ASIC_FLOW_CHECKLIST.md` for required inputs, outputs, and exit criteria for every stage. `flow/flow_manifest.json` mirrors the same **24-stage** flow in machine-readable form.

## Design

`astra_chip` contains:

- `astra_core`: custom 16-bit scalar CPU
- 8 × 16-bit architectural registers (`r0` hardwired to zero)
- arithmetic/logical instructions, branches, load/store, multiply, shifts
- memory-mapped GPIO
- 32-bit timer
- UART TX peripheral
- external instruction/data-memory interfaces
- optional technology-independent SRAM wrapper under `rtl/memory/`

The default implementation is a **core/block-level ASIC flow**. `io/README.md` documents what must be added for a standalone die/pad-ring or MPW-harness integration.

## Verification

The verification strategy is defined in `docs/VERIFICATION_PLAN.md`, with the ISA documented in `docs/ISA.md`.

### ISA encoding

```bash
make isa-test
```

Checks exact binary encodings for every instruction class, including a PC-relative `BEQ` label case.

### Architectural regression

```bash
make regress
```

Expected:

```text
PASS demo.asm: cycles=19
PASS alu.asm: cycles=13
PASS branch.asm: cycles=19
architectural regression PASS: 3/3 programs
```


### Randomized architectural regression

```bash
make random-regress
```

Runs 100 deterministic random straight-line programs, each containing 40 randomized ALU instructions, and compares stored architectural state against an independently calculated expected state.

### Peripheral RTL regression

```bash
make periph-sim
```

Uses `tests/programs/peripherals.asm` and `tb/tb_astra_peripherals.sv` to check GPIO MMIO, timer readback, and UART activity.

### RTL lint

```bash
make lint
```

Uses Verilator lint-only mode. CI also has separate Icarus simulation, Verilator lint, and generic Yosys synthesis jobs.

### RTL simulation

```bash
make sim
```

Requires Icarus Verilog. The self-checking testbench creates `build/astra_chip.vcd` and checks the demo memory results.

### Formal

```bash
make formal
```

The SBY flow checks core invariants including zero-register behavior and HALT behavior.

### Equivalence

```bash
make equiv
```

The repository includes both YosysHQ EQY and Synopsys Formality flow hooks for RTL/netlist equivalence.

## Synthesis

### Open source

```bash
make synth
```

`Yosys` reads the SystemVerilog RTL, performs generic synthesis, reports statistics, and writes a generic synthesized netlist/JSON representation.

### Synopsys

`synth/synopsys/dc.tcl` provides an environment-driven Design Compiler flow with:

- analyze/elaborate/link/check-design
- SDC application
- compile-ultra
- area/QoR/setup/hold/power-estimate reporting
- mapped netlist/DDC/SDC export

No proprietary library path is hard-coded.

## DFT and ATPG

`dft/synopsys/scan_insert.tcl` defines a two-chain reference scan architecture and produces:

- pre/post DFT DRC reports
- scan preview/path reports
- scan-inserted netlist
- scan SDC
- SPF protocol

`dft/atpg/tmax.tcl` contains stuck-at and transition ATPG templates and STIL generation. `dft/mbist/README.md` covers SRAM test integration.

Separate timing modes exist for:

- functional
- scan shift
- scan capture

under `constraints/modes/`.

## Physical implementation

### OpenLane / SKY130 route

`pnr/openlane/config.json` contains the open-source RTL-to-GDS configuration. The design starts from:

- 10 ns clock target
- 35% core utilization
- 45% placement target density

These are **starting constraints**, not achieved results.

```bash
make openlane
```

### OpenROAD stage flow

`pnr/openroad/full_flow.tcl` provides a staged implementation template:

```text
floorplan → pins → PDN → global placement → repair → detailed placement
→ CTS → hold repair → global route → detailed route → timing reports
```

### Synopsys ICC2

`pnr/icc2/run_icc2.tcl` provides a commercial reference implementation hook for floorplanning, placement, CTS, routing, QoR, timing, congestion, route checks, connectivity, and final netlist/SDC export.

## MCMM timing

`sta/mcmm/run_mcmm.sh` and `sta/primetime/run_scenario.tcl` support repeated PrimeTime analysis for:

- functional setup
- functional hold
- scan-shift setup/hold
- scan-capture setup/hold

The repository deliberately does not invent voltage, temperature, or RC-corner names. Supply real library/SPEF views from the chosen PDK/library stack.

## Power / IR / EM

- PrimeTime PX hook: `power/primetime_px/run_ptpx.tcl`
- OpenROAD PDNSim hook: `power/openroad/pdn_power.tcl`
- single-domain UPF scaffold: `power_intent/astra_chip.upf`

Accurate results require real characterized libraries, extracted parasitics, switching activity/current modeling, supply voltage, PDN geometry, and voltage-source/package assumptions.

## SRAM / macro integration

See `memory/README.md`. The repository keeps memories external by default rather than disguising registers as SRAM. A real macro integration must bring in the macro's behavioral/black-box model, Liberty, LEF, GDS/OASIS, LVS/CDL/SPICE views and signoff-corner data.

## Gate-level verification

`verification/gate_level/run_gls.sh` supports a simple zero-delay gate-level regression when a mapped netlist and cell models are available. Post-route SDF timing simulation should use the simulator and timing models qualified by the target methodology.

## Signoff and tapeout

Signoff scaffolding covers:

- MCMM setup/hold/DRV analysis
- extraction
- power
- IR/EM
- antenna
- DRC
- LVS
- density/fill
- ECO closure
- gate-level checks
- final stream-out/checksums/archive

Use:

- `docs/TAPEOUT_READINESS.md`
- `signoff/release_checklist.md`
- `signoff/drc/README.md`
- `signoff/lvs/README.md`
- `signoff/antenna/README.md`

A script existing is never treated as a signoff PASS.

## One-command best-effort run

```bash
make full-flow
```

`flow/run_full_asic_flow.sh` runs every stage supported by tools installed in the current environment and explicitly reports missing-tool stages as skipped.

## Useful commands

```bash
make preflight
make sdc-audit
make isa-test
make regress
make random-regress
make model
make sim
make periph-sim
make lint
make formal
make synth
make equiv
make openlane
make full-flow
```

## Results policy

Real implementation numbers belong under `reports/` only after the corresponding EDA stage has executed using the intended PDK, libraries, corners, extraction and constraints. The repository does not publish invented WNS/TNS, frequency, utilization, area, power, IR drop, EM, DRC/LVS, ATPG coverage, or tapeout claims.

## Production-flow extensions

The continued version adds infrastructure for scaling and release control:

- `flow/flow_manifest.json` — machine-readable, ordered **24-stage** RTL-to-tapeout manifest.
- `config/corners.example.json` — symbolic MMMC/PVT/RC scenario matrix; replace with real characterized views.
- `docs/MMMC_STRATEGY.md` — functional, scan-shift, and scan-capture signoff strategy.
- `docs/HIERARCHICAL_FLOW.md` — block/top implementation and handoff contract.
- `docs/ECO_CLOSURE.md` — post-route ECO loop with re-extraction, MCMM and equivalence requirements.
- `pnr/openroad/qor_reports.tcl` — standardized route/timing/clock/area report generation.
- `scripts/collect_qor.py` — extracts recognized metrics from real reports into JSON.
- `scripts/qor_gate.py` — checks available metrics against configurable release limits.
- `scripts/release_pack.py` — creates a checksummed reproducibility archive containing RTL, verification, DFT, P&R, STA, power, signoff, docs, and scripts.
- `scripts/audit_release.py` — verifies archive completeness plus archive/per-file SHA-256 consistency.
- `scripts/sdc_audit.py` — static constraint-presence audit for functional and scan timing modes.
- `signoff/erc/`, `signoff/density_fill/`, `signoff/waivers/` — additional physical-signoff governance.
- `silicon/BRINGUP.md` and `silicon/tests/SMOKE_PLAN.md` — post-fabrication first-power-on/test collateral.

Useful additions:

```bash
make manifest
make qor       # inspect any recognized real report metrics
make qor-strict # require the complete configured release metric set
make release   # generates release/astra_release.tar.gz + checksum manifest
make release-audit # rebuilds and verifies release completeness + hashes
```

`make qor` only evaluates metrics it can recognize from actual reports. For a strict release gate, invoke `scripts/qor_gate.py ... --require-all` after all required signoff reports are generated.
