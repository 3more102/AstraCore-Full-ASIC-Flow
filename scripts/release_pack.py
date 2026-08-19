#!/usr/bin/env python3
import argparse, hashlib, json, tarfile, time
from pathlib import Path

DEFAULT_INCLUDE=[
    'README.md','LICENSE','Makefile','MANIFEST.txt','PROJECT_TREE.txt',
    '.github','rtl','tb','tests','tools','sw','formal','synth','dft','constraints',
    'pnr','sta','power','power_intent','extraction','eco','signoff','verification',
    'docs','scripts','flow','config','io','memory','silicon','reports'
]

def sha256(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
    return h.hexdigest()

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--out',default='release/astra_release.tar.gz')
    ap.add_argument('--include',nargs='*',default=DEFAULT_INCLUDE)
    a=ap.parse_args(); root=Path(__file__).resolve().parents[1]
    out=root/a.out; out.parent.mkdir(parents=True,exist_ok=True)
    selected=[]
    for rel in a.include:
        p=root/rel
        if not p.exists(): continue
        selected.extend([p] if p.is_file() else [x for x in p.rglob('*') if x.is_file()])
    selected=[p for p in selected if p.resolve()!=out.resolve() and '__pycache__' not in p.parts]
    with tarfile.open(out,'w:gz') as tf:
        for p in sorted(set(selected)): tf.add(p,arcname=p.relative_to(root))
    selected=sorted(set(selected))
    manifest={
        'archive':str(out.relative_to(root)),
        'sha256':sha256(out),
        'created_unix':int(time.time()),
        'files':{str(p.relative_to(root)):sha256(p) for p in selected}
    }
    mf=out.with_suffix(out.suffix+'.manifest.json'); mf.write_text(json.dumps(manifest,indent=2)+'\n')
    print(f'created {out}')
    print(f'sha256 {manifest["sha256"]}')
    print(f'files {len(selected)}')
    print(f'manifest {mf}')
if __name__=='__main__': main()
