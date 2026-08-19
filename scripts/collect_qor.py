#!/usr/bin/env python3
import argparse, json, re
from pathlib import Path

PATTERNS={
 'setup_wns_ns':[r'(?i)setup[^\n]*WNS\s*[:=]?\s*(-?\d+(?:\.\d+)?)', r'(?i)WNS\s*[:=]?\s*(-?\d+(?:\.\d+)?)'],
 'setup_tns_ns':[r'(?i)setup[^\n]*TNS\s*[:=]?\s*(-?\d+(?:\.\d+)?)', r'(?i)TNS\s*[:=]?\s*(-?\d+(?:\.\d+)?)'],
 'hold_wns_ns':[r'(?i)hold[^\n]*WNS\s*[:=]?\s*(-?\d+(?:\.\d+)?)'],
 'hold_tns_ns':[r'(?i)hold[^\n]*TNS\s*[:=]?\s*(-?\d+(?:\.\d+)?)'],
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
        for src,txt in blobs:
            hit=None
            for pat in pats:
                m=re.search(pat,txt)
                if m: hit=m.group(1); break
            if hit is not None:
                metrics[key]=float(hit) if '.' in hit or '-' in hit else int(hit)
                sources[key]=src
                break
    out=Path(a.output); out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps({'metrics':metrics,'sources':sources},indent=2)+'\n')
    print(f'wrote {out} with {len(metrics)} recognized metrics')
if __name__=='__main__': main()
