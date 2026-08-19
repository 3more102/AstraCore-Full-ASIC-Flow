# Silicon bring-up plan

This is the post-fabrication checklist for a packaged/board-integrated AstraCore derivative.

## Before power-on

- verify package pin map against final release database,
- continuity/short checks on board rails,
- current-limited power supply,
- safe external clock source,
- reset controllability,
- UART/GPIO observation points,
- programmed instruction-memory source or test harness.

## First power-on

1. Apply rails in the qualified sequence.
2. Hold reset asserted.
3. Confirm static current is within the expected characterized range.
4. Apply a slow clock.
5. Release reset and run a minimal HALT program.
6. Run GPIO walking-bit test.
7. Read timer progression through software-visible accesses.
8. Transmit a UART character and check baud timing.
9. Run ALU/branch/memory smoke tests.
10. Increase frequency only after low-speed functionality is stable.

Measured limits must come from characterized signoff and board/package assumptions; this repository does not invent silicon voltage/current/frequency limits.
