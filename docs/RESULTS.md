# Results status

## Verified in this package

- Repository preflight: PASS.
- Required ASIC-flow artifact check: 27 core artifacts present before the latest expansion.
- Demo program assembly: PASS.
- Architectural emulator: PASS (`DMEM[0]=6`, `DMEM[1]=42`, 19 cycles).
- Architectural regressions: **3/3 PASS**:
  - `sw/demo.asm`
  - `tests/programs/alu.asm`
  - `tests/programs/branch.asm`

## Environment limitation

The package-generation environment contains Python but does not contain Icarus/Verilator, Yosys, SymbiYosys, OpenROAD/OpenLane, a technology PDK, or Synopsys implementation/signoff tools. Therefore those stages are supplied as scripts/configuration and must be run in the target EDA environment.

## Not fabricated

No WNS/TNS, Fmax, cell area, utilization, power, IR drop, EM, DRC/LVS, antenna, ATPG coverage, extracted SPEF quality, or final GDS signoff metric is claimed until a real tool report exists.
