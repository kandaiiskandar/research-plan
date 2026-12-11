"""RM1-P1.4-T05-P1-S01 — Claude independent verification (VP01-VP09, VP12).

Written by Claude from the T02/T03/T04 specifications and the LEC/CIC sources, NOT by
editing the ChatGPT package's verify.py. This script does NOT import or read the ChatGPT
package; it computes its own values. Instance inputs for VP07/08 and VP09 are read from
the package's results.json only by the separate script s01_compare.py.

Methods differ deliberately from verify.py:
  * CP upper bounds: 60-digit mpmath bisection on the regularised incomplete beta
    (cross-checked with scipy.stats.beta.ppf) instead of scipy only.
  * m_min: binary search over m using monotonicity, exact integer arithmetic.
  * Power: 60-digit mpmath sums with exact integer rejection boundaries, not scipy pmf/cdf.
  * Rejection boundary: forward cumulative pmf in exact integers.
Run: python s01_independent_verify.py OUTDIR
"""
import sys, json, math, itertools, platform
from fractions import Fraction as F
from pathlib import Path
import numpy as np, scipy
from scipy.stats import beta as sbeta
import mpmath as mp

mp.mp.dps = 60
OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
R = {"environment": {"python": sys.version, "platform": platform.platform(),
     "numpy": np.__version__, "scipy": scipy.__version__, "mpmath": mp.__version__}}

# ---------- exact binomial lower tail ----------
_cdf_cache = {}
def cdf_exact(k, n, e):
    """P(Bin(n,e) <= k) as an exact Fraction; e is a Fraction."""
    key = (k, n, e)
    if key in _cdf_cache: return _cdf_cache[key]
    if k < 0: v = F(0)
    elif k >= n: v = F(1)
    else:
        a, b = e.numerator, e.denominator
        tot = 0; term = (b - a) ** n          # j=0 numerator over b**n
        for j in range(k + 1):
            tot += term
            term = term * (n - j) * a // ((j + 1) * (b - a)) if j < n else 0
        v = F(tot, b ** n)
    _cdf_cache[key] = v
    return v

def cp_upper_mp(k, m, alpha):
    """One-sided CP upper bound: root p of P(Bin(m,p)<=k)=alpha, 60-digit bisection."""
    if m == 0 or k >= m: return mp.mpf(1)
    a = mp.mpf(alpha.numerator) / alpha.denominator if isinstance(alpha, F) else mp.mpf(alpha)
    lo, hi = mp.mpf(0), mp.mpf(1)
    for _ in range(220):
        mid = (lo + hi) / 2
        # P(Bin(m,p)<=k) = I_{1-p}(m-k, k+1)
        val = mp.betainc(m - k, k + 1, 0, 1 - mid, regularized=True)
        if val > a: lo = mid
        else: hi = mid
    return (lo + hi) / 2

eps = F(1, 20)
# ---------- VP01 ----------
vp01 = []
for n, k, al in [(50,1,F(1,20)),(100,2,F(1,20)),(500,10,F(1,20)),(150,2,F(1,20)),(99,1,F(1,20)),(90,1,F(1,20)),(80,0,F(1,800))]:
    p = cdf_exact(k, n, eps); U = cp_upper_mp(k, n, al)
    Us = float(sbeta.ppf(1 - float(al), k + 1, n - k))
    vp01.append(dict(n=n, k=k, alpha=str(al), p_exact=str(p), p=float(p), U_mp=mp.nstr(U, 20),
                     U_scipy=Us, abs_diff_scipy_vs_mp=float(abs(mp.mpf(Us) - U)),
                     p_le_alpha=p <= al, U_le_eps=U <= mp.mpf(1)/20,
                     equivalence_holds=(p <= al) == (U <= mp.mpf(1)/20)))
# Grid check of the decision equivalence and of floating boundary behaviour
grid = {"cases": 0, "exact_vs_mpCP_disagree": 0, "exact_vs_scipyCP_disagree": 0, "examples": []}
for al in [F(1,20), F(1,800), F(1,160)]:
    for m in range(1, 301):
        for k in range(0, min(m, 25) + 1):
            dec_exact = cdf_exact(k, m, eps) <= al
            if k >= m: Us = 1.0
            else: Us = float(sbeta.ppf(1 - float(al), k + 1, m - k))
            dec_sc = Us <= 0.05
            grid["cases"] += 1
            if dec_exact != dec_sc:
                grid["exact_vs_scipyCP_disagree"] += 1
                if len(grid["examples"]) < 10: grid["examples"].append([str(al), m, k, str(dec_exact), Us])
# mp check on a subset near the boundary (|p-alpha| small) to keep runtime bounded
near = 0
for al in [F(1,20), F(1,800)]:
    for m in range(1, 301):
        for k in range(0, min(m - 1, 25) + 1):
            p = cdf_exact(k, m, eps)
            if abs(p - al) < al / 4:
                near += 1
                if (p <= al) != (cp_upper_mp(k, m, al) <= mp.mpf(1)/20):
                    grid["exact_vs_mpCP_disagree"] += 1
grid["near_boundary_mp_checked"] = near
R["VP01"] = {"cases": vp01, "equivalence_grid": grid,
             "zero_eligibility": {"m": 0, "p": 1, "U": 1, "note": "specification convention; non-certifying"}}

# ---------- VP02 (binary search) ----------
def m_min(k, al, e=eps):
    lo = max(1, k)
    if cdf_exact(k, lo, e) <= al: return lo
    hi = lo
    while cdf_exact(k, hi, e) > al: hi *= 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if cdf_exact(k, mid, e) <= al: hi = mid
        else: lo = mid
    return hi
vp02 = {}
for J in [1, 12, 40, 49, 245, 8]:
    al = F(1, 20 * J); row = []
    for k in range(4):
        mm = m_min(k, al)
        row.append(dict(k=k, m_min=mm, qualifies=cdf_exact(k, mm, eps) <= al,
                        predecessor_fails=(mm == max(1, k)) or cdf_exact(k, mm - 1, eps) > al,
                        p_at_min=float(cdf_exact(k, mm, eps)),
                        p_at_pred=float(cdf_exact(k, mm - 1, eps)) if mm > max(1, k) else None))
    vp02[str(J)] = row
R["VP02"] = vp02

# ---------- rejection boundary (exact, forward cumulative) ----------
def boundary_exact(n, e, al):
    if n == 0: return -1
    a, b = e.numerator, e.denominator
    den = b ** n; term = (b - a) ** n; s = 0; last = -1
    for k in range(n + 1):
        s += term
        if F(s, den) <= al: last = k
        else: break                       # lower tail increasing in k: first failure ends
        if k < n: term = term * (n - k) * a // ((k + 1) * (b - a))
    return last

# ---------- VP03 power (mpmath, exact integer boundary) ----------
al3 = F(1, 800); r1 = mp.mpf(1) / 100
cb = [boundary_exact(m, eps, al3) for m in range(0, 2001)]
def power(N, q):
    q = mp.mpf(q); tot = mp.mpf(0)
    for m in range(1, N + 1):
        c = cb[m]
        if c < 0: continue
        pm = mp.binomial(N, m) * q ** m * (1 - q) ** (N - m) if q < 1 else (mp.mpf(1) if m == N else mp.mpf(0))
        if pm == 0: continue
        cdfv = mp.betainc(m - c, c + 1, 0, 1 - r1, regularized=True) if c < m else mp.mpf(1)
        tot += pm * cdfv
    return tot
vp03 = []
first_feasible = next(m for m in range(1, 2001) if cb[m] >= 0)
for N in [100, 200, 400, 800, 1200, 2000]:
    for q in ["1", "0.5", "0.25"]:
        pw = power(N, mp.mpf(q))
        exact_zero = N < first_feasible
        vp03.append(dict(N=N, q=float(q), power_mp=mp.nstr(pw, 15), power=float(pw),
                         one_minus_power=mp.nstr(1 - pw, 6),
                         classification=("exact zero (N < first feasible m=%d)" % first_feasible) if exact_zero
                         else ("positive, displays as 1 at float precision" if float(pw) == 1.0
                               else ("tiny positive" if pw < mp.mpf("1e-10") else "positive"))))
R["VP03"] = {"first_feasible_m": first_feasible, "cells": vp03,
             "single_.99^59": mp.nstr(mp.mpf("0.99") ** 59, 15)}

# ---------- VP04 ----------
def procedures(pvals, d=F(1, 20)):
    p = dict(zip("ABCDEF", [F(x) for x in pvals])); J = len(p)
    bonf = [j for j in "ABCDEF" if p[j] <= d / J]
    holm = []
    order = sorted("ABCDEF", key=lambda j: (p[j], j))
    for i, j in enumerate(order):
        if p[j] <= d / (J - i): holm.append(j)
        else: break
    def fixed(seq):
        out = []
        for j in seq:
            if p[j] <= d: out.append(j)
            else: break
        return out
    return dict(bonferroni=bonf, holm=sorted(holm), holm_order=holm,
                fixed_ABCDEF=fixed("ABCDEF"), fixed_ABDECF=fixed("ABDECF"))
def graph_example():
    # Bretz et al. style: alloc A,B .025, C 0; A->C weight 1, B->C weight 1.
    alloc = {"A": F(1,40), "B": F(1,40), "C": F(0)}; p = {"A": F(12,1000), "B": F(18,1000), "C": F(4,100)}
    G = {"A": {"C": F(1)}, "B": {"C": F(1)}, "C": {}}
    rej = []; active = set("ABC"); changed = True
    while changed:
        changed = False
        for j in sorted(active):
            if p[j] <= alloc[j]:
                rej.append(j); active.remove(j)
                for t, w in G[j].items():
                    if t in active: alloc[t] += alloc[j] * w
                alloc[j] = F(0); changed = True; break
    return dict(rejections=rej, final_alloc={k: str(v) for k, v in alloc.items()})
R["VP04"] = {"T02": procedures([".004", ".018", ".073", ".011", ".042", ".120"]),
             "T04": procedures([".004", ".009", ".073", ".011", ".042", ".120"]),
             "unadjusted_J40": float(1 - F(19, 20) ** 40),
             "bonferroni_J40": float(1 - (1 - F(1, 800)) ** 40),
             "graph": graph_example()}

# ---------- VP05 CIC-style example ----------
cand = [("P1", 99, 1), ("P2", 100, 2), ("P3", 180, 2)]
rows = []
for name, n, k in cand:
    p = cdf_exact(k, n, eps)
    rows.append(dict(name=name, n=n, k=k, p=float(p), pass_individual=p <= F(1, 20),
                     pass_bonf3=p <= F(1, 60), U05=mp.nstr(cp_upper_mp(k, n, F(1, 20)), 13),
                     U05_3=mp.nstr(cp_upper_mp(k, n, F(1, 60)), 13)))
fs = []
for r in rows:
    if r["pass_individual"]: fs.append(r["name"])
    else: break
bon = [r["name"] for r in rows if r["pass_bonf3"]]
R["VP05"] = {"rows": rows, "fixed_sequence_certified": fs, "fixed_sequence_selected": fs[-1] if fs else None,
             "bonferroni_certified": bon, "bonferroni_selected_max_coverage": bon[-1] if bon else None,
             "individually_passing_but_untested_by_FS": [r["name"] for r in rows if r["pass_individual"] and r["name"] not in fs]}

# ---------- VP06 ----------
configs = [(F(1,20),F(1,20)),(F(1,20),F(1,800)),(F(1,10),F(1,20)),(F(1,5),F(1,100)),(F(1,2),F(3,10)),(F(1,20),F(1,160))]
vp06 = {}; tables = {}
for e, a in configs:
    c = [boundary_exact(n, e, a) for n in range(0, 502)]
    tables[(e, a)] = c
    viol = [n for n in range(1, 501) if not (c[n] <= c[n + 1] <= c[n] + 1)]
    vp06[f"{e}|{a}"] = dict(c_1_to_500=c[1:501], monotone_step_violations=viol, comparisons=500)
R["VP06"] = {"configs": vp06, "total": 500 * len(configs)}

# ---------- VP12 (own extraction from Drive readback files) ----------
import re
ex = Path(__file__).resolve().parent / "drive_extract"
def ids(text, prefixes):
    return re.findall(r"\*\*((?:%s)\d{2})\*\*" % "|".join(prefixes), text)
t2 = (ex / "T02_s14_s19.txt").read_text()
t2ids = ids(t2, ["MF", "MA", "MR", "SV"])
vp12 = {"T02": {p: sum(i.startswith(p) for i in t2ids) for p in ["MF", "MA", "MR", "SV"]}}
vp12["T02"]["duplicates"] = [i for i in set(t2ids) if t2ids.count(i) > 1]
for name, fn, srcp, ctlp in [("T03", "T03_s17_s18.txt", ["DR", "FR", "EMR"], "EDR"), ("T04", "T04_s23.txt", ["BER", "SBR", "CBR", "ABR"], "CBL")]:
    txt = (ex / fn).read_text()
    head, tail = txt.split("# 18" if name == "T03" else "# controls")
    src = re.findall(r"\*\*((?:%s)\d{2})\*\*" % "|".join(srcp), head)
    ctl = re.findall(r"\*\*(%s\d{2})\*\* — Source(?: controls)?: ([A-Z0-9 ]+)\." % ctlp, tail)
    flat = [x for _, s in ctl for x in s.split()]
    vp12[name] = dict(source=len(src), source_unique=len(set(src)), controls=len(ctl),
                      mapped=len(flat), missing=sorted(set(src) - set(flat)), unknown=sorted(set(flat) - set(src)),
                      duplicates=sorted({x for x in flat if flat.count(x) > 1}),
                      mapping={c: s.split() for c, s in ctl}, source_ids=src)
R["VP12"] = vp12

(OUT / "claude_results.json").write_text(json.dumps(R, indent=2, default=str) + "\n")
print(json.dumps({k: v for k, v in R.items() if k not in ("VP06", "VP12")}, indent=1, default=str)[:6000])
print("VP06 violations:", {k: v["monotone_step_violations"] for k, v in vp06.items()})
print("VP12:", {k: {kk: vv for kk, vv in v.items() if kk not in ("mapping", "source_ids")} for k, v in vp12.items()})
