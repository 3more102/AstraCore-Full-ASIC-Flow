# MCMM signoff plan

Create scenarios for the actual PDK/library offering. A typical plan includes:

- setup: slow cells + worst RC + low voltage + high temperature (technology dependent)
- hold: fast cells + best RC + high voltage + low temperature (technology dependent)
- additional functional corners required by the foundry/library
- scan shift and scan capture modes
- propagated clocks after CTS
- extracted SPEF after route

Exact voltage, temperature and RC-corner names must come from the target PDK/library documentation. This repository deliberately does not invent them.
