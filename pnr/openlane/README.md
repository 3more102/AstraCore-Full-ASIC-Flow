# OpenLane 2 / SKY130 flow

From the project root, with OpenLane 2 installed:

```bash
openlane pnr/openlane/config.json
```

The configuration uses `sky130A` defaults and lets the PDK choose its default standard-cell library. Override PDK/SCL/clock/density on the command line or in a derived config as needed.

Key expected artifacts include synthesized netlist, DEF, routed GDS, SPEF/SDF, timing reports, DRC/LVS reports, and metrics. Do not claim tapeout readiness until DRC/LVS/STA and foundry-specific checks pass in the actual target PDK.
