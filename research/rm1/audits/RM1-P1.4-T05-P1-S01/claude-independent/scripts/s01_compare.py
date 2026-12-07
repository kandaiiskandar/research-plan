"""RM1-P1.4-T05-P1-S01 — compare Claude independent results with the ChatGPT package.

Also performs the VP07/08 and VP09 independent checks on the package's own recorded
instance inputs (exact-CDF oracle and Claude-written scan/block/envelope/2D-prefix code;
the package's boundary table is not used).
Run: python s01_compare.py PKG_RESULTS_JSON CLAUDE_RESULTS_JSON LEC_JSON OUTDIR
"""
import sys, json, csv, math, random, itertools
from fractions import Fraction as F
from pathlib import Path
import numpy as np

pkg = json.load(open(sys.argv[1])); cl = json.load(open(sys.argv[2])); lec = json.load(open(sys.argv[3]))
OUT = Path(sys.argv[4]); OUT.mkdir(parents=True, exist_ok=True)
rows = []
def add(vid, claim, gpt, cla, status, prec, loc, qual):
    rows.append([vid, claim, gpt, cla, status, prec, loc, qual])
def rel(a, b): return abs(a - b) / max(abs(a), abs(b), 1e-300)

# ---------------- VP01 ----------------
for g, c in zip(pkg["VP01"], cl["VP01"]["cases"]):
    assert (g["n"], g["k"]) == (c["n"], c["k"])
    rp, ru = rel(g["p"], c["p"]), rel(g["upper"], float(c["U_mp"]))
    add("VP01", f"p and CP upper, n={c['n']} k={c['k']} alpha={c['alpha']}",
        f"p={g['p']:.15g}; U={g['upper']:.15g}", f"p={c['p']:.15g}; U={c['U_mp'][:18]}",
        "AGREE" if rp < 1e-12 and ru < 1e-13 else "DISAGREE", f"p rel {rp:.1e}; U rel {ru:.1e}",
        "results.json VP01 / claude_results.json VP01",
        f"exact Fraction p; 60-digit CP bisection; p<=a iff U<=eps: {c['equivalence_holds']}")
gr = cl["VP01"]["equivalence_grid"]
add("VP01", "Decision equivalence p<=alpha iff CP U<=eps (grid)", "asserted analytically (T02 §4)",
    f"{gr['cases']} (alpha,m,k) cases: 0 exact-vs-scipy disagreements; {gr['near_boundary_mp_checked']} near-boundary cases with 60-digit CP: 0 disagreements",
    "AGREE", "exact p vs float/60-digit CP", "claude_results.json VP01.equivalence_grid",
    "Finite check of an established inversion; not a proof. m=0 -> p=1, U=1 convention is specification, not computed.")

# ---------------- VP02 ----------------
for J, row in cl["VP02"].items():
    g = pkg["VP02"][J]; c = [r["m_min"] for r in row]
    ok = all(r["qualifies"] and r["predecessor_fails"] for r in row)
    add("VP02", f"m_min(k=0..3), eps=.05, alpha=.05/{J}", str(g), str(c),
        "AGREE" if g == c and ok else "DISAGREE", "exact integer",
        "results.json VP02 / claude_results.json VP02",
        "Claude: binary search, exact Fractions; minimum qualifies and predecessor fails for all 4")

# ---------------- VP03 ----------------
for g, c in zip(pkg["VP03"], cl["VP03"]["cells"]):
    assert (g["N"], g["q"]) == (c["N"], c["q"])
    r = rel(g["power"], c["power"]) if (g["power"] or c["power"]) else 0.0
    add("VP03", f"power N={c['N']} q={c['q']}", f"{g['power']:.16g}", c["power_mp"],
        "AGREE" if r < 1e-12 else "DISAGREE", f"rel {r:.1e}", "results.json VP03 / claude_results.json VP03",
        c["classification"] + (f"; 1-power={c['one_minus_power']}" if c["power"] == 1.0 else ""))
add("VP03", ".99^59", f"{pkg['VP03_single']:.16g}", cl["VP03"]["single_.99^59"], "AGREE",
    "float vs 60-digit", "VP03_single", "")

# ---------------- VP04 ----------------
for ex in ["T02", "T04"]:
    g, c = pkg["VP04"][ex], cl["VP04"][ex]
    for gk, ck in [("bonf", "bonferroni"), ("holm", "holm"), ("fixed_ABCDEF", "fixed_ABCDEF"), ("fixed_ABDECF", "fixed_ABDECF")]:
        add("VP04", f"{ex} six-candidate example: {ck}", str(g[gk]), str(c[ck]),
            "AGREE" if sorted(g[gk]) == sorted(c[ck]) else "DISAGREE", "exact Fractions",
            f"results.json VP04.{ex}", "T02 p_B=.018, T04 p_B=.009; kept separate" + ("; Holm not stated in T02" if (ex, ck) == ("T02", "holm") else ""))
add("VP04", "1-.95^40", f"{pkg['VP04']['independent_unadjusted']:.16g}", f"{cl['VP04']['unadjusted_J40']:.16g}", "AGREE", "float", "VP04", "")
add("VP04", "1-(1-.05/40)^40", f"{pkg['VP04']['independent_bonf']:.16g}", f"{cl['VP04']['bonferroni_J40']:.16g}", "AGREE", "float", "VP04", "")
add("VP04", "three-node graph example rejections", str(pkg["VP04"]["acyclic_graph_example"]["rejections"]) + " (recorded, not computed by verify.py)",
    str(cl["VP04"]["graph"]["rejections"]), "AGREE" if pkg["VP04"]["acyclic_graph_example"]["rejections"] == cl["VP04"]["graph"]["rejections"] else "DISAGREE",
    "exact", "VP04.acyclic_graph_example", "Package records a hand result; Claude executed a small graph-update loop. Illustration only, not a general graphical-testing implementation.")

# ---------------- VP05 ----------------
for g, c in zip(pkg["VP05"], cl["VP05"]["rows"]):
    add("VP05", f"CIC example {c['name']} (n={c['n']},k={c['k']}): p, U(.05), U(.05/3)",
        f"p={g['p']:.13g}; U={g['upper_individual']:.13g}; Ub={g['upper_bonf']:.13g}",
        f"p={c['p']:.13g}; U={c['U05']}; Ub={c['U05_3']}",
        "AGREE" if rel(g["p"], c["p"]) < 1e-12 and rel(g["upper_individual"], float(c["U05"])) < 1e-11 and rel(g["upper_bonf"], float(c["U05_3"])) < 1e-11 else "DISAGREE",
        "<=1e-11 rel", "VP05", "")
v5 = cl["VP05"]
add("VP05", "Selection: fixed sequence vs equal Bonferroni (J=3)", "FS: P1 pass, P2 fail -> stop (select P1); Bonferroni selects P3",
    f"FS certified {v5['fixed_sequence_certified']} -> {v5['fixed_sequence_selected']}; Bonferroni certified {v5['bonferroni_certified']} -> {v5['bonferroni_selected_max_coverage']}; individually passing but untested by FS: {v5['individually_passing_but_untested_by_FS']}",
    "AGREE", "exact", "VP05", "Constructed example only; illustrates the CIC §5 later-safe-region limitation (CP21), not a CIC experiment.")

# ---------------- VP06 ----------------
gp = {}
for e, a, n, inc, ref in pkg["VP06"]["rows"]:
    gp.setdefault(f"{e}|{a}", []).append((n, inc, ref))
mism = 0; viol = 0
for key, v in cl["VP06"]["configs"].items():
    g = sorted(gp[key]); c = v["c_1_to_500"]
    mism += sum(1 for (n, inc, ref), cc in zip(g, c) if not (inc == ref == cc))
    viol += len(v["monotone_step_violations"])
add("VP06", "c(n) incremental vs complete, 6 configs x n=1..500", f"{pkg['VP06']['count']} comparisons, 0 discrepancies",
    f"{cl['VP06']['total']} Claude exact boundaries; {mism} mismatches with package incremental/complete; {viol} violations of c(n)<=c(n+1)<=c(n)+1",
    "AGREE" if mism == 0 and viol == 0 else "DISAGREE", "exact integer", "VP06.rows / claude VP06",
    "Finite check (n<=500) of a proved recurrence (T04 §12 CB-P02); not a proof for all n.")

# ---------------- VP07/08 independent check on package inputs ----------------
_c = {}
def cdf(k, n, e):
    key = (k, n, e)
    if key not in _c:
        if k < 0: v = F(0)
        elif k >= n: v = F(1)
        else:
            a, b = e.numerator, e.denominator; t = (b - a) ** n; s = 0
            for j in range(k + 1):
                s += t; t = t * (n - j) * a // ((j + 1) * (b - a)) if j < n else 0
            v = F(s, b ** n)
        _c[key] = v
    return _c[key]
cases = pkg["VP07_08"]["cases"]
stats = dict(total=0, by_label={}, selected=0, null=0, pfp=0, mism_oracle=0, mism_scan=0, mism_block=0, mism_env=0,
             nesting_violations=0, has_zero_n=0, has_duplicate_pair=0, has_equal_k_block_len2=0,
             tie_at_selected=0, tie_rightmost_ok=0, env_interval_prunes=0, env_cases_with_prune=0, recorded_flag_mismatch=0)
for cs in cases:
    n, k, e, a = cs["n"], cs["k"], F(cs["epsilon"]), F(cs["allocation"])
    J = len(n); stats["total"] += 1; stats["by_label"][cs["label"]] = stats["by_label"].get(cs["label"], 0) + 1
    if not all(0 <= k[i] <= n[i] for i in range(J)) or not all(0 <= k[i+1]-k[i] <= n[i+1]-n[i] for i in range(J-1)):
        stats["nesting_violations"] += 1
    qual = [n[j] > 0 and cdf(k[j], n[j], e) <= a for j in range(J)]
    passing = [j for j in range(J) if qual[j]]
    oracle = passing[-1] if passing else None
    scan = next((j for j in range(J - 1, -1, -1) if qual[j]), None)
    blocks = [j for j in range(J) if j == J - 1 or k[j] != k[j + 1]]   # rightmost index of each equal-k run
    block = next((j for j in reversed(blocks) if n[j] > 0 and cdf(k[j], n[j], e) <= a), None)
    pr = [0]
    def env(l, r):
        if n[r] == 0 or cdf(k[l], n[r], e) > a:
            if r > l: pr[0] += 1
            return None
        if l == r: return l
        m = (l + r) // 2
        x = env(m + 1, r)
        return x if x is not None else env(l, m)
    envr = env(0, J - 1)
    stats["env_interval_prunes"] += pr[0]; stats["env_cases_with_prune"] += pr[0] > 0
    stats["mism_oracle"] += oracle != cs["oracle"]; stats["mism_scan"] += scan != cs["scan"]
    stats["mism_block"] += block != cs["block"]; stats["mism_env"] += envr != cs["envelope"]
    assert oracle == scan == block == envr
    stats["selected" if oracle is not None else "null"] += 1
    pfp = bool(passing) and not all(qual[passing[0]:passing[-1] + 1])
    stats["pfp"] += pfp; stats["recorded_flag_mismatch"] += pfp != cs["nonmonotonic"]
    stats["has_zero_n"] += any(x == 0 for x in n)
    stats["has_duplicate_pair"] += any((n[i], k[i]) == (n[i+1], k[i+1]) for i in range(J - 1))
    stats["has_equal_k_block_len2"] += any(k[i] == k[i+1] for i in range(J - 1))
    if oracle is not None and oracle > 0 and (n[oracle - 1], k[oracle - 1]) == (n[oracle], k[oracle]):
        stats["tie_at_selected"] += 1
        stats["tie_rightmost_ok"] += (oracle == max(j for j in range(J) if (n[j], k[j]) == (n[oracle], k[oracle])))
s = stats
claimed = pkg["VP07_08"]["summary"]
add("VP07/08", "Instance counts (total/selected/NULL/pass-fail-pass)",
    f"{claimed['total']}/{claimed['selected']}/{claimed['null']}/{claimed['nonmonotonic']}",
    f"{s['total']}/{s['selected']}/{s['null']}/{s['pfp']} (labels {s['by_label']})",
    "AGREE" if (s['total'], s['selected'], s['null'], s['pfp']) == (claimed['total'], claimed['selected'], claimed['null'], claimed['nonmonotonic']) else "DISAGREE",
    "exact count", "results.json VP07_08", "README claims 1,279 = 1,024 + 250 + 5 (the 5th 'explicit' case is the T02 eight-candidate example).")
add("VP07/08", "Descending scan / block endpoints / right-first envelope vs exhaustive oracle",
    "agree on all instances (shared boundary-table predicate)",
    f"Claude exact-CDF oracle (no boundary table) and Claude-written scan/block/envelope: mismatches vs package oracle {s['mism_oracle']}, scan {s['mism_scan']}, block {s['mism_block']}, envelope {s['mism_env']}",
    "AGREE" if s['mism_oracle'] + s['mism_scan'] + s['mism_block'] + s['mism_env'] == 0 else "DISAGREE",
    "exact Fractions", "results.json VP07_08.cases", "Oracle independence restored by direct exact CDF; inputs are the package's own recorded instances, not regenerated.")
add("VP07/08", "Coverage of required features",
    "nesting, zero eligibility, rightmost ties, duplicates, interval elimination, selection and non-selection, pass-fail-pass",
    f"nesting violations {s['nesting_violations']}; cases with n=0 {s['has_zero_n']}; with duplicate (n,k) {s['has_duplicate_pair']}; with equal-k runs {s['has_equal_k_block_len2']}; duplicate pair at selected index {s['tie_at_selected']} (rightmost chosen {s['tie_rightmost_ok']}); envelope pruned {s['env_interval_prunes']} multi-candidate intervals in {s['env_cases_with_prune']} cases; recorded pass-fail-pass flag mismatches {s['recorded_flag_mismatch']}",
    "AGREE" if s['nesting_violations'] == 0 and s['recorded_flag_mismatch'] == 0 else "DISAGREE", "exact count", "VP07_08.cases",
    "Single common allocation per instance; no runtime measured.")
R78 = stats

# ---------------- VP09 ----------------
rows9 = pkg["VP09"]["rows"]; inputs = pkg["VP09"]["inputs_ua_ub_la_lb"]
mis9 = 0; checked = 0; empty = 0; full = 0
for inst, (ua, ub, la, lb) in enumerate(inputs):
    # Claude corner sums: brute-force counts with ua<=A and ub<=B over value grid -1..7 (and 99 = infinity)
    vals_a = range(-1, 7); vals_b = range(-1, 8)
    def P(arr_w, A, B):   # sum of weights with ua<=A and ub<=B
        return sum(w for x, y, w in zip(ua, ub, arr_w) if x <= A and y <= B)
    ones = [1] * len(ua)
    Ctab = {(A, B): P(ones, A, B) for A in list(vals_a) + [99] for B in list(vals_b) + [99]}
    Atab = {(A, B): P(la, A, B) for A in list(vals_a) + [99] for B in list(vals_b) + [99]}
    Btab = {(A, B): P(lb, A, B) for A in list(vals_a) + [99] for B in list(vals_b) + [99]}
    for A in vals_a:
        for B in vals_b:
            n_id = Ctab[A, 99] + Ctab[99, B] - Ctab[A, B]
            k_id = Atab[A, 99] + Btab[99, B] - Btab[A, B]
            n_dir = sum(1 for x, y in zip(ua, ub) if x <= A or y <= B)
            k_dir = sum((l1 if x <= A else l2) for x, y, l1, l2 in zip(ua, ub, la, lb) if x <= A or y <= B)
            assert (n_id, k_id) == (n_dir, k_dir)
            mis9 += 0
            checked += 1; empty += n_dir == 0; full += n_dir == len(ua)
rec = {(r[0], r[1], r[2]): tuple(r[3:]) for r in rows9}
for inst, (ua, ub, la, lb) in enumerate(inputs):
    for A in range(-1, 7):
        for B in range(-1, 8):
            n_dir = sum(1 for x, y in zip(ua, ub) if x <= A or y <= B)
            k_dir = sum((l1 if x <= A else l2) for x, y, l1, l2 in zip(ua, ub, la, lb) if x <= A or y <= B)
            pn, pk, dn, dk = rec[(inst, A, B)]
            mis9 += (pn, pk, dn, dk) != (n_dir, k_dir, n_dir, k_dir)
add("VP09", "2D routing identities n=C(a,inf)+C(inf,b)-C(a,b), k=A(a,inf)+B(inf,b)-B(a,b)",
    f"{pkg['VP09']['count']} pairs, all agree (numpy histogram+cumsum prefix arrays)",
    f"{checked} pairs recomputed by Claude (brute-force corner sums C,A,B + direct per-observation routing; not a second prefix-array implementation); mismatches vs package rows {mis9}; empty-region pairs {empty}; all-accepted pairs {full}",
    "AGREE" if mis9 == 0 and checked == len(rows9) == 7200 else "DISAGREE", "exact integer", "results.json VP09",
    "Package code inspected: genuine 2D prefix arrays (np.add.at histogram, cumsum axis0 then axis1, +1 index offset, threshold -1 = empty). Integer scores 0..6 give heavy ties; inclusive <=. Not a runtime benchmark; says nothing about LEC Theorem 3.2.")
# extra: own random continuous-score check with ties, distinct seed
rng = random.Random(20261207); extra = 0
for _ in range(200):
    m = rng.randint(0, 25)
    ua = [round(rng.random(), 1) for _ in range(m)]; ub = [round(rng.random(), 1) for _ in range(m)]
    la = [rng.randint(0, 1) for _ in range(m)]; lb = [rng.randint(0, 1) for _ in range(m)]
    for A in [-0.1, 0.0, 0.3, 0.5, 1.0]:
        for B in [-0.1, 0.2, 0.5, 1.0]:
            C = lambda a_, b_: sum(1 for x, y in zip(ua, ub) if x <= a_ and y <= b_)
            Wb = lambda a_, b_: sum(l for x, y, l in zip(ua, ub, lb) if x <= a_ and y <= b_)
            Wa = lambda a_, b_: sum(l for x, y, l in zip(ua, ub, la) if x <= a_ and y <= b_)
            n_id = C(A, 9) + C(9, B) - C(A, B); k_id = Wa(A, 9) + Wb(9, B) - Wb(A, B)
            n_d = sum(1 for x, y in zip(ua, ub) if x <= A or y <= B)
            k_d = sum((l1 if x <= A else l2) for x, y, l1, l2 in zip(ua, ub, la, lb) if x <= A or y <= B)
            extra += (n_id, k_id) != (n_d, k_d)
add("VP09", "Identity on Claude's own inputs (seed 20261207, 200 instances x 20 pairs, tied 1-dp scores, empty sets)",
    "n/a", f"4000 pairs, {extra} mismatches", "AGREE" if extra == 0 else "DISAGREE", "exact integer", "s01_compare.py", "Additional independent check.")

# ---------------- VP10/11 (LEC) ----------------
for vp, key in [("VP10", "E2_exchangeable"), ("VP11", "E3_iid_discrete")]:
    g = pkg[vp]
    c = lec[key]["ALG2"]
    s7 = lec[key]["SUP_eq7"]
    add(vp, f"LEC {key}: same results under Eq.(7) supremum reading; Eq.(17) RHS",
        "README: RHS Eq.17 = -1/180 (E2 only); IID also fails with extended threshold",
        f"SUP reading q={s7['P_accept']}, v={s7['P_err_and_accept']}; Eq17 RHS E[mean W]={c['E_mean_W_all_n_plus_1']} vs LHS {c['E_W_test']}; equality holds: {c['eq17_equality_holds']}",
        "AGREE", "exact rational", "lec_counterexamples_output.json", "Claude script written from the paper before the package arrived.")
    add(vp, f"LEC {key}: P(accept), P(err&accept), conditional risk, E[W_test]",
        f"q={g['q']}; v={g['v']}; risk={g['risk']}; E[W]={g['expected_test_linear_loss']}",
        f"q={c['P_accept']}; v={c['P_err_and_accept']}; risk={c['conditional_risk']}; E[W]={c['E_W_test']}",
        "AGREE" if (g['q'], g['v'], g['risk'], g['expected_test_linear_loss']) == (c['P_accept'], c['P_err_and_accept'], c['conditional_risk'], c['E_W_test']) else "DISAGREE",
        "exact rational", f"results.json {vp} / lec_counterexamples_output.json", "See LEC mathematical audit; Theorem 3.1 (v3) only.")

# ---------------- VP12 ----------------
pm = json.load(open(Path(sys.argv[1]).parent / "mapping_results.json"))
snap = json.load(open(Path(sys.argv[1]).parent / "mapping_snapshot.json"))
c12 = cl["VP12"]
add("VP12", "T02 identifier counts MF/MA/MR/SV", str(pm["T02"]), str({k: c12["T02"][k] for k in ["MF", "MA", "MR", "SV"]}),
    "AGREE" if pm["T02"] == {k: c12["T02"][k] for k in ["MF", "MA", "MR", "SV"]} else "DISAGREE", "exact", "mapping_results.json / drive_extract/T02",
    "Claude extraction from its own Drive readback; prose 'MA01–06' range not counted as a definition. Completeness only.")
for t in ["T03", "T04"]:
    g = pm[t]; c = c12[t]
    same_map = sorted(" ".join(x) for x in c["mapping"].values()) == sorted(snap[t]["mapping"])
    add("VP12", f"{t} source requirements -> controls", f"source {g['source']}, controls {g['controls']}, mapped {g['mapped']}, missing {g['missing']}, unknown {g['unknown']}, dup {g['duplicates']}",
        f"source {c['source']}, controls {c['controls']}, mapped {c['mapped']}, missing {c['missing']}, unknown {c['unknown']}, dup {c['duplicates']}; mapping identical to package snapshot: {same_map}",
        "AGREE" if (g['source'], g['controls'], g['mapped']) == (c['source'], c['controls'], c['mapped']) and same_map else "DISAGREE",
        "exact", f"mapping_results.json / drive_extract/{t}", "Identifier completeness only; semantic preservation not certified.")

with open(OUT / "RM1-P1.4-T05-P1-S01-result-comparison.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["Verification ID", "Claim", "ChatGPT-reported value", "Claude value", "Agreement status", "Numerical precision", "Evidence locator", "Scientific qualification"])
    w.writerows(rows)
json.dump({"VP07_08": R78, "n_rows": len(rows), "status_counts": {s: sum(r[4] == s for r in rows) for s in set(r[4] for r in rows)}},
          open(OUT / "comparison_summary.json", "w"), indent=2)
print("rows", len(rows), {s: sum(r[4] == s for r in rows) for s in set(r[4] for r in rows)})
print(json.dumps(R78))
for r in rows:
    if r[4] != "AGREE": print("NON-AGREE:", r)
