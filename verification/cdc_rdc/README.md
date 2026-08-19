# CDC / RDC

The reference `astra_chip` has one functional clock and one asynchronous active-low reset, so the CDC problem is intentionally small. Still check reset deassertion methodology and any future asynchronous I/O.

When adding extra clocks, PLLs, asynchronous peripherals or scan/test clocks, run a dedicated CDC/RDC tool and document:

- clock-domain inventory
- synchronizer structures
- gray/handshake/FIFO crossings
- reset-domain crossings
- waivers with justification
- structural and functional CDC clean reports
