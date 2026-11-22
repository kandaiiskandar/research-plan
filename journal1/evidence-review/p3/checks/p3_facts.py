"""J1-P3 saved-artifact arithmetic and fact extraction (new script, D-025).

Stdlib only. Imports NO repository Python code. Reads saved CSV/JSON/log/Markdown artefacts and
the text of condition_comparison.py (as text, never imported). Opens no raw dataset rows, runs no
classifier, reconstructs nothing. Writes only under journal1/evidence-review/p3/outputs/.

Usage (from repository root): python3 -I -B journal1/evidence-review/p3/checks/p3_facts.py
"""
import csv, hashlib, itertools, json, os, re, sys

ROOT = os.getcwd()
OUT = os.path.join("journal1", "evidence-review", "p3", "outputs")
S4 = "research_audits/A18_1_step4_20261121"
P0 = "journal1/evidence-review/p0_v0.2"
P1 = "journal1/evidence-review/p1"
P2 = "journal1/evidence-review/p2"
D7 = "journal1/evidence-review/dsc07"

checks = []   # one row per arithmetic / consistency check
facts = {}
read_log = []  # (path, scope)


def rd_csv(p, scope="full"):
    read_log.append((p, scope))
    with open(p, encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def rd_json(p, scope="full"):
    read_log.append((p, scope))
    with open(p, encoding="utf-8") as fh:
        return json.load(fh)


def rd_text(p, scope="full"):
    read_log.append((p, scope))
    with open(p, encoding="utf-8") as fh:
        return fh.read()


def pct(n, d, k=4):
    return round(100.0 * n / d, k)


def chk(cid, exp, quantity, computed, reference, ref_locator, formula, tier, note=""):
    ok = computed == reference
    checks.append(dict(check_id=cid, exp_id=exp, quantity=quantity, computed=computed,
                       reference=reference, reference_locator=ref_locator, formula=formula,
                       outcome="MATCH" if ok else "MISMATCH", evidence_tier=tier, note=note))
    return ok


# ---------------------------------------------------------------- saved sources
occ = {r["item_id"]: r for r in rd_csv(f"{S4}/04_state_occupancy.csv")}
dec = {r["item_id"]: r for r in rd_csv(f"{S4}/05_component_risk_decomposition.csv")}
pol = {r["item_id"]: r for r in rd_csv(f"{S4}/06_policy_pairwise_divergence.csv")}
sens = rd_csv(f"{S4}/08_sensitivity_and_secondary_results.csv")
sensd = {r["item_id"]: r for r in sens}
p2 = rd_json(f"{P2}/outputs/p2_gt_slot_audit.json")
p2t = rd_json(f"{P2}/08_TEST_RESULTS.json")
p0 = rd_json(f"{P0}/checks/p0_small_checks_output.json")
p1 = {r["result_id"]: r for r in rd_csv(f"{P1}/03_COMPUTED_RESULTS.csv")}
pathA = rd_text(f"{S4}/pathA_threshold_sensitivity.log")
pathA_cc = rd_text(f"{S4}/pathA_condition_comparison.log")
cc_src = rd_text("scripts/condition_comparison.py", "text lines 75-105 (masks), parsed as text, not imported")

CFG = {"PRIMARY": {"N": 9135}, "RESOLUTION": {"N": 5935}}

# ---------------------------------------------------------------- P3-04 occupancy
for c in CFG:
    o = occ[f"OCC-{c}-departure_window"]
    s, ca, u, n = (int(o[k]) for k in ("n_SAFE", "n_CAUTION", "n_UNSAFE", "denominator"))
    v = p2["configs"][c]
    CFG[c].update(SAFE=s, CAUTION=ca, UNSAFE=u)
    chk(f"A01-{c}-sum", "EXP-01", f"{c} window SAFE+CAUTION+UNSAFE", s + ca + u, n,
        f"{S4}/04_state_occupancy.csv OCC-{c}-departure_window denominator", "sum of state counts", "ARITHMETIC_OVER_SAVED")
    chk(f"A01-{c}-p2", "EXP-01", f"{c} window state counts vs P2", [s, ca, u],
        [v["window_state_counts"][k] for k in ("SAFE", "CAUTION", "UNSAFE")],
        f"{P2}/outputs/p2_gt_slot_audit.json configs.{c}.window_state_counts", "equality of saved counts",
        "CROSS_CHECK_P2_CONFORMANCE")
    chk(f"A01-{c}-N", "EXP-01", f"{c} window N vs P1", n, int(p1[f"P1-06-{c}-window"]["value"]),
        f"{P1}/03_COMPUTED_RESULTS.csv P1-06-{c}-window", "equality", "CROSS_CHECK_P1_INDEPENDENT")
    chk(f"A01-{c}-pct", "EXP-01", f"{c} CAUTION percent", pct(ca, n), float(o["pct_CAUTION"]),
        f"{S4}/04_state_occupancy.csv pct_CAUTION", "100*CAUTION/N (4 dp)", "ARITHMETIC_OVER_SAVED")
    a = occ[f"OCC-{c}-all_hours"]
    CFG[c]["all_hours"] = {k: int(a[k]) for k in ("denominator", "n_SAFE", "n_CAUTION", "n_UNSAFE")}
    chk(f"A01-{c}-allhours-N", "EXP-01", f"{c} all-hours N vs P1 usable rows", int(a["denominator"]),
        int(p1[f"P1-04-{c}-usable"]["value"]), f"{P1}/03_COMPUTED_RESULTS.csv P1-04-{c}-usable", "equality",
        "CROSS_CHECK_P1_INDEPENDENT", "all-hours state split itself is Step 4 only (IMPORTED)")

# ---------------------------------------------------------------- P3-02/03 masks and identities
mask_lines = {}
for c in ("C0", "C1", "C2", "C3"):
    m = re.search(r'"%s":\s*\{SAFE:\s*(\w+),\s*CAUTION:\s*(\w+),\s*UNSAFE:\s*(\w+)\}' % c, cc_src)
    mask_lines[c] = m.groups() if m else None
sets = {}
for name in ("FULL", "RESTRICTED", "EMPTY"):
    m = re.search(r"^%s = frozenset\((.*)\)$" % name, cc_src, re.M)
    sets[name] = sorted(re.findall(r'"(\w+)"', m.group(1))) if m else None
facts["masks_text"] = {"cells": mask_lines, "sets": sets,
                        "locator": "scripts/condition_comparison.py lines 81-83 and 90-105 (text)"}
chk("A02-mask-C0", "EXP-01", "C0 cells", list(mask_lines["C0"]), ["FULL", "FULL", "FULL"], "condition_comparison.py:90", "text parse", "TEXT_READ_OF_FROZEN_CODE")
chk("A02-mask-C1", "EXP-01", "C1 cells", list(mask_lines["C1"]), ["FULL", "FULL", "EMPTY"], "condition_comparison.py:93", "text parse", "TEXT_READ_OF_FROZEN_CODE")
chk("A02-mask-C2", "EXP-01", "C2 cells", list(mask_lines["C2"]), ["FULL", "RESTRICTED", "EMPTY"], "condition_comparison.py:102", "text parse", "TEXT_READ_OF_FROZEN_CODE")
chk("A02-mask-C3", "EXP-11", "C3 cells equal C1 cells", list(mask_lines["C3"]), list(mask_lines["C1"]), "condition_comparison.py:99 vs :93", "text parse", "TEXT_READ_OF_FROZEN_CODE", "structural identity")
chk("A02-sets", "EXP-01", "FULL / RESTRICTED / EMPTY", [sets["FULL"], sets["RESTRICTED"], sets["EMPTY"]],
    [sorted(["Go", "Delay", "DepartureTime", "Duration"]), sorted(["Go", "Delay"]), []], "condition_comparison.py:81-83", "text parse", "TEXT_READ_OF_FROZEN_CODE")

FULL = ["Go", "Delay", "DepartureTime", "Duration"]
for c in CFG:
    n, ca, u = CFG[c]["N"], CFG[c]["CAUTION"], CFG[c]["UNSAFE"]
    exp = {"C0C1": u, "C0C2": ca + u, "C0C3": u, "C1C2": ca, "C1C3": 0, "C2C3": ca}
    for pr, e in exp.items():
        key = f"POL-{c}-{pr}"
        if key in pol:
            chk(f"A03-{c}-{pr}", "EXP-01" if pr != "C1C3" else "EXP-11", f"{c} {pr} divergence numerator",
                int(pol[key]["numerator"]), e, f"{S4}/06_policy_pairwise_divergence.csv {key}",
                "cells where the two masks differ: identity from the mask table", "IDENTITY_BY_CONSTRUCTION")
    # strict-subset counterargument: any X != FULL at CAUTION gives the same C1-vs-C2 divergence
    divs = {}
    for k in range(0, 5):
        for X in itertools.combinations(FULL, k):
            divs["{" + ",".join(X) + "}"] = ca if set(X) != set(FULL) else 0
    facts.setdefault("strict_subset_divergence", {})[c] = {
        "n_subsets": len(divs), "strict_subsets": sum(1 for X, v in divs.items() if v == ca),
        "divergence_for_every_strict_subset": ca, "divergence_for_FULL": 0,
        "formula": "Delta_L2(X) = (1/N) sum_i 1[A_C1(S_i) != A_X(S_i)] = n_CAUTION/N for every X subset FULL with X != FULL"}
    chk(f"A04-{c}-strict", "EXP-01", f"{c} strict subsets giving identical divergence", facts["strict_subset_divergence"][c]["strict_subsets"], 15,
        "enumeration of the 16 subsets of FULL", "count of X != FULL", "IDENTITY_BY_CONSTRUCTION",
        "the measured Delta_L2 cannot discriminate between any two restricted CAUTION vocabularies")

# ---------------------------------------------------------------- P3-05 attribution
for c in CFG:
    v = p2["configs"][c]["window_caution_binding"]
    bind = {}
    for g in ("g_w", "g_r", "g_o", "g_t", "g_m"):
        r = dec[f"DEC-{c}-{g}"]
        e, b, msk = int(r["enters_CAUTION"]), int(r["is_binding_component_of_final_CAUTION"]), int(r["CAUTION_masked_by_overriding_UNSAFE"])
        bind[g] = dict(enters_CAUTION=e, binds=b, masked_by_UNSAFE=msk, enters_UNSAFE=int(r["enters_UNSAFE"]))
        chk(f"A05-{c}-{g}-bind", "EXP-06", f"{c} {g} binding vs P2", b, v[g], f"{S4}/05 DEC-{c}-{g}; {P2} window_caution_binding", "equality", "CROSS_CHECK_P2_CONFORMANCE")
        chk(f"A05-{c}-{g}-entry", "EXP-06", f"{c} {g} enters = binds + masked", e, b + msk, f"{S4}/05 DEC-{c}-{g}", "enters_CAUTION == binding + masked_by_UNSAFE", "ARITHMETIC_OVER_SAVED")
    ties = int(dec[f"DEC-{c}-ties"]["is_binding_component_of_final_CAUTION"] or 0) if dec[f"DEC-{c}-ties"]["is_binding_component_of_final_CAUTION"] else 0
    chk(f"A05-{c}-sum", "EXP-06", f"{c} sum of bindings = CAUTION (no ties)", sum(x["binds"] for x in bind.values()), CFG[c]["CAUTION"],
        f"{S4}/05; 04", "sum over components", "ARITHMETIC_OVER_SAVED")
    chk(f"A05-{c}-ties", "EXP-06", f"{c} ties", p2["configs"][c]["window_caution_ties"], 0, f"{P2} window_caution_ties", "equality", "CROSS_CHECK_P2_CONFORMANCE")
    CFG[c]["binding"] = bind
    CFG[c]["shares_pct"] = {g: pct(x["binds"], CFG[c]["CAUTION"], 2) for g, x in bind.items() if x["binds"]}
    # P0-only all-hours/all-daylight quantities (IMPORTED_P0_AGENT_CHECK)
    q = p0[c]
    CFG[c]["p0_imported"] = {k: q[k] for k in ("daylight_caution_n", "daylight_caution_g_o_share_pct", "g_w_activations_all_hours", "g_w_activation_is_sole_max")}
    chk(f"A06-{c}-daycaution-den", "EXP-07", f"{c} all-daylight CAUTION denominator vs Step 4 all-hours CAUTION", q["daylight_caution_n"],
        CFG[c]["all_hours"]["n_CAUTION"], f"{P0}/checks/p0_small_checks_output.json; {S4}/04 OCC-{c}-all_hours",
        "equality (night cannot be CAUTION under max aggregation since g_t(night)=UNSAFE)", "CONSISTENCY_OF_TWO_IMPORTED_SOURCES",
        "denominator only; the 98.71/97.66 numerator was not saved and is not reconstructed")

# ---------------------------------------------------------------- P3-08 daylight denominators
for c in CFG:
    sl = p2["configs"][c]["slots"]
    den = sum(sl[h]["g_t_SAFE"] for h in ("5", "6", "7", "8", "9"))
    dca = sum(sl[h]["final_S"]["CAUTION"] for h in ("5", "6", "7", "8", "9") if sl[h]["g_t_SAFE"] == sl[h]["rows"]) + \
          sum(0 for h in ("5", "6"))
    dun = sum(sl[h]["final_S"]["UNSAFE"] for h in ("7", "8", "9"))
    days = p2["configs"][c]["window_days"]
    ref = sensd["SENS-018" if c == "PRIMARY" else "SENS-058"]
    CFG[c]["daylight"] = dict(den=den, formula=f"{sl['5']['g_t_SAFE']} + {sl['6']['g_t_SAFE']} + 3 x {days}", caution=dca, unsafe=dun)
    chk(f"A07-{c}-den", "EXP-04", f"{c} daylight-only denominator", den, int(ref["denominator"]), f"{S4}/08 {ref['item_id']}; {P2} slots",
        "sum of g_t_SAFE over slots 05-09", "ARITHMETIC_OVER_SAVED", "P2 slot counts come from the D-021 conformance recheck")
    chk(f"A07-{c}-caution", "EXP-04", f"{c} daylight CAUTION (slots 07-09; 05/06 have no daylight CAUTION)", dca, int(ref["n_CAUTION"]), f"{S4}/08 {ref['item_id']}", "sum", "ARITHMETIC_OVER_SAVED")
    chk(f"A07-{c}-unsafe", "EXP-04", f"{c} daylight UNSAFE", dun + sum(sl[h]["final_S"]["UNSAFE"] for h in ("6",) if False), int(ref["n_UNSAFE"]), f"{S4}/08 {ref['item_id']}", "sum over slots 07-09 (slot-06 daylight hours are SAFE)", "ARITHMETIC_OVER_SAVED")
    chk(f"A07-{c}-pct", "EXP-04", f"{c} daylight-only percent", pct(CFG[c]["CAUTION"], den), float(ref["delta_l2_pct"]), f"{S4}/08 {ref['item_id']}", "100*CAUTION/daylight den", "ARITHMETIC_OVER_SAVED")
    chk(f"A07-{c}-slot6", "EXP-04", f"{c} slot-06 daylight hours all SAFE", sl["6"]["final_S"]["SAFE"], sl["6"]["g_t_SAFE"], f"{P2} slots.6", "equality", "ARITHMETIC_OVER_SAVED")

# ---------------------------------------------------------------- P3-06 sensitivity
facts["sens_rows"] = len(sens)
cfgrows = [r for r in sens if r["W_C"] not in ("",)]
summ = [r for r in sens if r["W_C"] == ""]
uniq = {(r["config"], r["W_C"], r["W_U"], r["R_C"], r["R_U"], r["O_C"], r["O_U"], r["denominator"]) for r in cfgrows}
facts["sens_composition"] = {"rows": len(sens), "configuration_rows": len(cfgrows), "summary_rows": len(summ),
                             "distinct_parameter_sets": len(uniq), "summary_ids": [r["item_id"] for r in summ]}
chk("A08-rows", "EXP-02", "Step 4 08 rows", [len(sens), len(cfgrows), len(summ), len(uniq)], [82, 78, 4, 56],
    f"{S4}/08_sensitivity_and_secondary_results.csv", "row classification by empty W_C; distinct (config, thresholds, denominator)",
    "ARITHMETIC_OVER_SAVED", "78 configuration ROWS, not 78 program executions")
pa_runs = len(re.findall(r"(?m)^\s*PRIMARY wave model\s+common", pathA))
facts["pathA_common_lines"] = pa_runs
env = {}
for c, lo, hi in (("PRIMARY", 19, 38), ("RESOLUTION", 59, 78)):
    cells = [r for r in sens if lo <= int(r["item_id"][5:]) <= hi and r["config"] == c]
    src = [r for r in cells if r["O_C"] == "1.0" and r["O_U"] in ("1.25", "1.9")]
    vals = sorted(float(r["delta_l2_pct"]) for r in src)
    allv = sorted(float(r["delta_l2_pct"]) for r in cells)
    env[c] = dict(grid_cells=len(cells), sourced_cells=len(src), sourced_min=vals[0], sourced_max=vals[-1], grid_min=allv[0], grid_max=allv[-1],
                  sourced_n_min=min(int(r["n_CAUTION"]) for r in src), sourced_n_max=max(int(r["n_CAUTION"]) for r in src))
    ref_env = {"PRIMARY": (5.6705, 9.5567), "RESOLUTION": (4.2628, 6.6386)}[c]
    chk(f"A09-{c}-env", "EXP-02", f"{c} sourced small-vessel envelope", [len(src), vals[0], vals[-1]], [10, ref_env[0], ref_env[1]],
        f"{S4}/08 SENS-{lo:03d}..{hi:03d} (O_C=1.0, O_U in 1.25/1.9)", "min/max over sourced cells", "ARITHMETIC_OVER_SAVED", "deterministic range, not a confidence interval")
facts["envelopes"] = env

# slopes (D-008): both definitions, sources located
sl_ = {}
for c, a, b, n in (("PRIMARY", "SENS-012", "SENS-014", 9135), ("RESOLUTION", "SENS-052", "SENS-054", 5935)):
    ra, rb = sensd[a], sensd[b]
    pe = round((float(rb["delta_l2_pct"]) - float(ra["delta_l2_pct"])) / ((float(rb["O_C"]) - float(ra["O_C"])) / 0.05), 3)
    ep = p0[c]["O_C_endpoints_pct"]
    fu = round((ep["1.25"] - ep["0.8"]) / ((1.25 - 0.80) / 0.05), 3)
    sl_[c] = dict(paired_endpoint=pe, paired_endpoint_points=[(ra["O_C"], ra["O_U"], ra["n_CAUTION"]), (rb["O_C"], rb["O_U"], rb["n_CAUTION"])],
                  fixed_upper=fu, fixed_upper_endpoints=ep, fixed_upper_reported=p0[c]["O_C_slope_pp_per_0.05m"])
    chk(f"A10-{c}-paired", "EXP-02", f"{c} paired-endpoint secant per 0.05 m of O_C", pe, {"PRIMARY": -1.221, "RESOLUTION": -1.252}[c],
        f"{S4}/08 {a},{b}; publications/active/aai-2026/drafts/aai-2026-phase7-evidence-resolution.md:236-239", "(pct(1.25,1.5)-pct(0.75,1.25))/10",
        "ARITHMETIC_OVER_SAVED", "both O_C and O_U move between the endpoints")
    chk(f"A10-{c}-fixed", "EXP-02", f"{c} fixed-upper sweep per 0.05 m", fu, p0[c]["O_C_slope_pp_per_0.05m"],
        f"{P0}/checks/p0_small_checks_output.json O_C_endpoints_pct", "(pct(1.25)-pct(0.80))/9", "ARITHMETIC_OVER_IMPORTED_P0",
        "endpoints exist only in the P0 agent check; no Step 4 row at O_C=0.80; at O_C=1.25=O_U the CAUTION band is degenerate")
facts["slopes"] = sl_

# rainfall and wind sweeps (FND-10, FND-11) and wave pairs (FND-08)
for c, rlo, rhi, wlo, whi, (a, b) in (("PRIMARY", 2, 6, 7, 11, ("SENS-012", "SENS-014")), ("RESOLUTION", 42, 46, 47, 51, ("SENS-052", "SENS-054"))):
    base = sensd["SENS-001" if c == "PRIMARY" else "SENS-041"]
    rv = [float(sensd[f"SENS-{i:03d}"]["delta_l2_pct"]) for i in range(rlo, rhi + 1)] + [float(base["delta_l2_pct"])]
    wv = [int(sensd[f"SENS-{i:03d}"]["n_CAUTION"]) for i in range(wlo, whi + 1)]
    chk(f"A17-{c}-rain", "EXP-02", f"{c} R_C sweep spread (pp), incl. canonical 10.0", round(max(rv) - min(rv), 4), {"PRIMARY": 0.4817, "RESOLUTION": 0.7751}[c],
        f"{S4}/08 SENS-{rlo:03d}..{rhi:03d} + canonical", "max-min", "ARITHMETIC_OVER_SAVED")
    chk(f"A17-{c}-wind", "EXP-02", f"{c} W_C sweep CAUTION counts all equal canonical", sorted(set(wv)), [int(base["n_CAUTION"])],
        f"{S4}/08 SENS-{wlo:03d}..{whi:03d}", "distinct counts", "ARITHMETIC_OVER_SAVED", "wind boundary has no effect on window CAUTION in this record")
    chk(f"A17-{c}-wavepairs", "EXP-02", f"{c} wave pairs (0.75,1.25) and (1.25,1.5) percent", [float(sensd[a]["delta_l2_pct"]), float(sensd[b]["delta_l2_pct"])],
        {"PRIMARY": [14.7455, 2.5397], "RESOLUTION": [14.187, 1.6681]}[c], f"{S4}/08 {a},{b}", "saved", "ARITHMETIC_OVER_SAVED", "(1.25,1.5) also moves O_U")
    chk(f"A17-{c}-gt-unsafe", "EXP-06", f"{c} window hours with g_t = UNSAFE", int(dec[f"DEC-{c}-g_t"]["enters_UNSAFE"]),
        sum(p2["configs"][c]["slots"][h]["g_t_UNSAFE"] for h in ("5", "6", "7", "8", "9")), f"{S4}/05 DEC-{c}-g_t; {P2} slots g_t_UNSAFE",
        "equality with P2 per-slot sum", "CROSS_CHECK_P2_CONFORMANCE")

# vessel bands
for c, ids in (("PRIMARY", ("SENS-016", "SENS-017")), ("RESOLUTION", ("SENS-056", "SENS-057"))):
    for i, lab in zip(ids, ("medium", "big")):
        r = sensd[i]
        chk(f"A11-{c}-{lab}", "EXP-05", f"{c} {lab} vessel percent", pct(int(r["n_CAUTION"]), int(r["denominator"])), float(r["delta_l2_pct"]),
            f"{S4}/08 {i}", "100*n/N", "ARITHMETIC_OVER_SAVED", "medium O_U 2.8 m has no recorded derivation (N-018)" if lab == "medium" else "")

# ---------------------------------------------------------------- P3-07 common period
cpP, cpR = sensd["SENS-081"], sensd["SENS-082"]
cp = dict(primary_common_n=int(cpP["n_CAUTION"]), common_N=int(cpP["denominator"]), primary_common_pct=pct(int(cpP["n_CAUTION"]), int(cpP["denominator"])),
          res_pct=pct(266, 5935), full_primary_pct=pct(531, 9135))
cp["wave_product_term_pp"] = round(cp["primary_common_pct"] - cp["res_pct"], 4)
cp["record_length_term_pp"] = round(cp["full_primary_pct"] - cp["primary_common_pct"], 4)
cp["net_pp"] = round(cp["full_primary_pct"] - cp["res_pct"], 4)
cp["pathA_printed"] = re.search(r"PRIMARY wave model\s+common n=([\d,]+)\s+departure n=([\d,]+)\s+Delta_L2 ([\d.]+)%", pathA).groups()
cp["integers_rounding_to_6.45_over_5935"] = [k for k in range(0, 5936) if round(100 * k / 5935, 2) == 6.45]
facts["common_period"] = cp
chk("A12-cp", "EXP-03", "common-period terms (+wave product, -record, net)", [cp["primary_common_pct"], cp["wave_product_term_pp"], cp["record_length_term_pp"], cp["net_pp"]],
    [6.4532, 1.9713, -0.6404, 1.3309], f"{S4}/08 SENS-081/082; P0 FND-12", "differences of saved percentages", "ARITHMETIC_OVER_SAVED",
    "383 remains IMPORTED_FROZEN_RESULT (Step 4 Path B only); Path A printed 6.45 at 2 dp")
chk("A12-cp-unique", "EXP-03", "integers k with round(100k/5935,2)=6.45", cp["integers_rounding_to_6.45_over_5935"], [383],
    f"{S4}/pathA_threshold_sensitivity.log line 117", "enumeration", "ARITHMETIC_OVER_SAVED", "consistency only; not an independent count")

# ---------------------------------------------------------------- P3-08 missingness
m = dict(missing_wave=int(p1["P1-05-RES-missing-wave"]["value"]), in_window=int(p1["P1-05-RES-missing-in-window"]["value"]),
         retained_den=int(p1["P1-05-RES-retained-denominator"]["value"]), illustration=float(p1["P1-05-RES-illustration"]["value"]))
chk("A13-res-retained", "EXP-01", "RES retained-denominator illustration", pct(266, 5935 + m["in_window"]), m["illustration"],
    f"{P1}/03 P1-05-RES-illustration", "100*266/(5935+5)", "ARITHMETIC_OVER_SAVED", "counterfactual (D-016); never mixed with the 5,935 complete-case figure")
facts["missingness"] = m

# ---------------------------------------------------------------- RQ1 artefacts
b5d = "data/journal1-layer3-prototype/batch5-fidelity-evaluation"
fr = rd_json(f"{b5d}/fidelity-results.json")
ras = rd_csv(f"{b5d}/rule-activation-summary.csv")
adv = sum(int(r["advisories_generated"]) for r in ras)
types = sorted({r["conclusion_type"] for r in ras if int(r["advisories_generated"]) > 0})
facts["batch5"] = dict(episodes=fr["F2"]["episodes_evaluated"], with_advisory=fr["F2"]["episodes_with_advisory"], advisory_records=fr["F2"]["advisory_records"],
                       F1_violations=fr["F1"]["violations"], F2_violations=fr["F2"]["violation_count"], generated_types=types,
                       deferred=[r["rule_id"] for r in ras if r["implementation_status"] != "IMPLEMENTED"])
chk("A14-b5-records", "EXP-12", "advisory records = sum of rule advisories", adv, fr["F2"]["advisory_records"], f"{b5d}/rule-activation-summary.csv; fidelity-results.json F2",
    "sum", "ARITHMETIC_OVER_SAVED", "synthetic enumerated episodes")
chk("A14-b5-types", "EXP-12", "generated conclusion types", types, ["Delay"], f"{b5d}/rule-activation-summary.csv", "distinct types with advisories > 0", "ARITHMETIC_OVER_SAVED")
chk("A14-b5-none", "EXP-12", "episodes with no advisory", fr["F2"]["episodes_evaluated"] - fr["F2"]["episodes_with_advisory"], 48, f"{b5d}/fidelity-results.json", "292-244", "ARITHMETIC_OVER_SAVED")
facts["p2_tests"] = {k: p2t[k] for k in ("tests_run", "passed", "failed", "errors", "skipped", "module", "exit_status")}
chk("A15-tests", "EXP-13", "Layer 3 unittest run", [p2t["tests_run"], p2t["passed"], p2t["failed"], p2t["errors"]], [139, 139, 0, 0], f"{P2}/08_TEST_RESULTS.json",
    "saved run record", "CROSS_CHECK_P2_EXECUTED_TEST", "engine/rule tests only; not classifier tests; no coverage measured")
s3 = rd_json("research_audits/A18_1_step3_20261121/audit_status.json")
facts["step3"] = s3.get("tests")

# ---------------------------------------------------------------- developmental / excluded
a182 = "research_audits/A18_2_CFB_v0_1_20261121/05_exclusion_and_incremental_binding.csv"
read_log.append((a182, "full (saved experiment output; not raw data)"))
cnt, rows = {}, 0
with open(a182, encoding="utf-8", newline="") as fh:
    for r in csv.DictReader(fh):
        rows += 1
        if r["policy"] == "C2" and r["excluded"] == "True" and r["proposal_valid"] == "True" and r["state"] == "CAUTION":
            cnt[r["advisor"]] = cnt.get(r["advisor"], 0) + 1
facts["a18_2"] = dict(rows=rows, c2_excluded_valid_caution=cnt)
chk("A16-a182-rows", "EXP-15", "ledger rows = 9135 x 6 advisors x 4 policies", rows, 9135 * 6 * 4, a182, "count", "ARITHMETIC_OVER_SAVED")
chk("A16-a182-B2", "EXP-15", "B2 valid proposals excluded by C2 at CAUTION", cnt.get("B2-FROZEN-VARYING", 0), 227, a182, "count policy=C2, excluded, valid, state=CAUTION",
    "ARITHMETIC_OVER_SAVED", "simulated heuristic; D-009 undecided; C1 admits all valid CAUTION proposals by mask")
ar = rd_json("research_audits/A18_2_R_reconciliation_20261122/audit_status.json")
facts["a18_2r"] = {k: v.get("verdict") for k, v in ar.get("resolution", {}).items()}
nd = rd_json("research/non-degeneracy/n1-n4-results.json")
facts["nondegeneracy"] = {k: v for k, v in nd.items() if k.endswith("PASS") or "PASS_" in k}
cr = rd_text("research/non-degeneracy/causal/causal-replication-results.md", "targeted: lines with leakage conclusion")
facts["causal_leakage_line"] = next((ln.strip()[:240] for ln in cr.splitlines() if "leakage" in ln and "percentage points" in ln), None)
ev = rd_json("data/journal1-canonical-consistency-sync/empirical-verification.json")
evs = json.dumps(ev)
mm = re.search(r'"transitions": "([^"]+)"', evs)
facts["exp18_trace"] = mm.group(1) if mm else None
facts["exp18_g_o_doc"] = (re.search(r'"g_o": "([^"]+)"', evs) or [None, None])[1] if re.search(r'"g_o": "([^"]+)"', evs) else None
e5 = rd_json("data/journal1-e5-benchmark/latency-results.json")
facts["e5"] = {k: e5[k] for k in ("run_type", "scientific_status", "target_hardware_evidence")}
a184 = rd_text("research_audits/A18_4_pass3A_r2/09_A18_4_PASS3A_EXECUTION_REPORT.md", "targeted: status table lines 15-25")
facts["a18_4_status"] = [ln.strip() for ln in a184.splitlines()[14:25] if "HOLD" in ln]
raw_dir = "research_audits/A18_4_pass3A_r2/raw"
facts["a18_4_raw_files"] = sum(len(f) for _, _, f in os.walk(raw_dir)) if os.path.isdir(raw_dir) else None
facts["a18_3_folder_exists"] = any(d.startswith("A18_3") for d in os.listdir("research_audits"))

facts["configs"] = CFG
facts["read_log"] = read_log
os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, "p3_facts.json"), "w", encoding="utf-8") as fh:
    json.dump(facts, fh, indent=1, sort_keys=True, default=str)
with open(os.path.join(OUT, "p3_arithmetic_checks.csv"), "w", encoding="utf-8", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(checks[0].keys()))
    w.writeheader()
    for c in checks:
        w.writerow({k: (json.dumps(v) if isinstance(v, (list, dict)) else v) for k, v in c.items()})
bad = [c["check_id"] for c in checks if c["outcome"] != "MATCH"]
print(len(checks), "checks;", len(checks) - len(bad), "MATCH;", len(bad), "MISMATCH", bad)
