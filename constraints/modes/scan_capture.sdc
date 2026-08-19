# Scan-capture mode: functional-speed capture with scan enable deasserted.
create_clock -name capture_clk -period 10.000 [get_ports clk_i]
set_case_analysis 0 [get_ports scan_en]
set_clock_uncertainty -setup 0.25 [get_clocks capture_clk]
set_clock_uncertainty -hold  0.12 [get_clocks capture_clk]
set_false_path -from [get_ports rst_ni]
