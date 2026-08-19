# DFT strategy

The reference DFT flow inserts two scan chains after synthesis and defines the functional clock and active-low reset as test signals. The script exports a scan netlist, SDC, scan-path report and SPF protocol.

Production extensions should include ATPG, stuck-at and transition coverage, scan compression where needed, MBIST for SRAM macros, test-mode STA, lockup latches for mixed clocks, and physical scan-chain reorder after placement.
