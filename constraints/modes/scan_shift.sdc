# Scan-shift mode: conservative low-frequency test clock example.
# Apply to the post-scan top where scan_en/scan_in*/scan_out* exist.
create_clock -name scan_clk -period 100.000 [get_ports clk_i]
set_case_analysis 1 [get_ports scan_en]
set_clock_uncertainty 0.50 [get_clocks scan_clk]
set_input_delay  5.0 -clock scan_clk [get_ports {scan_in0 scan_in1}]
set_output_delay 5.0 -clock scan_clk [get_ports {scan_out0 scan_out1}]
set_false_path -from [get_ports rst_ni]
