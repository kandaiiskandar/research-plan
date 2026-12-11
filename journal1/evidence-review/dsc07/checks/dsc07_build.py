"""DSC-07 builder: evaluates the hand-authored audit units against saved artefacts and writes the
machine-generated package tables (03, 04, 05, 08, 09, 01 and outputs/*). Read-only on the repository.
No A18.1 file is imported or run. Run from the repo root: python3 -I -B journal1/evidence-review/dsc07/checks/dsc07_build.py"""
import collections, csv, json, os, re, sys, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
assert sys.dont_write_bytecode, "run with python3 -B"
import dsc07_facts as FX
import dsc07_units_r2 as U2, dsc07_units_r3 as U3, dsc07_units_r4 as U4

P = "journal1/evidence-review/dsc07/"
REPORTS = {"R2": ("research_audits/A18_1_step2_20261121/10_A18_1_STEP2_AUDIT_REPORT.md", U2, 2),
           "R3": ("research_audits/A18_1_step3_20261121/10_A18_1_STEP3_REPORT.md", U3, 3),
           "R4": ("research_audits/A18_1_step4_20261121/11_A18_1_STEP4_REPORT.md", U4, 4)}
F = FX.build()

# ---------------------------------------------------------------- token extraction (for coverage)
STRIP = [r"`[^`]*\.(?:py|md|csv|json|txt|log)[^`]*`", r"[\w./-]+\.(?:py|md|csv|json|txt|log)(?::[\d,\-–]+)*",
         r"\b[0-9a-f]{12,}\b", r"review v\d+(?::[\d,]+)?", r"\bv\d+:\d+(?:,\d+)*", r"\bC\.\d+(?:\.\d+)*[a-z]?",
         r"\b(?:Step|Table|Pass|Level|Path|Sample|section|§)\s*\d+\b", r"^#+\s*\d+(?:\.\d+)*\.?",
         r"\b[A-Z]{1,5}-?\d+[a-z]?(?:\s*[–/-]\s*[A-Z]{1,5}-?\d+)*\b", r"\bg_[a-z]\b", r"Δ_L2", r"Delta_L2", r"\bO_[CU]\b", r"\b[WR]_[CU]\b",
         r"\bR2\b|\bR3\b|\bR4\b", r"\bF\d+\b", r"A_AI", r"\bpp\b"]
def tokens(s):
    for p in STRIP: s = re.sub(p, " ", s)
    out = re.findall(r"\d{4}-\d{2}-\d{2}(?:T\d{2}:\d{2})?", s); s = re.sub(r"\d{4}-\d{2}-\d{2}(?:T\d{2}:\d{2})?", " ", s)
    out += re.findall(r"\b\d{2}:\d{2}\b", s); s = re.sub(r"\b\d{2}:\d{2}\b", " ", s)
    out += re.findall(r"(?<![\w.])[−-]?\d[\d,]*(?:\.\d+)?%?", s)
    return [norm(t) for t in out if norm(t)]
def norm(t): return t.replace("−", "").replace("-", "", 1) if re.match(r"^[−-]\d", t) else t.rstrip(",").replace(",", "").rstrip("%").replace("−", "")
def norm_list(tokstr): return [norm(t) for t in tokstr.split("|") if t]

def kind(l):
    s = l.strip()
    if not s: return "blank"
    if s == "---": return "rule"
    if s.startswith("#"): return "heading"
    if s.startswith("```"): return "code-fence"
    if s.startswith("|") and re.fullmatch(r"\|[\s:|-]+\|?", s): return "table-separator"
    if s.startswith("|"): return "table-row"
    if s.startswith(("- ", "* ")) or re.match(r"^\d+\.\s", s): return "bullet"
    if s.startswith(">"): return "quote"
    return "paragraph"

ENVN = {"F": F, "json": json, "re": re}
units, coverage, uncovered = [], [], []
for rk, (path, mod, step) in REPORTS.items():
    text = open(path, encoding="utf-8").read().split("\n")
    env = dict(ENVN); env.update({k: v for k, v in vars(mod).items() if isinstance(v, str)})
    byline = collections.defaultdict(list); n = 0
    in_code = False
    for (ln, claim, ctype, tok, checks, override, tier, note, sev, rq) in sorted(mod.UNITS, key=lambda u: u[0]):
        n += 1; uid = f"DSC07-{rk}-{n:03d}"
        res = []
        for c in checks:
            try: res.append(bool(eval(c, env)))
            except Exception as e: res.append(f"ERROR:{type(e).__name__}:{e}")
        allok = all(r is True for r in res)
        outcome = override if override else ("MATCH" if allok else "CONTRADICTED")
        if any(isinstance(r, str) for r in res) and not override: outcome = "INDETERMINATE"
        excerpt = text[ln - 1].strip()[:120]
        u = dict(unit_id=uid, report=rk, step=step, line=ln, excerpt=excerpt, claim=claim, claim_type=ctype, tokens=tok,
                 checks=" && ".join(checks), check_results=";".join(str(r) for r in res) if res else "", checks_all_true=allok if res else "",
                 outcome=outcome, evidence_tier=tier, note=note, severity=sev, rq=rq, override=bool(override))
        units.append(u); byline[ln].append(u)
    for i, l in enumerate(text, 1):
        k = kind(l)
        if k == "code-fence": in_code = not in_code; k2 = "code-fence"
        else: k2 = "code" if in_code else k
        us = byline.get(i, [])
        toks = collections.Counter(tokens(l)) if k2 not in ("blank", "rule", "table-separator", "code-fence") else collections.Counter()
        covered = collections.Counter()
        for u in us: covered.update(norm_list(u["tokens"]))
        miss = toks - covered
        if k2 in ("blank", "rule", "table-separator", "code-fence"): status = "STRUCTURAL"
        elif k2 == "heading" and not us: status = "STRUCTURAL_HEADING"
        elif k2 == "table-row" and not us and i > 1 and (text[i] if i < len(text) else "").strip().startswith("|") and re.fullmatch(r"\|[\s:|-]+\|?", (text[i] if i < len(text) else "").strip()): status = "TABLE_HEADER"
        elif not us: status = "UNINDEXED"
        elif all(u["outcome"] == "NOT_CHECKABLE" for u in us): status = "NOT_CHECKABLE_ONLY"
        else: status = "CLAIM_UNITS"
        coverage.append(dict(report=rk, line=i, line_kind=k2, coverage_status=status, unit_ids=";".join(u["unit_id"] for u in us),
                             numeric_tokens=sum(toks.values()), tokens_covered=sum(toks.values()) - sum(miss.values()),
                             uncovered_tokens=" ".join(sorted(miss.elements())), excerpt=l.strip()[:100]))
        if miss and status not in ("STRUCTURAL", "STRUCTURAL_HEADING", "TABLE_HEADER"): uncovered.append((rk, i, dict(miss), l.strip()[:90]))
        if status == "UNINDEXED": uncovered.append((rk, i, "UNINDEXED", l.strip()[:90]))

os.makedirs(P + "outputs", exist_ok=True)
def W(name, rows_, header=None):
    header = header or list(rows_[0].keys())
    with open(P + name, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=header, extrasaction="ignore"); w.writeheader(); w.writerows(rows_)
W("03_REPORT_CLAIM_INDEX.csv", units, ["unit_id", "report", "step", "line", "excerpt", "claim", "claim_type", "tokens", "outcome", "evidence_tier", "rq"])
W("04_CLAIM_VERIFICATION.csv", units, ["unit_id", "report", "line", "claim", "claim_type", "tokens", "checks", "check_results", "checks_all_true", "outcome", "override", "evidence_tier", "severity", "rq", "note"])
W("05_REPORT_COVERAGE_MATRIX.csv", coverage)
json.dump({"uncovered": uncovered}, open(P + "outputs/coverage_gaps.json", "w"), indent=1, default=str)

# ---------------------------------------------------------------- 08 independent recounts
def rc(i, what, num, den, expr, value, rounding, source, cat="ARITHMETIC_OVER_SAVED_OUTPUT"):
    return dict(recount_id=f"RC-{i:02d}", quantity=what, numerator=num, denominator=den, expression=expr, value=value, rounding=rounding, source_locator=source, evidence_tier=cat)
sl = lambda c, h, k: F["p2"]["configs"][c]["slots"][str(h)][k]
R = []
R.append(rc(1, "PRIMARY daylight-only denominator", "", "", "sum_{h=5..9} g_t_SAFE(h) = 0 + 55 + 1827 + 1827 + 1827", F["p2.daylight_den.P"], "exact", "P2 outputs/p2_gt_slot_audit.json configs.PRIMARY.slots.{5..9}.g_t_SAFE"))
R.append(rc(2, "RESOLUTION daylight-only denominator", "", "", "0 + 33 + 1187 + 1187 + 1187", F["p2.daylight_den.R"], "exact", "P2 ... configs.RESOLUTION.slots.{5..9}.g_t_SAFE"))
R.append(rc(3, "PRIMARY CAUTION at 05:00/06:00 (so all window CAUTION is in daylight)", "", "", "final_S CAUTION at 05 + 06", F["p2.caution_05_06"]["PRIMARY"], "exact", "P2 slots 5,6 final_S"))
R.append(rc(4, "PRIMARY daylight-only rate", 531, 5536, "100*531/5536", round(100 * 531 / 5536, 4), "4 dp", "R4 l.102; Step4 SENS-018; P2 RC-01"))
R.append(rc(5, "RESOLUTION daylight-only rate", 266, 3594, "100*266/3594", round(100 * 266 / 3594, 4), "4 dp", "R4 l.103; SENS-058; RC-02"))
R.append(rc(6, "g_t UNSAFE window hours PRIMARY (cross-check of Step4 DEC-PRIMARY-g_t enters_UNSAFE=3599)", "", "", "sum g_t_UNSAFE over 05..09", F["p2.gt_unsafe_win.P"], "exact", "P2 slots; Step4 05 DEC-PRIMARY-g_t"))
R.append(rc(7, "g_t UNSAFE window hours RESOLUTION (cf. 2341)", "", "", "sum g_t_UNSAFE over 05..09", F["p2.gt_unsafe_win.R"], "exact", "P2 slots; Step4 05 DEC-RESOLUTION-g_t"))
R.append(rc(8, "Common-period numerator consistent with Path A 6.45%", "", 5935, "{n : round(100n/5935,2)=6.45}", [n for n in range(5936) if round(100 * n / 5935, 2) == 6.45], "2 dp", "Step4 SENS-081; pathA_threshold_sensitivity.log 'Delta_L2 6.45%'", "IMPORTED_FROZEN_RESULT (consistency only)"))
R.append(rc(9, "Common-period PRIMARY rate", 383, 5935, "100*383/5935", round(100 * 383 / 5935, 4), "4 dp", "SENS-081", "IMPORTED_FROZEN_RESULT"))
for i, (a, b, lab) in enumerate([(6.4532, 4.4819, "product+co-location"), (5.8128, 6.4532, "record length"), (5.8128, 4.4819, "net")], 10):
    R.append(rc(i, "Decomposition " + lab, "", "", f"{a} - {b}", round(a - b, 4), "4 dp", "R4 l.143-145; 07 M-31, M-32"))
R.append(rc(13, "Sourced envelope PRIMARY (min, max, cells)", "", 9135, "min/max over SENS-019..038 with wave in {(1.0,1.25),(1.0,1.9)}", F["env.P"], "4 dp", "Step4 08"))
R.append(rc(14, "Sourced envelope RESOLUTION", "", 5935, "SENS-059..078 same waves", F["env.R"], "4 dp", "Step4 08"))
R.append(rc(15, "Full grid PRIMARY", "", 9135, "SENS-019..038 all waves", F["grid.P"], "4 dp", "Step4 08"))
R.append(rc(16, "Full grid RESOLUTION", "", 5935, "SENS-059..078 all waves", F["grid.R"], "4 dp", "Step4 08"))
R.append(rc(17, "Sensitivity CSV composition", "", "", "rows; configuration rows; summary rows; unique configurations", (F["s4.sens.n"], F["s4.sens.cfgrows"], F["s4.sens.summaryrows"], F["s4.sens.unique"]), "exact", "Step4 08"))
R.append(rc(18, "Step 3 fixtures: total; with original_result; expectation-only", "", "", "count over 06", (F["s3.fx.n"], F["s3.fx.orig"], F["s3.fx.n"] - F["s3.fx.orig"]), "exact", "Step3 06_boundary_test_cases.csv"))
R.append(rc(19, "R3 Table C printed category sum", "", "", "sum of fixture column, R3 lines 87-101", F["s3.tableC.sum"], "exact", "R3 lines 87-101 vs Step3 06 (62)"))
R.append(rc(20, "Step 3 parity: sample A (offset % 1000 == 0) / B / A CAUTION", "", "", "timestamp arithmetic", (F["s3.par.A"], F["s3.par.B"], F["s3.par.A.caution"]), "exact", "Step3 07"))
for i, (k, v) in enumerate([("requested->wind cell km", F["d.req.wind"]), ("requested->ERA5 km", F["d.req.era5"]), ("requested->MFWAM km", F["d.req.mfwam"]), ("requested->land km", F["d.req.land"]), ("wind<->ERA5 km", F["d.wind.era5"]), ("wind<->MFWAM km", F["d.wind.mfwam"]), ("ERA5<->MFWAM km", F["d.era5.mfwam"])], 21):
    R.append(rc(i, "Haversine " + k, "", "", "haversine, R=6371.0088 km, coordinates from Step2 02 metadata", v, "2 dp", "Step2 02_source_data_inventory meta_latitude/meta_longitude; collect_raw_v2.py:51-52"))
for i, (lab, num, den) in enumerate([("PRIMARY window CAUTION", 531, 9135), ("RESOLUTION window CAUTION", 266, 5935), ("PRIMARY C0vsC1", 3917, 9135), ("RESOLUTION C0vsC1", 2438, 5935), ("PRIMARY C0vsC2", 4448, 9135), ("RESOLUTION C0vsC2", 2704, 5935), ("PRIMARY all-hours CAUTION", 2091, 43848), ("RESOLUTION all-hours CAUTION", 1110, 28501), ("PRIMARY big", 115, 9135), ("PRIMARY medium", 179, 9135), ("RESOLUTION medium", 39, 5935), ("RESOLUTION big", 22, 5935), ("PRIMARY Yaakob 1.9", 842, 9135), ("RESOLUTION Yaakob 1.9", 361, 5935)], 28):
    R.append(rc(i, lab, num, den, f"100*{num}/{den}", round(100 * num / den, 4), "4 dp", "Step4 04/06/08 integer counts"))
W("08_INDEPENDENT_RECOUNTS.csv", R)

# ---------------------------------------------------------------- 09 manifest and hash checks
M = []
for step, key, man in (("Step2", "man2", "08_manifest_sha256.txt"), ("Step3", "man3", "12_SHA256SUMS.txt"), ("Step4", "man4", "13_SHA256SUMS.txt")):
    for j, e in enumerate(F[key], 1):
        M.append(dict(check_id=f"MH-{step}-{j:02d}", manifest=f"{step}/{man}", path=e["path"], listed_sha256=e["listed"], current_sha256=e["current"] or "",
                      status=e["status"], integrity_class="BYTE-STABILITY_ONLY" if e["status"] == "MATCH" else "MISMATCH_RECORDED_NOT_REWRITTEN",
                      run_provenance="RUN_PROVENANCE_UNVERIFIED", note="DSC-06: known mismatch" if e["status"] == "MISMATCH" else ""))
for p in ("research_audits/A18_1_step2_20261121/08_manifest_sha256.txt", "research_audits/A18_1_step3_20261121/12_SHA256SUMS.txt", "research_audits/A18_1_step3_20261121/audit_status.json",
          "research_audits/A18_1_step4_20261121/13_SHA256SUMS.txt", "research_audits/A18_1_step4_20261121/audit_status.json"):
    M.append(dict(check_id="MH-UNCOVERED", manifest="(none)", path=p, listed_sha256="", current_sha256=F["cur"][p], status="NOT_LISTED_IN_ANY_MANIFEST",
                  integrity_class="GIT_BLOB_ONLY", run_provenance="RUN_PROVENANCE_UNVERIFIED", note="integrity anchor is the Git blob at 8cea7c1 (see 01)"))
W("09_MANIFEST_AND_HASH_CHECKS.csv", M)

# ---------------------------------------------------------------- 01 source manifest
gitprov = {}
for r in csv.DictReader(open(P + "logs/git_provenance.tsv", encoding="utf-8"), delimiter="\t"): gitprov[r["path"]] = r
S = []
for p in sorted(gitprov):
    r = gitprov[p]
    role = "AUDIT_OBJECT (claim-indexed)" if p in [v[0] for v in REPORTS.values()] else ("SUPPORTING_ARTEFACT" if p.startswith("research_audits/") else "CITED_SOURCE (text-only)")
    acc = "TEXT_ONLY_NEVER_IMPORTED_OR_RUN" if p.endswith(".py") and p.startswith("research_audits/") else ("HASH_FROM_INTEGRITY_TABLE_ONLY" if p.startswith("data/") else "READ")
    S.append(dict(path=p, role=role, bytes=r["bytes"], sha256=F["cur"].get(p, r.get("sha256", "")), git_blob=r["blob"], first_commit=r["first_commit"], last_commit=r["last_commit"],
                  manifest_status=next((e["status"] for k in ("man2", "man3", "man4") for e in F[k] if e["path"] == p), "not listed"), access=acc))
W("01_SOURCE_MANIFEST.csv", S)

# ---------------------------------------------------------------- summary
oc = collections.Counter(u["outcome"] for u in units)
byrep = {rk: collections.Counter(u["outcome"] for u in units if u["report"] == rk) for rk in REPORTS}
cov = collections.Counter((c["report"], c["coverage_status"]) for c in coverage)
tok = {rk: (sum(c["numeric_tokens"] for c in coverage if c["report"] == rk and c["coverage_status"] not in ("STRUCTURAL", "STRUCTURAL_HEADING", "TABLE_HEADER")),
            sum(c["tokens_covered"] for c in coverage if c["report"] == rk and c["coverage_status"] not in ("STRUCTURAL", "STRUCTURAL_HEADING", "TABLE_HEADER"))) for rk in REPORTS}
errs = [u["unit_id"] for u in units if "ERROR" in u["check_results"]]
summary = dict(units=len(units), outcomes=dict(oc), by_report={k: dict(v) for k, v in byrep.items()}, coverage={f"{a}:{b}": n for (a, b), n in cov.items()},
               numeric_tokens_in_claim_lines=tok, check_errors=errs, unindexed_lines=[(a, b) for a, b, c, d in uncovered if c == "UNINDEXED"],
               override_units=sum(u["override"] for u in units), checks_false_under_override=[u["unit_id"] for u in units if u["override"] and u["checks_all_true"] is False])
json.dump(summary, open(P + "outputs/dsc07_summary.json", "w"), indent=1)
json.dump({u["unit_id"]: u for u in units}, open(P + "outputs/dsc07_units_evaluated.json", "w"), indent=1, default=str)
print(json.dumps(summary, indent=1, default=str)[:3000])
print("ERRORS:", [(u["unit_id"], u["line"], u["check_results"]) for u in units if "ERROR" in u["check_results"]])
print("UNCOVERED:", len(uncovered))
for x in uncovered[:80]: print(" ", x)
