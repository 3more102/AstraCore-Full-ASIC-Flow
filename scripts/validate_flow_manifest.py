#!/usr/bin/env python3
import json, sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
manifest=root/'flow'/'flow_manifest.json'
data=json.loads(manifest.read_text())
schema = data.get('schema') if isinstance(data, dict) else None
if type(schema) is not int or schema != 2:
    print('flow manifest FAIL: unsupported flow manifest schema; expected 2')
    sys.exit(1)
errors=[]
ids=[]
for stage in data['stages']:
    sid=stage['id']; ids.append(sid)
    if not stage.get('name'): errors.append(f'{sid}: missing name')
    outputs = stage.get('runtime_outputs')
    if (not isinstance(outputs, list) or not outputs
            or any(not isinstance(output, str) or not output.strip() for output in outputs)):
        errors.append(f'{sid}: runtime_outputs must list nonempty output names')
    elif len(outputs) != len({output.strip() for output in outputs}):
        errors.append(f'{sid}: runtime_outputs contains duplicate output names')
    for rel in stage.get('repo_inputs',[]):
        if not (root/rel).exists(): errors.append(f'{sid}: missing repo input {rel}')
if ids != sorted(ids): errors.append('stage IDs are not sorted')
if len(ids) != len(set(ids)): errors.append('duplicate stage IDs')
if errors:
    print('flow manifest FAIL')
    for e in errors: print(' -',e)
    sys.exit(1)
print(f'flow manifest PASS: {len(ids)} ordered stages')
