# LVS signoff

Compare the extracted layout netlist against the intended post-DFT/post-ECO logical source. Verify:
- top-cell naming and black-box macro handling
- VDD/VSS connectivity and global-net conventions
- transistor/device correspondence where the deck requires it
- no shorts/opens/unmatched devices after final fill/metal changes

Archive the exact LVS deck version and the clean summary report with the release package.
