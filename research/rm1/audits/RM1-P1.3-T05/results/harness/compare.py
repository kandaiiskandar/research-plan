# Harness: leaf-by-leaf comparison of historical vs reproduced v1.6 JSON. Read-only on both inputs.
import json, csv, math, sys, collections
def leaves(o,p=''):
    if isinstance(o,dict):
        if not o: yield p,o
        for k,v in o.items(): yield from leaves(v,f'{p}/{k}')
    elif isinstance(o,list):
        if not o: yield p,o
        for i,v in enumerate(o): yield from leaves(v,f'{p}[{i}]')
    else: yield p,o
MACHINE=('/elapsed_seconds',)
def classify(k,h,r):
    machine=any(k.endswith(m) for m in MACHINE)
    if r=='<absent>': return 'MISSING_IN_REPRODUCTION'
    if h=='<absent>': return 'NEW_IN_REPRODUCTION'
    if h==r and type(h)==type(r): return 'EXACT'
    if machine: return 'EXPECTED_MACHINE_DEPENDENT'
    if isinstance(h,(int,float)) and isinstance(r,(int,float)) and not isinstance(h,bool) and not isinstance(r,bool):
        if math.isclose(h,r,rel_tol=1e-12,abs_tol=1e-15): return 'NUMERIC_WITHIN_1e-12'
    return 'UNEXPLAINED_MISMATCH'
def cmp(exp,hist,rep,rows):
    H=dict(leaves(json.load(open(hist)))); R=dict(leaves(json.load(open(rep))))
    for k in sorted(set(H)|set(R)):
        h=H.get(k,'<absent>'); r=R.get(k,'<absent>'); c=classify(k,h,r)
        rows.append(dict(experiment=exp,field_path=k,historical_value=json.dumps(h),reproduced_value=json.dumps(r),comparison=c,
            justification='wall-clock time measured on a different machine; not a scientific quantity' if c=='EXPECTED_MACHINE_DEPENDENT' else ''))
def cmp_text(exp,hist,rep,rows):
    H=open(hist).read().splitlines(); R=open(rep).read().splitlines()
    for i in range(max(len(H),len(R))):
        h=H[i] if i<len(H) else '<absent>'; r=R[i] if i<len(R) else '<absent>'
        rows.append(dict(experiment=exp,field_path=f'line[{i+1}]',historical_value=h,reproduced_value=r,
            comparison='EXACT' if h==r else ('MISSING_IN_REPRODUCTION' if r=='<absent>' else 'NEW_IN_REPRODUCTION' if h=='<absent>' else 'UNEXPLAINED_MISMATCH'),justification=''))
T='/home/claude/t05/'
rows=[]
cmp('M1DQ-E::v1.6 results_v16.json (historical vs reproduction)',T+'orig_v16/results_v16.json',T+'run_v16/results_v16.json',rows)
cmp('M1DQ-E::v1.6 results_v16.json (reproduction vs rerun without PYTHONHASHSEED)',T+'run_v16/results_v16.json',T+'run_v16_rerun_nohashseed/results_v16.json',rows)
cmp_text('M1DQ-E::v1.6 run.log (historical) vs reproduced stdout',T+'orig_v16/run.log',T+'logs/02_evaluate_v16.stdout',rows)
with open(sys.argv[1],'w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
c=collections.Counter((r['experiment'],r['comparison']) for r in rows)
for k,v in sorted(c.items()): print(v,k)
for r in rows:
    if r['comparison'] not in('EXACT',): print('!!',r['experiment'][:40],r['field_path'],r['historical_value'][:60],r['reproduced_value'][:60])
