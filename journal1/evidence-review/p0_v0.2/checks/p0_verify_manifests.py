import re,hashlib,os,sys
pk=sys.argv[1:]
for spec in pk:
    d,f=spec.split(':')
    ok=bad=miss=0; issues=[]
    for line in open(os.path.join(d,f),encoding='utf-8'):
        m=re.match(r'^([0-9a-f]{64})\s+(.+?)\s*(\[.*\])?\s*$',line.strip())
        if not m: continue
        h,p=m.group(1),m.group(2).strip()
        cands=[p, os.path.join(d,p), os.path.join('research_audits',p)]
        fp=next((c for c in cands if os.path.isfile(c)),None)
        if not fp: miss+=1; issues.append('MISSING '+p); continue
        a=hashlib.sha256(open(fp,'rb').read()).hexdigest()
        if a==h: ok+=1
        else: bad+=1; issues.append('MISMATCH '+p)
    print(f"{d}/{f}: ok={ok} mismatch={bad} missing={miss}")
    for i in issues[:8]: print('   ',i)
