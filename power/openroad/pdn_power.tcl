# OpenROAD PDNSim static IR-drop / EM hook.
# PRECONDITION: routed design/database loaded, power net connected, parasitics/current data available.
# Required env: POWER_NET, VOLTAGE. Optional: VSRC, IR_OUT, EM_OUT, CORNER.
foreach v {POWER_NET VOLTAGE} {
  if {![info exists ::env($v)]} { error "Missing environment variable $v" }
}
set net $::env(POWER_NET)
set voltage $::env(VOLTAGE)
set_pdnsim_net_voltage -net $net -voltage $voltage
set args [list -net $net]
if {[info exists ::env(CORNER)] && $::env(CORNER) ne ""} { lappend args -corner $::env(CORNER) }
if {[info exists ::env(VSRC)] && $::env(VSRC) ne ""} { lappend args -vsrc $::env(VSRC) }
if {[info exists ::env(IR_OUT)] && $::env(IR_OUT) ne ""} { lappend args -voltage_file $::env(IR_OUT) }
if {[info exists ::env(EM_OUT)] && $::env(EM_OUT) ne ""} { lappend args -enable_em -em_outfile $::env(EM_OUT) }
puts "Running PDNSim on $net at $voltage V"
analyze_power_grid {*}$args
