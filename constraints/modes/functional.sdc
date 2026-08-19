# Functional mode constraints. Source after libraries/design are loaded.
create_clock -name core_clk -period 10.000 [get_ports clk_i]
set_clock_uncertainty -setup 0.20 [get_clocks core_clk]
set_clock_uncertainty -hold  0.10 [get_clocks core_clk]
set_clock_transition 0.10 [get_clocks core_clk]
set_input_delay  1.00 -clock core_clk [remove_from_collection [all_inputs] [get_ports {clk_i rst_ni}]]
set_output_delay 1.00 -clock core_clk [all_outputs]
set_false_path -from [get_ports rst_ni]
# Prevent unconstrained I/O assumptions from silently entering signoff.
set_max_transition 1.0 [current_design]
set_max_fanout 8 [current_design]
