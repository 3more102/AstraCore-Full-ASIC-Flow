# Hierarchical P&R scaffold

The default AstraCore build is flat. This directory documents how to convert `astra_core` into a separately implemented block and then integrate it into `astra_chip`.

Recommended block deliverables: `astra_core.lef`, `astra_core.lib`, `astra_core.gds`/OASIS, `astra_core.v`, `astra_core.sdc`, optional `astra_core.spef`, and checksums.

The top-level flow must use the exact same block revision for logical, timing, abstract, and layout views.
