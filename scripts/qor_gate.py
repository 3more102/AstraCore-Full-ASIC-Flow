#!/usr/bin/env python3
import argparse, json, math, sys
from pathlib import Path

def finite_number(value):
    # JSON booleans are not metrics; integers are finite without a float cast.
    return type(value) is int or (type(value) is float and math.isfinite(value))

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('metrics')
    ap.add_argument('--limits',default='config/qor_limits.example.json')
    ap.add_argument('--require-all',action='store_true',help='fail if a required metric is absent')
    a=ap.parse_args()
    metrics=json.loads(Path(a.metrics).read_text()).get('metrics',{})
    limits=json.loads(Path(a.limits).read_text())['required']
    failures=[]; unknown=[]
    for k,lim in limits.items():
        if not finite_number(lim):
            failures.append(f'{k}: limit must be a finite number')
            continue
        if k not in metrics: unknown.append(k); continue
        val=metrics[k]
        if not finite_number(val):
            failures.append(f'{k}: metric must be a finite number')
            continue
        # Timing slack/total-negative-slack must be >= limit; violation counts must be <= limit.
        if k.endswith('_wns_ns') or k.endswith('_tns_ns'):
            if val < lim: failures.append(f'{k}={val} < {lim}')
        else:
            if val > lim: failures.append(f'{k}={val} > {lim}')
    if unknown: print('UNKNOWN:', ', '.join(unknown))
    if failures:
        print('QoR GATE FAIL')
        for x in failures: print(' -',x)
        return 1
    if a.require_all and unknown:
        print('QoR GATE FAIL: required metrics missing')
        return 2
    print('QoR GATE PASS for all available required metrics')
    return 0
if __name__=='__main__': sys.exit(main())
