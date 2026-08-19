# PrimeTime MCMM scenario definition template.
# Environment variables must point at REAL characterized libraries/parasitics.
# Required: NETLIST
# Optional per-corner env examples:
#   FUNC_SS_LIBS, FUNC_FF_LIBS, SCAN_SS_LIBS, SCAN_FF_LIBS
#   SPEF_WORST, SPEF_BEST
# Exact PVT/RC names and voltages MUST come from the selected PDK/library.

proc require_env {name} {
  if {![info exists ::env($name)] || $::env($name) eq ""} { error "Missing env $name" }
  return $::env($name)
}

set NETLIST [require_env NETLIST]

# This file is intentionally declarative: production MMMC setup differs by library stack.
# The runner consumes CORNER_LIBS and SPEF one invocation at a time and writes one report set per scenario.
set scenarios {
  func_setup
  func_hold
  scan_shift_setup
  scan_shift_hold
  scan_capture_setup
  scan_capture_hold
}
puts "Defined scenarios: $scenarios"
