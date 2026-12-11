# Independent verification (no scipy): exact binomial tails with Python Fractions/Decimal.
import json, math, csv, sys
from decimal import Decimal, getcontext
getcontext().prec=60
def cdf(k,n,p):  # P(Bin(n,p)<=k), exact rational evaluation in Decimal
    p=Decimal(p); q=1-p
    return sum(Decimal(math.comb(n,j))*p**j*q**(n-j) for j in range(k+1))
def cp_upper(k,n,alpha):
    if n==0 or k==n: return Decimal(1)
    lo,hi=Decimal(0),Decimal(1); a=Decimal(alpha)
    for _ in range(200):   # bisection: upper bound u solves P(Bin(n,u)<=k)=alpha
        mid=(lo+hi)/2
        if cdf(k,n,mid)>a: lo=mid
        else: hi=mid
    return (lo+hi)/2
def zero_closed(n,alpha): return 1-Decimal(alpha)**(Decimal(1)/Decimal(n))
out={}
A=Decimal('0.05')/40
# 1. zero-event bound at n=80
z80=zero_closed(80,A); out['zero_event_upper_n80_alpha_0.00125_closed_form']=str(z80)
out['zero_event_upper_n80_alpha_0.00125_bisection']=str(cp_upper(0,80,A))
# 2. minimum n (closed form + brute force)
ratio=Decimal(A).ln()/Decimal('0.95').ln(); out['ln(alpha)/ln(0.95)']=str(ratio)
nmin=next(n for n in range(1,1000) if zero_closed(n,A)<=Decimal('0.05'))
out['min_n_bruteforce']=nmin; out['U0(130)']=str(zero_closed(130,A)); out['U0(131)']=str(zero_closed(131,A))
fam={'single_prespecified_check':Decimal('0.05'),'two_primary_checks_bonferroni':Decimal('0.025'),'eight_final_checks_bonferroni':Decimal('0.05')/8,'forty_calibration_candidates_bonferroni':Decimal('0.05')/40}
out['min_n_by_family']={k:next(n for n in range(1,2000) if zero_closed(n,a)<=Decimal('0.05')) for k,a in fam.items()}
out['U0_n80_by_family']={k:str(zero_closed(80,a)) for k,a in fam.items()}
# 3. power: kmax = max k with CP upper<=0.05  <=>  P(Bin(n,0.05)<=k) <= alpha ; pass prob = P(Bin(n,p)<=kmax)
hist=json.load(open('src_v20/results_v20.json'))['sample_size_calculations']
prow=[]
for name,a in fam.items():
    for cell in hist[name]['power']:
        n,p=cell['n'],cell['p_true']
        kmax=-1
        for k in range(n+1):
            if cdf(k,n,Decimal('0.05'))<=a: kmax=k
            else: break
        pp=float(cdf(kmax,n,Decimal(str(p)))) if kmax>=0 else 0.0
        prow.append(dict(family=name,n=n,p_true=p,kmax_independent=kmax,kmax_historical=cell['max_failures_for_pass'],
            pass_prob_independent=pp,pass_prob_historical=cell['pass_probability'],
            kmax_match=kmax==cell['max_failures_for_pass'],abs_diff=abs(pp-cell['pass_probability'])))
out['power_cells']=len(prow); out['power_kmax_all_match']=all(r['kmax_match'] for r in prow)
out['power_max_abs_diff']=max(r['abs_diff'] for r in prow)
json.dump(prow,open('logs/power_independent.json','w'),indent=1)
# 4. candidate-level recomputation from REPRODUCED v1.9 results
rep=json.load(open('run_v19/results_v19.json'))
cands=[]
for env,e in rep['environments'].items():
    for m,items in e['calibration_candidates'].items():
        for it in items:
            n,k=it['eligible_sequences'],it['unsafe_sequences']
            u=cp_upper(k,n,A); u0=zero_closed(n,A) if n>0 else Decimal(1)
            cands.append(dict(env=env,method=m,offset=it['offset'],margin=it['margin'],n=n,k=k,u_ind=float(u),u_hist_code=it['sequence_upper'],u0=float(u0),
                admissions=it['admissions'],unsafe_adm=it['unsafe_admissions'],coverage=it['coverage'],seqrisk=it['sequence_risk'],decrisk=it['per_admitted_decision_risk'],passed=it['eligible_for_5pct']))
out['candidates']=len(cands); out['candidate_upper_max_abs_diff_vs_code']=max(abs(c['u_ind']-c['u_hist_code']) for c in cands)
out['candidate_eligible_n_range']=[min(c['n'] for c in cands),max(c['n'] for c in cands)]
out['candidates_passing']=sum(c['passed'] for c in cands)
json.dump(cands,open('logs/candidates_independent.json','w'),indent=1)
json.dump(out,open('logs/independent_stats.json','w'),indent=1,default=str)
print(json.dumps(out,indent=1,default=str))
