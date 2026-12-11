from pathlib import Path
from collections import Counter
import json
p=Path(__file__).resolve().parent
s=json.loads((p/'mapping_snapshot.json').read_text());r={}
ids=s['T02']['ids'].split();r['T02']={pre:sum(x.startswith(pre) for x in ids) for pre in ['MF','MA','MR','SV']};assert r['T02']=={'MF':18,'MA':12,'MR':16,'SV':10} and len(ids)==len(set(ids))
for t,c in [('T03',25),('T04',30)]:
 src=s[t]['source'].split();m=s[t]['mapping'];flat=' '.join(m).split();r[t]={'source':len(src),'controls':len(m),'mapped':len(flat),'missing':sorted(set(src)-set(flat)),'unknown':sorted(set(flat)-set(src)),'duplicates':[k for k,v in Counter(flat).items() if v>1]};assert len(m)==c and len(src)==len(set(src)) and Counter(src)==Counter(flat)
(p/'mapping_results.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r,indent=2));print('All identifier assertions passed; semantic equivalence not tested.')
