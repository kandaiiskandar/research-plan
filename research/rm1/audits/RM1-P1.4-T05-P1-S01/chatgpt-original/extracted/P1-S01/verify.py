"""P1-S01 fresh analytical and correctness checks; no historical experiment code.
Run: python verify.py > execution.log. Output: results.json in script directory.
"""
import itertools, math, json, sys, platform, hashlib
from pathlib import Path
from fractions import Fraction as F
import numpy as np
import scipy
from scipy.stats import binom, beta
OUT=Path(__file__).resolve().parent
R={'environment':{'python':sys.version,'platform':platform.platform(),'numpy':np.__version__,'scipy':scipy.__version__},'scope':'Fresh checks, not historical experiment reproduction; rightmost-index ties; fixed common significance.'}
def cdf(k,n,e):
    if k<0:return F(0)
    if k>=n:return F(1)
    a,b=e.numerator,e.denominator
    return F(sum(math.comb(n,j)*a**j*(b-a)**(n-j) for j in range(k+1)),b**n)
def cp(k,n,a):return float(beta.ppf(1-a,k+1,n-k)) if n>0 and k<n else 1.
R['VP01']=[dict(n=n,k=k,alpha=.05,p=float(cdf(k,n,F(1,20))),upper=cp(k,n,.05)) for n,k in [(50,1),(100,2),(500,10),(150,2),(99,1),(90,1)]]
R['VP01'].append(dict(n=80,k=0,alpha=.00125,p=float(cdf(0,80,F(1,20))),upper=cp(0,80,.00125)))
R['VP02']={}
for J in [1,12,40,49,245,8]:
 a=F(1,20*J); mins=[]
 for k in range(4):
  n=max(1,k)
  while cdf(k,n,F(1,20))>a:n+=1
  assert cdf(k,n,F(1,20))<=a and (n==max(1,k) or cdf(k,n-1,F(1,20))>a)
  mins.append(n)
 R['VP02'][str(J)]=mins
assert list(R['VP02'].values())==[[59,93,124,153],[107,150,187,221],[131,176,215,251],[135,181,220,256],[166,215,257,295],[99,141,177,210]]
# Full reference for power: independent vectorised scan of the binomial CDF, not PPF adjustment.
def scipy_boundary(N,e,a):
 return np.array([-1]+[int(np.flatnonzero(binom.cdf(np.arange(n+1),n,e)<=a)[-1]) if binom.cdf(0,n,e)<=a else -1 for n in range(1,N+1)])
c=scipy_boundary(2000,.05,.00125)
R['VP03']=[dict(N=N,q=q,power=float(np.dot(binom.pmf(np.arange(N+1),N,q),binom.cdf(c[:N+1],np.arange(N+1),.01)))) for N in [100,200,400,800,1200,2000] for q in [1.,.5,.25]]
R['VP03_single']=.99**59
# VP04: distinct T02 and T04 examples; exact decimal fractions.
def methods(vals):
 p=dict(zip('ABCDEF',map(F,vals)));d=F(1,20);J=len(p)
 def fixed(order):
  out=[]
  for j in order:
   if p[j]>d:break
   out.append(j)
  return out
 holm=[]
 for i,j in enumerate(sorted(p,key=p.get)):
  if p[j]>d/(J-i):break
  holm.append(j)
 return dict(p={k:str(v) for k,v in p.items()},bonf=[j for j in p if p[j]<=d/J],holm=holm,fixed_ABCDEF=fixed('ABCDEF'),fixed_ABDECF=fixed('ABDECF'))
R['VP04']={'T02':methods(['.004','.018','.073','.011','.042','.120']),'T04':methods(['.004','.009','.073','.011','.042','.120']),'independent_unadjusted':1-.95**40,'independent_bonf':1-(1-.05/40)**40,'acyclic_graph_example':{'initial':{'A':.025,'B':.025,'C':0},'p':{'A':.012,'B':.018,'C':.04},'rejections':['A','B','C'],'C_after_transfers':.05}}
assert R['VP04']['T04']['holm']==['A','B','D']
assert R['VP04']['T02']['holm']==['A']
R['VP05']=[dict(n=n,k=k,p=float(cdf(k,n,F(1,20))),upper_individual=cp(k,n,.05),upper_bonf=cp(k,n,.05/3)) for n,k in [(99,1),(100,2),(180,2)]]
assert [x['p']<=.05 for x in R['VP05']]==[True,False,True]
assert [x['p']<=.05/3 for x in R['VP05']]==[False,False,True]
# Exact integer complete reference vs incremental boundary. Full scan through all k,
# using exact integer binomial masses (no floating cutoff).
def exact_boundary_full(n,e,a):
 u,v=e.numerator,e.denominator;den=v**n;term=(v-u)**n;s=0;last=-1
 for k in range(n+1):
  s+=term
  if s*a.denominator<=den*a.numerator:last=k
  if k<n:term=term*(n-k)*u//((k+1)*(v-u))
 return last
configs=[(F(1,20),F(1,20)),(F(1,20),F(1,800)),(F(1,10),F(1,20)),(F(1,5),F(1,100)),(F(1,2),F(3,10)),(F(1,20),F(1,160))]
lookup={};rows=[]
for e,a in configs:
 table=[-1];b=-1
 for n in range(1,501):
  if cdf(b+1,n,e)<=a:b+=1
  ref=exact_boundary_full(n,e,a)
  assert b==ref,(n,e,a,b,ref)
  table.append(b);rows.append([str(e),str(a),n,b,ref])
 lookup[e,a]=table
R['VP06']={'columns':['epsilon','allocation','n','incremental','complete_exact'],'rows':rows,'count':len(rows)}
# Oracle uses complete table; algorithms share numerical predicate, not statistical procedure.
# Full nesting: 0<=delta k<=delta n, including tied counts.
search=[]
def verify_search(n,k,e,a,label):
 n=list(map(int,n));k=list(map(int,k));assert all(0<=x<=y for x,y in zip(k,n));assert all(0<=k[i+1]-k[i]<=n[i+1]-n[i] for i in range(len(n)-1))
 b=lookup[e,a];qual=[ni>0 and ki<=b[ni] for ni,ki in zip(n,k)];passing=[j for j,q in enumerate(qual) if q];ref=passing[-1] if passing else None
 scan=next((j for j in reversed(range(len(n))) if n[j]>0 and k[j]<=b[n[j]]),None)
 ends=[j for j in range(len(n)) if j==len(n)-1 or k[j]!=k[j+1]]
 block=next((j for j in reversed(ends) if n[j]>0 and k[j]<=b[n[j]]),None)
 def env(l,r):
  if l>r or n[r]==0 or k[l]>b[n[r]]:return None
  if l==r:return l
  m=(l+r)//2;v=env(m+1,r);return v if v is not None else env(l,m)
 envelope=env(0,len(n)-1)
 assert ref==scan==block==envelope
 nonmono=bool(passing and not all(qual[passing[0]:passing[-1]+1]))
 search.append(dict(label=label,n=n,k=k,epsilon=str(e),allocation=str(a),oracle=ref,scan=scan,block=block,envelope=envelope,nonmonotonic=nonmono))
for bits in itertools.product([0,1],repeat=10):verify_search(range(11),[0]+list(itertools.accumulate(bits)),F(1,2),F(3,10),'exhaustive_length10')
rng=np.random.default_rng(71027)
for i in range(250):
 n=np.sort(rng.integers(0,301,60));rate=float(rng.choice([0,.005,.03,.1,.5]));k=np.r_[0,np.cumsum(rng.binomial(1,rate,300))][n];verify_search(n,k,F(1,20),F(1,160),'seeded_nested')
for n,k,a,label in [([0,99,100,150,180],[0,1,2,2,2],F(1,20),'pass_fail_pass'),([0,59,59,60],[0,0,0,1],F(1,20),'duplicate_boundary59'),([0,131,131,132],[0,0,0,1],F(1,800),'duplicate_boundary131'),([0,0],[0,0],F(1,20),'zero_only'),([70,95,110,150,180,200,230,260],[0,0,1,1,1,3,3,3],F(1,160),'T02_eight_candidates')]:verify_search(n,k,F(1,20),a,label)
R['VP07_08']={'cases':search,'summary':{'total':len(search),'selected':sum(x['oracle'] is not None for x in search),'null':sum(x['oracle'] is None for x in search),'nonmonotonic':sum(x['nonmonotonic'] for x in search)}}
R['T02_eight']=[float(cdf(k,n,F(1,20))) for n,k in [(70,0),(95,0),(110,1),(150,1),(180,1),(200,3),(230,3),(260,3)]]
assert search[-1]['oracle']==7
# VP09: actual histogram + prefix arrays, compared against independent per-row routing.
routing=[];inputs=[]
for i in range(100):
 ua,ub=rng.integers(0,7,(2,30));la,lb=rng.integers(0,2,(2,30));inputs.append([x.tolist() for x in [ua,ub,la,lb]])
 C=np.zeros((9,9),dtype=int);A=C.copy();B=C.copy()
 np.add.at(C,(ua+1,ub+1),1);np.add.at(A,(ua+1,ub+1),la);np.add.at(B,(ua+1,ub+1),lb)
 C,A,B=[x.cumsum(0).cumsum(1) for x in [C,A,B]]
 for x in range(-1,7):
  for y in range(-1,8):
   n=int(C[x+1,-1]+C[-1,y+1]-C[x+1,y+1]);k=int(A[x+1,-1]+B[-1,y+1]-B[x+1,y+1])
   direct=[int(aa) if u<=x else int(bb) if v<=y else None for u,v,aa,bb in zip(ua,ub,la,lb)]
   ref=(sum(z is not None for z in direct),sum(z or 0 for z in direct));assert (n,k)==ref
   routing.append([i,x,y,n,k,*ref])
R['VP09']={'inputs_ua_ub_la_lb':inputs,'columns':['instance','a','b','prefix_n','prefix_k','direct_n','direct_k'],'rows':routing,'count':len(routing)}
# VP10/11 source Algorithm 2, observed scores, largest feasible threshold; NULL abstains.
def lec(cal):
 return max((t for t in sorted(set(u for u,l in cal)) if sum((F(l)-F(1,5) for u,l in cal if u<=t),F(0))<=-1),default=None)
def lec_case(seq,prob):
 t=lec(seq[:5]);u,l=seq[5];accept=t is not None and u<=t;return dict(sequence=seq,threshold=t,probability=str(prob),accept=accept,error_and_accept=bool(accept and l))
def lec_sum(rows):
 q=sum((F(x['probability']) for x in rows if x['accept']),F(0));v=sum((F(x['probability']) for x in rows if x['error_and_accept']),F(0));return dict(q=str(q),v=str(v),risk=str(v/q),expected_test_linear_loss=str(v-q*F(1,5)),cases=rows)
R['VP10']=lec_sum([lec_case(s,F(1,720)) for s in itertools.permutations([(i,int(i==0)) for i in range(6)])])
R['VP11']=lec_sum([lec_case(s,math.prod(F(3,10) if l else F(7,10) for u,l in s)) for s in itertools.product([(0,1),(1,0)],repeat=6)])
assert R['VP10']['risk']=='1' and R['VP11']['risk']=='3/10'
# Input source fingerprints; no source redistribution.
R['source_sha256']={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in OUT.parent.glob('*.pdf') if p.name.startswith(('LEC-','Fixed-Sequence'))}
(OUT/'results.json').write_text(json.dumps(R,indent=2)+'\n')
print('Environment:',R['environment'])
for key in ['VP01','VP02','VP03','VP03_single','VP04','VP05','T02_eight']:print(key,json.dumps(R[key]))
print('VP06 exact boundary comparisons:',len(rows))
print('VP07/08:',R['VP07_08']['summary'])
print('VP09 actual prefix vs direct comparisons:',len(routing))
for key in ['VP10','VP11']:print(key,{k:v for k,v in R[key].items() if k!='cases'},'enumerated',len(R[key]['cases']))
print('ALL ASSERTIONS PASSED')
