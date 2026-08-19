# PrimeTime PX template. Accurate power requires activity (SAIF/VCD), libraries, and parasitics.
source sta/primetime/run_pt.tcl
if {[info exists ::env(SAIF)] && [file exists $::env(SAIF)]} {
  read_saif $::env(SAIF) -strip_path tb_astra_chip/dut
}
update_power
report_power -hierarchy > build/ptpx_power_hier.rpt
report_power > build/ptpx_power.rpt
