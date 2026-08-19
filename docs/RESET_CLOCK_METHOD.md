# Clock/reset methodology

- One functional clock: `clk_i`.
- Active-low asynchronous assertion reset: `rst_ni`.
- The project treats reset deassertion as a functional integration responsibility; a production SoC should verify reset release timing/metastability according to its clock/reset architecture.
- Functional STA defines `rst_ni` as a false-path source because it is not a synchronous data input. Recovery/removal requirements must still be addressed using the chosen sequential-cell library and reset methodology.
- Scan shift/capture timing modes are constrained separately after DFT insertion.

Because the reference design has one functional clock domain, CDC is trivial at this level; CDC becomes mandatory when integrating additional asynchronous clocks/peripherals.
