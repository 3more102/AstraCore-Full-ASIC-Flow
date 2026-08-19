# PrimeTime ECO guidance template after post-route timing analysis.
# Load the routed netlist, SDC, parasitics and libraries before sourcing.
update_timing
report_constraint -all_violators > build/eco_pre_violations.rpt
# Typical production loop:
#   1) identify setup/hold/DRV violations
#   2) use physical-aware ECO functions approved for your PT/ICC2 version
#   3) write ECO changes
#   4) apply in ICC2, legalize/route incrementally
#   5) re-extract and re-run all affected scenarios
# Exact ECO commands are release-dependent and therefore intentionally not hard-coded here.
puts "ECO checkpoint generated. Apply only tool/version-qualified ECO commands in the target environment."
