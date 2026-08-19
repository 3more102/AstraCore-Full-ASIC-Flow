# Full ASIC flow map

`spec/RTL → lint → simulation → formal → synthesis → equivalence → DFT/scan → floorplan → power planning → placement → pre-CTS optimization → CTS → post-CTS optimization → global routing → detailed routing → extraction → post-route STA → power → IR/EM → DRC/LVS/antenna → GDS/OASIS release`

## Open-source path

- RTL: SystemVerilog
- Simulation: Icarus Verilog or Verilator
- Formal: SymbiYosys/Yosys
- Synthesis: Yosys / OpenLane
- Physical implementation: OpenLane 2 + OpenROAD
- STA: OpenSTA (inside OpenROAD/OpenLane)
- Layout inspection/signoff assistance: KLayout + PDK rule decks

## Commercial hooks

- Synthesis/DFT: Design Compiler / DFT Compiler
- Equivalence: Formality
- P&R: ICC2
- STA: PrimeTime
- Power: PrimeTime PX

All commercial scripts use environment variables rather than hard-coded proprietary PDK/library paths.
