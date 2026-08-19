# MBIST integration point

The current physical top uses external instruction/data-memory interfaces, so no SRAM macro is instantiated inside `astra_chip`. If SRAM macros are integrated later, add:

- memory compiler views: LEF/GDS/LIB/Verilog/SPICE
- functional/BIST muxing
- MBIST controller and repair interface if redundancy exists
- memory test clock/reset constraints
- MBIST timing scenarios
- macro placement halos/channels and power straps
- LVS/DRC/extraction views for each macro

Do not treat scan ATPG as a substitute for SRAM MBIST.
