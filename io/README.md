# IO / pad-ring integration

The default `astra_chip` flow is a **core/block implementation**. A standalone fabricated die normally also requires the target program's IO/ESD/power-pad strategy or an MPW harness.

Chip-level integration should define:
- signal pads, drive strengths, input thresholds and voltage domains
- clock/reset pads and any dedicated analog requirements
- VDD/VSS pad count/placement and package/bump assumptions
- ESD cells and foundry-required pad fillers/corners
- pad-to-core constraints and top-level LVS connectivity
- seal ring, scribe-lane and density/fill requirements where applicable

Those cells and dimensions are PDK/program specific and are intentionally not invented here.
