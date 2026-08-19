#!/usr/bin/env python3
import json, sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
manifest=root/'flow'/'flow_manifest.json'
data=json.loads(manifest.read_text())
errors=[]
ids=[]
for stage in data['stages']:
    sid=stage['id']; ids.append(sid)
    if not stage.get('name'): errors.append(f'{sid}: missing name')
    for rel in stage.get('repo_inputs',[]):
        if not (root/rel).exists(): errors.append(f'{sid}: missing repo input {rel}')
if ids != sorted(ids): errors.append('stage IDs are not sorted')
if len(ids) != len(set(ids)): errors.append('duplicate stage IDs')
if errors:
    print('flow manifest FAIL')
    for e in errors: print(' -',e)
    sys.exit(1)
print(f'flow manifest PASS: {len(ids)} ordered stages')
