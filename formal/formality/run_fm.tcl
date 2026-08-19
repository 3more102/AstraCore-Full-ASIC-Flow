# Synopsys Formality RTL-to-synthesis equivalence template.
# Env vars: RTL_ROOT, REF_LIBS, SYN_NETLIST
set_app_var synopsys_auto_setup true
set hdlin_ignore_full_case false
foreach lib [split $::env(REF_LIBS) ":"] { read_db $lib }
read_sverilog -r [list \
  $::env(RTL_ROOT)/astra_core.sv \
  $::env(RTL_ROOT)/uart_tx.sv \
  $::env(RTL_ROOT)/astra_chip.sv]
set_top r:/WORK/astra_chip
read_verilog -i $::env(SYN_NETLIST)
set_top i:/WORK/astra_chip
match
verify
report_verification -summary > build/formality_summary.rpt
report_failing_points > build/formality_failing_points.rpt
