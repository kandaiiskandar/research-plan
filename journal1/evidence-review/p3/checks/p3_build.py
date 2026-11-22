"""J1-P3 package builder (new script, D-025). Stdlib only; imports no repository code.

Reads outputs/p3_facts.json and outputs/p3_arithmetic_checks.csv (produced by p3_facts.py), the P0 v0.2
registers (read-only), logs/integrity_before.tsv and logs/git_blobs.tsv, and writes deliverables
00-16 under journal1/evidence-review/p3/ (02 and SHA256SUMS are written by p3_finalise.py).
Usage (from repository root): python3 -I -B journal1/evidence-review/p3/checks/p3_build.py
"""
import csv, json, os

P3 = os.path.join("journal1", "evidence-review", "p3")
P0 = "journal1/evidence-review/p0_v0.2"
F = json.load(open(os.path.join(P3, "outputs", "p3_facts.json"), encoding="utf-8"))
CHK = list(csv.DictReader(open(os.path.join(P3, "outputs", "p3_arithmetic_checks.csv"), encoding="utf-8")))
EXP = {r["exp_id"]: r for r in csv.DictReader(open(f"{P0}/03_Experiment_to_RQ_Matrix.csv", encoding="utf-8"))}
FND = {r["finding_id"]: r for r in csv.DictReader(open(f"{P0}/04_Findings_Register.csv", encoding="utf-8"))}
CLM = {r["claim_id"]: r for r in csv.DictReader(open(f"{P0}/06_Claims_Register.csv", encoding="utf-8"))}
HASH = {}
for r in csv.DictReader(open(os.path.join(P3, "logs", "integrity_before.tsv"), encoding="utf-8"), delimiter="\t"):
    HASH[r["path"]] = r
BLOB = {}
for line in open(os.path.join(P3, "logs", "git_blobs.tsv"), encoding="utf-8"):
    meta, path = line.rstrip("\n").split("\t", 1)
    BLOB[path] = meta.split()[1]
P, R = F["configs"]["PRIMARY"], F["configs"]["RESOLUTION"]
assert len(EXP) == 21 and len(FND) == 38 and len(CLM) == 13


def checks_for(exp):
    return ";".join(c["check_id"] for c in CHK if c["exp_id"] == exp)


def wcsv(name, header, rows):
    with open(os.path.join(P3, name), "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(header)
        for r in rows:
            w.writerow(r)


def wtxt(name, text):
    with open(os.path.join(P3, name), "w", encoding="utf-8") as fh:
        fh.write(text.strip() + "\n")


S4 = "research_audits/A18_1_step4_20261121"
NONCLAIM = "No scientific claim is approved by this package (D-025); acceptance of P3 would not approve paper claims or operational safety."

# ------------------------------------------------------------------ 03 experiment scope
# exp: scope, eval_type (a-e), estimand, unit, period, vessel, comparator, inclusion, ex_ante, granularity,
#      decision_relevance, causal_status, primary_artifact, independent_checks, tier, obs_vs_synth, p0_annotation, reason
X = {
 "EXP-01": ("IN_SCOPE_CORE", "b RETROSPECTIVE_DESCRIPTIVE (+ a identity)", "Delta_L2 = (1/N) sum 1[A_C1(S_i) != A_C2(S_i)] = n_CAUTION/N by construction",
   "hour (departure window 05:00-09:00 inclusive)", "PRIMARY 2020-01-01..2024-12-31; RESOLUTION 2021-10-01T11:00..2024-12-31", "small (<10 GRT)",
   "C1 participation-only (also C0, C3)", "complete-case joined rows; 11 RES null-wave rows dropped (5 in window)", "HINDSIGHT (reanalysis; no issued forecasts)",
   "hourly", "occupancy of the state at which the masks differ; not a recommendation, interception or outcome", "DESCRIPTIVE",
   f"{S4}/04_state_occupancy.csv; 06_policy_pairwise_divergence.csv", "P1 denominators (independent stdlib); P2 canonical-code conformance recheck 531/266; DSC-07 MATCH",
   "T-S4 + T-P2 + T-P1(denominators) + P3-ARITH", "OBSERVED_REANALYSIS", "P0 'independent reproduction: Yes' qualified: Path B depends on the Step 3 transcription (DSC07-02); P2 reran canonical code (conformance, not independence)",
   "headline RQ2 quantity"),
 "EXP-02": ("IN_SCOPE_CORE", "b RETROSPECTIVE_DESCRIPTIVE", "Delta_L2 under alternative sourced/designer thresholds", "hour (window)", "as EXP-01", "small; medium/big rows in grid",
   "canonical thresholds SENS-001/041", "as EXP-01", "HINDSIGHT", "hourly", "robustness of occupancy to threshold choice", "DESCRIPTIVE (deterministic range, not a CI)",
   f"{S4}/08_sensitivity_and_secondary_results.csv (82 rows); pathA_threshold_sensitivity.log", "DSC-07 row reconciliation (DSC07-04/-05)", "T-S4 + P3-ARITH",
   "OBSERVED_REANALYSIS", "P0 '78 executions / 56 configurations' -> 82 rows = 78 configuration rows (56 distinct parameter sets) + 4 summary rows; one Path A program invocation",
   "RQ2 sensitivity"),
 "EXP-03": ("IN_SCOPE_CORE", "b RETROSPECTIVE_DESCRIPTIVE", "sequential descriptive contrast over common 5,935 hours", "hour (window)", "common period 2021-10-01T11:00..2024-12-31",
   "small", "RESOLUTION over identical hours", "intersection of timestamps", "HINDSIGHT", "hourly", "data-configuration sensitivity only", "DESCRIPTIVE; order-dependent; spatially confounded",
   f"{S4}/08 SENS-081/082; pathA log line 117 (6.45%)", "DSC-07 DSC07-17 (383 imported)", "IMPORTED_FROZEN_RESULT (383) + P3-ARITH", "OBSERVED_REANALYSIS",
   "383/5,935 stays IMPORTED_FROZEN_RESULT (D-024)", "RQ2 data configuration"),
 "EXP-04": ("IN_SCOPE_CORE", "b RETROSPECTIVE_DESCRIPTIVE", "Delta_L2 with daylight-only denominator", "hour (window AND daylight)", "as EXP-01", "small", "canonical denominator",
   "window hours with g_t = SAFE", "HINDSIGHT", "hourly, judged at hour start", "dependence of headline on night => UNSAFE policy", "DESCRIPTIVE",
   f"{S4}/08 SENS-018/058; p2/outputs/p2_gt_slot_audit.json slots", "P2 slot counts; DSC-07 RC-01/02 (DSC07-21)", "T-S4 + T-P2 + P3-ARITH", "OBSERVED_REANALYSIS",
   "denominators derived by arithmetic over saved P2 slot counts, not a classification run", "RQ2 limitation (time policy)"),
 "EXP-05": ("IN_SCOPE_SUPPORTING", "b RETROSPECTIVE_DESCRIPTIVE", "Delta_L2 at medium/big vessel wave bands", "hour (window)", "as EXP-01", "medium (10-25 GRT), big (>25 GRT)",
   "small-vessel canonical", "as EXP-01", "HINDSIGHT", "hourly", "scope limit for vessel class", "DESCRIPTIVE", f"{S4}/08 SENS-016/017/056/057", "DSC-07 row reconciliation",
   "T-S4 + P3-ARITH", "OBSERVED_REANALYSIS", "medium 2.8 m UNSAFE boundary has no recorded derivation (DSC-05; N-018 open)", "RQ2 scope limit; low authority for medium"),
 "EXP-06": ("IN_SCOPE_CORE", "b RETROSPECTIVE_DESCRIPTIVE", "which g_i equals the final state when S = CAUTION (window)", "window CAUTION hour", "as EXP-01", "small", "none (descriptive)",
   "window CAUTION hours 531 / 266", "HINDSIGHT", "hourly", "component attribution at this site", "DESCRIPTIVE", f"{S4}/05_component_risk_decomposition.csv",
   "P2 conformance (window_caution_binding MATCH); DSC-07", "T-S4 + T-P2 + P3-ARITH", "OBSERVED_REANALYSIS", "", "RQ3 primary (negative)"),
 "EXP-07": ("IN_SCOPE_SUPPORTING", "b RETROSPECTIVE_DESCRIPTIVE", "g_o share of all-daylight CAUTION hours (all hours of day)", "daylight CAUTION hour", "full record", "small",
   "none", "all CAUTION hours (= all-daylight CAUTION, night cannot be CAUTION)", "HINDSIGHT", "hourly", "different denominator from EXP-06", "DESCRIPTIVE",
   "journal1/evidence-review/p0_v0.2/checks/p0_small_checks_output.json (98.71/97.66 over 2,091/1,110); docs only otherwise",
   "NONE by P1/P2/DSC-07; denominator consistent with Step 4 all-hours CAUTION (A06)", "IMPORTED_P0_AGENT_CHECK / P0_SCOPING_EVIDENCE", "OBSERVED_REANALYSIS",
   "P0 'REPRODUCED / Yes: P0 CHK-05 recomputed independently' -> P0 agent run that imported canonical_gt; numerator not saved", "RQ3 supporting only; must not be mixed with 531/266"),
 "EXP-08": ("IN_SCOPE_CORE", "b RETROSPECTIVE_DESCRIPTIVE", "hours with g_w >= CAUTION and whether decisive", "hour", "window (core) and all hours (imported)", "small",
   "none", "window: Step 4 05; all hours: P0 CHK-05", "HINDSIGHT", "hourly", "negative RQ3 finding for wind", "DESCRIPTIVE",
   f"{S4}/05 DEC-*-g_w (window: enters CAUTION 1 PRIMARY / 0 RES; binds 0); p0_small_checks_output.json (all hours 2 / 1)",
   "window figures: DSC-07 (DSC07-06) + P2 binding 0; all-hours: NONE (P0 only)", "Core on T-S4 window figures; all-hours IMPORTED_P0_AGENT_CHECK", "OBSERVED_REANALYSIS",
   "Core status rests on the Step 4 window figures (R4); all-hours counts P0-imported; RES all-hours 1 not in any controlling document (DSC-11)", "RQ3 negative"),
 "EXP-09": ("IN_SCOPE_CORE", "a FORMAL_IDENTITY / CONTRACT_CONFORMANCE", "reconstruction of G(S), A_AI(S), C0-C3 and thresholds matches original", "fixture / parity row",
   "n/a (fixtures); parity sampled from PRIMARY", "small", "original scripts", "62 fixtures (35 original-code, 27 expectation-only); 164 parity rows", "n/a", "n/a",
   "contract conformance of the replay harness", "n/a", "research_audits/A18_1_step3_20261121/_test_summary.json; audit_status.json; 06/07 CSVs",
   "DSC-07 (DSC07-01 Medium); P2 (DSC-P2-06)", "AUDIT_ARTIFACT (Step 3) qualified by DSC-07", "SYNTHETIC_FIXTURES + LIMITED_PARITY",
   "FND-24 corrected: 35 original-code comparisons / 27 expectation fixtures / 164 parity rows (D-022, D-024)", "RQ1 conformance"),
 "EXP-10": ("IN_SCOPE_CORE", "a FORMAL_IDENTITY", "Totality C.1/C.1b, containment C.2, Safety Dominance C.3", "proof", "n/a", "n/a", "none", "n/a", "n/a", "n/a",
   "formal contract only", "n/a", "docs/canonical/appendix-c-formalisation.md (via P2 09_FORMAL_PROPERTIES.md)", "P2 09 (partial-reading limitation, D-022 cond. 7)",
   "T-FORMAL (documented, not re-derived)", "FORMAL", "operational totality is formal only; NOT implemented for required w/r/o (DSC-P2-01)", "RQ1 formal"),
 "EXP-11": ("IN_SCOPE_CORE", "a FORMAL_IDENTITY", "C1 = C3 mask identity", "mask cell", "n/a", "n/a", "C1", "n/a", "n/a", "n/a", "harness consistency, not a baseline result", "n/a",
   "scripts/condition_comparison.py:93,99 (text); {S4}/06 POL-*-C1C3".format(S4=S4), "P2 03 policy truth table; P3 A02/A03", "IDENTITY_BY_CONSTRUCTION", "FORMAL",
   "", "RQ1/RQ2 baseline structure"),
 "EXP-12": ("IN_SCOPE_SUPPORTING", "c SYNTHETIC_PROTOTYPE", "Layer 3 emits only admissible types (F1-F3)", "enumerated synthetic episode", "n/a", "n/a", "none",
   "292 enumerated episodes", "n/a", "n/a", "prototype fidelity; advisory content degenerate", "n/a", "data/journal1-layer3-prototype/batch5-fidelity-evaluation/",
   "P2 (DSC-P2-07); P3 A14", "SAVED_PROTOTYPE_ARTIFACT + P3-ARITH", "SYNTHETIC", "FND-34: 292 are enumerated synthetic cases, not real episodes (D-022 cond. 5)", "RQ1 implementation limit"),
 "EXP-13": ("IN_SCOPE_CORE", "d ENGINEERING_TEST", "Layer 3 rule and engine behaviour", "unittest", "n/a", "n/a", "none", "tests/test_governance_engine.py only", "n/a", "n/a",
   "engine/rule behaviour; not classifier integration or safety validation", "n/a", "journal1/evidence-review/p2/08_TEST_RESULTS.json (139 run, 139 passed)",
   "P2 executed (D-021)", "T-P2 EXECUTED_TEST", "SYNTHETIC_FIXTURES", "P0 'Not recorded / not run' superseded by P2 139/139", "RQ1 engineering"),
 "EXP-14": ("IN_SCOPE_CORE", "b RETROSPECTIVE_DESCRIPTIVE (data audit)", "row counts, schema, integrity, missingness", "file / row", "as EXP-01", "n/a", "none",
   "raw files D01-D04", "n/a", "hourly", "data lineage", "n/a", "research_audits/A18_1_step2_20261121/", "P1 (D-018); DSC-07", "T-P1 + T-DSC07", "OBSERVED_REANALYSIS",
   "P0 'report prose not yet audited' superseded by DSC-07 (D-024)", "all RQs (provenance); provider identity unverified"),
 "EXP-15": ("DEVELOPMENTAL_CONDITIONAL", "c SIMULATED_PROPOSAL", "I_CF: valid proposal admitted by C1 and excluded by C2", "case x advisor x policy", "PRIMARY window", "small",
   "B0 unrestricted; B1 constant-type advisors", "9,135 x 6 advisors x 4 policies = 219,240 rows", "HINDSIGHT", "hourly", "heuristic-specific level", "SIMULATED",
   "research_audits/A18_2_CFB_v0_1_20261121/05_exclusion_and_incremental_binding.csv", "P0 CHK-06 recount; P3 A16 recount", "SAVED_EXPERIMENT_OUTPUT + P3-ARITH",
   "SIMULATED", "D-009 undecided; 227/9,135 is heuristic-specific", "not an RQ2 estimand; researcher decision"),
 "EXP-16": ("DEVELOPMENTAL_CONDITIONAL", "c CORRECTION_RECORD", "corrections to six A18.2 report figures", "report figure", "n/a", "n/a", "v0.1 CSVs", "R-01..R-04, R-11, R-12",
   "n/a", "n/a", "use reconciled values only", "n/a", "research_audits/A18_2_R_reconciliation_20261122/audit_status.json", "P0 manifest check 30/30", "SAVED_EXPERIMENT_OUTPUT",
   "SIMULATED", "", "supports EXP-15 only"),
 "EXP-17": ("EXCLUDED", "c SIMULATED_GENERATOR / e investigation", "non-degenerate candidate-advice pool (N1-N4); causal replication", "case / episode", "PRIMARY (and 2021-2024)",
   "small", "anticipative vs causal generators", "n/a", "LEAKY (G-L) vs causal (G-A, G-B)", "hourly", "answers no locked RQ", "SIMULATED",
   "research/non-degeneracy/n1-n4-results.json; causal/results-causal-replication.json; causal-replication-results.md", "none", "SAVED_EXPERIMENT_OUTPUT (not checked)",
   "SIMULATED", "gate failed as preregistered (N2 unstratified, N3, N4 FALSE); the report withdraws its own '~30.5 pp leakage' statement", "future work only"),
 "EXP-18": ("EXCLUDED", "b RETROSPECTIVE_DESCRIPTIVE (documentary trace)", "transitions and hysteresis reduction", "hour", "full record", "small", "no-hysteresis baseline",
   "n/a", "HINDSIGHT", "hourly", "outside locked RQs", "DESCRIPTIVE", "data/journal1-canonical-consistency-sync/empirical-verification.json ('3661 / 3439 / 222 / 26 / 10.36%')",
   "none (documentary consistency record, not a computational output)", "T-DOC", "OBSERVED_REANALYSIS", "P0 'Not located' corrected: saved documentary trace exists; not independently reproduced",
   "CLM-13 stays excluded"),
 "EXP-19": ("EXCLUDED", "d ENGINEERING_BENCHMARK", "governance latency", "call", "n/a", "n/a", "none", "n/a", "n/a", "n/a", "deferred deployment evaluation", "n/a",
   "data/journal1-e5-benchmark/latency-results.json (DEVELOPMENT_MACHINE_REFERENCE, REFERENCE_ONLY)", "none", "T-DOC", "ENGINEERING", "", "deferred; never run in P3"),
 "EXP-20": ("UNVERIFIED", "e UNSUPPORTED", "A18.3 reference design", "n/a", "n/a", "n/a", "n/a", "n/a", "n/a", "n/a", "no artefact", "n/a",
   "NO A18_3 folder; mentioned only in A18.2-R and A18.4 registers (A18.4 report lines 126, 161)", "none", "NONE", "n/a", "UNVERIFIED/EXCLUDED (DSC-09)", "no evidence"),
 "EXP-21": ("EXCLUDED", "e HOLD", "independent dataset retrieval", "file", "n/a", "n/a", "n/a", "n/a", "n/a", "n/a", "no data imported", "n/a",
   "research_audits/A18_4_pass3A_r2/09 report status table (Track A HOLD 0 bytes; Track B HOLD 0 records); raw/ holds README.md only", "none", "T-DOC", "n/a",
   "contains network collector reproduce_acquisition.py (never run)", "excluded from Journal 1"),
}
rows = []
for e in sorted(EXP):
    x = X[e]
    p0 = EXP[e]
    rows.append([e, p0["name"], p0["rq"], x[0], x[1], x[2], x[3], x[4], x[5], x[6], x[7], x[8], x[9], x[10], x[11], x[12], x[13], x[14], x[15],
                 p0["evidence_status"], x[16], checks_for(e), x[17]])
wcsv("03_EXPERIMENT_SCOPE_AND_ELIGIBILITY.csv",
     ["exp_id", "name_p0", "rq_p0", "p3_scope", "evaluation_type", "estimand", "unit_of_observation", "period_window", "vessel", "comparator", "inclusion_exclusion",
      "ex_ante_vs_hindsight", "granularity", "decision_relevance", "causal_vs_descriptive", "primary_saved_artifact", "independent_checks", "evidence_tier",
      "observed_vs_synthetic", "p0_evidence_status", "p3_annotation_of_p0", "p3_check_ids", "role_and_reason"], rows)

# ------------------------------------------------------------------ 04 estimand and baseline matrix
m = F["masks_text"]
rows = []
for c in ("C0", "C1", "C2", "C3"):
    cells = m["cells"][c]
    rows.append(["MASK", c, cells[0], cells[1], cells[2], "", "", "", "scripts/condition_comparison.py:90-102 (text)",
                 {"C0": "ungated: full scope everywhere", "C1": "participation-only gate", "C2": "proposed graduated scope (CAUTION = {Go, Delay})",
                  "C3": "simplified port of Flehmig-style traffic light: orange keeps full AI scope; NOT a replication of Flehmig et al."}[c]])
ident = [("C0 vs C1", "n_UNSAFE", "UNSAFE"), ("C0 vs C2", "n_CAUTION + n_UNSAFE", "CAUTION,UNSAFE"), ("C0 vs C3", "n_UNSAFE", "UNSAFE"),
         ("C1 vs C2", "n_CAUTION", "CAUTION"), ("C1 vs C3", "0 (identical masks)", "none"), ("C2 vs C3", "n_CAUTION", "CAUTION")]
for pr, f, cellset in ident:
    vp = {"n_UNSAFE": P["UNSAFE"], "n_CAUTION + n_UNSAFE": P["CAUTION"] + P["UNSAFE"], "n_CAUTION": P["CAUTION"], "0 (identical masks)": 0}[f]
    vr = {"n_UNSAFE": R["UNSAFE"], "n_CAUTION + n_UNSAFE": R["CAUTION"] + R["UNSAFE"], "n_CAUTION": R["CAUTION"], "0 (identical masks)": 0}[f]
    rows.append(["IDENTITY", pr, "", "", "", f, f"{vp}/9135", f"{vr}/5935", f"{S4}/06 POL-*-{pr.replace(' vs ', '')} (C2C3 derived)",
                 f"divergence occurs only in state(s) {cellset}; fixed by the mask table, not measured"])
ss = F["strict_subset_divergence"]
rows.append(["COUNTERARGUMENT", "C1 vs C2_X, X any subset of FULL", "", "X", "", "n_CAUTION if X != FULL else 0",
             f"{ss['PRIMARY']['strict_subsets']} of {ss['PRIMARY']['n_subsets']} subsets give {ss['PRIMARY']['divergence_for_every_strict_subset']}/9135",
             f"{ss['RESOLUTION']['strict_subsets']} of {ss['RESOLUTION']['n_subsets']} subsets give {ss['RESOLUTION']['divergence_for_every_strict_subset']}/5935",
             "P3 enumeration (A04)", "Delta_L2 cannot discriminate {Go, Delay} from any other strict subset, including EMPTY; it measures P(CAUTION), not the value of the chosen vocabulary"])
rows.append(["EVALUATION_CAPABILITY", "C0-C3 comparison", "", "", "", "", "", "",
             "P3 assessment", "Answers: how often the intermediate state occurs (RQ2). Cannot answer: whether the restriction is appropriate, safer, or useful; whether any recommendation was withheld (no generator in replay); novelty over prior mechanisms"])
wcsv("04_ESTIMAND_AND_BASELINE_MATRIX.csv", ["row_type", "condition_or_pair", "SAFE_cell", "CAUTION_cell", "UNSAFE_cell", "divergence_formula", "PRIMARY", "RESOLUTION", "locator", "interpretation"], rows)

# ------------------------------------------------------------------ 05 RQ1 spec vs implementation
FS, EX, TL, E2E = "FORMALLY_SPECIFIED", "EXECUTED_IN_REPLAY", "TESTED_IN_LAYER3", "CONNECTED_END_TO_END"
rq1 = [
 ("R1-01", "Totality over ideal valid domains (Theorem C.1)", "YES", "YES (complete-case rows only)", "n/a", "NO", "appendix-c C.1; P2 09; canonical_figures.py:141 max", "holds over valid values; says nothing about missing inputs"),
 ("R1-02", "Operational totality over observations with D (Theorem C.1b), resolution map rho_{D,tau}", "YES", "NOT IMPLEMENTED (dropna, canonical_figures.py:127)", "NOT TESTED", "NO", "P2 06 FS-01..03; DSC-P2-01", "formal only"),
 ("R1-03", "g_i(bottom) = UNSAFE for required w, r, o (Corollary C.1b.1)", "YES", "NOT IMPLEMENTED (NaN would yield SAFE for w, r)", "NOT TESTED", "NO", "P2 06 FS-01..03; DSC-P2-01 (High)", "no missing-input fail-safe claim permitted (D-022)"),
 ("R1-04", "g_t(bottom) = UNSAFE (clock/solar fault)", "YES", "IMPLEMENTED in canonical_gt (default UNSAFE)", "n/a", "NO", "P2 06 FS-07/FS-08", "time component only"),
 ("R1-05", "Range validation (invalid -> bottom)", "YES", "NOT IMPLEMENTED", "NOT TESTED", "NO", "P2 06 FS-05; DSC-P2-02", ""),
 ("R1-06", "Freshness map (stale -> bottom); age_i", "YES (age_i unspecified)", "NOT IMPLEMENTED", "NOT TESTED", "NO", "P2 06 FS-06; DSC-P2-02", "no age_i value exists"),
 ("R1-07", "Declared exclusion D = {m}, g_m pinned SAFE (lower bound)", "YES", "IMPLEMENTED (constant SAFE)", "n/a", "n/a", "P2 06 FS-09; canonical_figures.py:140", "all severities are lower bounds"),
 ("R1-08", "Startup refusal when v unconfigured", "YES", "NOT IMPLEMENTED (KeyError, not a refusal state)", "NOT TESTED", "NO", "P2 06 FS-10; DSC-P2-03", ""),
 ("R1-09", "Three-state gate G(S) and masks A_AI(S) (C0-C3)", "YES", "EXECUTED (condition_comparison.py masks; historical classification)", "YES (rule sets RS(S))", "NO", "P3 A02; P2 03; P2 08", ""),
 ("R1-10", "Strict containment A_AI(SAFE) > A_AI(CAUTION) > A_AI(UNSAFE) = empty (C.2)", "YES", "YES (by mask definition)", "YES (rule sets)", "NO", "P3 A02-sets; appendix-c C.2", "true by definition"),
 ("R1-11", "Safety Dominance AI(E) subset of A_AI(S) (C.3)", "YES (assumptions A1-A4)", "n/a (replay has no generator)", "YES for caller-supplied S (139 tests; Batch 5 F1/F2 0 violations, synthetic)", "NO",
  "P2 08; batch5 fidelity-results.json; DSC-P2-04", "conditional on supplied S; historical_replay.py:246 check is vacuous (DSC-P2-09)"),
 ("R1-12", "Classifier -> Layer 3 interface (L2 -> L3)", "YES", "NO", "NO (Layer 3 trusts S)", "NO", "P2 06 FS-11; DSC-P2-04", "no integrated pipeline"),
 ("R1-13", "Full admissible vocabulary reachable", "YES (four types at SAFE)", "n/a", "NO: only Delay generated; R-SAFE-001 DEFERRED; 244 Delay / 48 none of 292 synthetic", "NO",
  "batch5 rule-activation-summary.csv; P3 A14", "DepartureTime/Duration need a forecast input"),
 ("R1-14", "Reasons/provenance annotations (fault, hazard, policy)", "YES (C.2.0.8)", "NOT IMPLEMENTED", "NOT TESTED", "NO", "CLAUDE.md provenance contract ('runtime capture is unimplemented')", ""),
 ("R1-15", "Hysteresis", "optional precaution", "documentary figures only (EXP-18)", "n/a", "NO", "empirical-verification.json", "excluded from locked RQs"),
 ("R1-16", "Measured test coverage / safety validation", "n/a", "n/a", "NOT MEASURED", "NO", "P2 07/08", "139 passing Layer 3 tests are not classifier tests and not safety validation"),
]
wcsv("05_RQ1_SPEC_VS_IMPLEMENTATION.csv", ["clause_id", "clause", FS, EX, TL, E2E, "evidence", "limitation"], rq1)

# ------------------------------------------------------------------ 06 RQ2 results and denominators
cp = F["common_period"]
rq2 = [
 ("Q2-01", "EXP-01", "PRIMARY", "window", "CAUTION", P["CAUTION"], 9135, "5.8128", "T-S4+T-P2+T-P1(den)", f"{S4}/04 OCC-PRIMARY-departure_window", "A01-PRIMARY-*", "eligible hours, not trips/outcomes"),
 ("Q2-02", "EXP-01", "RESOLUTION", "window", "CAUTION", R["CAUTION"], 5935, "4.4819", "T-S4+T-P2+T-P1(den)", f"{S4}/04 OCC-RESOLUTION-departure_window", "A01-RESOLUTION-*", ""),
 ("Q2-03", "EXP-01", "PRIMARY", "window", "SAFE / UNSAFE", f"{P['SAFE']} / {P['UNSAFE']}", 9135, "51.3082 / 42.8790", "T-S4+T-P2", f"{S4}/04", "A01-PRIMARY-p2", "UNSAFE largely g_t (3,599 window hours g_t UNSAFE)"),
 ("Q2-04", "EXP-01", "RESOLUTION", "window", "SAFE / UNSAFE", f"{R['SAFE']} / {R['UNSAFE']}", 5935, "54.4398 / 41.0783", "T-S4+T-P2", f"{S4}/04", "A01-RESOLUTION-p2", ""),
 ("Q2-05", "EXP-01", "PRIMARY", "all hours", "SAFE/CAUTION/UNSAFE", "{n_SAFE}/{n_CAUTION}/{n_UNSAFE}".format(**P["all_hours"]), P["all_hours"]["denominator"], "41.9654/4.7687/53.2658", "IMPORTED (Step 4 only); N by P1", f"{S4}/04 OCC-PRIMARY-all_hours", "A01-PRIMARY-allhours-N", "state split not independently checked"),
 ("Q2-06", "EXP-01", "RESOLUTION", "all hours", "SAFE/CAUTION/UNSAFE", "{n_SAFE}/{n_CAUTION}/{n_UNSAFE}".format(**R["all_hours"]), R["all_hours"]["denominator"], "43.9985/3.8946/52.1069", "IMPORTED (Step 4 only); N by P1", f"{S4}/04 OCC-RESOLUTION-all_hours", "A01-RESOLUTION-allhours-N", ""),
 ("Q2-07", "EXP-04", "PRIMARY", "window AND daylight", "CAUTION", 531, P["daylight"]["den"], "9.5918", "T-S4+T-P2 slots+P3-ARITH", f"{S4}/08 SENS-018; P2 slots", "A07-PRIMARY-*", "den = " + P["daylight"]["formula"]),
 ("Q2-08", "EXP-04", "RESOLUTION", "window AND daylight", "CAUTION", 266, R["daylight"]["den"], "7.4012", "T-S4+T-P2 slots+P3-ARITH", f"{S4}/08 SENS-058; P2 slots", "A07-RESOLUTION-*", "den = " + R["daylight"]["formula"]),
 ("Q2-09", "EXP-03", "PRIMARY wave model", "common period window", "CAUTION", cp["primary_common_n"], cp["common_N"], "6.4532", "IMPORTED_FROZEN_RESULT", f"{S4}/08 SENS-081; pathA log 6.45%", "A12-cp*", "383 is the only integer consistent with Path A's 6.45%; not independently counted"),
 ("Q2-10", "EXP-03", "RESOLUTION", "common period window", "CAUTION", 266, 5935, "4.4819", "T-S4+T-P2", f"{S4}/08 SENS-082", "A12-cp", "same hours as Q2-02"),
 ("Q2-11", "EXP-01", "RESOLUTION", "window, missing-wave rows retained", "CAUTION (counterfactual)", 266, F["missingness"]["retained_den"], "4.4781", "T-P1 (D-016)", "p1/03 P1-05-RES-illustration", "A13-res-retained",
  "counterfactual over the replay population under the fail-safe contract; never mixed with 5,935"),
 ("Q2-12", "EXP-05", "PRIMARY", "window", "CAUTION medium / big", "179 / 115", 9135, "1.9595 / 1.2589", "T-S4", f"{S4}/08 SENS-016/017", "A11-PRIMARY-*", "medium 2.8 m ungrounded"),
 ("Q2-13", "EXP-05", "RESOLUTION", "window", "CAUTION medium / big", "39 / 22", 5935, "0.6571 / 0.3707", "T-S4", f"{S4}/08 SENS-056/057", "A11-RESOLUTION-*", "medium 2.8 m ungrounded"),
 ("Q2-14", "EXP-01", "both", "window", "C0-C3 divergences", "see 04", "", "", "IDENTITY_BY_CONSTRUCTION", f"{S4}/06", "A03-*", "identities of the mask table"),
]
wcsv("06_RQ2_RESULTS_AND_DENOMINATORS.csv", ["result_id", "exp_id", "config", "population", "quantity", "numerator", "denominator", "percent", "evidence_tier", "locator", "p3_checks", "scope_note"], rq2)

# ------------------------------------------------------------------ 07 sensitivity and confounds
env, sl, sc = F["envelopes"], F["slopes"], F["sens_composition"]
rows = [
 ("S7-01", "EXP-02", "Step 4 08 composition", f"{sc['rows']} rows = {sc['configuration_rows']} configuration rows ({sc['distinct_parameter_sets']} distinct parameter sets) + {sc['summary_rows']} summary rows {sc['summary_ids']}", "", "DSC07-05; A08-rows", "not 78 program executions; Path A ran threshold_sensitivity.py once (saved log)"),
 ("S7-02", "EXP-02", "Sourced small-vessel envelope PRIMARY", f"{env['PRIMARY']['sourced_min']}-{env['PRIMARY']['sourced_max']}% over {env['PRIMARY']['sourced_cells']} cells (n {env['PRIMARY']['sourced_n_min']}-{env['PRIMARY']['sourced_n_max']})", "SOURCED (R_C values) x SOURCED/DESIGNER wave pairs", "A09-PRIMARY-env", "deterministic range, not a CI"),
 ("S7-03", "EXP-02", "Sourced small-vessel envelope RESOLUTION", f"{env['RESOLUTION']['sourced_min']}-{env['RESOLUTION']['sourced_max']}% over {env['RESOLUTION']['sourced_cells']} cells (n {env['RESOLUTION']['sourced_n_min']}-{env['RESOLUTION']['sourced_n_max']})", "as above", "A09-RESOLUTION-env", ""),
 ("S7-04", "EXP-02", "Full 20-cell grid (low authority)", f"PRIMARY {env['PRIMARY']['grid_min']}-{env['PRIMARY']['grid_max']}%; RESOLUTION {env['RESOLUTION']['grid_min']}-{env['RESOLUTION']['grid_max']}%", "mixes vessel bands incl. ungrounded medium 2.8 m", "SENS-040/080", "keep separate from S7-02/03"),
 ("S7-05", "EXP-02", "Rainfall onset sweep R_C 5.0-19.9", "spread 0.4817 pp PRIMARY / 0.7751 pp RESOLUTION", "10.0 is non-MET (JPS/DID)", "A17-*-rain", "rain boundary not driving the headline"),
 ("S7-06", "EXP-02", "Wind onset sweep W_C 18-25 kn", "window CAUTION unchanged (531 / 266)", "MET Cat 1", "A17-*-wind", "no effect in this record; not 'wind irrelevant'"),
 ("S7-07", "EXP-02", "Wave pairs (0.75,1.25) / (1.25,1.5)", "14.7455 / 2.5397% PRIMARY; 14.1870 / 1.6681% RESOLUTION", "designer perturbations", "A17-*-wavepairs", "(1.25,1.5) moves O_U too"),
 ("S7-08", "EXP-02", "Slope definition (i) paired-endpoint secant", f"{sl['PRIMARY']['paired_endpoint']} / {sl['RESOLUTION']['paired_endpoint']} pp per 0.05 m of O_C", "D-008", "A10-*-paired; Step 4 SENS-012/014/052/054; AAI phase7 doc 236-239", "source LOCATED (not DOCUMENTED_ONLY); both boundaries move"),
 ("S7-09", "EXP-02", "Slope definition (ii) fixed-upper sweep O_C 0.80-1.25, O_U = 1.25", f"{sl['PRIMARY']['fixed_upper']} / {sl['RESOLUTION']['fixed_upper']} pp per 0.05 m", "D-008", "A10-*-fixed; P0 CHK-05 endpoints only", "IMPORTED_P0_AGENT_CHECK: no Step 4 row at O_C = 0.80; endpoint O_C = O_U is a degenerate band"),
 ("S7-10", "EXP-03", "Common-period sequential contrast", f"+{cp['wave_product_term_pp']} pp (wave product, common hours) then {cp['record_length_term_pp']} pp (record length); net {cp['net_pp']} pp", "descriptive", "A12-cp", "order-dependent; wave product, grid and wind-wave co-location (7.20 vs 2.73 km) change together; not a causal 'resolution effect'"),
 ("S7-11", "EXP-03", "383/5,935", f"{cp['primary_common_pct']}%; Path A printed {cp['pathA_printed'][2]}%", "IMPORTED_FROZEN_RESULT", "A12-cp-unique; DSC07-17", "unique consistent integer; not an independent count"),
 ("S7-12", "EXP-02", "Attribution stability across the grid", "NOT COMPUTED", "", "no stored artefact", "no claim permitted"),
 ("S7-13", "EXP-02", "Statistical uncertainty", "NOT COMPUTED", "", "", "hours autocorrelated; no CI or significance test valid on N hours"),
]
wcsv("07_RQ2_SENSITIVITY_AND_CONFOUNDS.csv", ["row_id", "exp_id", "item", "value", "source_vs_designer", "locator", "interpretation_limit"], rows)

# ------------------------------------------------------------------ 08 RQ3 attribution
rows = []
for c, cfg in (("PRIMARY", P), ("RESOLUTION", R)):
    for g in ("g_o", "g_r", "g_w", "g_t", "g_m"):
        b = cfg["binding"][g]
        status = {"g_t": "STRUCTURAL: codomain {SAFE, UNSAFE}; cannot bind CAUTION", "g_m": "STRUCTURALLY PINNED SAFE (D = {m}); lower bound"}.get(g, "MEASURED")
        rows.append([c, "window", g, b["enters_CAUTION"], b["binds"], b["masked_by_UNSAFE"], b["enters_UNSAFE"], cfg["CAUTION"],
                     f"{round(100*b['binds']/cfg['CAUTION'],2)}%", 0, status, f"{S4}/05 DEC-{c}-{g}; P2 window_caution_binding", "T-S4+T-P2+P3-ARITH"])
    q = cfg["p0_imported"]
    rows.append([c, "all-daylight CAUTION (all hours of day)", "g_o", "", "", "", "", q["daylight_caution_n"], f"{q['daylight_caution_g_o_share_pct']}%", "",
                 "IMPORTED_P0_AGENT_CHECK; numerator not saved", "p0_v0.2/checks/p0_small_checks_output.json; denominator = Step 4 all-hours CAUTION", "P0_SCOPING_EVIDENCE"])
    rows.append([c, "all hours", "g_w", q["g_w_activations_all_hours"], 0, "", "", cfg["all_hours"]["denominator"], "", "",
                 f"IMPORTED_P0_AGENT_CHECK; sole maximum {q['g_w_activation_is_sole_max']}", "p0_v0.2/checks/p0_small_checks_output.json", "P0_SCOPING_EVIDENCE"])
wcsv("08_RQ3_COMPONENT_ATTRIBUTION.csv", ["config", "population", "component", "enters_CAUTION", "binds_final_CAUTION", "CAUTION_masked_by_UNSAFE", "enters_UNSAFE",
     "population_CAUTION_or_N", "binding_share", "ties", "status", "locator", "evidence_tier"], rows)

# ------------------------------------------------------------------ 09 evidence chain
E = "ELIGIBLE_FOR_LATER_REVIEW"; Q = "QUALIFY"; W = "WITHHOLD"; NS = "NOT_SUPPORTED"
fmap = {
 "FND-01": ("EXP-01", "S4 04 OCC-PRIMARY-departure_window; 06 POL-PRIMARY-C1C2", "A01-PRIMARY-*; A03-PRIMARY-C1C2", "P1 N; P2 531 MATCH; DSC-07 MATCH", "T-S4+T-P2+T-P1(den)", E, "activation rate of eligible hours only; FND-35/36 qualifiers"),
 "FND-02": ("EXP-01", "S4 04 OCC-RESOLUTION-departure_window; 06 POL-RESOLUTION-C1C2", "A01-RESOLUTION-*", "P1 N; P2 266 MATCH", "T-S4+T-P2+T-P1(den)", E, "as FND-01; complete-case 5,935"),
 "FND-03": ("EXP-01", "S4 04", "A01-*-p2", "P2 MATCH", "T-S4+T-P2", E, ""),
 "FND-04": ("EXP-01", "condition_comparison.py:90-105; S4 06", "A02-*; A03-*; A04-*", "P2 03", "IDENTITY_BY_CONSTRUCTION", E, "interpretation constraint: invariant to A_AI(CAUTION) content"),
 "FND-05": ("EXP-01", "S4 06 POL-*-C0C1/C0C2", "A03-*", "P2 03", "IDENTITY_BY_CONSTRUCTION", E, "mask identities, not effects"),
 "FND-06": ("EXP-02", "S4 08 SENS-019..038, 059..078", "A09-*", "DSC-07", "T-S4+P3-ARITH", E, "deterministic range"),
 "FND-07": ("EXP-02", "S4 08 SENS-040/080", "A09-* (grid min/max)", "DSC-07", "T-S4", Q, "mixes vessel classes; medium 2.8 m ungrounded; low authority"),
 "FND-08": ("EXP-02", "S4 08 SENS-012/014/052/054", "A17-*-wavepairs", "DSC-07", "T-S4", E, "(1.25,1.5) moves O_U"),
 "FND-09": ("EXP-02", "S4 08 SENS-012/014/052/054; P0 CHK-05 endpoints", "A10-*", "none for (ii)", "(i) T-S4; (ii) IMPORTED_P0_AGENT_CHECK", Q, "quote only with sweep definition (D-008); (i) source located"),
 "FND-10": ("EXP-02", "S4 08 SENS-002..006/042..046", "A17-*-rain", "DSC-07", "T-S4", E, ""),
 "FND-11": ("EXP-02", "S4 08 SENS-007..011/047..051", "A17-*-wind", "DSC-07", "T-S4", E, "avoid 'structural zero' ambiguity (DSC-03)"),
 "FND-12": ("EXP-03", "S4 08 SENS-081/082", "A12-cp*", "DSC-07 DSC07-17", "IMPORTED_FROZEN_RESULT (383)", Q, "descriptive, order-dependent, confounded"),
 "FND-13": ("EXP-05", "S4 08 SENS-016/017/056/057", "A11-*", "DSC-07", "T-S4", Q, "medium 2.8 m unresolved (N-018)"),
 "FND-14": ("EXP-04", "S4 08 SENS-018/058; P2 slots", "A07-*", "P2; DSC-07 RC-01/02", "T-S4+T-P2+P3-ARITH", E, "limitation: conditional on night policy"),
 "FND-15": ("EXP-15", "A18.2 05_exclusion_and_incremental_binding.csv", "A16-*", "P0 CHK-06", "SAVED_EXPERIMENT_OUTPUT+P3-ARITH", W, "D-009 undecided; simulated heuristic"),
 "FND-16": ("EXP-01", "S4 10 B-05; condition_comparison.py (no generator)", "", "DSC-07 DSC07-18", "T-DSC07", E, "limitation"),
 "FND-17": ("EXP-01", "S4 10 B-08; 17 Nov handover", "", "none (event count never recomputed)", "T-DOC", Q, "autocorrelation limitation stands; 201 days / 85-123 events are documentary"),
 "FND-18": ("EXP-06", "S4 05 DEC-*", "A05-*", "P2 binding MATCH", "T-S4+T-P2", E, "site-specific; shares 97.55% / 2.45% and 95.11% / 4.89%"),
 "FND-19": ("EXP-07", "p0_small_checks_output.json", "A06-*", "NONE", "IMPORTED_P0_AGENT_CHECK", Q, "P0-only; numerator not saved; different denominator from FND-18"),
 "FND-20": ("EXP-08", "p0_small_checks_output.json (all hours); S4 05 DEC-*-g_w (window)", "A05-*-g_w-*", "window: DSC-07 DSC07-06, P2; all hours: NONE", "window T-S4; all hours IMPORTED_P0_AGENT_CHECK", Q,
            "state scope: all hours 2 / 1 (P0) vs window enters CAUTION 1 / 0, binds 0"),
 "FND-21": ("EXP-06", "canonical_figures.py:140; P2 FS-09", "", "P2", "T-P2 (code)", E, "lower bound"),
 "FND-22": ("EXP-06", "S4 05 DEC-*-g_t", "A17-*-gt-unsafe", "P2 slots", "T-S4+T-P2", E, "night policy is researcher-defined"),
 "FND-23": ("EXP-06", "S4 05 DEC-*", "A05-*-entry", "P2", "T-S4+P3-ARITH", E, "activation differs from binding"),
 "FND-24": ("EXP-09", "Step 3 _test_summary.json; 06/07 CSVs", "", "DSC-07 DSC07-01; P2 DSC-P2-06", "AUDIT_ARTIFACT qualified", Q, "35 original-code / 27 expectation / 164 parity (D-022 cond. 4)"),
 "FND-25": ("EXP-11", "condition_comparison.py:93,99; S4 06 POL-*-C1C3", "A02-mask-C3; A03-*-C1C3", "P2 03", "IDENTITY_BY_CONSTRUCTION", E, "structural identity, not a baseline result"),
 "FND-26": ("EXP-10", "appendix-c C.1/C.1b", "", "P2 09, P2 06", "T-FORMAL", Q, "operational fail-safe NOT implemented for w/r/o (DSC-P2-01..03)"),
 "FND-27": ("EXP-10", "appendix-c C.2", "A02-sets", "P2 09", "T-FORMAL", E, "true by definition"),
 "FND-28": ("EXP-10", "appendix-c C.3", "A15-tests; A14-*", "P2 08, P2 09", "T-FORMAL+T-P2", Q, "conditional on caller-supplied S; no L2->L3 integration (DSC-P2-04)"),
 "FND-29": ("EXP-10", "lock sections F, Q; P0 08 inventory", "", "none", "T-DOC", W, "CLM-08 withheld pending N-017"),
 "FND-30": ("EXP-09", "canonical_figures.py:135-138; P2 02", "", "P2 02", "T-P2 (code)", E, ""),
 "FND-31": ("EXP-09", "Step 3 A-03; appendix-c line 607", "", "DSC-07", "AUDIT_ARTIFACT", Q, "limitation linked to withheld CLM-08"),
 "FND-32": ("EXP-05", "appendix-c line 611", "", "none", "T-DOC", Q, "N-018 open"),
 "FND-33": ("EXP-04", "canonical_gt.py:93-105; P2 slot audit", "A07-*-slot6", "P2", "T-P2", E, "boundary judged at hour start"),
 "FND-34": ("EXP-12", "batch5 rule-activation-summary.csv; fidelity-results.json", "A14-*", "P2 DSC-P2-07", "SAVED_PROTOTYPE_ARTIFACT+P3-ARITH", Q, "292 enumerated synthetic cases, not real episodes"),
 "FND-35": ("EXP-14", "Step 2 D-08", "", "P1; DSC-07", "T-P1+T-DSC07", E, "limitation; accompanies every replay number"),
 "FND-36": ("EXP-14", "Step 2 D-07", "", "P1 (D-018)", "T-P1", E, "limitation"),
 "FND-37": ("EXP-14", "S4 03 POP-02; P1 P1-04/P1-05", "A13-res-retained", "P1 independent", "T-P1", E, ""),
 "FND-38": ("EXP-01", "canonical_figures.py:127; P1 08; P2 FS-01", "A13-res-retained", "P1; P2", "T-P1+T-P2", E, "limitation; DSC-12 / D-016"),
}
cmap = {
 "CLM-01": ("EXP-01", E, "numbers traced and cross-checked; must carry every P0 scope limit, FND-35/36, autocorrelation, activation-rate framing"),
 "CLM-02": ("EXP-02", Q, "range is eligible; slopes only with sweep definition (D-008); 'no measurable effect' of wind is window CAUTION only"),
 "CLM-03": ("EXP-03", Q, "383 IMPORTED_FROZEN_RESULT; descriptive, order-dependent, confounded"),
 "CLM-04": ("EXP-05", Q, "medium figure depends on ungrounded 2.8 m (N-018)"),
 "CLM-05": ("EXP-04", E, "daylight denominators traced to P2 slot counts"),
 "CLM-06": ("EXP-06", Q, "window shares 97.55/2.45 (not 97.6 unless rounded and stated); '2 activations, 0 bindings' is all-hours P0-imported; window g_w enters CAUTION once (masked)"),
 "CLM-07": ("EXP-10", Q, "PARTIALLY SUPPORTED: formal totality/containment yes; operational totality and missing-input fail-safe NOT implemented (DSC-P2-01..04); RQ1 status open (D-007, D-010)"),
 "CLM-08": ("EXP-10", W, "withheld pending N-017 source-vs-designer inventory review"),
 "CLM-09": ("EXP-01", E, "identity verified (A04: 15 of 16 subsets give identical divergence)"),
 "CLM-10": ("EXP-15", W, "D-009 undecided; simulated"),
 "CLM-11": ("EXP-12", Q, "state that the 292 episodes are enumerated synthetic cases"),
 "CLM-12": ("none", NS, "excluded by lock section P"),
 "CLM-13": ("EXP-18", NS, "claim withdrawn; EXP-18 trace is documentary only"),
}
rows = []
for k in sorted(FND):
    f = FND[k]
    exp, loc, chks, cross, tier, st, lim = fmap[k]
    rows.append(["FINDING", k, f["rq"], f["polarity"], f["statement"], f["claim_ids"], exp, loc, chks, cross, tier, "NO", st, lim, f["verification_status"], f["numerator"], f["denominator"], f["value"]])
for k in sorted(CLM):
    c = CLM[k]
    exp, st, lim = cmap[k]
    rows.append(["CLAIM", k, c["rq"], "", c["candidate_claim"], c["supporting_findings"], exp, "", "", "", c["evidence_category"], "NO", st, lim, c["readiness"], "", "", ""])
wcsv("09_EVIDENCE_CHAIN_FOR_CLAIMS.csv", ["record_type", "id", "rq", "polarity", "statement_p0", "linked_ids", "experiment", "saved_row_locator", "p3_checks",
     "p1_p2_dsc07_crossref", "evidence_tier", "researcher_approved", "p3_status", "precise_limitation", "p0_verification_or_readiness", "numerator", "denominator", "value"], rows)

# ------------------------------------------------------------------ 12 discrepancies
D = [
 ("P3D-01", "Medium", "P0 v0.2 03 EXP-07 'independent_reproduction: Yes: P0 CHK-05 recomputed independently'; 04 FND-19 'REPRODUCED'", "p0_v0.2/checks/p0_small_checks.py imports canonical_gt and pandas; output json has no numerator",
  "EXP-07 / FND-19 rest on one agent computation with canonical code; no P1/P2/DSC-07 verification; 98.71% numerator unsaved", "label IMPORTED_P0_AGENT_CHECK; never cite as independently verified", "OPEN"),
 ("P3D-02", "Low", "P0 v0.2 FND-20/EXP-08 (all hours 2 / 1)", "Step 4 05 DEC-PRIMARY-g_w enters_CAUTION 1, masked 1; DEC-RESOLUTION-g_w 0 (DSC07-06)",
  "two different populations; all-hours figures P0-only", "always state population: all hours (P0) vs window (Step 4)", "OPEN"),
 ("P3D-03", "Low", "P0 v0.2 EXP-02 '78 executions / 56 configurations'", "Step 4 08: 82 rows = 78 configuration rows (56 distinct) + 4 summary rows; Path A log shows one invocation",
  "rows are not executions", "use 'configuration rows'", "CORRECTED_IN_P3_RECORDS"),
 ("P3D-04", "Low", "P0 v0.2 EXP-09/FND-24 '62/62 fixtures; 164/164 parity'", "DSC07-01; D-022 cond. 4", "overstates original-code comparison", "35 original-code / 27 expectation / 164 parity", "CORRECTED_IN_P3_RECORDS"),
 ("P3D-05", "Low", "P0 v0.2 EXP-13 'Not recorded in P0'", "p2/08_TEST_RESULTS.json 139/139", "superseded", "annotate; tests are Layer 3 engine/rule tests only", "CORRECTED_IN_P3_RECORDS"),
 ("P3D-06", "Low", "P0 v0.2 EXP-18 'Not located in P0' / CLM-13 'figures not traced'", "data/journal1-canonical-consistency-sync/empirical-verification.json '3661 / 3439 / 222 / 26 / 10.36%'",
  "a saved documentary trace exists; it is a consistency record, not a computation", "cite as T-DOC; keep outside locked RQs", "CORRECTED_IN_P3_RECORDS"),
 ("P3D-07", "Info", "P0 v0.2 FND-09 (ii) T3; CLM-02 slopes", "fixed-upper endpoints exist only in P0 CHK-05 (no Step 4 row at O_C 0.80; O_C 1.25 = O_U degenerate); paired-endpoint traceable to Step 4 SENS-012/014/052/054 and AAI phase7 doc 236-239",
  "slope (i) source located; slope (ii) P0-only", "quote each only with its sweep (D-008)", "OPEN"),
 ("P3D-08", "Medium", "P0 v0.2 EXP-01 'independent reproduction: Yes: A18.1 Step 4 Path B (stdlib)'", "DSC07-02 (Path B loads the Step 3 transcription); P2 reran canonical code (conformance)",
  "window state numerators have no fully independent recount; only denominators are independent (P1)", "describe as 'reproduced by original code, Step 3 transcription and P2 canonical conformance recheck'", "OPEN (carries DSC07-02)"),
 ("P3D-09", "Medium", "Lock section H / CLM-01 framing of Delta_L2 as comparison against participation-only gating", "P3 A04 enumeration: 15 of 16 subsets X of FULL give identical C1-vs-C2_X divergence",
  "the comparison cannot discriminate the chosen CAUTION vocabulary; C3 zero divergence is a structural identity", "present Delta_L2 as P(CAUTION) by construction (CLM-09); no novelty inference", "OPEN (evaluation design)"),
 ("P3D-10", "Medium", "RQ1 / CLM-07 'classification remains total'", "P2 06 FS-01..FS-11; DSC-P2-01..04", "no empirical demonstration of the safety contract end to end; operational fail-safe not implemented",
  "keep CLM-07 PARTIALLY SUPPORTED; formal vs implemented distinguished (05)", "OPEN (carries DSC-P2-01..04)"),
 ("P3D-11", "Low", "P0 v0.2 FND-17 '531 CAUTION hours in 201 days and 85-123 independent events'", "no saved artefact recomputes the event count", "documentary only",
  "use only as qualitative autocorrelation limitation", "OPEN"),
 ("P3D-12", "Info", "research/non-degeneracy/causal/causal-replication-results.md line 23 ('~30.5 pp ... leakage')", "same file line 4 withdraws that statement", "internal correction inside an excluded experiment",
  "if ever cited, use the corrected statement only", "NOTED"),
 ("P3D-13", "Low", "CLM-06 'g_o ... 97.6%'", "518/531 = 97.55% (A05)", "rounding to 1 dp", "state 518/531 (97.55%) or declare rounding", "OPEN"),
 ("P3D-14", "Info", "J1_P3_TASK_v0.2 s8 '755-file ... integrity'", "D-025 R1; P3 hash tree 1,063 files", "superseded by R1", "P3 integrity covers the full scope", "CORRECTED_BY_R1"),
 ("P3D-15", "Info", "EXP-20 (A18.3)", "no research_audits/A18_3* folder; A18.4 report lines 126, 161 and A18.2-R register mentions", "no evidence", "UNVERIFIED/EXCLUDED (DSC-09)", "OPEN"),
 ("P3D-16", "Info", "EXP-21 (A18.4)", "report status: Track A HOLD 0 bytes; Track B HOLD 0 records; raw/ holds README.md only", "no data", "EXCLUDED", "NOTED"),
 ("P3D-17", "Low", "P0 v0.2 FND-28 / lock 'Safety Dominance holds by implementation'", "P2 DSC-P2-04, DSC-P2-09 (historical_replay.py:246 vacuous)", "holds only for caller-supplied S in Layer 3", "state the condition with every use", "OPEN"),
]
wcsv("12_DISCREPANCIES.csv", ["p3_id", "severity", "locator_A", "locator_B", "finding", "bounded_correction", "status"], D)
CARRIED = "DSC-P2-01 (High), DSC-P2-02, DSC-P2-03, DSC-P2-04 (D-022); DSC07-01, DSC07-02, DSC07-17 (D-024); DSC-05 / N-018 (2.8 m); D-009 (A18.2); D-007 / D-010 (RQ authority); N-017 (CLM-08); DSC-09 (A18.3); DSC-11 (RES g_w all-hours count)"

# ------------------------------------------------------------------ 01 source manifest
srcs = []
seen = set()
for p, scope in F["read_log"]:
    if p in seen:
        continue
    seen.add(p)
    srcs.append((p, "PRIMARY_INPUT (read by p3_facts.py)", scope))
extra = [
 (f"{P0}/03_Experiment_to_RQ_Matrix.csv", "P0 v0.2 authority (read by p3_build.py)", "full"),
 (f"{P0}/04_Findings_Register.csv", "P0 v0.2 authority", "full"),
 (f"{P0}/06_Claims_Register.csv", "P0 v0.2 authority", "full"),
 (f"{P0}/02_Research_Evidence_Inventory.csv", "P0 v0.2 locator index", "targeted (INV ids)"),
 (f"{P0}/05_Discrepancies_and_Limitations.md", "P0 v0.2", "targeted (DSC-02, DSC-09 lines)"),
 (f"{P0}/08_Source_vs_Designer_Inventory.csv", "P0 v0.2 (CLM-08 context)", "not opened beyond ids (CLM-08 withheld)"),
 ("journal1/evidence-review/p2/06_FAILSAFE_AND_REPLAY_MATRIX.csv", "P2 accepted output", "full"),
 ("journal1/evidence-review/p2/02_CONTRACT_AND_RULE_MATRIX.csv", "P2 accepted output", "full"),
 ("journal1/evidence-review/p2/11_DISCREPANCIES.csv", "P2 accepted output", "full"),
 ("journal1/evidence-review/dsc07/06_DISCREPANCIES.csv", "DSC-07 accepted output", "full"),
 ("journal1/evidence-review/p1/04_DISCREPANCIES.csv", "P1 accepted output", "full"),
 ("docs/analysis/final-research-chain-lock.md", "locked RQ1-RQ3", "targeted (section E lines 44-50; table lines 203-205)"),
 ("publications/active/aai-2026/drafts/aai-2026-phase7-evidence-resolution.md", "cited publication (slope (i))", "targeted (lines 230-242)"),
 ("scripts/canonical_figures.py", "frozen code (TEXT ONLY)", "not opened in P3; line references via P2 02/06"),
 ("scripts/condition_comparison.py", "frozen code (TEXT ONLY)", "targeted text lines 1-30, 81-105"),
 ("CLAUDE.md", "project instructions", "session context (provenance contract; EXP-18 figures)"),
]
for t in extra:
    if t[0] not in seen:
        srcs.append(t); seen.add(t[0])
rows = []
for p, role, scope in srcs:
    h = HASH.get(p, {})
    rows.append([p, role, scope, h.get("sha256", "NOT_IN_HASH_TREE"), h.get("bytes", ""), BLOB.get(p, "untracked_or_n/a")])
wcsv("01_SOURCE_MANIFEST.csv", ["path", "role", "read_scope", "sha256_before", "bytes", "git_blob"], rows)

# ------------------------------------------------------------------ markdown deliverables
cnt = {}
for e in X.values():
    cnt[e[0]] = cnt.get(e[0], 0) + 1
st = {}
for r in list(fmap.values()):
    st[r[5]] = st.get(r[5], 0) + 1
stc = {}
for r in cmap.values():
    stc[r[1]] = stc.get(r[1], 0) + 1
nmatch = sum(1 for c in CHK if c["outcome"] == "MATCH")
F_STATS = dict(exp=cnt, fnd=st, clm=stc, checks=len(CHK), match=nmatch)
json.dump(F_STATS, open(os.path.join(P3, "outputs", "p3_summary.json"), "w"), indent=1, sort_keys=True)

wtxt("00_README.md", f"""
# J1_P3_EVIDENCE_v0.1: experimental evidence, baselines and RQ traceability

**Status:** agent-reported evidence package, 2026-11-22. Executed under D-025 (N-038) against J1_P3_TASK_v0.2 with binding corrections R1-R4. Awaiting ChatGPT independent review (N-041) and the researcher's decision.

{NONCLAIM}

## Scope
- This package audits evidence eligibility for locked RQ1-RQ3 (`docs/analysis/final-research-chain-lock.md` section E). It is not an experimental rerun.
- Supervisor authority over the RQs remains open (DSC-01; D-007, D-010). P3 does not decide which RQ set is authoritative.
- Inputs were saved artefacts only: P0 v0.2 registers, accepted P1/P2/DSC-07 outputs, A18.1 Step 2-4 saved CSV/JSON/logs, and saved outputs of A18.2, A18.2-R, non-degeneracy, Batch 5, E5, A18.4 and the consistency-sync record.
- Pre-existing Python was read as text only.
- No raw dataset rows were opened. Raw files were hashed for integrity only, as permitted by R4.
- No classifier, `g_t`, generator, benchmark or test was run.

## New scripts (stdlib only, `python3 -I -B`, import no repository code)
- `checks/p3_hash_tree.py`: before/after integrity snapshot over the full R1/R2 scope.
- `checks/p3_facts.py`: {F_STATS['checks']} arithmetic and consistency checks over saved artefacts. Results: {F_STATS['match']} MATCH, {F_STATS['checks']-F_STATS['match']} MISMATCH.
- `checks/p3_build.py`: builds deliverables 00-16.
- `checks/p3_finalise.py`: execution log, integrity comparison and SHA256SUMS.

## Evidence-tier vocabulary
| Tier | Meaning |
|---|---|
| T-P1 | Independent stdlib recount in Pass 1 (denominators, populations, missingness) |
| T-P2 | Pass 2 canonical-code conformance recheck (D-021) or P2-executed test. Not independent of the original implementation |
| T-DSC07 | DSC-07 report-to-saved-artefact reconciliation |
| T-S4 | A18.1 Step 4 saved artefact. Path A is the original script; Path B depends on the Step 3 transcription (DSC07-02) |
| IMPORTED_FROZEN_RESULT | Saved number with no independent trace (for example 383/5,935) |
| IMPORTED_P0_AGENT_CHECK / P0_SCOPING_EVIDENCE | Computed only by the P0 agent check (`p0_small_checks.py`, which imported canonical_gt). Accepted for scoping only (D-015) |
| IDENTITY_BY_CONSTRUCTION | Fixed by the mask table; not measured |
| T-FORMAL | Documented proof, not re-derived |
| T-DOC | Documentary trace only |
| P3-ARITH | P3 arithmetic over saved artefacts. Not a new experiment |

## Evaluation types (task section 1)
- **a.** Formal identity or contract conformance.
- **b.** Retrospective computed descriptive quantity.
- **c.** Synthetic prototype or simulated proposal result.
- **d.** Engineering test.
- **e.** Unsupported or held.

## Coverage
- **Experiments:** all 21 classified. {', '.join(f'{k} {v}' for k, v in sorted(cnt.items()))}.
- **Findings** (38): {', '.join(f'{k} {v}' for k, v in sorted(st.items()))}.
- **Claims** (13): {', '.join(f'{k} {v}' for k, v in sorted(stc.items()))}.
- **Researcher approval:** NO for every record.

## Files
| File | Contents |
|---|---|
| 01 | Source manifest |
| 02 | Execution log |
| 03 | Experiment scope and eligibility |
| 04 | Estimand and baseline matrix |
| 05 | RQ1 specification vs implementation |
| 06 | RQ2 results and denominators |
| 07 | RQ2 sensitivity and confounds |
| 08 | RQ3 component attribution |
| 09 | Evidence chain for claims |
| 10 | Negative, degenerate and limitation findings |
| 11 | Baseline and novelty boundary |
| 12 | Discrepancies |
| 13 | RQ synthesis |
| 14 | Claims JSON |
| 15 | Limitations |
| 16 | Reproducibility |

`outputs/` holds `p3_facts.json`, `p3_arithmetic_checks.csv` and `p3_summary.json`. `logs/` holds the integrity, cache, git and stdout records.

## Observed vs synthetic
- **Observed reanalysis:** EXP-01..08 and EXP-14.
- **Synthetic fixtures or prototype:** EXP-09, EXP-12 and EXP-13.
- **Simulated:** EXP-15..17.
- **Documentary:** EXP-18 and EXP-19.
- **No artefact:** EXP-20.
- **HOLD:** EXP-21.
""")

wtxt("10_NEGATIVE_DEGENERACY_LIMITATIONS.md", f"""
# 10 Negative, degenerate and unmeasured findings

All of these are preserved as findings. None is a defect to be repaired in P3.

## Negative results (RQ3, RQ2)
1. **Three of five components never bind window CAUTION.** g_w, g_t and g_m bind no window CAUTION hour in either configuration. g_o binds 518/531 (97.55%) and 253/266 (95.11%); g_r binds 13 in each; there are no ties. Sources: Step 4 05, cross-checked with P2.
2. **g_w activates rarely and never decides.** In the window it enters CAUTION once in PRIMARY (an hour already UNSAFE through another component) and never in RESOLUTION. Over all hours it activates 2 / 1 times, from the P0 agent check only. It never binds. Do not write "never fires".
3. **The wind boundary has no effect on window CAUTION.** W_C swept from 18 to 25 kn leaves 531/266 unchanged.
4. **The rainfall boundary has little effect.** R_C swept from 5.0 to 19.9 mm/hr moves Delta_L2 by 0.4817 pp (PRIMARY) and 0.7751 pp (RESOLUTION).
5. **The intermediate state approaches vacuity for larger vessels.** Medium 1.9595% / 0.6571%; big 1.2589% / 0.3707%. The medium figure rests on an ungrounded 2.8 m boundary.

## Degenerate or tautological results
6. **Delta_L2 equals P(S = CAUTION) by construction.** 15 of the 16 subsets X of FULL give the same C1-vs-C2_X divergence, so the result is invariant to the CAUTION vocabulary (P3 A04).
7. **C1 and C3 masks are identical.** Their 0/9,135 and 0/5,935 divergence is a structural identity, not a baseline result.
8. **C0-vs-C1 and C0-vs-C2 divergences are identities.** They equal UNSAFE and CAUTION+UNSAFE occupancy.
9. **Layer 3 output is degenerate.** Only Delay is generated: 454 advisory records across 244 of 292 enumerated synthetic episodes, and 48 episodes produce nothing. R-SAFE-001 (Go) is DEFERRED. DepartureTime and Duration are unreachable with current inputs.
10. **The non-degeneracy gate failed as preregistered.** N2 (unstratified), N3 and N4 are FALSE. The causal replication's own report withdraws its leakage magnitude statement.

## Unmeasured effects (no claim permitted)
11. **The replay has no proposal generator.** No recommendation was withheld from anyone, and no interception, incident prevention, trust, utility or safety benefit was observed.
12. **There is no ground truth.** There are no incident data, AIS trips, fisher behaviour data, issued-forecast archive, calibrated local risk labels or expert-confirmed thresholds.
13. **The marine-warning archive is absent.** With g_m pinned SAFE, every state is a lower bound on severity.
14. **Operational fail-safe behaviour is not implemented for w/r/o.** Missing-input, range and freshness handling, startup refusal and the L2-to-L3 interface are formal only (DSC-P2-01..04).
15. **Several quantities were never computed.** There is no attribution stability over the grid, no statistical uncertainty, and no independent recount of the 201-day / 85-123-event autocorrelation figures.

## How these constrain interpretation
- **RQ2** can report how often the intermediate state occurs and how sensitive that frequency is to thresholds. It cannot report that the restriction is appropriate or beneficial.
- **RQ3** can report a site-specific binding profile. It can neither establish nor refute transfer.
- **RQ1** has formal properties and engineering tests, but no empirical end-to-end demonstration of the safety contract.
""")

wtxt("11_BASELINE_AND_NOVELTY_BOUNDARY.md", f"""
# 11 Baseline fairness and novelty boundary

This is not a literature-priority assessment; literature novelty verification is a separate task.

## Baselines as implemented (text read of `scripts/condition_comparison.py` lines 81-105)
| Condition | SAFE | CAUTION | UNSAFE |
|---|---|---|---|
| C0 ungated | FULL | FULL | FULL |
| C1 participation-only | FULL | FULL | EMPTY |
| C2 proposed | FULL | RESTRICTED = {{Go, Delay}} | EMPTY |
| C3 Flehmig-style port | FULL | FULL | EMPTY |

FULL = {{Go, Delay, DepartureTime, Duration}}.

## Fairness assessment
- **The baselines are fixed by definition.** C0-C3 are maps from state to admissible set over the same classified state sequence. No baseline was tuned, and none could perform better or worse, because no recommendations exist in the replay.
- **C3 is a simplified port, not a replication of Flehmig et al.** It keeps only the governance shape of a traffic light: the orange level keeps full AI scope. The literature method's supervisory behaviour, degradation index and backup control are absent. Its zero divergence from C1 follows from identical mask cells and is a structural identity, not an empirical win.
- **Pairwise divergences are identities of the mask table:**
  - C0 vs C1 = UNSAFE occupancy
  - C0 vs C2 = CAUTION + UNSAFE occupancy
  - C1 vs C2 = CAUTION occupancy
  - C1 vs C3 = 0

## Can the comparison answer the novelty question?
No. It shows that a designer-defined policy difference exists at CAUTION, and how often CAUTION occurs at this site (5.8128% / 4.4819%).

**Strong counterargument (recorded as required).** Any strict subset of FULL at CAUTION, including EMPTY, which would make the design a two-level participation gate with a different threshold, yields exactly the same Delta_L2. In P3 A04, 15 of 16 subsets give identical divergence. Delta_L2 therefore cannot distinguish the proposed graduated scope from:
- a participation-only gate that switches off at CAUTION, or
- any other restricted vocabulary.

The measured number is a property of the classifier's CAUTION band, not of the advisory restriction.

## What survives
| Category | Statements |
|---|---|
| **Survives as description** | The intermediate state occurs in 5.81% / 4.48% of eligible window hours. It is governed almost entirely by the wave CAUTION onset. Its frequency ranges 5.67-9.56% / 4.26-6.64% over sourced thresholds |
| **Tautology by construction** | Delta_L2 = P(CAUTION); C1 = C3; nesting of admissible sets; Safety Dominance for caller-supplied S |
| **Hypothesis (needs new evidence)** | That {{Go, Delay}} is the right CAUTION vocabulary; that restriction improves decisions or safety; that the design transfers to other sites or vessels |
| **Established mechanisms (conceded to prior work)** | Classification with max aggregation, participation gating, action masking and shielding, advisory inhibition by externally measured state, totality over incomplete observations |
| **Researcher-authored elements** | Three-state cardinality, the CAUTION vocabulary, night => UNSAFE, D = {{m}}, the 05:00-09:00 window, dual-configuration reporting, LOA-to-GRT transfer of wave bands, the 10.0 mm/hr non-MET boundary, and the 2.8 m medium boundary |

The itemised count of researcher-authored elements is withheld with CLM-08 (N-017).
""")

wtxt("13_RQ_SYNTHESIS.md", f"""
# 13 RQ1-RQ3 evidence synthesis

This synthesis is not manuscript prose and approves nothing. Every statement below remains a candidate.

## RQ1: operational specification
**Answer: partially supported.**

| What | Status | Evidence |
|---|---|---|
| Totality over ideal domains (C.1), strict containment (C.2) and Safety Dominance (C.3) | Formally specified | T-FORMAL |
| The three-state gate and masks | Executed in the historical classification | condition_comparison.py, A02 |
| Layer 3 rule sets | Tested | 139/139 unittest (P2) |
| Batch 5 prototype | 0 F1/F2 violations | 292 enumerated synthetic episodes |
| Operational totality over observations, the w/r/o missing-input fail-safe, range and freshness validation, startup refusal, and the classifier-to-Layer-3 interface | Not implemented and not tested | DSC-P2-01..04 |

- Safety Dominance holds only for a caller-supplied S.
- There is no empirical end-to-end demonstration of the safety contract.
- The part of RQ1 asking which elements are designer-decided is withheld with CLM-08 (N-017).
- Whether RQ1 remains an RQ is undecided (D-007, D-010).

## RQ2: empirical characterisation and robustness
**Answer: supported as description, with mandatory qualifiers.**

| Quantity | PRIMARY | RESOLUTION |
|---|---|---|
| Intermediate state, share of complete-case 05:00-09:00 hours (small vessels) | 531/9,135 = 5.8128% | 266/5,935 = 4.4819% |
| Sourced-threshold envelope | 5.6705-9.5567% | 4.2628-6.6386% |
| Daylight-only denominator | 9.5918% (5,536 = 0 + 55 + 3 x 1,827) | 7.4012% (3,594 = 0 + 33 + 3 x 1,187) |

- The 531/266 figures are cross-checked against P1 denominators and the P2 conformance recheck.
- The envelope is dominated by the wave onset. The rainfall boundary moves it by under 0.8 pp, and the wind boundary has no effect.
- The headline is conditional on the night policy, which the daylight-only denominator shows.
- The common-period contrast (+1.97 / -0.64 pp; 383/5,935 IMPORTED_FROZEN_RESULT) is descriptive, order-dependent and confounded.
- By construction, the frequency equals P(CAUTION) and cannot speak to recommendation effectiveness, interception, safety or utility.
- **Mandatory qualifiers:**
  - hindsight reanalysis, not issued forecasts
  - hours are autocorrelated
  - provider identity unverified
  - g_m pinned SAFE (lower bound)
  - complete-case denominator; a 5,940 counterfactual is reported separately

## RQ3: structural warrant of the multi-component classifier
**Answer: a site-specific negative characterisation is supported.**
- In window CAUTION hours, g_o binds 97.55% / 95.11% and g_r binds 2.45% / 4.89%. g_w, g_t and g_m bind none, and there are no ties.
- g_t cannot emit CAUTION, and g_m is structurally pinned.
- g_w enters window CAUTION once (PRIMARY, masked by UNSAFE). The all-hours activations (2 / 1) and all-daylight g_o shares (98.71% / 97.66% over 2,091 / 1,110) are P0-only imported evidence.
- The record does not warrant equal importance of the five components at this site. It neither establishes nor refutes transfer. Non-binding does not establish redundancy elsewhere.

## Contribution test
- **What survives** is the empirical characterisation of intermediate-state occurrence and its threshold dependence (RQ2) and the binding profile (RQ3), both as descriptions.
- **What does not** is any claim that the graduated design outperforms participation-only gating. Delta_L2 is invariant to the CAUTION vocabulary (see 11).
- **Mechanisms** are conceded to prior work.

## Open items
D-007 / D-010 (RQ authority), D-009 (A18.2), N-017 (CLM-08), N-018 (2.8 m), DSC-P2-01..04, DSC07-01/02/17, and P3D-01..17.
""")

wtxt("15_LIMITATIONS.md", f"""
# 15 Limitations of this package

1. **No new execution.** P3 re-derived nothing from raw data. Window and all-hours state counts trace to the original code (Step 4 Path A), the Step 3 transcription (Path B) and the P2 canonical-code conformance recheck. Only the denominators were counted independently (P1).
2. **Imported quantities stay imported:**
   - 383/5,935
   - the all-hours state split
   - the all-daylight g_o shares and all-hours g_w activations (P0 agent check only)
   - the fixed-upper slope endpoints (P0 only)
   - the EXP-18 transition figures (documentary only)
3. **Partial reading.**
   - Frozen code was read only at the targeted line ranges listed in 01.
   - Appendix C was not re-read in P3; formal statements rely on the P2 09 partial reading (D-022 condition 7).
   - The P0 08 source-vs-designer inventory was not reviewed (N-017).
4. **Historical source validity.**
   - Reanalysis is hindsight data.
   - Provider identity is unverified (D-018).
   - There is no marine-warning archive or issued-forecast archive.
   - The wave bands are LOA-sourced and applied to a GRT class.
5. **Run provenance.** Byte stability of the saved artefacts is not proof of how they were produced (D-024 condition 7).
6. **RQ supervision is unresolved** (DSC-01; D-007, D-010). P3 uses the locked RQ1-RQ3 without deciding their authority.
7. **Statistics.** No interval, significance test or independence assumption is valid on hourly N. The event-level count was never recomputed.
8. **Excluded or held experiments were not audited for correctness:**
   - EXP-17 (non-degeneracy and causal replication)
   - EXP-19 (E5 benchmark)
   - EXP-21 (A18.4)
   - EXP-15 and EXP-16 beyond the 227 recount
""")

wtxt("16_REPRODUCIBILITY.md", f"""
# 16 Reproducibility

Run from the repository root at HEAD f05edd1033dce5239e180fb21b4f9f585ff6dc24 with Python 3.10.12. Use stdlib only and set no environment variables.

```
python3 -I -B journal1/evidence-review/p3/checks/p3_hash_tree.py journal1/evidence-review/p3/logs/integrity_before.tsv
GIT_OPTIONAL_LOCKS=0 git ls-files -s > journal1/evidence-review/p3/logs/git_blobs.tsv   # tab-separated: meta<TAB>path
python3 -I -B journal1/evidence-review/p3/checks/p3_facts.py
python3 -I -B journal1/evidence-review/p3/checks/p3_build.py
python3 -I -B journal1/evidence-review/p3/checks/p3_hash_tree.py journal1/evidence-review/p3/logs/integrity_after.tsv
python3 -I -B journal1/evidence-review/p3/checks/p3_finalise.py
```

- The four P3 scripts import no repository code.
- `p3_facts.py` reads only the saved artefacts listed in 01 (read_log in `outputs/p3_facts.json`). It parses `condition_comparison.py` as text.
- Every check has a formula, a reference locator and an outcome in `outputs/p3_arithmetic_checks.csv`.
- **Reproducible:** P3's own arithmetic ({F_STATS['checks']} checks).
- **Not reproducible here:** the underlying saved numbers. Reproducing those would need the original programs, which D-025 forbids running.

**Key hashes** (sha256 before execution; see 01 for all inputs):
- Step 4 04 `{HASH.get(S4 + '/04_state_occupancy.csv', {}).get('sha256', '?')}`
- Step 4 05 `{HASH.get(S4 + '/05_component_risk_decomposition.csv', {}).get('sha256', '?')}`
- Step 4 06 `{HASH.get(S4 + '/06_policy_pairwise_divergence.csv', {}).get('sha256', '?')}`
- Step 4 08 `{HASH.get(S4 + '/08_sensitivity_and_secondary_results.csv', {}).get('sha256', '?')}`
- P2 slot audit `{HASH.get('journal1/evidence-review/p2/outputs/p2_gt_slot_audit.json', {}).get('sha256', '?')}`
- P0 CHK-05 output `{HASH.get(P0 + '/checks/p0_small_checks_output.json', {}).get('sha256', '?')}`
""")

# ------------------------------------------------------------------ 14 claims json
claims = []
for k in sorted(CLM):
    c = CLM[k]
    exp, stt, lim = cmap[k]
    claims.append(dict(claim_id=k, rq=c["rq"], candidate_claim=c["candidate_claim"], experiment=exp, evidence_category=c["evidence_category"],
                       p3_status=stt, limitation=lim, supporting_findings=c["supporting_findings"], researcher_approved=False,
                       prohibited_extrapolations=["safety benefit", "recommendation effectiveness", "causal effect", "trust", "universal transfer", "mechanism novelty", "statistical significance on hourly N"]))
json.dump(dict(package="J1_P3_EVIDENCE_v0.1", authority="D-025 (N-038), J1_P3_TASK_v0.2 + R1-R4", approvals_granted=False, carried_open=CARRIED,
               claims=claims, findings={k: fmap[k][5] for k in sorted(fmap)}), open(os.path.join(P3, "14_CLAIMS.json"), "w", encoding="utf-8"), indent=1)
print("built", F_STATS)
