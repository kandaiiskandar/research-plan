"""T04 independent statistical recomputation (Claude, 2026-12-06).

Inputs: results/instrumented/candidates.csv and selection_check.json (supplementary harness output, which
calls the unmodified v1.3 functions), and the historical results_v13.json. Does not import v1.3 code.
Independent methods:
  - exact binomial lower-tail p-value P(Bin(n, 0.05) <= k) in rational arithmetic (fractions.Fraction);
  - one-sided Clopper-Pearson upper bound by bisection on scipy.stats.binom.cdf (not beta.ppf);
  - Bonferroni rule p <= 0.05 / family_size, compared with the original rule U_adj <= 0.05;
  - selection rule re-applied (max calibration coverage, ties -> larger margin);
  - verification bound at 0.05/12 recomputed from saved counts.
Executed in a Claude Science Python kernel (runs run_wfk2kmdrkrrvwgpps80d0z4c7x, run_pkb9nja1jfvdq92badtmz57efc,
run_dqpx62st8n1qeetc5cc3eyzdye [failed at the last line on a variable-name clash; tables written], run_1nqvrqvey0gkfgke6a4cgzgp5h).
Usage: python independent_stats_t04.py <instrumented_dir> <historical_results_v13.json> <out_dir>
"""
import sys, os, json, math
from fractions import Fraction
import numpy as np, pandas as pd
from scipy.stats import binom

base, hist_path, outdir = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(outdir, exist_ok=True)
cand = pd.read_csv(os.path.join(base, 'candidates.csv'))
sel = json.load(open(os.path.join(base, 'selection_check.json')))
hist = json.load(open(hist_path))
TARGET = 0.05; FAM = 0.05

def p_exact(k, n, t=Fraction(1, 20)):
    if n == 0: return 1.0
    return float(sum(Fraction(math.comb(n, i)) * t**i * (1 - t)**(n - i) for i in range(k + 1)))

def cp_bisect(k, n, a):
    if n == 0 or k == n: return 1.0
    lo, hi = 0.0, 1.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if binom.cdf(k, n, mid) > a: lo = mid
        else: hi = mid
    return hi

def nmin(k, a):
    n = k + 1
    while p_exact(k, n) > a: n += 1
    return n

def kmax(n, a):
    k = -1
    while k + 1 <= n and p_exact(k + 1, n) <= a: k += 1
    return k

cand['alpha_each'] = FAM / cand['family_size']
cand['p_value_exact'] = [p_exact(int(k), int(n)) for k, n in zip(cand.cal_violations, cand.cal_admitted)]
cand['cp_upper_adjusted_bisection'] = [cp_bisect(int(k), int(n), a) for k, n, a in zip(cand.cal_violations, cand.cal_admitted, cand.alpha_each)]
cand['cp_upper_unadjusted_alpha05'] = [cp_bisect(int(k), int(n), 0.05) for k, n in zip(cand.cal_violations, cand.cal_admitted)]
cand['cp_abs_diff_vs_original_fn'] = (cand.cp_upper_adjusted_bisection - cand.cp_upper_adjusted_original_fn).abs()
cand['certified_by_original_rule'] = (cand.cal_admitted > 0) & (cand.cp_upper_adjusted_original_fn <= TARGET)
cand['certified_by_pvalue_rule'] = (cand.cal_admitted > 0) & (cand.p_value_exact <= cand.alpha_each)
cand['pass_unadjusted_alpha05'] = (cand.cal_admitted > 0) & (cand.p_value_exact <= 0.05)
cand['cal_empirical_conditional_risk'] = np.where(cand.cal_admitted > 0, cand.cal_violations / cand.cal_admitted.where(cand.cal_admitted > 0, 1), np.nan)
cand['k_max_certifiable_adjusted'] = [kmax(int(n), a) if n > 0 else -1 for n, a in zip(cand.cal_admitted, cand.alpha_each)]

def cause(r):
    if r.cal_admitted == 0: return 'ZERO_ELIGIBILITY'
    if r.certified_by_pvalue_rule: return 'CERTIFIED'
    if r.k_max_certifiable_adjusted < 0: return 'SAMPLE_SIZE_INFEASIBLE (n below zero-event minimum)'
    return 'INSUFFICIENT_EVIDENCE (k exceeds certifiable maximum for n)'
cand['calibration_outcome'] = cand.apply(cause, axis=1)

nmin0 = {nc: nmin(0, FAM / nc) for nc in (49, 245)}
nmin_tab = {lbl: [nmin(k, a) for k in range(4)] for lbl, a in [('0.05', 0.05), ('0.05/12', 0.05 / 12), ('0.05/49', 0.05 / 49), ('0.05/245', 0.05 / 245)]}

out = []
for key, s in sel.items():
    env, pol = key.split('|'); c = cand[(cand.environment == env) & (cand.policy == pol)]
    cert = c[c.certified_by_pvalue_rule]; hp = hist['environments'][env]['policies'][pol]
    rec = dict(environment=env, policy=pol, family_size=int(c.family_size.iloc[0]), alpha_each=float(c.alpha_each.iloc[0]),
               n_certified_candidates=len(cert), acquisition_cutoff=s['acquisition_cutoff'],
               calibration_request_rate=s['calibration_request_rate'], verification_request_rate=s['verification_request_rate'])
    if len(cert):
        w = cert.sort_values(['cal_coverage', 'margin'], ascending=False).iloc[0]
        rec.update(sel_margin_independent=float(w.margin), sel_reject=w.reject_sigma,
                   sel_matches_historical=bool(hp['verification'] is not None and abs(hp['verification']['margin'] - w.margin) < 1e-12),
                   cal_n=int(w.cal_admitted), cal_k=int(w.cal_violations), cal_risk=w.cal_violations / w.cal_admitted,
                   cal_coverage=float(w.cal_coverage), cal_p=float(w.p_value_exact), cal_U_adj=float(w.cp_upper_adjusted_bisection),
                   cal_U_hist=hp['fit']['calibration_upper_simultaneous'])
        v = s['verification']; a12 = 0.05 / 12
        rec.update(ver_n=v['admitted'], ver_k=v['violations'], ver_risk=v['violations'] / v['admitted'], ver_coverage=v['coverage'],
                   ver_p=p_exact(v['violations'], v['admitted']), ver_U_adj12=cp_bisect(v['violations'], v['admitted'], a12),
                   ver_U_hist=hp['verification']['upper_simultaneous'], ver_U_unadj=cp_bisect(v['violations'], v['admitted'], 0.05),
                   ver_pass_independent=bool(cp_bisect(v['violations'], v['admitted'], a12) <= 0.05), ver_pass_hist=hp['verification']['passes_5pct'])
    else:
        rec.update(sel_matches_historical=hp['verification'] is None)
        b = c.sort_values('p_value_exact').iloc[0]
        rec.update(best_margin=float(b.margin), best_reject=b.reject_sigma, best_n=int(b.cal_admitted), best_k=int(b.cal_violations),
                   best_p=float(b.p_value_exact), best_U_adj=float(b.cp_upper_adjusted_bisection), best_U_unadj=float(b.cp_upper_unadjusted_alpha05),
                   best_kmax_adj=int(b.k_max_certifiable_adjusted), n_cand_n_ge_zero_event_min=int((c.k_max_certifiable_adjusted >= 0).sum()),
                   outcome_counts=c.calibration_outcome.value_counts().to_dict())
    out.append(rec)
summ = pd.DataFrame(out)

mono = []
for (e, p, rj), g in cand.groupby(['environment', 'policy', 'reject_sigma'], dropna=False):
    g = g.sort_values('margin'); r = g.cal_empirical_conditional_risk.dropna()
    mono.append(dict(env=e, pol=p, rej=rj, n_nonincreasing=bool((g.cal_admitted.diff().dropna() <= 0).all()),
                     risk_monotone_nonincreasing=bool((r.diff().dropna() <= 1e-12).all())))
mono_df = pd.DataFrame(mono)

rows = []
for (e, p), g in cand[cand.reject_sigma.isna()].groupby(['environment', 'policy']):
    for mg in (-0.1, 0.0, 0.1, 0.2):
        r = g.loc[(g.margin - mg).abs() < 1e-9].iloc[0]
        rows.append(dict(environment=e, policy=p, margin=mg, cal_admitted=int(r.cal_admitted), cal_coverage=r.cal_coverage,
                         cal_violations=int(r.cal_violations), cal_risk=r.cal_empirical_conditional_risk, p=r.p_value_exact, U_adj=r.cp_upper_adjusted_bisection))
fixed = pd.DataFrame(rows)

cols = ['environment', 'policy', 'margin', 'reject_sigma', 'family_size', 'alpha_each', 'acquisition_cutoff', 'cal_n_episodes', 'cal_admitted', 'cal_violations',
        'cal_coverage', 'cal_empirical_conditional_risk', 'p_value_exact', 'cp_upper_adjusted_original_fn', 'cp_upper_adjusted_bisection', 'cp_abs_diff_vs_original_fn',
        'cp_upper_unadjusted_alpha05', 'k_max_certifiable_adjusted', 'certified_by_original_rule', 'certified_by_pvalue_rule', 'pass_unadjusted_alpha05', 'calibration_outcome']
cand[cols].to_csv(os.path.join(outdir, 'candidate_level_independent.csv'), index=False)
summ.to_csv(os.path.join(outdir, 'policy_level_certification_summary.csv'), index=False)
fixed.to_csv(os.path.join(outdir, 'environment_fixed_margin_contrast.csv'), index=False)
json.dump(dict(zero_event_min_n={'49': nmin0[49], '245': nmin0[245]}, min_n_by_k=nmin_tab,
               max_cp_diff_vs_original=float(cand.cp_abs_diff_vs_original_fn.max()),
               rule_disagreements=int((cand.certified_by_original_rule != cand.certified_by_pvalue_rule).sum()),
               eligible_n_nonincreasing_in_margin_all_series=bool(mono_df.n_nonincreasing.all()),
               empirical_risk_monotone_series=int(mono_df.risk_monotone_nonincreasing.sum()), series=len(mono_df),
               outcome_counts=cand.groupby(['environment', 'calibration_outcome']).size().unstack(fill_value=0).to_dict(orient='index')),
          open(os.path.join(outdir, 'independent_summary.json'), 'w'), indent=2)
