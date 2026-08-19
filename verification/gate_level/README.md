# Gate-level verification

Two useful checkpoints are supported conceptually:

1. **Post-synthesis GLS**: scan/non-scan mapped netlist + standard-cell functional models. This catches reset initialization, black-box/model mismatches, and integration errors.
2. **Post-route timing GLS**: final netlist + SDF + timing-capable simulator/cell timing models. This is supplementary to STA, not a replacement for STA.

`run_gls.sh` provides a simple zero-delay Icarus path. SDF support depends on the simulator; use the simulator qualified by your project methodology for final timing GLS.
