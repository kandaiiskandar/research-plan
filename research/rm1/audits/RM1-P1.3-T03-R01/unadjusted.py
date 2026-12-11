# R01: unadjusted exact binomial tests from SAVED T03 counts only (no experiment code imported).
import json, math, csv, sys
from decimal import Decimal, getcontext
getcontext().prec=60
SRC=sys.argv[1]; OUT=sys.argv[2]
def cdf(k,n,p):
    p=Decimal(p); q=1-p
    return sum(Decimal(math.comb(n,j))*p**j*q**(n-j) for j in range(k+1))
def cp_upper(k,n,a):
    if n==0 or k==n: return Decimal(1)
    lo,hi=Decimal(0),Decimal(1)
    for _ in range(200):
        mid=(lo+hi)/2
        if cdf(k,n,mid)>a: lo=mid
        else: hi=mid
    return (lo+hi)/2
T=Decimal('0.05'); A_ADJ=T/40; A_UN=Decimal('0.05')
c=json.load(open(SRC)); rows=[]
for x in c:
    n,k=x['n'],x['k']
    p=cdf(k,n,T) if n>0 else Decimal(1)
    u_un=cp_upper(k,n,A_UN); u_adj=cp_upper(k,n,A_ADJ)
    u0_un=1-A_UN**(Decimal(1)/n) if n>0 else Decimal(1)
    rows.append({'environment':x['env'],'method':x['method'],'offset':x['offset'],'margin':round(x['margin'],6),
      'eligible_sequences_n':n,'violating_sequences_k':k,'empirical_sequence_risk':float(Decimal(k)/n) if n else '',
      'empirical_at_or_below_target':(Decimal(k)/n<=T) if n else '',
      'exact_binomial_p_value':float(p),'pass_unadjusted_alpha_0.05':p<=A_UN,'pass_adjusted_alpha_0.00125':p<=A_ADJ,
      'cp_upper_unadjusted_95':float(u_un),'cp_upper_adjusted_0.00125':float(u_adj),
      'cp_upper_adjusted_matches_T03':abs(float(u_adj)-x['u_ind'])<1e-12,
      'zero_event_bound_unadjusted_at_n':float(u0_un),'zero_event_feasible_unadjusted':u0_un<=T,
      'zero_event_feasible_adjusted':(1-A_ADJ**(Decimal(1)/n))<=T if n else False,
      'max_k_passing_unadjusted':max([kk for kk in range(n+1) if cdf(kk,n,T)<=A_UN],default=-1),
      'source':'T03 results/independent-checks/candidates_independent.json (n,k only)'})
with open(OUT,'w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
best=min(rows,key=lambda r:r['exact_binomial_p_value'])
print('candidates',len(rows))
print('pass unadjusted',sum(r['pass_unadjusted_alpha_0.05'] for r in rows),'| pass adjusted',sum(r['pass_adjusted_alpha_0.00125'] for r in rows))
print('emp<=5%',sum(r['empirical_at_or_below_target'] is True for r in rows),'emp>5%',sum(r['empirical_at_or_below_target'] is False for r in rows))
print('min p',best['exact_binomial_p_value'],best['environment'],best['method'],best['offset'],best['eligible_sequences_n'],best['violating_sequences_k'],best['empirical_sequence_risk'],best['cp_upper_unadjusted_95'])
print('adjusted bounds match T03:',all(r['cp_upper_adjusted_matches_T03'] for r in rows))
print('zero-event feasible unadjusted:',sum(r['zero_event_feasible_unadjusted'] for r in rows),'of',len(rows),'| n range of infeasible:',[r['eligible_sequences_n'] for r in rows if not r['zero_event_feasible_unadjusted']])
print('min n zero-event at 0.05:',next(n for n in range(1,500) if 1-A_UN**(Decimal(1)/n)<=T))
print('candidates whose max_k_passing_unadjusted>=0 (k=0 would pass):',sum(r['max_k_passing_unadjusted']>=0 for r in rows),'| any with max_k>=1:',sum(r['max_k_passing_unadjusted']>=1 for r in rows))
print('cross-check equivalence p<=a <=> U<=t (unadjusted):',all((r['exact_binomial_p_value']<=0.05)==(r['cp_upper_unadjusted_95']<=0.05) for r in rows))
