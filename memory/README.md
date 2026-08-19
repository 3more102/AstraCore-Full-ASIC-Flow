# SRAM / memory-macro integration

AstraCore exposes instruction/data-memory interfaces at `astra_chip`; this keeps the reference core synthesizable without pretending a particular foundry SRAM exists.

For a real SoC/tapeout:
1. Select or generate SRAM macros for IMEM/DMEM.
2. Use the macro's synthesizable/behavioral model for simulation and black-box declaration for synthesis as required.
3. Add `.lib` timing/power views for every signoff corner.
4. Add LEF for floorplan/P&R, GDS/OASIS for stream-out, CDL/SPICE for LVS, and any antenna/abstract views required by the flow.
5. Instantiate through a wrapper such as `rtl/memory/astra_sram_1rw.sv` so the technology-specific pin convention stays localized.
6. Floorplan macros before standard-cell placement, add halos/channels, route macro power, and check pin accessibility/congestion.
7. Add memory timing arcs to MCMM and include macro current in IR/EM.
8. Add MBIST/BISR when required by the test plan.

Do not synthesize a large inferred register-array and report it as an SRAM-macro implementation.
