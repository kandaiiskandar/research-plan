"""J1-P4 findings verification facts (new script, D-027). Stdlib only; imports NO repository code.

1. Verifies the P3 arithmetic-check file against the K3 hash and loads its 93 check results (reused, not repeated).
2. Runs NEW_P4_ARITH only for finding values that P3 did not check (M5/K3).
3. Runs TEXT_LOCATOR checks: confirms that a cited statement exists at the cited file/line range in frozen text
   (code is read as text, never imported or executed; no raw data rows are opened).
4. Resolves register rows (Step 2/3/4 registers, P1 missingness) cited by findings.
Writes only under journal1/evidence-review/p4/outputs/.
Usage (repository root): python3 -I -B journal1/evidence-review/p4/checks/p4_facts.py
"""
import csv, hashlib, json, os, re

OUT = os.path.join("journal1", "evidence-review", "p4", "outputs")
P3 = "journal1/evidence-review/p3"
S4 = "research_audits/A18_1_step4_20261121"
K3_SHA = "f334dd5445588bc712fa3c3019aa3a4ec71003e0dcdbcb18a308e95c3cf53d42"
read_log = []


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def rcsv(p, scope="full"):
    read_log.append((p, scope))
    return list(csv.DictReader(open(p, encoding="utf-8", newline="")))


def lines(p, scope):
    read_log.append((p, scope))
    return open(p, encoding="utf-8").read().splitlines()


def pct(n, d, k=4):
    return round(100.0 * n / d, k)


# ---------------------------------------------------------------- 1. P3 reuse
p3_sha = sha(f"{P3}/outputs/p3_arithmetic_checks.csv")
p3_checks = rcsv(f"{P3}/outputs/p3_arithmetic_checks.csv")
p3_ok = {c["check_id"]: c["outcome"] for c in p3_checks}
assert p3_sha == K3_SHA, "P3 arithmetic file hash differs from K3"
assert len(p3_ok) == 93 and set(p3_ok.values()) == {"MATCH"}

# ---------------------------------------------------------------- 2. NEW_P4_ARITH
new = []


def arith(cid, fnd, quantity, computed, reference, locator, formula, note=""):
    new.append(dict(check_id=cid, finding=fnd, kind="NEW_P4_ARITH", quantity=quantity, computed=computed, reference=reference,
                    outcome="MATCH" if computed == reference else "MISMATCH", locator=locator, formula=formula, note=note))


occ = {r["item_id"]: r for r in rcsv(f"{S4}/04_state_occupancy.csv")}
pol = {r["item_id"]: r for r in rcsv(f"{S4}/06_policy_pairwise_divergence.csv")}
dec = {r["item_id"]: r for r in rcsv(f"{S4}/05_component_risk_decomposition.csv")}
sens = {r["item_id"]: r for r in rcsv(f"{S4}/08_sensitivity_and_secondary_results.csv")}
for c, N in (("PRIMARY", 9135), ("RESOLUTION", 5935)):
    o = occ[f"OCC-{c}-departure_window"]
    s, u = int(o["n_SAFE"]), int(o["n_UNSAFE"])
    arith(f"N01-{c}", "FND-03", f"{c} SAFE / UNSAFE percent", [pct(s, N), pct(u, N)], [float(o["pct_SAFE"]), float(o["pct_UNSAFE"])],
          f"{S4}/04 OCC-{c}-departure_window", "100*n/N (4 dp)", "P3 checked CAUTION percent only (A01)")
    for pr in ("C0C1", "C0C2"):
        r = pol[f"POL-{c}-{pr}"]
        arith(f"N02-{c}-{pr}", "FND-05", f"{c} {pr} divergence percent", pct(int(r["numerator"]), int(r["denominator"])), float(r["percent"]),
              f"{S4}/06 POL-{c}-{pr}", "100*numerator/denominator", "P3 checked the numerator identity only (A03)")
    caut = int(o["n_CAUTION"])
    sh = [round(100 * int(dec[f"DEC-{c}-{g}"]["is_binding_component_of_final_CAUTION"]) / caut, 2) for g in ("g_o", "g_r")]
    arith(f"N03-{c}", "FND-18", f"{c} g_o / g_r binding shares (2 dp)", sh, {"PRIMARY": [97.55, 2.45], "RESOLUTION": [95.11, 4.89]}[c],
          f"{S4}/05 DEC-{c}-g_o/g_r", "100*binding/CAUTION", "P3 checked the binding counts and their sum only (A05)")
for c, lo, hi, ref in (("PRIMARY", 19, 38, (1.1056, 9.5567, 101, 873)), ("RESOLUTION", 59, 78, (0.1516, 6.6386, 9, 394))):
    cells = [sens[f"SENS-{i:03d}"] for i in range(lo, hi + 1)]
    v = sorted((float(r["delta_l2_pct"]), int(r["n_CAUTION"])) for r in cells)
    arith(f"N04-{c}", "FND-07", f"{c} full 20-cell grid min/max (pct, n)", [v[0][0], v[-1][0], v[0][1], v[-1][1]], list(ref),
          f"{S4}/08 SENS-{lo:03d}..{hi:03d}", "min/max over all 20 grid cells", "P3 checked the 10 sourced cells only (A09)")
arith("N05", "FND-15", "I_CF percent", pct(227, 9135), 2.4849, "research_audits/A18_2_CFB_v0_1_20261121/audit_status.json; P3 A16-a182-B2 (227)",
      "100*227/9135", "simulated heuristic; D-009 undecided")
pop = {r["item_id"]: r for r in rcsv(f"{S4}/03_population_reconciliation.csv")}
p1 = {r["result_id"]: r for r in rcsv("journal1/evidence-review/p1/03_COMPUTED_RESULTS.csv")}
arith("N06", "FND-37", "RES joined / rejected-null-wave / usable (Step 4 POP-02 vs P1)",
      [int(pop["POP-02"]["inner_join_rows"]), int(pop["POP-02"]["rejected_null_wave"]), int(pop["POP-02"]["usable_rows"])],
      [int(p1["P1-04-RESOLUTION-joined"]["value"]), int(p1["P1-05-RES-missing-wave"]["value"]), int(p1["P1-04-RESOLUTION-usable"]["value"])],
      f"{S4}/03 POP-02; p1/03 P1-04/P1-05", "equality of saved counts", "P1 is an independent stdlib recount (T-P1)")
miss = rcsv("journal1/evidence-review/p1/08_MISSINGNESS_AND_DSC12.csv")
blocks = [[r["group_start"], r["group_end"], r["group_hours"]] for r in miss
          if r["source_or_item"] == "D03" and r["field_or_quantity"].startswith("wave_height")]
arith("N07", "FND-37", "RES null-wave-height groups (start, end, hours)", blocks, [["2021-10-01T00:00", "2021-10-01T10:00", "11"]],
      "p1/08_MISSINGNESS_AND_DSC12.csv row D03 wave_height", "one contiguous group expected per FND-37", "P1 independent recount")
p0f = rcsv("journal1/evidence-review/p0_v0.2/04_Findings_Register.csv")
arith("N08", "ALL", "P0 v0.2 register sizes (FND, CLM, EXP)", [len(p0f), len(rcsv("journal1/evidence-review/p0_v0.2/06_Claims_Register.csv")),
      len(rcsv("journal1/evidence-review/p0_v0.2/03_Experiment_to_RQ_Matrix.csv"))], [38, 13, 21], "P0 v0.2 04/06/03", "row counts", "")

# ---------------------------------------------------------------- 3. TEXT_LOCATOR
tl = []


def loc(cid, fnd, path, lo, hi, pattern, regex=False):
    L = lines(path, f"targeted lines {lo}-{hi} (text)")
    seg = L[lo - 1:hi]
    hit = [lo + i for i, s in enumerate(seg) if (re.search(pattern, s) if regex else pattern in s)]
    tl.append(dict(check_id=cid, finding=fnd, kind="TEXT_LOCATOR", path=path, line_range=f"{lo}-{hi}", pattern=pattern,
                   found_at=";".join(map(str, hit)), outcome="FOUND" if hit else "NOT_FOUND", file_sha256=sha(path)))


CF, GT, HR = "scripts/canonical_figures.py", "scripts/canonical_gt.py", "scripts/historical_replay.py"
AC, LK, AI = "docs/canonical/appendix-c-formalisation.md", "docs/analysis/final-research-chain-lock.md", "docs/canonical/architecture-illustration.md"
loc("T01", "FND-38", CF, 127, 127, 'dropna(subset=["wave", "wind", "precip"])')
loc("T02", "FND-30", CF, 135, 135, 'd["wind"] > W_CAUTION')
loc("T03", "FND-30", CF, 137, 137, 'd["precip"] > R_CAUTION')
loc("T04", "FND-30", CF, 138, 138, 'd["wave"] >= lo')
loc("T05", "FND-21", CF, 140, 140, "g_m = np.full(len(d), SAFE)")
loc("T06", "FND-26", CF, 141, 141, "np.max(np.column_stack([g_w, g_r, g_m, g_o, g_t]), axis=1)")
loc("T07", "FND-33", GT, 92, 94, "t.dt.hour")
loc("T08", "FND-33", GT, 105, 105, "SAFE if (a <= hi < b) else UNSAFE")
loc("T09", "FND-22", GT, 97, 97, "fail-safe default")
loc("T10", "FND-28", HR, 246, 246, "A_AI[s] <= A_AI[s]")
loc("T11", "FND-26", AC, 675, 679, "Theorem C.1 (Totality of f over ideal domains)")
loc("T12", "FND-26", AC, 706, 712, "Theorem C.1b (Operational Totality)")
loc("T13", "FND-26", AC, 730, 736, "Corollary C.1b.1 (Fail-safe)")
loc("T14", "FND-27", AC, 842, 846, "Theorem C.2 (Monotonicity of A_AI)")
loc("T15", "FND-27", AC, 874, 878, "Corollary C.2 (Strict Monotonicity)")
loc("T16", "FND-28", AC, 906, 910, "Theorem C.3 (Safety Dominance Property)")
loc("T17", "FND-31", AC, 607, 607, "LOA")
loc("T18", "FND-31", AC, 607, 607, "small (< 10 GRT)")
loc("T19", "FND-32", AC, 611, 611, "medium (10–25 GRT)")
loc("T20", "FND-32", AC, 611, 611, r"[Ii]nterpolat", regex=True)
loc("T21", "CLM-07", LK, 44, 52, "RQ1 — Operational specification")
loc("T22", "CLM-01", LK, 44, 52, "RQ2 — Empirical characterisation and robustness")
loc("T23", "CLM-06", LK, 44, 52, "RQ3 — Structural warrant of the multi-component classifier")
loc("T24", "FND-29", LK, 203, 203, "Four boundaries sourced")
loc("T25", "FND-29", LK, 203, 203, "three load-bearing choices researcher-defined")
loc("T26", "CLM-09", LK, 79, 79, "is a researcher-defined design choice")
loc("T27", "CLM-09", LK, 81, 81, "Gao (2024) and Rahim et al. (2024)")
loc("T28", "CLM-09", LK, 81, 81, "architecture-illustration.md")
loc("T29", "CLM-09", AI, 190, 210, "Gao (2024)")
loc("T30", "CLM-09", AI, 1, 10_000, "Rahim")
loc("T31", "CLM-09", LK, 315, 315, "domain rationale")
loc("T32", "FND-11", LK, 109, 120, r"(?i)structural zero", regex=True)

# ---------------------------------------------------------------- 4. register rows
regs = []


def reg(cid, fnd, path, key, col_hint):
    rows = rcsv(path, f"row {key}")
    r = next((x for x in rows if list(x.values())[0] == key), None)
    regs.append(dict(check_id=cid, finding=fnd, kind="REGISTER_ROW", path=path, row=key, outcome="FOUND" if r else "NOT_FOUND",
                     excerpt=(" | ".join(str(v) for v in list(r.values())[1:4])[:220] if r else ""), file_sha256=sha(path)))


reg("R01", "FND-16", f"{S4}/10_discrepancy_blocker_register.csv", "B-05", "finding")
reg("R02", "FND-17", f"{S4}/10_discrepancy_blocker_register.csv", "B-08", "finding")
reg("R03", "FND-36", "research_audits/A18_1_step2_20261121/09_discrepancy_and_blocker_register.csv", "D-07", "")
reg("R04", "FND-35", "research_audits/A18_1_step2_20261121/09_discrepancy_and_blocker_register.csv", "D-08", "")
reg("R05", "FND-12", "research_audits/A18_1_step2_20261121/09_discrepancy_and_blocker_register.csv", "D-12", "")
reg("R06", "FND-31", "research_audits/A18_1_step3_20261121/05_rule_assumptions_and_discrepancies.csv", "A-03", "")
reg("R07", "FND-28", "research_audits/A18_1_step3_20261121/05_rule_assumptions_and_discrepancies.csv", "A-07", "")
reg("R08", "FND-33", "research_audits/A18_1_step3_20261121/05_rule_assumptions_and_discrepancies.csv", "A-10", "")
reg("R09", "FND-37", f"{S4}/03_population_reconciliation.csv", "POP-02", "")
reg("R10", "FND-24", "journal1/evidence-review/dsc07/06_DISCREPANCIES.csv", "DSC07-01", "")
reg("R11", "FND-34", "journal1/evidence-review/p2/11_DISCREPANCIES.csv", "DSC-P2-07", "")

# '201 days' / '85-123 events' (FND-17): search saved audit artefacts only
hits = []
for root in (S4, "research_audits/A18_1_step2_20261121", "research_audits/A18_1_step3_20261121", "journal1/evidence-review/p1",
             "journal1/evidence-review/p2", "journal1/evidence-review/dsc07", "journal1/evidence-review/p3"):
    for dp, dn, fn in os.walk(root):
        for f in fn:
            if f.endswith((".csv", ".json", ".md", ".log", ".txt")):
                p = os.path.join(dp, f)
                t = open(p, encoding="utf-8", errors="replace").read()
                if re.search(r"201 days|85[-–]123", t):
                    hits.append(p)
facts = dict(p3_arith_sha=p3_sha, p3_checks=len(p3_ok), new_arith=new, text_locators=tl, register_rows=regs,
             fnd17_event_count_hits_in_saved_audits=sorted(hits), read_log=read_log)
os.makedirs(OUT, exist_ok=True)
json.dump(facts, open(os.path.join(OUT, "p4_facts.json"), "w", encoding="utf-8"), indent=1, default=str)
allrows = new + tl + regs
keys = ["check_id", "finding", "kind", "quantity", "computed", "reference", "path", "line_range", "row", "pattern", "found_at", "excerpt", "locator", "formula", "outcome", "note", "file_sha256"]
with open(os.path.join(OUT, "p4_new_checks.csv"), "w", encoding="utf-8", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=keys)
    w.writeheader()
    for r in allrows:
        w.writerow({k: (json.dumps(r[k]) if isinstance(r.get(k), (list, dict)) else r.get(k, "")) for k in keys})
bad = [r["check_id"] for r in allrows if r["outcome"] not in ("MATCH", "FOUND")]
print(f"P3 reuse: {len(p3_ok)} checks, sha OK; new arith {len(new)}; text locators {len(tl)}; register rows {len(regs)}; not MATCH/FOUND: {bad}; FND-17 hits: {len(hits)}")
