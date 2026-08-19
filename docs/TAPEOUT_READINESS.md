# Tapeout readiness matrix

Status codes: `READY` = infrastructure exists in this repository; `RUN` = must be executed in a real PDK/EDA environment; `PASS` = only after a clean tool report exists.

| Item | Repo status | Evidence expected before tapeout |
|---|---|---|
| RTL build | READY | compiler/lint logs |
| Architectural model | READY | deterministic regression logs |
| RTL simulation | READY | self-checking pass log |
| Formal properties | READY | SBY/Formal tool proof logs |
| Synthesis | READY | mapped netlist, QoR, timing, area |
| RTL-netlist equivalence | READY | equivalence PASS report |
| Scan insertion | READY | DFT DRC + scan-chain report |
| ATPG | READY | stuck-at/transition coverage reports + patterns |
| Floorplan/placement/CTS/route | READY | routed database + QoR/congestion/clock reports |
| Extraction | READY | SPEF per required RC corner |
| MCMM STA | READY | setup/hold clean across all required PVT/RC/modes |
| Power | READY | activity-backed dynamic/leakage reports |
| IR/EM | READY | voltage-drop/current-density reports |
| DRC/LVS/antenna | READY | foundry-deck clean reports |
| GDS/OASIS | READY | final stream + checksum |
| Silicon tapeout | RUN | foundry/MPW acceptance and release approval |

No row becomes `PASS` merely because a script exists.
