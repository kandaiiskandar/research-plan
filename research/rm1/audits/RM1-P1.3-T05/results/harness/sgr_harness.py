"""T05 supplementary audit harness (NEWLY INSTRUMENTED EXECUTION, not historical output).

Imports the UNMODIFIED v1.6 modules from a copy of the bundle and calls their own functions
(make_paired, v14.prefit_margin, v14.fixed_base, v14.metrics, v14.cp_up, literal_sgr, v14.finite_grid)
with v1.6's own configuration (train 180, calibration 650, verification 850; delta = 0.05/4).
It emits quantities v1.6 computes internally but does not save:
  - threshold_enumeration.csv: n and k for EVERY distinct threshold candidate on the calibration
    order statistics (diagnostic only; not a selection procedure; nothing is certified from it);
  - grid_candidates.csv: the 32 finite-grid quantile candidates with n, k (v14.finite_grid internals);
  - sgr_rerun_trace.json: literal_sgr re-executed (to compare with the trace saved in results_v16.json);
  - verification_all.json: verification n, k at each SGR-visited threshold (descriptive);
  - calibration_summary.json: base-admitted counts, ties, -1e100 block size per configuration.
It does not change thresholds, sample sizes, candidate families or any source file (hashes asserted).
Usage: python sgr_harness.py <bundle_copy_dir> <out_dir>
"""
import sys, json, csv, hashlib
from pathlib import Path
src = Path(sys.argv[1]).resolve(); out = Path(sys.argv[2]).resolve(); out.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(src))
before = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in src.glob('*.py')}
import numpy as np
import evaluate_v16 as v16, evaluate_v14 as v14

NTRAIN, NCAL, NVER = 180, 650, 850
DELTA = .05 / 4
enum_rows, grid_rows, rerun, verall, summ = [], [], {}, {}, {}
for env in ['M1c', 'E2_cumulative']:
    tr = v16.make_paired('train', NTRAIN, env)
    ca = v16.make_paired('calibration', NCAL, env)
    ve = v16.make_paired('selection', NVER, env)
    for mode in ['no_acquire', 'always_acquire']:
        margin = v14.prefit_margin(tr, mode)
        cal = v14.fixed_base(ca, mode, margin)
        ver = v14.fixed_base(ve, mode, margin)
        sgr = v16.literal_sgr(cal, delta=DELTA)
        rerun[f'{env}|{mode}'] = {'margin': margin, 'steps': sgr['steps'], 'visited': sgr['visited'],
                                  'raw_final_pass': sgr['raw_final_pass'], 'deployed_theta': sgr['deployed_theta']}
        conf = cal['confidence']; adm = cal['base_admit']
        vals = np.unique(conf[adm])
        summ[f'{env}|{mode}'] = {'margin': margin, 'm': len(conf), 'base_admitted': int(adm.sum()),
            'non_admitted_block_minus1e100': int((~adm).sum()), 'distinct_admitted_confidence_values': int(len(vals)),
            'tied_admitted_values': int(adm.sum() - len(vals)), 'steps_floor_log2m': sgr['steps']}
        k_iter = sgr['steps']
        # every distinct threshold, including "all base-admitted" (theta = -1e100)
        for theta in [-1e100] + [float(x) for x in vals]:
            q = v14.metrics(cal, theta)
            enum_rows.append(dict(environment=env, mode=mode, margin=margin, theta=theta, cal_admitted=q['admitted'],
                cal_violations=q['violations'], cal_coverage=q['coverage'],
                cp_upper_delta_over_k_original_fn=v14.cp_up(q['violations'], q['admitted'], DELTA / k_iter)))
        # finite grid internals (same expressions as v14.finite_grid)
        qs = np.unique(np.quantile(vals, np.linspace(0, 1, 32)))
        for x in qs:
            q = v14.metrics(cal, float(x))
            grid_rows.append(dict(environment=env, mode=mode, margin=margin, theta=float(x), family_size=len(qs),
                alpha_each=DELTA / len(qs), cal_admitted=q['admitted'], cal_violations=q['violations'], cal_coverage=q['coverage'],
                cp_upper_original_fn=v14.cp_up(q['violations'], q['admitted'], DELTA / len(qs))))
        g = v14.finite_grid(cal, alpha=DELTA)
        verall[f'{env}|{mode}'] = {'grid_fit': g, 'sgr_visited_verification': [
            dict(iter=v['iter'], threshold=v['threshold'], **{k: v14.metrics(ver, v['threshold'])[k] for k in ('admitted', 'violations', 'coverage')})
            for v in sgr['visited']]}
after = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in src.glob('*.py')}
assert before == after, 'source changed'
for name, rows in (('threshold_enumeration.csv', enum_rows), ('grid_candidates.csv', grid_rows)):
    with open(out / name, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
(out / 'sgr_rerun_trace.json').write_text(json.dumps(rerun, indent=2))
(out / 'verification_all.json').write_text(json.dumps(verall, indent=2, default=float))
(out / 'calibration_summary.json').write_text(json.dumps(summ, indent=2))
print('enumerated', len(enum_rows), 'grid', len(grid_rows), 'source unchanged', before == after)
