# Generic OpenROAD stage template.
# Requires environment variables: TECH_LEF, SC_LEF, LIBERTY, NETLIST.
foreach v {TECH_LEF SC_LEF LIBERTY NETLIST} {
    if {![info exists ::env($v)]} { error "Missing environment variable $v" }
}
read_lef $::env(TECH_LEF)
read_lef $::env(SC_LEF)
read_liberty $::env(LIBERTY)
read_verilog $::env(NETLIST)
link_design astra_chip
read_sdc constraints/astra_chip.sdc

# Floorplan. Site/track names are PDK-specific; replace CORE_SITE for your library.
if {![info exists ::env(CORE_SITE)]} { error "Set CORE_SITE for your standard-cell library" }
initialize_floorplan -utilization 35 -aspect_ratio 1.0 -core_space 5 -site $::env(CORE_SITE)
place_pins -hor_layers $::env(HOR_LAYER) -ver_layers $::env(VER_LAYER)

# PDN is PDK-specific: source a validated PDN script here.
if {[info exists ::env(PDN_TCL)]} { source $::env(PDN_TCL) }

global_placement
estimate_parasitics -placement
repair_design
repair_timing

detailed_placement
optimize_mirroring

clock_tree_synthesis
set_propagated_clock [all_clocks]
estimate_parasitics -placement
repair_timing -hold

global_route
detailed_route
estimate_parasitics -global_routing
report_checks -path_delay min_max -fields {slew cap input_pins} -format full_clock_expanded
report_wns
report_tns

write_def build/astra_chip_routed.def
write_verilog build/astra_chip_routed.v
write_sdc build/astra_chip_routed.sdc
