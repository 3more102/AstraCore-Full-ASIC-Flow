#!/usr/bin/env python3
import argparse, json, re
from pathlib import Path

NUMBER = r'([+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:e[+-]?\d+)?)(?=$|\s)'

def timing_pattern(kind, metric):
    label = rf'{kind}\b[^\n]*?\b{metric}' if kind else metric
    return rf'(?im)^[ \t]*{label}(?:[ \t]*[:=][ \t]*|[ \t]+){NUMBER}'

PATTERNS={
 'setup_wns_ns':[timing_pattern('setup', 'WNS'), timing_pattern('', 'WNS')],
 'setup_tns_ns':[timing_pattern('setup', 'TNS'), timing_pattern('', 'TNS')],
 'hold_wns_ns':[timing_pattern('hold', 'WNS')],
 'hold_tns_ns':[timing_pattern('hold', 'TNS')],
 'drc_errors':[r'(?i)(?:DRC|design rule)[^\n]*(?:errors?|violations?)\s*[:=]?\s*(\d+)'],
 'lvs_errors':[r'(?i)LVS[^\n]*(?:errors?|mismatches?)\s*[:=]?\s*(\d+)'],
 'antenna_violations':[r'(?i)antenna[^\n]*violations?\s*[:=]?\s*(\d+)'],
 'unrouted_nets':[r'(?i)unrouted[^\n]*(?:nets?)?\s*[:=]?\s*(\d+)']
}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('paths', nargs='+')
    ap.add_argument('-o','--output',default='reports/qor_metrics.json')
    a=ap.parse_args()
    blobs=[]
    for x in a.paths:
        p=Path(x)
        if p.is_dir():
            for f in p.rglob('*'):
                if f.is_file():
                    try: blobs.append((str(f),f.read_text(errors='ignore')))
                    except OSError: pass
        elif p.is_file(): blobs.append((str(p),p.read_text(errors='ignore')))
    metrics={}
    sources={}
    for key,pats in PATTERNS.items():
        for pat in pats:
            for src,txt in blobs:
                m=re.search(pat,txt)
                if m:
                    hit=m.group(1)
                    metrics[key]=float(hit) if any(c in hit for c in '.-eE') else int(hit)
                    sources[key]=src
                    break
            if key in metrics:
                break
    out=Path(a.output); out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps({'metrics':metrics,'sources':sources},indent=2)+'\n')
    print(f'wrote {out} with {len(metrics)} recognized metrics')
if __name__=='__main__': main()
