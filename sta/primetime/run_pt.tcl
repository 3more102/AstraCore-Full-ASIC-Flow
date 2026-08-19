# PrimeTime STA template. Required env: NETLIST, LINK_LIBS, SDC; optional SPEF.
set_app_var link_path [split $::env(LINK_LIBS) ":"]
read_verilog $::env(NETLIST)
current_design astra_chip
link_design astra_chip
read_sdc $::env(SDC)
if {[info exists ::env(SPEF)] && [file exists $::env(SPEF)]} {
  read_parasitics -format spef $::env(SPEF)
}
update_timing
check_timing -verbose > build/pt_check_timing.rpt
report_global_timing > build/pt_global_timing.rpt
report_timing -delay_type max -max_paths 100 > build/pt_setup.rpt
report_timing -delay_type min -max_paths 100 > build/pt_hold.rpt
report_constraint -all_violators > build/pt_violations.rpt
