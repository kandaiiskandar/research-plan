"""S01 Task E5 extension — does the E2/E3 construction also contradict LEC Theorem 3.2
(two-model routing, supplied arXiv v3, p.4 and Appendix A.2, Eqs. 9-11)?

Construction (Claude): primary model G(a) is exactly the E2 / E3 model. Secondary model
G(b) is degenerate: u^(b) = 0 for every example and err^(b) = 1 for every example.
Joint tuples (u_a, u_b, err_a, err_b) are exchangeable (E2: random permutation of six fixed
tuples) or IID (E3). alpha = 1/5, n = 5 calibration + 1 test.
Routing (paper p.4): accept via G(a) if u_a <= lam_a; else accept via G(b) if u_b <= lam_b.
Eq.(10): feasible pairs with sum_i (Z_i - alpha S_i) <= -1; Eq.(11): any argmax of
empirical acceptance among feasible pairs; empty feasible set -> abstain.
The threshold grid covers every distinct acceptance pattern for calibration AND test points
(scores are integers, so half-integer offsets and +/-big values are representative).
For each outcome we record the test decision under EVERY argmax solution, and report the
conditional risk if solutions are chosen adversarially-best (min risk) and worst.
Run: python lec_routing_check.py OUT.json
"""
import sys, json, itertools, math
from fractions import Fraction as F

ALPHA = F(1, 5)
GRID_A = [F(-1)] + [F(x, 2) for x in range(0, 12)] + [F(100)]      # -1, 0, .5, ..., 5.5, 100
GRID_B = [F(-1), F(0), F(100)]

def route(u_a, u_b, e_a, e_b, la, lb):
    if u_a <= la: return 1, e_a
    if u_b <= lb: return 1, e_b
    return 0, 0

def solutions(cal):
    feas = []
    for la in GRID_A:
        for lb in GRID_B:
            s = z = 0
            for t in cal:
                si, zi = route(*t, la, lb); s += si; z += zi
            if z - ALPHA * s <= -1: feas.append((s, la, lb))
    if not feas: return []
    best = max(f[0] for f in feas)
    return [(la, lb) for s, la, lb in feas if s == best]

def analyse(outcomes):
    # outcomes: list of (sequence of 6 tuples, probability)
    acc_lo = err_lo = acc_hi = err_hi = F(0); consistent = True; n_abstain = 0
    for seq, pr in outcomes:
        cal, test = seq[:5], seq[5]
        sols = solutions(cal)
        if not sols: n_abstain += 1; continue
        res = {route(*test, la, lb) for la, lb in sols}
        if len(res) > 1: consistent = False
        # risk-minimising choice among solutions: prefer non-accept, then accept-correct
        lo = min(res, key=lambda r: (r[1], -r[0]) if r[0] else (-1, 0))
        hi = max(res, key=lambda r: (r[0] and r[1], r[0]))
        acc_lo += pr * lo[0]; err_lo += pr * lo[1]; acc_hi += pr * hi[0]; err_hi += pr * hi[1]
    out = dict(outcomes=len(outcomes), abstain_outcomes=n_abstain,
               test_decision_identical_across_all_solutions=consistent,
               P_accept=str(acc_lo), P_err_and_accept=str(err_lo),
               conditional_risk=str(err_lo / acc_lo) if acc_lo else "undefined (vacuous)",
               worst_choice_conditional_risk=str(err_hi / acc_hi) if acc_hi else "undefined")
    return out

R = {}
base = [(i, 0, 1 if i == 0 else 0, 1) for i in range(6)]          # (u_a, u_b, err_a, err_b)
R["E2_routing_exchangeable"] = analyse([(list(p), F(1, 720)) for p in itertools.permutations(base)])
pop = [((0, 0, 1, 1), F(3, 10)), ((1, 0, 0, 1), F(7, 10))]
R["E3_routing_iid"] = analyse([([t for t, _ in s], math.prod((p for _, p in s), start=F(1))) for s in itertools.product(pop, repeat=6)])
R["alpha"] = str(ALPHA)
json.dump(R, open(sys.argv[1], "w"), indent=2)
print(json.dumps(R, indent=2))
