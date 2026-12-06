"""RM1-P1.3-T05-FINAL supplementary numerical analysis (Claude, 2026-12-06).

SUPPLEMENTARY NUMERICAL ANALYSIS, NOT A NEW HISTORICAL EXPERIMENTAL RESULT, NOT A NEW SEARCH ALGORITHM.
It replays the SGR index-search conventions over the SAVED T05 threshold-level calibration counts only
(results/independent-checks/threshold_enumeration_independent.csv and results/instrumented/calibration_summary.json
of audits/RM1-P1.3-T05). No M1d-Q code is imported and no experiment is re-run.

Conventions replayed, within the project's adapted selection structure (composite eligibility, -1e100 sentinel
block for base-non-admitted episodes, m = 650, total delta = 0.0125 per configuration):
  floor   : k = floor(log2 m) = 9,  z = floor((zmin+zmax)/2), per-test delta/9   (historical v1.6)
  ceiling : k = ceil(log2 m)  = 10, z = ceil((zmin+zmax)/2),  per-test delta/10  (published Algorithm 1 index
            conventions, arXiv:1705.08500v2 p. 4, lines 4-5)
The ceiling replay is NOT a source-faithful reproduction of the complete published SGR method (fixed rule-based
selector, project confidence score and index space are retained). The floor replay is validated against the saved
historical traces in results_v16.json. Enumerated "numerically passing" thresholds are exploratory: applying a
per-iteration allocation to every threshold gives no simultaneous validity across the enumerated family (T05-Q03).
Usage: python corrected_search_replay.py <T05_audit_dir> <historical results_v16.json> <out_dir>
"""
import sys, os, json, math
import numpy as np, pandas as pd
from scipy.stats import binom

A, H, OUT = sys.argv[1].rstrip('/') + '/', sys.argv[2], sys.argv[3].rstrip('/') + '/'
os.makedirs(OUT, exist_ok=True)
en = pd.read_csv(A + 'results/independent-checks/threshold_enumeration_independent.csv')
summ = json.load(open(A + 'results/instrumented/calibration_summary.json'))
hist = json.load(open(H))
DELTA = 0.0125; TARGET = 0.05; M = 650

def Bstar(k, n, d):
    """Geifman & El-Yaniv (2017) Lemma 3.1 eq. (4), solved by bisection on the exact binomial CDF."""
    if n == 0 or k == n: return 1.0
    lo, hi = 0.0, 1.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if binom.cdf(k, n, mid) > d: lo = mid
        else: hi = mid
    return hi

def candidate(cfg, z):
    """1-based index z on the ascending sort -> saved (theta, n, k). Positions 1..block are the -1e100 sentinel."""
    g, block = cfg['g'], cfg['block']
    r = g.iloc[0] if z <= block else g.iloc[z - block]
    return float(r.theta), int(r.cal_admitted), int(r.cal_violations)

cfgs = {}
for (e, mo), g in en.groupby(['environment', 'mode']):
    g = g.assign(_s=g.theta.where(g.theta > -1e99, -np.inf)).sort_values('_s').reset_index(drop=True)
    s = summ[f'{e}|{mo}']
    assert g.theta.iloc[0] < -1e99 and len(g) == s['base_admitted'] + 1
    cfgs[(e, mo)] = dict(g=g, block=s['non_admitted_block_minus1e100'])

def replay(cfg, conv):
    k = math.floor(math.log2(M)) if conv == 'floor' else math.ceil(math.log2(M))
    mid = (lambda a, b: (a + b) // 2) if conv == 'floor' else (lambda a, b: -(-(a + b) // 2))
    a, b = 1, M; rows = []
    for i in range(1, k + 1):
        z = mid(a, b); th, n, kk = candidate(cfg, z); U = Bstar(kk, n, DELTA / k); p = (n > 0) and (U < TARGET)
        rows.append(dict(iteration=i, z_min_before=a, z_max_before=b, midpoint_index_1based=z, threshold=th,
            threshold_is_sentinel=th < -1e99, eligible_n=n, violations_k=kk, empirical_conditional_risk=(kk / n if n else None),
            confidence_allocation=DELTA / k, upper_Bstar=U, passes=p, update=('z_max=z' if p else 'z_min=z')))
        if p: b = z
        else: a = z
    for r in rows: r['candidate_returned'] = False
    rows[-1]['candidate_returned'] = True
    rows[-1]['deployed'] = 'final iterate (passes)' if rows[-1]['passes'] else 'zero-coverage fallback (no selected substantive policy)'
    return rows

allrows, checks = [], {}
for (e, mo), cfg in cfgs.items():
    for conv in ('floor', 'ceiling'):
        for r in replay(cfg, conv): allrows.append(dict(environment=e, mode=mo, convention=conv, **r))
    hv = hist['environments'][e]['published_method'][mo]['SGR_original_pseudocode']['visited']
    fl = [r for r in allrows if r['environment'] == e and r['mode'] == mo and r['convention'] == 'floor']
    checks[f'{e}|{mo}'] = len(hv) == len(fl) and all(h['index_1based'] == f['midpoint_index_1based'] and h['n'] == f['eligible_n']
        and h['k'] == f['violations_k'] and abs(h['upper'] - f['upper_Bstar']) < 1e-12 and h['pass'] == f['passes'] for h, f in zip(hv, fl))
assert all(checks.values()), checks
rep = pd.DataFrame(allrows)

ts = []
for (e, mo), cfg in cfgs.items():
    g = cfg['g']
    for conv, k in (('floor', 9), ('ceiling', 10)):
        U = np.array([Bstar(int(kk), int(n), DELTA / k) for kk, n in zip(g.cal_violations, g.cal_admitted)])
        ok = (g.cal_admitted.values > 0) & (U < TARGET)
        visited = set(rep[(rep.environment == e) & (rep['mode'] == mo) & (rep.convention == conv)].threshold)
        sub = g[ok]; i = sub.cal_coverage.idxmax() if len(sub) else None
        ts.append(dict(environment=e, mode=mo, convention=conv, per_test_alpha=DELTA / k, distinct_thresholds=len(g),
            numerically_passing=int(ok.sum()), max_passing_coverage=(float(g.cal_coverage[i]) if i is not None else None),
            n_at_max=(int(g.cal_admitted[i]) if i is not None else None), k_at_max=(int(g.cal_violations[i]) if i is not None else None),
            U_at_max=(float(U[i]) if i is not None else None), theta_at_max=(float(g.theta[i]) if i is not None else None),
            max_passing_threshold_visited=(bool(g.theta[i] in visited) if i is not None else None),
            search_returned_passing=bool(rep[(rep.environment == e) & (rep['mode'] == mo) & (rep.convention == conv)].iloc[-1].passes),
            distinct_thresholds_visited=len(visited), bound_evaluations=k, redundant_evaluations=k - len(visited)))
pd.DataFrame(ts).to_csv(OUT + 'corrected-threshold-summary.csv', index=False)
rep.to_csv(OUT + 'corrected-search-replay.csv', index=False)
print('floor replay reproduces saved historical traces:', checks)
