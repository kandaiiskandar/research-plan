"""T04 supplementary audit harness (NEWLY INSTRUMENTED EXECUTION, not historical output).

Imports the UNMODIFIED v1.3 modules from a copy of the bundle and calls their own functions
(data, public_arrays, eval_margin, cp_up, best_from_calibration) to emit candidate-level
quantities the historical implementation computes internally but does not save.
It does not change thresholds, sample sizes, candidate families or any source file.
Writes: candidates.csv (calibration, all candidates), selection_check.json,
        diagnostics.json (Task F descriptive quantities), e2_construction_check.json.
Usage: python candidate_harness.py <bundle_copy_dir> <out_dir>
"""
import sys, json, csv, hashlib
from pathlib import Path
src=Path(sys.argv[1]).resolve(); out=Path(sys.argv[2]).resolve(); out.mkdir(parents=True,exist_ok=True)
sys.path.insert(0,str(src))
before={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in src.glob('*.py')}
import numpy as np
import evaluate_v13 as v, evaluate_v10 as core, evaluate_v11 as envsrc, m1dq_generator_v04 as gen

N_CAL,N_VER,N_TEST=500,1000,400
rows=[]; sel={}; diag={}
for env in v.ENVS:
    cal=v.data('calibration',N_CAL,env); ver=v.data('selection',N_VER,env); test=v.data('evaluation',N_TEST,env)
    D=diag[env]={}
    for split,rr in (('calibration',cal),('verification',ver),('test',test)):
        lab=np.array([[r['oracle'][a] for a in ('A1','A2','A3')] for r,_,_ in rr])
        D[split]={'n':len(rr),'per_action_unsafe_rate':dict(zip(('A1','A2','A3'),lab.mean(0).round(6).tolist())),
                  'any_plan_safe_fraction':float((~lab).any(1).mean()),'all_plans_unsafe_fraction':float(lab.all(1).mean()),
                  'capacity_mean':float(np.mean([r['capacity'] for r,_,_ in rr]))}
    for p in v.POLICIES:
        if p in ('boundary_50','uncertainty_50'):
            mode='proximity' if p=='boundary_50' else 'uncertainty'
            cutoff=float(np.quantile([core.public_policy_score(r,mode) for r,_,_ in cal],.5))
        else: cutoff=None
        ca=v.public_arrays(cal,p,cutoff); va=v.public_arrays(ver,p,cutoff)
        reject_options=[None]
        if p=='selective_reject': reject_options=[float(z) for z in np.quantile(ca['sig'],[.2,.4,.6,.8,.95])]
        nc=len(v.MARGINS)*len(reject_options)
        for m in v.MARGINS:
            for rej in reject_options:
                met=v.eval_margin(ca,float(m),rej)
                rows.append(dict(environment=env,policy=p,margin=float(m),reject_sigma='' if rej is None else rej,
                    family_size=nc,alpha_per_candidate=v.ALPHA/nc,acquisition_cutoff='' if cutoff is None else cutoff,
                    cal_n_episodes=N_CAL,cal_admitted=met['admitted'],cal_violations=met['violations'],cal_coverage=met['coverage'],
                    cal_requests=ca['requests'],cal_late=int(ca['late'].sum()),
                    cp_upper_adjusted_original_fn=v.cp_up(met['violations'],met['admitted'],v.ALPHA/nc)))
        pars,fit=v.best_from_calibration(ca,p)
        s=sel[f'{env}|{p}']={'acquisition_cutoff':cutoff,'family_size':nc,'fit':fit,'selected':pars,
            'calibration_request_rate':float(ca['acq'].mean()),'verification_request_rate':float(va['acq'].mean()),
            'calibration_late':int(ca['late'].sum()),'verification_late':int(va['late'].sum())}
        if pars is not None:
            ve=v.eval_margin(va,pars[0],pars[1]); s['verification']=ve
        # score-label association on calibration (descriptive, Task F): first-admissible-plan slack vs its label at margin 0
        slack=ca['cap'][:,None]-ca['scores']
        s['cal_mean_min_slack']=float(slack.max(1).mean())
        # per-action: rank association between score and unsafe label (AUC of score predicting unsafe)
        auc={}
        for j,a in enumerate(('A1','A2','A3')):
            x=ca['scores'][:,j]-ca['cap']; y=ca['bad'][:,j]
            pos=x[y]; neg=x[~y]
            if len(pos) and len(neg):
                r=np.argsort(np.argsort(np.concatenate([neg,pos])))+1
                auc[a]=float((r[len(neg):].sum()-len(pos)*(len(pos)+1)/2)/(len(pos)*len(neg)))
            else: auc[a]=None
        s['cal_auc_score_minus_capacity_vs_unsafe']=auc
# E2 construction check: are E2 primary observations computed from E2 loads or inherited M1c loads?
chk=[]
for i in range(20):
    fault,scen=core.unit_stream('calibration',i)
    m=envsrc.episode_for_environment('calibration',i,fault,'M1c'); e=envsrc.episode_for_environment('calibration',i,fault,'E2_cumulative')
    om=gen.observation(m,9); oe=gen.observation(e,9)
    age=oe['reported_age_steps']+(e.f2_delta if e.fault=='F2' else 0); idx=9+5-age
    expect_e2=None if oe['value'] is None or fault in('F5',) else e.loads[idx]+e.bias+e.sigma_reported[9]*(e.severity if fault=='F1' else 1.)*e.primary_base_noise[idx]
    chk.append(dict(i=i,fault=fault,obs_M1c=om['value'],obs_E2=oe['value'],obs_E2_recomputed_from_E2_loads=expect_e2,
        same_noise_stream=m.primary_base_noise==e.primary_base_noise,capacity_M1c=m.capacity,capacity_E2=e.capacity,
        public_capacity_E2=gen.policy_input(e,9,'I1')['capacity'],public_params_E2=gen.policy_input(e,9,'I1')['public_parameters']))
after={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in src.glob('*.py')}
assert before==after, 'source changed'
with open(out/'candidates.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
(out/'selection_check.json').write_text(json.dumps(sel,indent=2,default=float))
(out/'diagnostics.json').write_text(json.dumps(diag,indent=2))
(out/'e2_construction_check.json').write_text(json.dumps(chk,indent=2))
print('candidates',len(rows),'source unchanged',before==after)
