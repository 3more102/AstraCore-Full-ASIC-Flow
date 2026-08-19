# MMMC / PVT strategy

This repository separates **mode**, **process/library set**, and **RC corner** so timing signoff can be expanded without rewriting the design flow.

## Timing modes

- `functional`: normal operation, functional clock and I/O constraints.
- `scan_shift`: low-frequency scan shifting; scan enable asserted.
- `scan_capture`: at-speed capture constraints; scan enable deasserted during capture.

## Corner intent

`config/corners.example.json` is deliberately symbolic. Replace `$LIB_*` and `$SPEF_*` values with characterized Liberty and extracted parasitic views from the target PDK/library stack. The example demonstrates scenario structure only; it does not claim a specific foundry voltage/temperature.

## Minimum signoff matrix

At minimum, sign off setup at a slow/max-delay combination and hold at a fast/min-delay combination for every required mode. Real projects may require additional voltage, temperature, aging, OCV/AOCV/POCV, SI/crosstalk, and RC scenarios.

## Closure rule

A scenario is not clean until setup/hold, recovery/removal, max transition, max capacitance, max fanout, clock checks, unconstrained path review, and exceptions review are all complete for that scenario.
