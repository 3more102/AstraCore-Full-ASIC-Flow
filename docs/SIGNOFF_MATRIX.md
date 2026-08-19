# Signoff evidence matrix

This matrix defines the evidence expected before an ASIC release is declared tapeout-ready. A project may package scripts before these results exist, but it must not label absent reports as passed.

| Gate | Evidence | Required disposition |
|---|---|---|
| RTL regression | directed + random + peripheral logs | PASS |
| Lint | tool report | zero unwaived high-severity findings |
| CDC/RDC | structural report | zero unexplained crossings |
| Synthesis | check-design/QoR/timing/area | reviewed |
| Equivalence | RTL↔mapped report | PASS |
| DFT DRC | scan-rule report | clean/waived |
| ATPG stuck-at | coverage + untestable faults | target approved |
| ATPG transition | coverage + untestable faults | target approved |
| Floorplan | utilization/congestion/macro/IO review | approved |
| CTS | skew/latency/transition report | within project limits |
| Routing | route DRC/connectivity/unrouted nets | clean |
| Extraction | SPEF/RC corner inventory | complete |
| MCMM STA | setup/hold/DRV by scenario | clean |
| Power | vector/activity methodology + report | reviewed |
| IR/EM | rail/drop/current-density evidence | within technology limits |
| Antenna | report | clean/waived |
| DRC | foundry-qualified deck report | zero unwaived errors |
| LVS | foundry-qualified deck report | matched |
| ERC | report | clean/waived |
| Density/fill | report + final filled layout | clean |
| ECO equivalence | post-ECO equivalence | PASS |
| Final STA | post-ECO/fill/extraction timing | clean |
| Stream-out | GDSII/OASIS checksum | archived |
| Release | manifest + signoff approvals | complete |

`config/qor_limits.example.json` is only an example automation gate. Foundry/library-specific electrical and physical limits must come from the qualified technology collateral.
