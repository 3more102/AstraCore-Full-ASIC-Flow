# Synopsys Design Compiler reference flow.
# Required env vars: RTL_ROOT, TARGET_LIB, LINK_LIB, OUT_DIR
set RTL_ROOT $::env(RTL_ROOT)
set OUT_DIR  $::env(OUT_DIR)
file mkdir $OUT_DIR
set_app_var target_library [list $::env(TARGET_LIB)]
set_app_var link_library   [list "*" $::env(LINK_LIB)]

analyze -format sverilog [list \
  $RTL_ROOT/astra_core.sv \
  $RTL_ROOT/uart_tx.sv \
  $RTL_ROOT/astra_chip.sv]
elaborate astra_chip
current_design astra_chip
link
check_design > $OUT_DIR/check_design.rpt
source constraints/astra_chip.sdc
set_fix_multiple_port_nets -all -buffer_constants
compile_ultra
report_qor > $OUT_DIR/qor.rpt
report_area > $OUT_DIR/area.rpt
report_timing -max_paths 20 -delay_type max > $OUT_DIR/timing_setup.rpt
report_timing -max_paths 20 -delay_type min > $OUT_DIR/timing_hold.rpt
report_power > $OUT_DIR/power_estimate.rpt
write -format verilog -hierarchy -output $OUT_DIR/astra_chip_syn.v
write -format ddc -hierarchy -output $OUT_DIR/astra_chip.ddc
write_sdc $OUT_DIR/astra_chip_syn.sdc
