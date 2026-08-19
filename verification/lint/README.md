# RTL lint

Run:

```bash
make lint
```

The target uses Verilator in lint-only SystemVerilog mode with warnings enabled. A warning waiver should be explicit and reviewed rather than globally disabling a warning class. Lint is a pre-synthesis quality gate; it does not replace synthesis checks, CDC/RDC, formal, or simulation.
