# Post-route ECO closure

## Timing ECO loop

1. Freeze a routed checkpoint and extracted parasitics.
2. Run all required MCMM scenarios.
3. Classify violations: setup, hold, DRV, SI, clock, constraint, or false/unconstrained.
4. Generate a minimal ECO candidate list.
5. Apply legal physical ECO changes.
6. Incrementally route affected nets.
7. Re-extract affected parasitics.
8. Re-run MCMM timing and physical checks.
9. Run logical equivalence against the intended reference.
10. Archive before/after metrics and ECO script.

## ECO priorities

Prefer constraint fixes for genuine constraint errors, then buffering/resizing/Vt swaps where legal, then limited route optimization. Logic restructuring should be controlled and followed by formal equivalence.

## Exit criteria

No release is accepted from timing alone. DRC/LVS/antenna, connectivity, clock, power, IR/EM, and equivalence must still pass after the final ECO.
