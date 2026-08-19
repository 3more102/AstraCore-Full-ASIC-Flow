# Hierarchical implementation strategy

AstraCore is small enough for flat implementation, but this repository includes a hierarchical methodology so the same project can scale.

## Proposed hierarchy

1. `astra_core` — CPU block.
2. `uart_tx` — peripheral block, normally kept flat because it is small.
3. `astra_chip` — integration/top block.

For a larger derivative, memories and accelerators should become hard macros or independently implemented partitions.

## Block handoff contract

Each implemented block should export:

- synthesized or post-route netlist,
- LEF abstract,
- Liberty timing model or ETM,
- SDC/interface constraints,
- DEF/GDS/OASIS implementation view,
- SPEF (if flat signoff consumes block parasitics),
- LVS CDL/SPICE view,
- UPF power intent where applicable,
- version/checksum manifest.

## Top-level integration

Top-level P&R imports block abstracts, reserves halos/channels, places feedthroughs deliberately, verifies power-grid continuity, and signs off both interface timing and physical verification. Do not mix block revisions without updating the release manifest.
