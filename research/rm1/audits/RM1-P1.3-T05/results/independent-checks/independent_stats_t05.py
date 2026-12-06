"""T05 independent statistical recomputation (Claude, 2026-12-06). Does not import any M1d-Q code.

B* of Geifman & El-Yaniv (2017) Lemma 3.1, eq. (4), is solved by bisection on the exact binomial CDF
(independent of scipy beta.ppf, which the historical code uses). Inputs: the historical results files
(results_v16.json; results_v14.json and results_v15.json read statically) and the supplementary harness
outputs in results/instrumented/ (newly instrumented). Outputs: the tables in this folder and the
search-trace deliverable. Executed in Claude Science Python kernels (runs run_4hh20t9yyv9azmnfv77m9cjmyz,
run_ner6mxvbaerf93f88mst55j348, run_0k2nv821n0wfpfjp75ebvdk2r9); this script consolidates them.
Usage: python independent_stats_t05.py <t05_root> <out_dir> <trace_out_csv>
"""
import sys, os, json, math, itertools
import numpy as np, pandas as pd
from scipy.stats import binom, beta

B, OUT, TRACE = sys.argv[1].rstrip('/') + '/', sys.argv[2].rstrip('/') + '/', sys.argv[3]
os.makedirs(OUT, exist_ok=True)
hist = json.load(open(B + 'orig_v16/results_v16.json'))
TARGET = 0.05; DELTA = 0.05 / 4

def Bstar(k, n, d):
    """Lemma 3.1 eq. (4): solve sum_{j=0}^{k} C(n,j) b^j (1-b)^(n-j) = d for b by bisection."""
    if n == 0 or k == n: return 1.0
    lo, hi = 0.0, 1.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if binom.cdf(k, n, mid) > d: lo = mid
        else: hi = mid
    return hi

# 1. v1.6 search trace (historical saved trace) with reconstructed interval and independent bounds
rows = []
for env, E in hist['environments'].items():
    for mode, P in E['published_method'].items():
        s = P['SGR_original_pseudocode']; m = 650; k = s['steps']; zmin, zmax = 1, m
        for v in s['visited']:
            z_expected = int(math.floor((zmin + zmax) / 2)); U = Bstar(v['k'], v['n'], DELTA / k)
            rows.append(dict(environment=env, policy_or_evidence_regime=mode, source='HISTORICAL (results_v16.json visited) + independent recomputation',
                iteration=v['iter'], z_min_before=zmin, z_max_before=zmax, midpoint_index_1based=v['index_1based'],
                midpoint_matches_floor_rule=(z_expected == v['index_1based']), threshold=v['threshold'],
                threshold_is_minus1e100_block=(v['threshold'] < -1e99), eligible_n=v['n'], violations_k=v['k'],
                empirical_conditional_risk=(v['k'] / v['n'] if v['n'] else None), confidence_allocation=DELTA / k,
                upper_historical=v['upper'], upper_independent_Bstar=U, abs_diff=abs(U - v['upper']),
                pass_historical=v['pass'], pass_independent=(v['n'] > 0) and (U < TARGET),
                update=('z_max=z' if v['pass'] else 'z_min=z'), candidate_returned=(v['iter'] == k)))
            if v['pass']: zmax = v['index_1based']
            else: zmin = v['index_1based']
        rows[-1]['final_deployed'] = 'theta=%s (%s)' % (s['deployed_theta'], 'final iterate passes' if s['raw_final_pass'] else 'zero-coverage fallback; final iterate fails')
tr = pd.DataFrame(rows)

# 2. Threshold enumeration (diagnostic) at v1.6's own per-test level delta/9
en = pd.read_csv(B + 'results/instrumented/threshold_enumeration.csv')
en['U_indep'] = [Bstar(int(k), int(n), DELTA / 9) for k, n in zip(en.cal_violations, en.cal_admitted)]
en['abs_diff'] = (en.U_indep - en.cp_upper_delta_over_k_original_fn).abs()
en['passes_strict_at_delta_over_9'] = (en.cal_admitted > 0) & (en.U_indep < TARGET)
nmin0 = next(n for n in range(1, 2000) if Bstar(0, n, DELTA / 9) < TARGET)
diag = []
for (e, mo), g in en.groupby(['environment', 'mode']):
    pas = g[g.passes_strict_at_delta_over_9]; best = g.loc[g.U_indep.idxmin()]
    diag.append(dict(environment=e, mode=mo, n_thresholds=len(g), n_passing=len(pas),
        max_cov_passing=(pas.cal_coverage.max() if len(pas) else None),
        theta_maxcov_passing=(pas.loc[pas.cal_coverage.idxmax(), 'theta'] if len(pas) else None),
        n_at_maxcov=(int(pas.loc[pas.cal_coverage.idxmax(), 'cal_admitted']) if len(pas) else None),
        min_U=best.U_indep, n_at_minU=int(best.cal_admitted), k_at_minU=int(best.cal_violations), theta_at_minU=best.theta,
        max_n=int(g.cal_admitted.max()), n_ge_zero_event_min=int((g.cal_admitted >= nmin0).sum())))
diag = pd.DataFrame(diag)

# 3. Finite grid (32 calibration-quantile thresholds, alpha = delta/32 each, non-strict <= as coded)
gr = pd.read_csv(B + 'results/instrumented/grid_candidates.csv')
gr['U_indep'] = [Bstar(int(k), int(n), a) for k, n, a in zip(gr.cal_violations, gr.cal_admitted, gr.alpha_each)]
gr['abs_diff'] = (gr.U_indep - gr.cp_upper_original_fn).abs()
gr['certified'] = (gr.cal_admitted > 0) & (gr.U_indep <= TARGET)
gsel = []
for (e, mo), g in gr.groupby(['environment', 'mode']):
    c = g[g.certified]
    w = c.sort_values(['cal_coverage', 'theta'], ascending=False).iloc[0] if len(c) else None
    hp = hist['environments'][e]['published_method'][mo]['finite_grid']
    gsel.append(dict(environment=e, mode=mo, family=int(g.family_size.iloc[0]), certified=len(c),
        theta_indep=(w.theta if w is not None else None), U=(w.U_indep if w is not None else None),
        n=(int(w.cal_admitted) if w is not None else None), k=(int(w.cal_violations) if w is not None else None),
        theta_hist=hp['theta'], match=(w is not None and abs(w.theta - hp['theta']) < 1e-12) or (w is None and not hp['passes'])))
gsel = pd.DataFrame(gsel)

# 4. Verification bounds at 0.05/4
ver = []
for env, E in hist['environments'].items():
    for mode, P in E['published_method'].items():
        for meth, R in P['results'].items():
            vm = R['verification']; U = Bstar(vm['violations'], vm['admitted'], DELTA)
            ver.append(dict(environment=env, mode=mode, method=meth, n=vm['admitted'], k=vm['violations'], coverage=vm['coverage'],
                U_indep=U, U_hist=vm['upper_familywise'], abs_diff=abs(U - vm['upper_familywise']),
                pass_indep=bool(vm['admitted'] > 0 and U <= TARGET), pass_hist=vm['passes'],
                U_unadjusted=Bstar(vm['violations'], vm['admitted'], 0.05), test_n=R['heldout']['admitted'], test_k=R['heldout']['violations']))
ver = pd.DataFrame(ver)

# 5. Abstract index analysis of the two iteration/midpoint conventions (no data)
def paths(m, k, mid):
    res = []
    for bits in itertools.product([True, False], repeat=k):
        a, b = 1, m; seen = []
        for p in bits:
            z = mid(a, b); seen.append(z)
            if p: b = z
            else: a = z
        res.append((b - a, seen))
    return res
CEIL = lambda a, b: -(-(a + b) // 2); FLOOR = lambda a, b: (a + b) // 2
ia = []
for m in list(range(1, 65)) + [100, 127, 128, 129, 255, 256, 257, 400, 511, 512, 513, 650, 700, 1000, 1023, 1024, 1025]:
    kc = math.ceil(math.log2(m)) if m > 1 else 0; kf = max(1, math.floor(math.log2(m))) if m > 1 else 1
    r = {'m': m, 'k_paper_ceil': kc, 'k_v16_floor': kf, 'power_of_two': (m & (m - 1)) == 0}
    for lab, k, mid in [('paper', kc, CEIL), ('v16', kf, FLOOR)]:
        if k == 0:
            r.update({f'{lab}_max_final_width': None, f'{lab}_index1_reachable': False, f'{lab}_indexm_reachable': False, f'{lab}_max_repeat_tests': 0}); continue
        Pp = paths(m, k, mid); allz = set(z for _, s in Pp for z in s)
        r[f'{lab}_max_final_width'] = max(w for w, _ in Pp)
        r[f'{lab}_index1_reachable'] = 1 in allz; r[f'{lab}_indexm_reachable'] = m in allz
        r[f'{lab}_max_repeat_tests'] = max(len(s) - len(set(s)) for _, s in Pp)
        r[f'{lab}_distinct_indices_reachable'] = len(allz)
    ia.append(r)
ia = pd.DataFrame(ia)

# 6. Saved v1.4 / v1.5 traces (static) with independent bounds; combined deliverable
old = []
d4 = json.load(open(B + 'orig_v14/results_v14.json'))
for env, E in d4['environments'].items():
    for mode, P in E.items():
        s = P['methods']['SGR_2017_adapted']; d = 0.05 / (2 * 2) / s['steps']
        for l in s['log']:
            U = Bstar(l['violations'], l['admitted'], d)
            old.append(dict(version='v1.4', environment=env, policy_or_evidence_regime=mode, source='HISTORICAL saved trace (results_v14.json; static, not re-executed) + independent bound',
                iteration=l['iteration'], threshold=l['theta'], eligible_n=l['admitted'], violations_k=l['violations'],
                empirical_conditional_risk=(l['violations'] / l['admitted'] if l['admitted'] else None), confidence_allocation=d,
                upper_historical=l['upper'], upper_independent_Bstar=U, abs_diff=abs(U - l['upper']), pass_historical=l['passes'],
                pass_independent=bool(l['admitted'] > 0 and U < 0.05), update=('hi=mid-1 (toward LESS coverage)' if l['passes'] else 'lo=mid+1 (toward MORE coverage)')))
d5 = json.load(open(B + 'orig_v15/results_v15.json'))
for cond, C in d5['rows'].items():
    for mode, P in C.items():
        chk = P['methods']['SGR_style_corrected']['search_checks']; steps = math.ceil(math.log2(max(2, d5['sizes']['calibration']))); d = 0.05 / 8 / steps
        for i, l in enumerate(chk, 1):
            U = Bstar(l['violations'], l['admitted'], d)
            old.append(dict(version='v1.5', environment=cond, policy_or_evidence_regime=mode, source='HISTORICAL saved trace (results_v15.json; static, not re-executed) + independent bound',
                iteration=i, threshold=l['theta'], eligible_n=l['admitted'], violations_k=l['violations'],
                empirical_conditional_risk=(l['violations'] / l['admitted'] if l['admitted'] else None), confidence_allocation=d,
                upper_historical=l['upper'], upper_independent_Bstar=U, abs_diff=abs(U - l['upper']), pass_historical=l['passes'],
                pass_independent=bool(l['admitted'] > 0 and U <= 0.05), update=('left=mid+1 (toward MORE coverage)' if l['passes'] else 'right=mid-1 (toward LESS coverage)')))
old = pd.DataFrame(old)
v16 = tr.copy(); v16.insert(0, 'version', 'v1.6')

tr.to_csv(OUT + 'search_trace_independent.csv', index=False)
en.to_csv(OUT + 'threshold_enumeration_independent.csv', index=False)
diag.to_csv(OUT + 'threshold_enumeration_summary.csv', index=False)
gr.to_csv(OUT + 'grid_candidates_independent.csv', index=False)
gsel.to_csv(OUT + 'grid_selection_check.csv', index=False)
ver.to_csv(OUT + 'verification_bounds_independent.csv', index=False)
ia.to_csv(OUT + 'iteration_convention_analysis.csv', index=False)
pd.concat([v16, old], ignore_index=True, sort=False).to_csv(TRACE, index=False)
json.dump(dict(trace_rows=len(tr), trace_max_abs_diff=float(tr.abs_diff.max()), trace_pass_mismatches=int((tr.pass_historical != tr.pass_independent).sum()),
               bstar_vs_betappf_max_diff=float(max(abs(Bstar(kk, nn, DELTA / 9) - beta.ppf(1 - DELTA / 9, kk + 1, nn - kk)) for nn, kk in [(260, 12), (448, 6), (3, 0), (326, 2)])),
               enumeration_rows=len(en), enumeration_max_abs_diff=float(en.abs_diff.max()), zero_event_min_n_delta_over_9=nmin0,
               grid_rows=len(gr), grid_max_abs_diff=float(gr.abs_diff.max()), verification_max_abs_diff=float(ver.abs_diff.max()),
               old_trace_rows=len(old), old_trace_max_abs_diff=float(old.abs_diff.max()), old_trace_pass_mismatches=int((old.pass_historical != old.pass_independent).sum())),
          open(OUT + 'independent_summary.json', 'w'), indent=2)
