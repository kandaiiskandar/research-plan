# Harness: leaf-by-leaf comparison of historical vs reproduced JSON. Read-only on both inputs.
import json, csv, math, sys
def leaves(o,p=''):
    if isinstance(o,dict):
        for k,v in o.items(): yield from leaves(v,f'{p}/{k}')
    elif isinstance(o,list):
        if not o: yield p,o
        for i,v in enumerate(o): yield from leaves(v,f'{p}[{i}]')
    else: yield p,o
MACHINE=('runtime_profile','elapsed_seconds')
def cmp(exp,hist,rep,rows):
    H=dict(leaves(json.load(open(hist)))); R=dict(leaves(json.load(open(rep))))
    for k in sorted(set(H)|set(R)):
        h=H.get(k,'<absent>'); r=R.get(k,'<absent>')
        machine=any(m in k for m in MACHINE)
        if k not in R: cls='MISSING_IN_REPRODUCTION'
        elif k not in H: cls='NEW_IN_REPRODUCTION'
        elif h==r and type(h)==type(r): cls='EXACT'
        elif isinstance(h,(int,float)) and isinstance(r,(int,float)) and not isinstance(h,bool) and math.isclose(h,r,rel_tol=1e-12,abs_tol=1e-15):
            cls='NUMERIC_WITHIN_1e-12'
        elif machine: cls='EXPECTED_MACHINE_DEPENDENT'
        else: cls='MISMATCH'
        rows.append(dict(experiment=exp,field_path=k,historical_value=h,reproduced_value=r,comparison=cls,
            justification='timing/RSS/platform measured on a different machine; not a scientific quantity' if cls=='EXPECTED_MACHINE_DEPENDENT' else ''))
rows=[]
cmp('M1DQ-E::v1.9','src_v19/results_v19.json','run_v19/results_v19.json',rows)
cmp('M1DQ-E::v1.9 (rerun without PYTHONHASHSEED vs primary reproduction)','run_v19/results_v19.json','run_v19_rerun_nohashseed/results_v19.json',rows)
cmp('M1DQ-E::v2.0','src_v20/results_v20.json','run_v20/results_v20.json',rows)
cmp('M1DQ-E::v2.0 (test_roundtrip output vs primary reproduction)','run_v20/results_v20.json','logs/results_v20_written_by_test_roundtrip.json',rows)
with open(sys.argv[1],'w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
import collections
c=collections.Counter((r['experiment'],r['comparison']) for r in rows)
for k,v in sorted(c.items()): print(v,k)
for r in rows:
    if r['comparison'] in('MISMATCH','MISSING_IN_REPRODUCTION','NEW_IN_REPRODUCTION'): print('!!',r['experiment'],r['field_path'],r['historical_value'],r['reproduced_value'])
