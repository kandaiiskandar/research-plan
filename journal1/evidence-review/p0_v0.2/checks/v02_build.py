"""J1-P0 v0.2 build: copy P0 v0.1 and apply the C-01 to C-10 amendments.

Read-only with respect to v0.1: it reads journal1/evidence-review/p0/ and writes
only into journal1/evidence-review/p0_v0.2/. Every text edit is an exact
replacement asserted to match exactly once, so a silent no-op is impossible:
if any target text is missing or ambiguous, the script stops before writing.

Run from the repository root:  python3 -I journal1/evidence-review/p0_v0.2/checks/v02_build.py
"""
import csv, io, shutil, sys
from pathlib import Path

ROOT = Path.cwd()
SRC = ROOT / "journal1/evidence-review/p0"
DST = ROOT / "journal1/evidence-review/p0_v0.2"
assert SRC.is_dir() and (SRC / "SHA256SUMS.txt").is_file(), "run from the repository root"

out = {}          # relative path -> new text (written only if every edit succeeds)
log = []          # change records: (file, change id, description)


def read(rel):
    return (SRC / rel).read_text(encoding="utf-8")


def rep(text, old, new, rel, cid, what):
    n = text.count(old)
    if n != 1:
        sys.exit(f"STOP {rel} {cid}: expected 1 match, found {n}: {old[:70]!r}")
    log.append((rel, cid, what))
    return text.replace(old, new)


# ---------------------------------------------------------------- dossiers
HDR_NOTE = ("\n> **v0.2** (2026-11-22) amends v0.1 for the ChatGPT review J1_P0_REVIEW_CHATGPT_v0.1 "
            "(corrections C-01 to C-10) and the researcher decisions of 22 Nov. v0.1 is preserved "
            "unchanged in `../p0/` (commit cdb096f). Every change is listed in `10_CHANGELOG.md`. "
            "Verification tiers T1 to T4 are defined in `00_README.md`.\n")

C06 = (" · C-06: hashes establish byte integrity only, not provider authenticity, issued-forecast "
       "availability, timestamp meaning, ground truth or safety (LIM-01, LIM-10).")

# RQ1
rel = "J1_RQ1_Evidence_Dossier_v0.1.md"; t = read(rel)
t = rep(t, "# J1 RQ1 Evidence Dossier v0.1 —", "# J1 RQ1 Evidence Dossier v0.2 —", rel, "HDR", "version in title")
t = rep(t, "IDs refer to `02_Research_Evidence_Inventory.csv` (INV),",
        HDR_NOTE.strip() + "\n\nIDs refer to `02_Research_Evidence_Inventory.csv` (INV), `08_Source_vs_Designer_Inventory.csv` (SD),",
        rel, "HDR", "v0.2 note; SD register added")
t = rep(t, "| FND-29 | Sourced vs researcher-defined elements enumerated | RESEARCHER_DEFINED | Counts inconsistent (DSC-04) |",
        "| FND-29 | Sourced vs researcher-defined elements; for the enumeration see `08_Source_vs_Designer_Inventory.csv` (34 itemised elements, no count of load-bearing choices asserted) | RESEARCHER_DEFINED | v0.1 counts inconsistent (DSC-04); itemised in v0.2, awaiting review |",
        rel, "C-02", "FND-29 points to the itemised inventory")
t = rep(t, "| FND-30 | Operator asymmetry (wave inclusive, wind and rain strict) | VERIFIED_FROM_CODE | P0 code read |",
        "| FND-30 | Operator asymmetry (wave inclusive, wind and rain strict) | VERIFIED_FROM_CODE | P0 code read |\n"
        "| FND-38 | The replay drops rows with a null input after the join instead of resolving them to ⊥ → UNSAFE (11 RESOLUTION hours) | VERIFIED_FROM_CODE | P0 v0.2 code read, `canonical_figures.py:127` (DSC-12, SD-23) |",
        rel, "NEW", "FND-38 added")
t = rep(t, "so it says nothing about informativeness.",
        "so it says nothing about informativeness · The replay excludes null-input rows instead of classifying them UNSAFE, which is what the fail-safe contract would do in deployment (FND-38, DSC-12)" + C06,
        rel, "C-06", "limits carried; DSC-12 noted")
t = rep(t, "DSC-01 (RQ status) · DSC-04 (enumeration counts) · DSC-05 (2.8 m boundary has no recorded derivation).",
        "DSC-01 (RQ status; locked RQ1–RQ3 provisional, older sets superseded for this chain, no supervisor approval evidenced, C-10) · DSC-04 (itemised in v0.2 with no predetermined count; awaiting review) · DSC-05 (2.8 m boundary has no recorded derivation) · DSC-12 (replay drop rule versus the fail-safe contract).",
        rel, "C-02/C-10", "contradictions updated")
t = rep(t, "For the second clause, the documents name sourced boundaries (MET wind categories, MET *Ribut Petir*, JPS/DID *Light*, Jeong & Im's 1.0 m onset, Yaakob's 1.25 m ceiling, COLREGs Rule 20(b)) and researcher-defined choices (at least `A_AI(CAUTION) = {Go, Delay}`, `night ⇒ UNSAFE`, three-state cardinality). The exact enumeration needs reconciling (DSC-04) before it is stated as an answer.",
        "For the second clause, `08_Source_vs_Designer_Inventory.csv` itemises 34 specification elements by source class, and records for each whether it affects the formal contract, classification, evaluation or reporting. The picture is mixed rather than a clean split. Some boundaries carry an official or literature value (MET wind Categories 1 and 2, MET *Ribut Petir*, MET Category 1 maximum, JPS/DID *Light*, Jeong & Im's 1.0 m onset, Yaakob's 1.25 m ceiling, COLREGs Rule 20(b)). Several of those values are applied through a designer choice (an LOA-based source on a GRT class, the operational ceiling rather than the failure point, JPS/DID where MET is silent). Others are researcher-defined outright, for example `A_AI(CAUTION) = {Go, Delay}`, `night ⇒ UNSAFE`, three-state cardinality, the departure window, `D = {m}` and the 2.8 m medium boundary. No count of load-bearing choices is asserted.",
        rel, "C-02", "candidate answer uses the inventory, no forced count")
t = rep(t, "CLM-08 (provenance enumeration) waits on DSC-04 and DSC-05.",
        "CLM-08 (provenance) is **withheld** until the inventory has been independently reviewed and DSC-05 is resolved (C-02). Other RQ1 formal results remain conditional on the stated contract and assumptions A1–A4.",
        rel, "C-02", "CLM-08 withheld")
t = rep(t, "| Enumeration counts | Researcher reconciles DSC-04 |",
        "| Enumeration | Itemised in `08_Source_vs_Designer_Inventory.csv` (v0.2); independent review needed before CLM-08 is released |",
        rel, "C-02", "gap row updated")
out["J1_RQ1_Evidence_Dossier_v0.2.md"] = t

# RQ2
rel = "J1_RQ2_Evidence_Dossier_v0.1.md"; t = read(rel)
t = rep(t, "# J1 RQ2 Evidence Dossier v0.1 —", "# J1 RQ2 Evidence Dossier v0.2 —", rel, "HDR", "version in title")
t = rep(t, "IDs refer to the package registers (INV, EXP, FND, DSC, LIM, CLM).",
        HDR_NOTE.strip() + "\n\nIDs refer to the package registers (INV, EXP, FND, DSC, LIM, CLM, SD).", rel, "HDR", "v0.2 note")
t = rep(t, "| FND-01 Δ_L2 PRIMARY | 5.8128% | 531 / 9,135 | Original, Step 4 Path B, P0 CHK-05 |",
        "| FND-01 Δ_L2 PRIMARY | 5.8128% | 531 / 9,135 | T1 original script; T2b Step 4 Path B; T3 P0 CHK-05; T4 inspected |", rel, "C-01", "explicit tiers")
t = rep(t, "| FND-02 Δ_L2 RESOLUTION | 4.4819% | 266 / 5,935 | Same three paths |",
        "| FND-02 Δ_L2 RESOLUTION | 4.4819% | 266 / 5,935 | T1; T2b; T3; T4 inspected |", rel, "C-01", "explicit tiers")
t = rep(t, "| FND-03 states (PRIMARY) | 51.31 / 5.81 / 42.88% | 4,687 / 531 / 3,917 of 9,135 | Same three paths |",
        "| FND-03 states (PRIMARY) | 51.31 / 5.81 / 42.88% | 4,687 / 531 / 3,917 of 9,135 | T1; T2b; T3; T4 inspected |", rel, "C-01", "explicit tiers")
t = rep(t, "| FND-12 common period | 6.4532% vs 4.4819%; +1.97 / −0.64 / net 1.33 pp | 383 and 266 of 5,935 | Step 4 |",
        "| FND-12 common period (descriptive sequential contrast) | 6.4532% vs 4.4819% on the same 5,935 hours (+1.97 pp); full-record PRIMARY minus common-period PRIMARY −0.64 pp; net 1.33 pp | 383 and 266 of 5,935 | T2 Step 4 |",
        rel, "C-04", "decomposition requalified")
t = rep(t, "LIM-13 (wave-threshold sensitivity).", "LIM-13 (wave-threshold sensitivity)" + C06, rel, "C-06", "limits carried")
t = rep(t, "- **DSC-02:** the slope per 0.05 m is −1.221 / −1.252 from the canonical endpoints and −1.422 / −1.378 over 0.80–1.25 m with O_U fixed. The lock says −1.4 and the AAI paper says −1.2. A sweep definition must be chosen and stated with the number.",
        "- **DSC-02, decided (D-008, 22 Nov):** both calculations are preserved with their definitions, and neither is a universal slope. (i) Secant between the endpoint configurations (O_C, O_U) = (0.75, 1.25) m and (1.25, 1.5) m, which moves both boundaries: −1.221 pp per 0.05 m of O_C (PRIMARY, n = 9,135) and −1.252 (RESOLUTION, n = 5,935). (ii) O_C swept from 0.80 to 1.25 m with O_U fixed at 1.25 m: −1.422 and −1.378 pp per 0.05 m (P0 CHK-05). The lock's −1.4 corresponds to (ii) and the AAI paper's −1.2 to (i). The Journal 1 finding is the verified sensitivity range, not a slope.",
        rel, "C-03", "both sweeps preserved with definitions")
t = rep(t, "The frequency is sensitive but still informative. Across sourced small-vessel thresholds it ranges from 5.67% to 9.56% (primary), governed almost entirely by the wave CAUTION onset; the rainfall boundary moves it by under half a point (primary) and the wind boundary not measurably. The gap between configurations is +1.97 points from the wave model and −0.64 points from record length, not grid resolution alone.",
        "The frequency is sensitive but still informative. **Across externally sourced small-vessel thresholds it ranges from 5.67% to 9.56% (primary) and 4.26% to 6.64% (alternative).** This verified range is the result to report; no single per-step slope summarises it. Within the range the wave CAUTION onset dominates; the rainfall boundary moves the rate by under half a point (primary) and the wind boundary not measurably. The 1.33-point gap between configurations is not explained by grid resolution alone. A sequential, order-dependent contrast over the common 5,935 hours gives +1.97 points with the change of wave product and −0.64 points with the shorter record, but wave product, model grid and wind-wave co-location change together, so neither term is a causal attribution or an isolated wave-model effect.",
        rel, "C-03/C-04", "candidate answer leads with the range; decomposition descriptive")
t = rep(t, "CLM-02 (sensitivity; slope wording blocked on DSC-02) · CLM-03 (decomposition)",
        "CLM-02 (sensitivity range; any slope quoted only with its sweep definition, D-008) · CLM-03 (descriptive decomposition, requalified per C-04)", rel, "C-03/C-04", "claims line")
t = rep(t, "CLM-10 (simulated I_CF) is a separate estimand; whether Journal 1 V2 reports it at all is a researcher decision.",
        "CLM-10 (simulated I_CF) is a separate estimand; whether Journal 1 V2 reports it at all is a researcher decision (D-009, C-07).", rel, "C-07", "decision reference")
t = rep(t, "| Slope definition | Researcher decides DSC-02 |",
        "| Slope definition | Closed by D-008: both calculations kept with their sweep definitions; the headline is the range |", rel, "C-03", "gap closed")
out["J1_RQ2_Evidence_Dossier_v0.2.md"] = t

# RQ3
rel = "J1_RQ3_Evidence_Dossier_v0.1.md"; t = read(rel)
t = rep(t, "# J1 RQ3 Evidence Dossier v0.1 —", "# J1 RQ3 Evidence Dossier v0.2 —", rel, "HDR", "version in title")
t = rep(t, "IDs refer to the package registers (INV, EXP, FND, DSC, LIM, CLM).",
        HDR_NOTE.strip() + "\n\nIDs refer to the package registers (INV, EXP, FND, DSC, LIM, CLM, SD).", rel, "HDR", "v0.2 note")
t = rep(t, "| FND-18 `g_o` binds | 518 / 531 (97.6%) | 253 / 266 (95.1%) | Step 4 Path B; P0 CHK-05 |",
        "| FND-18 `g_o` binds | 518 / 531 (97.6%) | 253 / 266 (95.1%) | T2b Step 4 Path B; T3 P0 CHK-05; T4 inspected |", rel, "C-01", "explicit tiers")
t = rep(t, "The finding does not refute the *transferability* of the five-component specification (lock §K).",
        "Transfer of the five-component specification to other sites or vessel classes was **not evaluated**. The specification is designed to accommodate other conditions; this record neither supports nor refutes transfer, and no general redundancy conclusion follows (C-05)" + C06,
        rel, "C-05/C-06", "transferability restated as not evaluated")
t = rep(t, "The five-component structure stays defensible as a transferable specification, because the record cannot test components that are unmeasured (`g_m`) or excluded from CAUTION by design (`g_t`).",
        "The record cannot test components that are unmeasured (`g_m`) or excluded from CAUTION by design (`g_t`), so it gives no evidence about their importance under other conditions. Keeping all five is a design rationale; transfer was not evaluated.",
        rel, "C-05", "candidate answer")
t = rep(t, "The five-component state remains defensible as a transferable specification, but the evaluated record does not warrant equal importance of all five components at this site.\"*",
        "The evaluated record does not warrant equal importance of all five components at this site; the specification was designed to support other conditions, but transfer was not evaluated.\"*",
        rel, "C-05", "candidate claim")
out["J1_RQ3_Evidence_Dossier_v0.2.md"] = t

# ---------------------------------------------------------------- 03 experiment matrix
rel = "03_Experiment_to_RQ_Matrix.csv"; t = read(rel)
t = rep(t, "EXP-03,Common-period comparison,RQ2,Separate wave-model effect from record-length effect,",
        "EXP-03,Common-period comparison,RQ2,Descriptive sequential contrast of record period and wave product (not a causal or isolated decomposition; C-04),",
        rel, "C-04", "EXP-03 purpose requalified")
out[rel] = t

# ---------------------------------------------------------------- 04 findings register
rel = "04_Findings_Register.csv"
rows = list(csv.DictReader(io.StringIO(read(rel))))
fields = list(rows[0].keys())
REVIEWED = {"FND-01", "FND-02", "FND-03", "FND-15", "FND-18", "FND-20", "FND-37"}


def tier(v):
    if "REPRODUCED_3_PATHS" in v: t_ = "T1; T2b; T3"
    elif "Path A and B" in v: t_ = "T2a; T2b"
    elif "Step 4 Path B" in v: t_ = "T2b"
    elif "Step 4 and P0" in v: t_ = "T2; T3"
    elif "Step 4 B-07" in v: t_ = "T2 (Step 4 report item; path not stated in v0.1)"
    elif v.startswith("REPRODUCED (Step 4)"): t_ = "T2 (path not stated in v0.1)"
    elif "P0 CHK" in v: t_ = "T3"
    elif v.startswith("AUDIT_REPORTED"): t_ = "A (audit report; prose not audited, DSC-07)"
    elif v.startswith("VERIFIED"): t_ = "C (code or artefact read in P0)"
    elif v.startswith("DOCUMENTED"): t_ = "D (documented only)"
    elif v.startswith("UNRESOLVED"): t_ = "see statement"
    else: sys.exit(f"STOP 04: unmapped verification_status {v!r}")
    return t_


by = {r["finding_id"]: r for r in rows}
for r in rows:
    r["verification_tier"] = tier(r["verification_status"]) + ("; T4 inspected by ChatGPT, not executed" if r["finding_id"] in REVIEWED else "")
    if r["verification_status"].startswith("REPRODUCED_3_PATHS"):
        r["verification_status"] = "REPRODUCED: T1 original script, T2b A18.1 Step 4 Path B, T3 P0 CHK-05 (T3 imports canonical g_t)"
        log.append((rel, "C-01", f"{r['finding_id']} vague label replaced"))
log.append((rel, "C-01", "verification_tier column added to all rows"))


def setf(fid, field, new, cid, what):
    assert fid in by and field in by[fid], (fid, field)
    by[fid][field] = new
    log.append((rel, cid, f"{fid}.{field}: {what}"))


setf("FND-09", "statement", "Two wave-onset sensitivity calculations are preserved, each with its sweep, and neither is a universal slope (D-008). (i) Secant between endpoint configurations (O_C, O_U) = (0.75, 1.25) m and (1.25, 1.5) m, which moves both boundaries: -1.221 pp (PRIMARY) / -1.252 pp (RESOLUTION) per 0.05 m of O_C. (ii) O_C swept from 0.80 to 1.25 m with O_U fixed at 1.25 m: -1.422 / -1.378 pp per 0.05 m.", "C-03", "both sweeps with definitions")
setf("FND-09", "verification_status", "Both calculations preserved by researcher decision D-008 (22 Nov); (i) from canonical endpoints, (ii) P0 CHK-05", "C-03", "status")
setf("FND-09", "verification_tier", "(i) T2; (ii) T3", "C-01", "tier")
setf("FND-12", "statement", "Over the common 5,935 hours the PRIMARY configuration gives 6.4532% and the RESOLUTION configuration 4.4819% (difference +1.9713 pp); full-record PRIMARY (5.8128%) is -0.6404 pp from its common-period value; net 1.3309 pp. These are sequential, order-dependent descriptive contrasts under the stated alignment. Wave product, model grid and wind-wave co-location change together, so neither term is a causal attribution to resolution or an isolated wave-model effect.", "C-04", "requalified as descriptive")
setf("FND-18", "assumptions_and_limitations", "Site-specific. Transfer of the five-component specification to other sites or vessel classes was not evaluated; the specification is designed to accommodate other conditions, but this record neither supports nor refutes transfer (C-05). RESOLUTION shares are computed here from counts in lock section K", "C-05", "transferability not evaluated")
setf("FND-29", "assumptions_and_limitations", by["FND-29"]["assumptions_and_limitations"] + ". v0.2: itemised in 08_Source_vs_Designer_Inventory.csv without a predetermined count (C-02)", "C-02", "points to inventory")
for fid in ("FND-35", "FND-36"):
    setf(fid, "assumptions_and_limitations", by[fid]["assumptions_and_limitations"] + ". Must accompany every replay number used in a claim (C-06)", "C-06", "carried with claims")
new = {k: "" for k in fields + ["verification_tier"]}
new.update({"finding_id": "FND-38", "rq": "RQ1;RQ2", "polarity": "limitation",
            "statement": "The canonical replay drops rows with a null wave, wind or precipitation value after the join instead of resolving them to bottom and classifying them UNSAFE as the fail-safe contract would in deployment; this removes 11 RESOLUTION hours (2021-10-01 00:00 to 10:00) from every denominator and none from PRIMARY.",
            "evidence_source": "scripts/canonical_figures.py", "code_or_output_locator": "canonical_figures.py:127 (dropna); A18.1 Step 4 POP-02",
            "commit": "bb0dfc9", "metric_definition": "Rows removed by the drop rule", "numerator": "11", "denominator": "28512", "value": "11 rows",
            "evidence_category": "VERIFIED_FROM_CODE", "verification_status": "VERIFIED (P0 v0.2 read of code)", "verification_tier": "C (code read in P0 v0.2)",
            "assumptions_and_limitations": "Replay design choice, not a defect; a deployed classifier would yield UNSAFE for these hours (SD-22, SD-23, DSC-12)",
            "supports_journal1_claim": "Yes (as limitation)", "claim_ids": "CLM-01"})
rows.append(new); log.append((rel, "NEW", "FND-38 added"))
buf = io.StringIO(); w = csv.DictWriter(buf, fieldnames=fields + ["verification_tier"], lineterminator="\n"); w.writeheader(); w.writerows(rows)
out[rel] = buf.getvalue()

# ---------------------------------------------------------------- 06 claims register
rel = "06_Claims_Register.csv"
crow = list(csv.DictReader(io.StringIO(read(rel))))
cf = list(crow[0].keys()); cby = {r["claim_id"]: r for r in crow}
C06c = " Hashes establish byte integrity only, not provider authenticity, issued-forecast availability, timestamp meaning, ground truth or safety (C-06)."


def setc(cid_, field, new, c, what):
    assert cid_ in cby and field in cby[cid_], (cid_, field)
    cby[cid_][field] = new; log.append((rel, c, f"{cid_}.{field}: {what}"))


for cid_ in ("CLM-01", "CLM-02", "CLM-03", "CLM-04", "CLM-05", "CLM-06"):
    setc(cid_, "scope_limits_that_must_accompany_it", cby[cid_]["scope_limits_that_must_accompany_it"].rstrip(".") + "." + C06c, "C-06", "replay limits carried")
setc("CLM-02", "scope_limits_that_must_accompany_it", "Deterministic sensitivity range, never a confidence interval. The range is the reported result; no universal slope. A per-step figure may be quoted only with its sweep: (i) endpoint secant (0.75, 1.25) to (1.25, 1.5) m, -1.221 / -1.252 pp per 0.05 m; (ii) O_C 0.80 to 1.25 m with O_U = 1.25 m, -1.422 / -1.378 pp per 0.05 m (D-008)." + C06c, "C-03", "slope rule")
setc("CLM-02", "readiness", "READY_FOR_REVIEW", "C-03", "slope block lifted by D-008")
setc("CLM-02", "blocking_items", "None for the range; slope figures only with their sweep definitions (D-008)", "C-03", "blocking")
setc("CLM-03", "candidate_claim", "The 1.33-point difference between the two configurations is not explained by grid resolution alone. A sequential, order-dependent contrast over the common 5,935 hours gives +1.97 points with the change of wave product and -0.64 points with the shorter record; wave product, model grid and wind-wave co-location change together, so neither term is a causal attribution or an isolated wave-model effect.", "C-04", "descriptive wording")
setc("CLM-03", "scope_limits_that_must_accompany_it", "Descriptive only; the order of contrasts is fixed (common period first); configurations differ in wave product, record length and wind-wave co-location (LIM-11)." + C06c, "C-04", "scope")
setc("CLM-06", "candidate_claim", "Of five component classifiers, the ocean-state function is the binding component in 97.6% of primary intermediate-state window hours and the rainfall function in 2.4%; wind (2 activations, 0 bindings), time (no CAUTION by construction) and marine warning (structurally excluded) bind in none. The evaluated record does not warrant equal importance of all five components at this site; the specification was designed to support other conditions, but transfer was not evaluated.", "C-05", "transferability sentence removed")
setc("CLM-08", "candidate_claim", "The specification distinguishes elements with an official or literature source from elements decided by the designer, and records where no official source exists (no MET criterion below 20 mm/hr). The itemised inventory (08_Source_vs_Designer_Inventory.csv) shows a mixed picture, including sourced values applied through designer choices; no count of load-bearing choices is asserted.", "C-02", "rewritten on the inventory")
setc("CLM-08", "readiness", "WITHHELD", "C-02", "withheld")
setc("CLM-08", "blocking_items", "Independent review of the 08 inventory; DSC-05 (2.8 m medium boundary)", "C-02", "blocking")
setc("CLM-08", "supporting_findings", cby["CLM-08"]["supporting_findings"] + ", SD-01 to SD-34", "C-02", "inventory linked")
setc("CLM-10", "blocking_items", "Researcher decision D-009: whether Journal 1 V2 reports A18.2 at all (C-07)", "C-07", "decision reference")
buf = io.StringIO(); w = csv.DictWriter(buf, fieldnames=cf, lineterminator="\n"); w.writeheader(); w.writerows(crow)
out[rel] = buf.getvalue()

# ---------------------------------------------------------------- 05 discrepancies
rel = "05_Discrepancies_and_Limitations.md"; t = read(rel)
lines = t.split("\n")
for i, l in enumerate(lines):
    if l.startswith("| DSC-02 |"):
        assert l.endswith("| Open |"); lines[i] = l[: -len("| Open |")] + "| **Decided (D-008, 22 Nov): both calculations preserved with their sweep definitions; no universal slope; headline is the range** |"
        log.append((rel, "C-03", "DSC-02 status"))
    if l.startswith("| DSC-04 |"):
        assert l.endswith("| Open |"); lines[i] = l[: -len("| Open |")] + "| **Addressed in v0.2: itemised in 08_Source_vs_Designer_Inventory.csv (34 elements, no predetermined count); CLM-08 withheld pending review** |"
        log.append((rel, "C-02", "DSC-04 status"))
    if l.startswith("| DSC-11 |"):
        lines.insert(i + 1, "| DSC-12 | Medium | Replay drop rule versus the fail-safe contract | Appendix C Corollary C.1b.1: an absent required input resolves to ⊥ → UNSAFE | `canonical_figures.py:127` drops null-input rows after the join, so they leave the denominator | Read the loader (v0.2) | 11 RESOLUTION hours; denominators, not the classifier | Report as a replay design choice beside every RESOLUTION figure (FND-38, SD-23) | Open (new in v0.2) |")
        log.append((rel, "NEW", "DSC-12 added")); break
t = "\n".join(lines)
t = rep(t, "# 05 — Discrepancies and Limitations", "# 05 — Discrepancies and Limitations (v0.2)", rel, "HDR", "version")
t += """
## E. v0.2 corrections from the ChatGPT review (J1_P0_REVIEW_CHATGPT_v0.1)

| Correction | Where addressed in v0.2 | Status |
|---|---|---|
| C-01 verification tiers | `00_README.md` tier table; `verification_tier` column in 04; dossier tables | Addressed |
| C-02 RQ1 designer-choice enumeration | `08_Source_vs_Designer_Inventory.csv`; RQ1 dossier §6, §10–12; CLM-08 WITHHELD | Addressed; inventory awaits review |
| C-03 wave-onset slope | FND-09, CLM-02, RQ2 dossier §9–12; DSC-02 | Addressed per D-008 |
| C-04 PRIMARY vs RESOLUTION decomposition | FND-12, CLM-03, EXP-03, RQ2 dossier §6, §10 | Addressed |
| C-05 RQ3 transferability | FND-18, CLM-06, RQ3 dossier §8, §10, §11 | Addressed |
| C-06 provenance limits | CLM-01 to CLM-06 scope limits; FND-35, FND-36; dossier §8 | Addressed |
| C-07 scope gaps (A18.2, A18.3, A18.4) | CLM-10 blocking item (D-009); DSC-09 unchanged | Unresolved by design: researcher decisions |
| C-08 integrity and Git | `09_Drive_Byte_Verification.csv`; v0.1 committed as cdb096f | Addressed |
| C-09 A18.1 report-to-artefact audit | DSC-07 unchanged | **Open, high priority** |
| C-10 RQ authority | RQ1 dossier §9; DSC-01 unchanged | Open: supervisor approval not evidenced |

## F. Drive copies of v0.1 (C-08)

All 22 Drive files of `J1_P0_EVIDENCE_v0.1` (21 manifest entries plus `SHA256SUMS.txt` itself) were downloaded and hashed: **22 of 22 are byte-identical** to the committed v0.1 files. The native Google Sheet `06_Claims_Register` is a **convenience copy**: it is outside the manifest, its bytes are not comparable, and its CSV export is cell-identical to the canonical `06_Claims_Register.csv` (14 rows by 9 columns, 0 differences). The canonical file is the CSV. Details in `09_Drive_Byte_Verification.csv`.
"""
log.append((rel, "C-01..C-10", "sections E and F added"))
out[rel] = t

# ---------------------------------------------------------------- unchanged copies
for rel in ("01_RQ_Authority_Matrix.md", "02_Research_Evidence_Inventory.csv"):
    out[rel] = read(rel); log.append((rel, "COPY", "unchanged from v0.1"))
for p in sorted((SRC / "checks").iterdir()):
    out["checks/" + p.name] = p.read_text(encoding="utf-8"); log.append(("checks/" + p.name, "COPY", "unchanged from v0.1"))
out["07_Execution_Log.md"] = read("07_Execution_Log.md")   # v0.2 section appended separately
log.append(("07_Execution_Log.md", "COPY", "v0.1 log kept; v0.2 section appended"))

# ---------------------------------------------------------------- write
DST.mkdir(exist_ok=True); (DST / "checks").mkdir(exist_ok=True)
for rel, text in out.items():
    (DST / rel).write_text(text, encoding="utf-8")
with open(DST / "checks/v02_build_changes.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n"); w.writerow(["file", "change_id", "description"]); w.writerows(log)
print(f"wrote {len(out)} files, {len(log)} change records")
