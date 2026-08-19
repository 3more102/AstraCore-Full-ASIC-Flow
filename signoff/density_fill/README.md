# Density and metal fill

Metal density/fill is a signoff operation tied to foundry decks and extraction methodology.

Required sequence:

1. run pre-fill density checks,
2. insert foundry-qualified dummy fill,
3. re-extract parasitics if required by the methodology,
4. re-run timing/power/IR-sensitive analyses as needed,
5. run final DRC/density and LVS-equivalent checks according to foundry guidance,
6. archive the final filled stream separately from pre-fill data.
