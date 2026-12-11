# Check: CP_upper(k,n,a) <= t  <=>  p = P(Bin(n,t) <= k) <= a  (valid p-value for H0: risk >= t), per candidate.
import json, math
from decimal import Decimal, getcontext
getcontext().prec=60
def cdf(k,n,p):
    p=Decimal(p); q=1-p; return sum(Decimal(math.comb(n,j))*p**j*q**(n-j) for j in range(k+1))
A=Decimal('0.05')/40; t=Decimal('0.05')
c=json.load(open('logs/candidates_independent.json')); rows=[]
for x in c:
    pv=cdf(x['k'],x['n'],t) if x['n']>0 else Decimal(1)
    rows.append({**x,'binomial_p_value':float(pv),'p_le_alpha':pv<=A,'cp_le_target':x['u_ind']<=0.05})
agree=all(r['p_le_alpha']==r['cp_le_target'] for r in rows)
# min p-value attainable at each n (k=0): 0.95^n
minp=[{'n':r['n'],'min_attainable_p':float(Decimal('0.95')**r['n'])} for r in rows]
json.dump(rows,open('logs/candidates_with_pvalues.json','w'),indent=1)
print('decisions agree:',agree,'| min p-value over candidates:',min(r['binomial_p_value'] for r in rows),'| alpha_each:',float(A))
print('min attainable p at n=80 (k=0):',float(Decimal('0.95')**80),'> alpha_each' if Decimal('0.95')**80>A else '<=')
