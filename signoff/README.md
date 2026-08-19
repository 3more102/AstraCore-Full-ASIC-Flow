# Signoff gates

A project is **not tapeout-ready** just because placement/routing completed. At minimum, signoff should cover:

1. Post-route STA at required PVT/RC corners (setup, hold, recovery/removal, max transition/cap/fanout).
2. Physical DRC with the foundry-qualified rule deck.
3. LVS against the intended schematic/netlist, including power/ground connectivity.
4. Antenna checks and fixes.
5. Extraction and post-layout timing/power using extracted parasitics.
6. Static/dynamic IR drop and EM using realistic switching/current models.
7. DFT DRC, scan connectivity, ATPG coverage, and test-mode timing.
8. CDC/RDC where multiple clock/reset domains exist.
9. Gate-level simulation where required by the methodology.
10. Final GDS/OASIS integrity checks, layer map, density/fill, waiver review, and release checklist.

This repository provides hooks/templates for these stages but intentionally contains no fabricated signoff metrics.
