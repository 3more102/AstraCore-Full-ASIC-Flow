# ICC2 reference skeleton. All technology/library paths are environment-driven.
# Required: DESIGN_LIB, REF_LIBS, TECH_FILE, NETLIST, SDC
create_lib -technology $::env(TECH_FILE) -ref_libs [split $::env(REF_LIBS) ":"] $::env(DESIGN_LIB)
read_verilog -top astra_chip $::env(NETLIST)
read_sdc $::env(SDC)

initialize_floorplan -core_utilization 0.35 -shape R -side_ratio {1 1} -core_offset {5 5}
place_pins -self
create_placement -floorplan
place_opt
report_placement > build/icc2_place.rpt

clock_opt
report_clock_qor > build/icc2_clock_qor.rpt

route_auto
route_opt
report_qor > build/icc2_qor.rpt
report_timing -max_paths 50 > build/icc2_timing.rpt
report_congestion > build/icc2_congestion.rpt

check_routes > build/icc2_check_routes.rpt
check_lvs > build/icc2_lvs_connectivity.rpt
write_verilog build/astra_chip_icc2.v
write_sdc build/astra_chip_icc2.sdc
save_lib
