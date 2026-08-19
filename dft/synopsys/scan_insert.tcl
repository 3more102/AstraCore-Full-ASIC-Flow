# Synopsys DFT Compiler / Design Compiler scan-insertion template.
# Run after the synthesis setup/library variables are configured.
current_design astra_chip
set_scan_configuration -chain_count 2 -clock_mixing no_mix
set_dft_signal -view existing_dft -type ScanClock -port clk_i -timing {45 55}
set_dft_signal -view existing_dft -type Reset -port rst_ni -active_state 0

# Create scan ports if they are not part of RTL top-level.
create_port -direction in  scan_en
create_port -direction in  scan_in0
create_port -direction in  scan_in1
create_port -direction out scan_out0
create_port -direction out scan_out1
set_dft_signal -view spec -type ScanEnable -port scan_en -active_state 1
set_dft_signal -view spec -type ScanDataIn  -port scan_in0
set_dft_signal -view spec -type ScanDataIn  -port scan_in1
set_dft_signal -view spec -type ScanDataOut -port scan_out0
set_dft_signal -view spec -type ScanDataOut -port scan_out1

create_test_protocol
dft_drc -verbose > build/dft_drc_pre.rpt
preview_dft -show all > build/dft_preview.rpt
insert_dft
compile_ultra -incremental -scan
set_scan_state test_ready

dft_drc -verbose > build/dft_drc_post.rpt
report_scan_path -view existing_dft > build/scan_paths.rpt
report_qor > build/dft_qor.rpt
write -format verilog -hierarchy -output build/astra_chip_scan.v
write_sdc build/astra_chip_scan.sdc
write_test_protocol -output build/astra_chip.spf
