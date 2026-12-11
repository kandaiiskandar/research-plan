"""RM1-P1.4-T05-P1-S01 — independent exact verification of the LEC counterexamples (Claude, 2026-12-07).

Written from the LEC manuscript only (arXiv:2512.01556v3, SHA-256 e5a25777…0f24ea): Eq. (5)-(7), Theorem 3.1,
Appendix A.1 Eq. (12)-(19) and Algorithm 2 (p. 20). It does NOT use or import ChatGPT's verify.py.

Two threshold-selection readings are implemented and both are evaluated:
  ALG2 : Algorithm 2 literally — candidates T = calibration scores; L(lam) = sum_i (Z_i - alpha*S_i) with
         S_i = 1{u_i <= lam}; keep the LAST feasible candidate scanned in ascending order (L <= -1);
         if none, return NULL and abstain on every test point.
  SUP  : Eq. (7) — lam_hat = sup{lam in R : sum_{j<=k(lam)} (err_(j) - alpha) <= -1}; the feasible set is a union
         of intervals [u_(k), u_(k+1)) (u_(n+1) = +inf), so sup = u_(k*+1) for the largest feasible count k* < n
         (or +inf if k* = n). Acceptance at test time uses u_{n+1} <= lam_hat, exactly as stated.
All arithmetic uses fractions.Fraction (exact). Output: JSON to stdout.
"""
import itertools, json, sys
from fractions import Fraction as F

def L(cal, lam, alpha):
    return sum((e - alpha) for (u, e) in cal if u <= lam)

def thr_alg2(cal, alpha):
    lam_hat = None
    for lam in sorted(u for u, _ in cal):          # ascending candidate scan, ties repeat harmlessly
        if L(cal, lam, alpha) <= -1:
            lam_hat = lam
    return lam_hat                                  # None == NULL (abstain everywhere)

def thr_sup(cal, alpha):
    us = sorted(u for u, _ in cal)
    errs = [e for _, e in sorted(cal, key=lambda t: t[0])]
    n = len(us); best = None
    # feasible set as a union of intervals; evaluate the count k(lam) on each distinct interval
    pts = sorted(set(us))
    # interval (-inf, pts[0]) has k=0 -> sum 0, never <= -1 since -1 < 0
    for idx, p in enumerate(pts):
        if L(cal, p, alpha) <= -1:
            best = pts[idx + 1] if idx + 1 < len(pts) else float('inf')   # sup of [p, next)
    return best

def accept(u, lam_hat):
    return lam_hat is not None and u <= lam_hat

def evaluate(outcomes, alpha, rule):
    """outcomes: iterable of (prob, calibration list[(u,err)], test (u,err)). Exact sums."""
    pA = pEA = F(0); EW = F(0); EWsym = F(0); n_vac = 0
    for p, cal, test in outcomes:
        lam = rule(cal, alpha)
        a = accept(test[0], lam)
        pA += p * a; pEA += p * (a and test[1] == 1)
        w_test = (test[1] - alpha) if a else 0
        EW += p * w_test
        allpts = cal + [test]
        w_all = sum(((e - alpha) if accept(u, lam) else 0) for u, e in allpts)
        EWsym += p * F(w_all, 1) / len(allpts)
    return dict(P_accept=str(pA), P_err_and_accept=str(pEA),
                conditional_risk=(str(pEA / pA) if pA else 'undefined (P_accept=0)'),
                E_W_test=str(EW), E_mean_W_all_n_plus_1=str(EWsym),
                eq17_equality_holds=(EW == EWsym))

def e2(alpha=F(1, 5)):
    data = [(F(s), int(s == 0)) for s in range(6)]           # scores 0..5, error only at score 0
    perms = list(itertools.permutations(range(6)))
    out = [(F(1, len(perms)), [data[i] for i in p[:5]], data[p[5]]) for p in perms]
    return len(perms), out

def e3(alpha=F(1, 5)):
    pop = [((F(0), 1), F(3, 10)), ((F(1), 0), F(7, 10))]     # (score, err), prob
    seqs = list(itertools.product(pop, repeat=6))
    out = []
    for s in seqs:
        p = F(1)
        for _, q in s: p *= q
        out.append((p, [x for x, _ in s[:5]], s[5][0]))
    return len(seqs), out

if __name__ == '__main__':
    alpha = F(1, 5); res = {}
    for name, gen in (('E2_exchangeable', e2), ('E3_iid_discrete', e3)):
        cnt, outs = gen(alpha)
        res[name] = {'outcomes_enumerated': cnt, 'total_probability': str(sum(p for p, _, _ in outs))}
        for rname, rule in (('ALG2', thr_alg2), ('SUP_eq7', thr_sup)):
            res[name][rname] = evaluate(outs, alpha, rule)
    # E2 per-case structure (exact, for the derivation)
    cnt, outs = e2(alpha)
    case = {'score0_is_test': {'lam_ALG2': None, 'count': 0}, 'score0_in_calibration': {'lam_ALG2': None, 'count': 0}}
    for p, cal, test in outs:
        k = 'score0_is_test' if test[0] == 0 else 'score0_in_calibration'
        case[k]['count'] += 1; lam = thr_alg2(cal, alpha)
        case[k]['lam_ALG2'] = str(lam) if lam is not None else 'NULL'
    res['E2_cases'] = case
    json.dump(res, sys.stdout, indent=2)
