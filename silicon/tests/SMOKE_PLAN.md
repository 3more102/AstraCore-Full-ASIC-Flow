# Manufacturing / bring-up smoke tests

- reset + HALT
- register/ALU arithmetic vectors
- branch taken/not-taken
- external instruction fetch
- external data load/store
- GPIO write/readback
- timer low/high reads
- UART transmit busy/status behavior
- scan-chain integrity (production test environment)
- SRAM MBIST when real SRAM macros are integrated

Record lot/device ID, board revision, supply, temperature, clock frequency, pass/fail, and failure signature for every run.
