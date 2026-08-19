# ASIC flow execution checklist

| # | Stage | Required inputs | Main outputs | Exit criterion |
|---|---|---|---|---|
| 01 | Specification | architecture/ISA, clocks, interfaces | frozen requirements | interfaces/clock/reset intent reviewed |
| 02 | RTL | spec | synthesizable SV | lint clean; no unintended latches |
| 03 | RTL verification | RTL + tests | logs/VCD/coverage | regressions pass |
| 04 | Formal | RTL + properties | proofs/counterexamples | required properties proven or dispositioned |
| 05 | Synthesis | RTL + .lib + SDC | mapped netlist/DDC, QoR | no unresolved refs; timing/area reviewed |
| 06 | Equivalence | RTL + synthesized netlist | equivalence report | zero unexplained non-equivalent points |
| 07 | DFT/scan | mapped netlist + test protocol | scan netlist/SPF | DFT DRC clean; scan paths connected |
| 08 | ATPG | scan netlist + libs/SPF | STIL/WGL patterns + coverage | target coverage achieved and exceptions reviewed |
| 09 | Floorplan | netlist + tech data | floorplan DEF/db | legal die/core, macro/IO plan, utilization reasonable |
| 10 | Power plan | floorplan + current assumptions | rings/straps/rails | connectivity clean; early IR risk reviewed |
| 11 | Placement | floorplan | placed DEF/db | legal placement; congestion/DRV acceptable |
| 12 | Pre-CTS opt | placed design | optimized placement | setup/DRV suitable for CTS |
| 13 | CTS | placed design + clock intent | clock tree | skew/latency/transition reviewed |
| 14 | Post-CTS opt | CTS design | hold/setup repaired db | hold/setup trending clean |
| 15 | Routing | CTS design | routed DEF/db | detailed-route DRC/antenna manageable |
| 16 | Extraction | routed design | SPEF/RC database | parasitics generated for signoff corners |
| 17 | MCMM STA | netlist + SDC + libs + SPEF | setup/hold/DRV reports | all required scenarios clean |
| 18 | Power | activity + routed netlist/libs | power reports | methodology and activity coverage reviewed |
| 19 | IR/EM | PDN + currents + voltage sources | IR/EM maps/reports | limits met or fixes completed |
| 20 | Physical signoff | final layout + foundry decks | DRC/LVS/antenna | zero unwaived signoff errors |
| 21 | Gate-level checks | SDF/netlist + tests | GLS logs | reset/test/critical boot tests pass where required |
| 22 | ECO closure | violations + physical db | ECO netlist/layout | ECO equivalence + STA + DRC/LVS rerun clean |
| 23 | GDS/OASIS release | clean final db | GDS/OASIS, netlist, reports | release checksum/manifests archived |
| 24 | Tapeout archive | all final artifacts | immutable release package | peer-reviewed signoff matrix complete |
