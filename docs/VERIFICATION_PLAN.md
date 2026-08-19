# Verification plan

## Objectives

Prove that the RTL implements the documented ISA and peripheral behavior before physical implementation, and maintain regression coverage after synthesis/DFT/ECO transformations.

## Verification layers

| Layer | Collateral | Primary checks |
|---|---|---|
| ISA encoding | `tests/test_isa_encoding.py` | exact binary encodings, labels/PC-relative branch format |
| Architectural directed | `tests/run_regression.py` | demo, ALU, branch-loop results |
| Architectural randomized | `tests/random_isa_regression.py` | deterministic random ALU state transitions |
| RTL core/chip | `tb/tb_astra_chip.sv` | program execution and external data-memory results |
| RTL peripherals | `tb/tb_astra_peripherals.sv` | GPIO MMIO, timer readback, UART activity |
| Formal | `formal/astra_core.sby` | architectural invariants and halt behavior |
| Equivalence | EQY/Formality | RTL to synthesized/ECO netlist preservation |
| Gate level | `verification/gate_level/` | mapped netlist smoke regression; SDF where qualified |
| CDC/RDC | `verification/cdc_rdc/` | clock/reset crossings and reset methodology |

## Regression policy

Every change to RTL, assembler, ISA, constraints, DFT, or implementation scripts should execute at least:

```bash
make all
make sim
make periph-sim
make lint
make synth
```

Tool-dependent jobs are run in CI where the corresponding package is available. Signoff-tool regressions belong in the licensed/PDK-qualified environment.

## Coverage targets

This repository does not claim fabricated code/functional/toggle coverage percentages. When a simulator with coverage support is used, archive statement/branch/toggle/FSM coverage and review all uncovered design logic. Formal properties are tracked by property name and proof status rather than folded into a misleading single percentage.
