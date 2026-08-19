# Single PrimeTime scenario runner, intended to be invoked repeatedly for MCMM coverage.
# Required env: NETLIST, LINK_LIBS, SDC, SCENARIO, OUT_DIR
# Optional: SPEF
foreach v {NETLIST LINK_LIBS SDC SCENARIO OUT_DIR} {
  if {![info exists ::env($v)]} { error "Missing environment variable $v" }
}
file mkdir $::env(OUT_DIR)
set_app_var link_path [split $::env(LINK_LIBS) ":"]
read_verilog $::env(NETLIST)
current_design astra_chip
link_design astra_chip
read_sdc $::env(SDC)
if {[info exists ::env(SPEF)] && $::env(SPEF) ne "" && [file exists $::env(SPEF)]} {
  read_parasitics -format spef $::env(SPEF)
}
update_timing
set pfx "$::env(OUT_DIR)/$::env(SCENARIO)"
check_timing -verbose > ${pfx}_check_timing.rpt
report_analysis_coverage > ${pfx}_coverage.rpt
report_constraint -all_violators > ${pfx}_violations.rpt
report_timing -delay_type max -max_paths 100 -input_pins -nets -transition_time -capacitance > ${pfx}_setup.rpt
report_timing -delay_type min -max_paths 100 -input_pins -nets -transition_time -capacitance > ${pfx}_hold.rpt
report_clock -skew -attribute > ${pfx}_clocks.rpt
report_design > ${pfx}_design.rpt
