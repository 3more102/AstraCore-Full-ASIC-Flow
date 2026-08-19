# Standardized OpenROAD QoR reporting hook.
# Source this after routing with timing libraries/constraints/parasitics loaded.
file mkdir reports/openroad
redirect -file reports/openroad/checks.rpt {
    report_checks -path_delay min_max -fields {input_pin slew capacitance} -format full_clock_expanded
}
redirect -file reports/openroad/worst_slack_min.rpt { report_worst_slack -min -digits 3 }
redirect -file reports/openroad/worst_slack_max.rpt { report_worst_slack -max -digits 3 }
redirect -file reports/openroad/tns.rpt { report_tns -digits 3 }
redirect -file reports/openroad/drv.rpt {
    report_check_types -max_slew -max_capacitance -max_fanout -violators -digits 3
}
redirect -file reports/openroad/clock_skew.rpt { report_clock_skew -digits 3 }
redirect -file reports/openroad/cts.rpt { report_cts }
redirect -file reports/openroad/floating_nets.rpt { report_floating_nets -verbose }
redirect -file reports/openroad/design_area.rpt { report_design_area }
