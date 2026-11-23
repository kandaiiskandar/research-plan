"""J1-P6 builder: contribution-eligibility audit (new script, D-035). Stdlib only; imports NO repository code.

Reads frozen saved evidence only: P0 v0.2, P3, P4, P5, P5R matrices, the research-chain lock, and the P6 passage plan and
passage results recorded by the agent (paper passages are paraphrased; no paper text is copied). Builds the effective
66-row P5 view, P6-01..P6-13 deliverables, and validates the C2 approval-field schema and M9 wording rules.
No experiment, classifier, simulation, raw observation row, network or repository code.
Usage (repository root): python3 -I -B journal1/evidence-review/p6/checks/p6_build.py
"""
import csv, hashlib, json, os, re

ER = "journal1/evidence-review"
R = os.path.join(ER, "p6")
read = []
checks = []


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def rc(p, scope="full"):
    read.append((p, scope))
    return list(csv.DictReader(open(p, encoding="utf-8", newline="")))


def chk(cid, desc, got, exp, src):
    checks.append(dict(check_id=cid, description=desc, computed=json.dumps(got, ensure_ascii=False), expected=json.dumps(exp, ensure_ascii=False),
                       source=src, outcome="MATCH" if got == exp else "MISMATCH"))


def sums(d):
    out = {}
    for ln in open(os.path.join(d, "SHA256SUMS.txt"), encoding="utf-8"):
        h, rel = ln.rstrip("\n").split("  ", 1)
        out[rel] = h
    read.append((os.path.join(d, "SHA256SUMS.txt"), "full"))
    return out


# ---------------------------------------------------------------- frozen package integrity (P3, P4, P5, P5R)
for pk in ("p3", "p4", "p5", "p5r"):
    s = sums(os.path.join(ER, pk))
    bad = [rel for rel, h in s.items() if sha(os.path.join(ER, pk, rel)) != h]
    chk(f"I-{pk}", f"every {pk} file matches its SHA256SUMS", bad, [], f"{ER}/{pk}/SHA256SUMS.txt")
S5 = sums(os.path.join(ER, "p5"))
S5R = sums(os.path.join(ER, "p5r"))

# ---------------------------------------------------------------- sources
CLM0 = rc(f"{ER}/p0_v0.2/06_Claims_Register.csv")
FND0 = rc(f"{ER}/p0_v0.2/04_Findings_Register.csv")
EXP0 = rc(f"{ER}/p0_v0.2/03_Experiment_to_RQ_Matrix.csv")
EXP3 = {r["exp_id"]: r for r in rc(f"{ER}/p3/03_EXPERIMENT_SCOPE_AND_ELIGIBILITY.csv")}
D3 = rc(f"{ER}/p3/12_DISCREPANCIES.csv")
ATT3 = rc(f"{ER}/p3/08_RQ3_COMPONENT_ATTRIBUTION.csv")
FND4 = {r["fnd_id"]: r for r in rc(f"{ER}/p4/03_FND_MASTER_VERIFICATION.csv")}
NEG4 = rc(f"{ER}/p4/06_NEGATIVE_AND_NULL_RESULTS.csv")
CLM4 = {r["claim_id"]: r for r in rc(f"{ER}/p4/08_CLAIM_ELIGIBILITY_AND_DEPENDENCIES.csv")}
DSC4 = rc(f"{ER}/p4/09_INHERITED_AND_NEW_DISCREPANCIES.csv")
A5 = rc(f"{ER}/p5/03_ASSUMPTION_EVIDENCE_LIMITATION_MATRIX.csv")
DSC5 = rc(f"{ER}/p5/10_INHERITED_AND_NEW_DISCREPANCIES.csv")
RQ5 = {r["claim_id"]: r for r in rc(f"{ER}/p5/11_RQ_TO_ASSUMPTION_AND_CLAIM_MATRIX.csv")}
A5R = rc(f"{ER}/p5r/03_ASSUMPTION_CORRECTIONS.csv")
OV5R = json.load(open(f"{ER}/p5r/06_STATUS_COUNT_OVERLAY.json", encoding="utf-8"))
read.append((f"{ER}/p5r/06_STATUS_COUNT_OVERLAY.json", "full"))
LOCK = open("docs/analysis/final-research-chain-lock.md", encoding="utf-8").read().splitlines()
read.append(("docs/analysis/final-research-chain-lock.md", "sections A, C, D, E, O, P"))
PLAN = rc(f"{R}/07b_P6_PASSAGE_PLAN.csv")
EXT = list(csv.DictReader(open(f"{R}/logs/external_working_files.tsv", encoding="utf-8"), delimiter="\t"))

chk("N-CLM", "claims (P0 v0.2 / P4 08 / P5 11)", [len(CLM0), len(CLM4), len(RQ5)], [13, 13, 13], "P0 06; P4 08; P5 11")
chk("N-FND", "findings (P0 v0.2 / P4 03)", [len(FND0), len(FND4)], [38, 38], "P0 04; P4 03")
chk("N-EXP", "experiments (P0 v0.2 / P3 03)", [len(EXP0), len(EXP3)], [21, 21], "P0 03; P3 03")
chk("N-NEG", "P4 negative/null entries", len(NEG4), 31, "P4 06")
chk("N-DSC", "P4 09 / P5 10 discrepancy rows", [len(DSC4), len(DSC5)], [29, 46], "P4 09; P5 10")
chk("N-PLAN", "passage plan rows", len(PLAN), 15, "07b")

# ---------------------------------------------------------------- [M7] effective 66-row P5 view (D-032)
p503 = sha(f"{ER}/p5/03_ASSUMPTION_EVIDENCE_LIMITATION_MATRIX.csv")
chk("M7-hash", "P5 03 sha equals P5 SHA256SUMS and P5R original_p5_03_sha256", [p503 == S5["03_ASSUMPTION_EVIDENCE_LIMITATION_MATRIX.csv"],
    sorted({r["original_p5_03_sha256"] for r in A5R})], [True, [p503]], "P5 SHA256SUMS; P5R 03")
sup = {}
for r in A5R:
    sup.setdefault(r["supersedes"], []).append(r["new_id"])
chk("M7-sup", "P5R supersession map", {k: sorted(v) for k, v in sup.items()},
    {"A5-035": ["A5-035a", "A5-035b"], "A5-036": ["A5-036a", "A5-036b"], "A5-043": ["A5-043a", "A5-043b"]}, "P5R 03")
eff = [dict(id=r["id"], p5_status=r["p5_status"], source="P5 03", assumption=r["assumption"]) for r in A5 if r["id"] not in sup]
for r in A5R:
    eff.append(dict(id=r["new_id"], p5_status=r["p5_status"], source="P5R 03 (supersedes " + r["supersedes"] + ")", assumption=r["assumption"]))
cnt = {}
for r in eff:
    cnt[r["p5_status"]] = cnt.get(r["p5_status"], 0) + 1
chk("M7-66", "effective view rows and counts equal P5R 06 overlay", [len(eff), cnt], [OV5R["overlay_rows"], OV5R["overlay_counts"]], "P5R 06")
effd = {r["id"]: r for r in eff}


def redirect(ids):
    out = []
    for a in [x for x in ids.split(";") if x]:
        out += sup.get(a, [a])
    return ";".join(out)


# ---------------------------------------------------------------- [M11] RQ text, local lock vs Drive control doc
def lock_rq(n):
    for ln in LOCK:
        m = re.match(r"> \*\*RQ%d — [^*]+\.\*\* (.*)$" % n, ln)
        if m:
            return m.group(1)
    return None


LOCAL = {n: lock_rq(n) for n in (1, 2, 3)}
# Transcribed from the Drive control document 143g1n57... section 2 (read 2026-11-23 via the Drive connector).
DRIVE = {
 1: "Can AI participation and admissible advisory scope be specified as two separate state-conditioned functions over a classified multi-component environmental state such that classification remains total and the containment property is preserved when some conceptually required components are structurally unavailable — and which elements of that specification must be decided by the designer rather than derived from published sources?",
 2: "Over a multi-year historical environmental record for the deployment site, how frequently does the intermediate safety state produce a stricter admissible recommendation set than a participation-only gate, and how sensitive is that frequency to defensible environmental-threshold and data configurations?",
 3: "Which components of the environmental state actually determine the intermediate classification at the deployment site, and is the multi-component structure warranted by the evaluated record?",
}
chk("M11-rq", "local lock section E RQ text identical to Drive control document", [LOCAL[n] == DRIVE[n] for n in (1, 2, 3)], [True, True, True], "lock lines 46-50; Drive 143g1n57 s2")
M11_DIFFS = [
 ("RQ1-RQ3 text", "identical (character comparison, check M11-rq)", "none"),
 ("Primary contribution wording", "lock s.O: 'empirical characterisation of intermediate advisory-scope activation'",
  "Drive s.1: 'empirical characterisation of graduated advisory-scope governance'; recorded, not resolved (P6D-05)"),
 ("Wind characterisation", "lock and P4 FND-11/FND-20: wind boundary has no measurable effect; g_w reaches CAUTION 2 times, never decisive (data-specific)",
  "Drive s.4: 'wind is structural zero'; recorded, not resolved (P6D-05)"),
]

# ---------------------------------------------------------------- P6 decisions
F = "false"; T = "true"
SLG = "EMPIRICAL_CHARACTERISATION_CANDIDATE + SOURCE_LIMITED_GAP"
CLM6 = {
 "CLM-01": ("EVIDENCE_SUPPORTED_DESCRIPTIVE", "", SLG, "PRIMARY_RESULT", "RQ2",
            "transferred small-vessel wave thresholds and hindsight reanalysis (A5-003/A5-005/A5-032); window numerators lack a fully independent recount (P3D-08)",
            "Under the configured rules the intermediate state occupied 531/9,135 (5.8128%) PRIMARY and 266/5,935 (4.4819%) RESOLUTION eligible window grid-hours; this equals the C1-C2 mask divergence by construction (P3D-09)",
            "safety, risk or intervention effect; advice withheld from anyone; Sabah-wide rate"),
 "CLM-02": ("EVIDENCE_SUPPORTED_DESCRIPTIVE", "deterministic configuration range", SLG, "PRIMARY_RESULT", "RQ2",
            "placement of the 1.25 m boundary (A5-005, P5D-01)",
            "Across sourced small-vessel thresholds the occupancy ranges 5.6705-9.5567% (PRIMARY) and 4.2628-6.6386% (RESOLUTION), governed mainly by the wave onset",
            "confidence interval; universal slope; optimal threshold"),
 "CLM-03": ("IMPORTED_OR_UNVERIFIED", "descriptive, order-dependent, confounded", "NOT_APPLICABLE", "SECONDARY_RESULT", "RQ2",
            "383/5,935 IMPORTED_FROZEN_RESULT; comparability UNVERIFIED (A5-036b)",
            "A sequential order-dependent contrast over the common 5,935 hours is reported descriptively with its confounds",
            "causal grid-resolution or wave-product effect"),
 "CLM-04": ("DOMAIN_CONTEXT_CONDITIONAL", "medium figure depends on ungrounded 2.8 m", "NOT_APPLICABLE", "LIMITATION_OR_NEGATIVE_RESULT", "RQ2",
            "2.8 m medium boundary (N-018)", "Occupancy is specific to the small-vessel band under the source family's thresholds",
            "medium-vessel rate as sourced"),
 "CLM-05": ("EVIDENCE_SUPPORTED_DESCRIPTIVE", "conditional on the night => UNSAFE policy", "NOT_APPLICABLE", "SECONDARY_RESULT", "RQ2",
            "night policy is a researcher choice (A5-029)", "With a daylight-only denominator the rates are 9.5918% and 7.4012%",
            "night is physically unsafe; COLREGs requires abstention"),
 "CLM-06": ("EVIDENCE_SUPPORTED_DESCRIPTIVE", "all-hours shares IMPORTED (P3D-01/02)", SLG, "PRIMARY_RESULT", "RQ3",
            "one site; transferred wave threshold (A5-062)",
            "In PRIMARY window CAUTION hours the wave function binds 518/531 and rainfall 13/531 (RESOLUTION 253/266 and 13/266); wind, time and warning bind none",
            "other components unnecessary elsewhere; wind physically irrelevant"),
 "CLM-07": ("FORMAL_OR_STRUCTURAL_ONLY", "IMPLEMENTATION_LIMITED", "APPLICATION_SPECIFICATION_ONLY; mechanisms KNOWN_MECHANISM", "METHODS_OR_SPECIFICATION", "RQ1",
            "operational totality and w/r/o fail-safe not implemented; Layer 2-3 not wired (P3D-10, DSC-P2-01..04)",
            "G(S) and A_AI(S) are specified as separate state-conditioned functions with formal totality and containment",
            "implemented operational safety; end-to-end assurance"),
 "CLM-08": ("WITHHELD_PENDING_DECISION", "N-017", "NOT_APPLICABLE", "WITHHOLD", "RQ1", "N-017 open", "withheld", "source/designer counts"),
 "CLM-09": ("FORMAL_OR_STRUCTURAL_ONLY", "negative result", "NOT_APPLICABLE", "LIMITATION_OR_NEGATIVE_RESULT", "RQ1;RQ2",
            "policy-content rationale CONFLICTING (A5-039/A5-040, P5D-03/04)",
            "The measured rate is invariant to the content of A_AI(CAUTION) for every proper subset, so it gives no evidence that {Go, Delay} is appropriate",
            "{Go, Delay} validated, safer or optimal"),
 "CLM-10": ("WITHHELD_PENDING_DECISION", "D-009; simulated", "NOT_APPLICABLE", "WITHHOLD", "separate", "D-009 open", "withheld", "real advice exclusion"),
 "CLM-11": ("IMPLEMENTATION_LIMITED", "synthetic episodes only (A5-043a)", "NOT_APPLICABLE", "LIMITATION_OR_NEGATIVE_RESULT", "RQ1",
            "usefulness of Delay without forecast UNVERIFIED (A5-043b)",
            "In 292 enumerated synthetic episodes the prototype produced only Delay or no advice; DepartureTime and Duration need a forecast input it lacks",
            "real episodes; operational correctness; advice quality"),
 "CLM-12": ("NOT_SUPPORTED", "", "NOT_APPLICABLE", "EXCLUDED", "none", "no outcome data", "not supported", "any outcome claim"),
 "CLM-13": ("NOT_SUPPORTED", "", "NOT_APPLICABLE", "EXCLUDED", "none", "claim withdrawn", "not supported", "hysteresis mitigation"),
}
E, FO, IL, DC, IU, WH, NS, EX = ("EVIDENCE_SUPPORTED_DESCRIPTIVE", "FORMAL_OR_STRUCTURAL_ONLY", "IMPLEMENTATION_LIMITED", "DOMAIN_CONTEXT_CONDITIONAL",
                                 "IMPORTED_OR_UNVERIFIED", "WITHHELD_PENDING_DECISION", "NOT_SUPPORTED", "EXCLUDED_OR_FUTURE")
NA, KM = "NOT_APPLICABLE", "KNOWN_MECHANISM"
PR, SR, MS, BG, LN, XC, FW, WT = ("PRIMARY_RESULT", "SECONDARY_RESULT", "METHODS_OR_SPECIFICATION", "BACKGROUND_OR_CONTEXT",
                                  "LIMITATION_OR_NEGATIVE_RESULT", "EXCLUDED", "FUTURE_WORK", "WITHHOLD")
FND6 = {
 "FND-01": (E, SLG, PR, "headline occupancy; lead with P3D-09"), "FND-02": (E, SLG, PR, "RESOLUTION headline; denominator 5,935 (M8)"),
 "FND-03": (E, NA, PR, "state counts"), "FND-04": (FO, NA, LN, "identity Delta_L2 = P(CAUTION); P3D-09"),
 "FND-05": (FO, NA, MS, "mask-table identities"), "FND-06": (E, SLG, PR, "sourced-threshold envelope; deterministic range"),
 "FND-07": (E, NA, SR, "full grid includes medium/big bands"), "FND-08": (E, SLG, PR, "wave onset dominates sensitivity"),
 "FND-09": (E, NA, SR, "sweep-specific slopes (D-008)"), "FND-10": (E, NA, SR, "rain boundary minimal effect (negative)"),
 "FND-11": (E, NA, SR, "wind boundary no measurable effect; data-specific"), "FND-12": (IU, NA, SR, "383 imported; confounded; A5-036b"),
 "FND-13": (DC, NA, LN, "medium/big bands; N-018"), "FND-14": (E, NA, SR, "daylight denominator; policy-conditional"),
 "FND-15": (WH, NA, WT, "D-009"), "FND-16": (E, NA, LN, "no proposal generator; nothing withheld"),
 "FND-17": (E, NA, LN, "autocorrelation; hours not independent"), "FND-18": (E, SLG, PR, "window binding 518/13"),
 "FND-19": (IU, NA, SR, "IMPORTED; different denominator; never mixed with 531/266"), "FND-20": (E, NA, SR, "window figures core; all-hours imported"),
 "FND-21": (E, NA, LN, "g_m excluded; all figures lower bounds"), "FND-22": (FO, NA, MS, "g_t emits no CAUTION by construction"),
 "FND-23": (E, SLG, PR, "entry vs binding"), "FND-24": (IL, NA, MS, "contract reconstruction 62 fixtures (35 original-code)"),
 "FND-25": (FO, NA, LN, "C1 = C3 identity; not a baseline win"), "FND-26": (FO, KM, MS, "totality formal; operational not implemented (P3D-10)"),
 "FND-27": (FO, KM, MS, "nested admissible sets"), "FND-28": (FO, KM, MS, "dominance by construction under A1-A4"),
 "FND-29": (WH, NA, WT, "N-017"), "FND-30": (FO, NA, MS, "onset operators"), "FND-31": (DC, NA, LN, "LOA to GRT transfer"),
 "FND-32": (DC, NA, LN, "2.8 m no interpolation rule; N-018"), "FND-33": (FO, NA, MS, "hour-start judgement"),
 "FND-34": (IL, NA, LN, "degenerate prototype output; A5-043a/b"), "FND-35": (E, NA, LN, "hindsight data only"),
 "FND-36": (E, NA, LN, "provider identity unverified"), "FND-37": (E, NA, MS, "11 null-wave rows; A5-035a; selection bias UNVERIFIED (A5-035b)"),
 "FND-38": (E, NA, LN, "complete-case replay; not fail-safe"),
}
EXP6 = {
 "EXP-01": (E, SLG, PR, "RQ2"), "EXP-02": (E, SLG, PR, "RQ2"), "EXP-03": (IU, NA, SR, "RQ2"), "EXP-04": (E, NA, SR, "RQ2"),
 "EXP-05": (DC, NA, LN, "RQ2"), "EXP-06": (E, SLG, PR, "RQ3"), "EXP-07": (IU, NA, SR, "RQ3"), "EXP-08": (E, NA, SR, "RQ3"),
 "EXP-09": (IL, NA, MS, "RQ1"), "EXP-10": (FO, KM, MS, "RQ1"), "EXP-11": (FO, NA, LN, "RQ1;RQ2"), "EXP-12": (IL, NA, LN, "RQ1"),
 "EXP-13": (IL, NA, MS, "RQ1"), "EXP-14": (E, NA, MS, "all"), "EXP-15": (WH, NA, WT, "separate"), "EXP-16": (WH, NA, WT, "separate"),
 "EXP-17": (EX, NA, FW, "none"), "EXP-18": (EX, NA, XC, "none"), "EXP-19": (EX, NA, FW, "none"), "EXP-20": (NS, NA, XC, "none"),
 "EXP-21": (EX, NA, XC, "none"),
}
chk("D-cover", "P6 decisions cover all CLM/FND/EXP ids", [sorted(CLM6) == sorted(CLM4), sorted(FND6) == sorted(FND4), sorted(EXP6) == sorted(EXP3)], [True, True, True], "P6 decision tables")
chk("D-fixed", "fixed classifications (CLM-08/10 WITHHELD; CLM-12/13 NOT_SUPPORTED; EXP-17/18/19/21 excluded; EXP-20 unverified)",
    [CLM6["CLM-08"][0], CLM6["CLM-10"][0], CLM6["CLM-12"][0], CLM6["CLM-13"][0], [EXP6[e][0] for e in ("EXP-17", "EXP-18", "EXP-19", "EXP-21")], EXP6["EXP-20"][0]],
    [WH, WH, NS, NS, [EX] * 4, NS], "P6-02")
att = {(r["config"], r["component"]): r for r in ATT3 if r["population"] == "window"}
chk("P6-08", "window binding PRIMARY g_o/g_r and RESOLUTION g_o/g_r",
    [att[("PRIMARY", "g_o")]["binds_final_CAUTION"], att[("PRIMARY", "g_r")]["binds_final_CAUTION"], att[("RESOLUTION", "g_o")]["binds_final_CAUTION"], att[("RESOLUTION", "g_r")]["binds_final_CAUTION"]],
    ["518", "13", "253", "13"], "P3 08")

# ---------------------------------------------------------------- B1-B4 passage results (agent reading, paraphrased)
PDF = {
 "B1": ("Flehmig et al. (2024)", "papers/sources/Implementing Artificial Intelligence in Safety-Critical Systems during Operation: Challenges and Extended Framework for a Quality Assurance Process.pdf"),
 "B2": ("Dalrymple et al. (2024)", "papers/sources/Towards Guaranteed Safe AI- A Framework for Ensuring Robust and Reliable AI Systems.pdf"),
 "B3": ("Indykov et al. (2025)", "papers/sources/Architectural tactics to achieve quality attributes of machine-learning-enabled systems- a systematic literature review.pdf"),
 "B4": ("Odriozola-Olalde et al. (2023)", "papers/sources/Shielded Reinforcement Learning- A review of reactive methods for safe learning.pdf"),
}
RES = {
 "PC-01": ("CONFIRMED_IN_PASSAGE", "p.5-6, Fig. 2", "A weighted index from AI performance metrics and outlier/drift indicators yields one of three severity levels shown as green, orange and red."),
 "PC-02": ("QUALIFIED_BY_PASSAGE", "p.6, Fig. 2 and adjacent text", "At the orange level the paper still recommends relying on the AI as the safety function while the supervisory component must investigate. The paper does not discuss output scope, so 'identical full scope' is an inference from absence, not a stated property. The levels are triggered by AI performance degradation, not by an external environmental state."),
 "PC-03": ("CONFIRMED_IN_PASSAGE", "p.6", "At the red level control of the safety-related system passes to the conventional non-AI safety controller."),
 "PC-04": ("CONFIRMED_IN_PASSAGE", "p.6, Discussion", "The authors make their own priority statement about indexing AI degradation. It concerns their index and gives no support to this project's contribution."),
 "PC-05": ("CONFIRMED_IN_PASSAGE", "p.2, Introduction; p.7, Conclusion", "The authors state the aim of an AI assistant collaborating with a human operator and favour assistants over fully autonomous systems."),
 "PC-06": ("QUALIFIED_BY_PASSAGE", "p.5-6", "The AI is described as the safety function in control of a safety-related system, while elsewhere it is said to act more as an assistant. The setting is degradation of an AI safety function, not human-facing advice conditioned on environmental state. The framework is presented as a preliminary draft awaiting evaluation. C3 therefore reproduces only the three-level shape."),
 "PC-07": ("CONFIRMED_IN_PASSAGE", "p.1, Abstract", "GS AI is defined by a world model, a safety specification and a verifier."),
 "PC-08": ("QUALIFIED_BY_PASSAGE", "p.16, deployment infrastructure", "If runtime monitoring finds the world model inaccurate the AI system could be disabled, with a trustworthy backup taking the system to a safe state. The deployment horizon can be shortened, with shutdown or safe mode when re-verification fails. The paper also describes graded spectra of assurance. 'Binary at the verification level' is the project's characterisation; no intermediate advisory-scope mode was found in the examined passages, which is not evidence of absence from the paper."),
 "PC-09": ("QUALIFIED_BY_PASSAGE", "p.1, Abstract; Section 4", "The paper describes itself as a position paper and offers examples. Absence of any empirical evaluation was not checked across the full text."),
 "PC-10": ("CONFIRMED_IN_PASSAGE", "p.1, Abstract", "The review covers 206 primary sources, 11 common quality attributes, 16 architectural tactics and 85 trade-offs."),
 "PC-11": ("CONTRADICTED_BY_PASSAGE", "p.13, Table 3; p.8, s.4.1.4; p.7, Table 1", "Table 3 has no Safety row. Its rows are the ten listed quality attributes, and Safety is not among the common quality attributes defined in the synthesised model. Safety appears only as an occurrence count (19) in Table 1. The frozen statement 'AT11 -> Safety = 0' is therefore not supported. The notes file's value 'a' is also unsupported."),
 "PC-12": ("CONFIRMED_IN_PASSAGE", "p.13, Table 3 legend", "The legend defines predominantly positive, predominantly negative, ambivalent, and insufficient evidence either way."),
 "PC-13": ("CONFIRMED_IN_PASSAGE", "p.2-3, Fig. 2", "Methods are classified into three Safety Levels for soft, probabilistic and hard constraints, adopted from a prior taxonomy."),
 "PC-14": ("QUALIFIED_BY_PASSAGE", "p.3-6, s.III and Table 1", "The reviewed shields act per proposed action, blocking or replacing it or switching to a backup policy. The Safety Levels are constraint-guarantee tiers. However, centralised and factored shielding assigns shields to state subspaces, so 'no method conditions the shield on states' is overstated as worded. Restriction of recommendation types was not found in the examined passages."),
 "PC-15": ("CONFIRMED_IN_PASSAGE", "p.3, s.III", "The shield intervenes only at time steps where the agent's chosen action is foreseen to violate a constraint. It acts on autonomous RL agent actions, mostly in simulation."),
}
chk("PC-cover", "every plan item has a result", sorted(RES) == sorted(r["pc_id"] for r in PLAN), True, "07b; passage results")
os.makedirs(os.path.join(R, "outputs"), exist_ok=True)

# ---------------------------------------------------------------- writers
FIX = ["scientific_approval", "eligibility_is_not_approval"]


def wcsv(name, hdr, rows):
    with open(os.path.join(R, name), "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(hdr)
        w.writerows(rows)


HDR_MD = "scientific_approval: false | eligibility_is_not_approval: true | No statement in this document is an approved scientific claim."

# 03 RQ requirements
rq_rows = [
 ("RQ1", "a", "two separate state-conditioned functions G(S), A_AI(S)", "SPECIFIED (formal)", "FND-27;FND-28;EXP-10", "", "D-007/D-010 OPEN"),
 ("RQ1", "b", "classification remains total", "FORMAL ONLY", "FND-26;EXP-10", "operational totality and w/r/o fail-safe not implemented (P3D-10; DSC-P2-01..04; FND-38)", "D-007/D-010 OPEN"),
 ("RQ1", "c", "containment preserved when components structurally unavailable", "FORMAL ONLY (D = {m})", "FND-21;FND-27", "no end-to-end demonstration; Layer 2-3 not wired", "D-007/D-010 OPEN"),
 ("RQ1", "d", "which elements must be decided by the designer", "WITHHELD", "FND-29;CLM-08", "N-017 open; N-018 open", "D-007/D-010 OPEN"),
 ("RQ2", "a", "how frequently the intermediate state yields a stricter admissible set than a participation-only gate", "ANSWERED DESCRIPTIVELY (subpart: occupancy)", "FND-01;FND-02;FND-03;FND-04;EXP-01",
  "equals P(CAUTION) for every proper CAUTION subset (P3D-09); no proposals (FND-16); numerators not independently recounted (P3D-08)", "D-007/D-010 OPEN"),
 ("RQ2", "b", "sensitivity to defensible environmental thresholds", "ANSWERED DESCRIPTIVELY", "FND-06..FND-11;EXP-02", "deterministic range; 1.25 m placement (P5D-01); 2.8 m (N-018)", "D-007/D-010 OPEN"),
 ("RQ2", "c", "sensitivity to data configurations", "PARTIAL", "FND-12;EXP-03", "383 imported; confounded; comparability UNVERIFIED (A5-036b); selection bias UNVERIFIED (A5-035b)", "D-007/D-010 OPEN"),
 ("RQ3", "a", "which components determine the intermediate classification at the site", "ANSWERED DESCRIPTIVELY (site-specific)", "FND-18;FND-20;FND-22;FND-23;EXP-06;EXP-08",
  "one site; transferred wave threshold; g_t cannot emit CAUTION (forced zero); g_m unmeasured (lower bound)", "D-007/D-010 OPEN"),
 ("RQ3", "b", "is the multi-component structure warranted by the evaluated record", "PARTIAL / NOT ESTABLISHED", "FND-18;FND-21",
  "two components bind; zero wind binding is data-specific; forced and unavailable zeros cannot test warrant", "D-007/D-010 OPEN"),
]
rows = []
for q, cl, txt, st, ev, gap, sup_ in rq_rows:
    rows.append([q, LOCAL[int(q[2])] if cl == "a" else "", cl, txt, st, ev, gap, sup_, "identical to Drive (M11)", F, T])
wcsv("03_RQ1_RQ2_RQ3_REQUIREMENTS_AND_EVIDENCE.csv", ["rq", "rq_text_verbatim_lock_section_E", "clause", "clause_text", "p6_status", "evidence", "unproven_or_limit", "supervisor_status", "m11_local_vs_drive"] + FIX, rows)

# 04 CLM eligibility
rows = []
for c in sorted(CLM6):
    el, q2, nov, pl, rq, weak, allowed, prohib = CLM6[c]
    p4 = CLM4[c]
    rows.append([c, rq, p4["candidate_claim_p0"], p4["linked_findings"], p4["claim_verdict"], p4["leading_discrepancy"], redirect(RQ5[c]["required_assumptions"]),
                 "; ".join(f"{a}:{effd[a]['p5_status']}" for a in redirect(RQ5[c]["required_assumptions"]).split(";") if a in effd),
                 el, q2, nov, pl, weak, allowed, prohib, "OPEN: " + ", ".join(x for x in ("N-017" if c == "CLM-08" else "", "D-009" if c == "CLM-10" else "", "D-007/D-010") if x), F, T])
wcsv("04_CLM_CONTRIBUTION_ELIGIBILITY.csv", ["claim_id", "rq", "candidate_claim_p0_verbatim", "linked_findings", "p4_claim_verdict_verbatim", "leading_discrepancy",
     "effective_p5_assumptions_M7", "effective_p5_statuses", "p6_eligibility", "secondary_qualifier", "p6_novelty_label", "candidate_placement", "weakest_link",
     "allowed_candidate_wording", "prohibited_interpretation", "open_decisions"] + FIX, rows)

# 05 FND/EXP inclusion
rows = []
for f in sorted(FND6):
    el, nov, pl, note = FND6[f]
    r = FND4[f]
    rows.append(["FND", f, r["rq"], r["polarity_p0"], r["verdict"], r["linked_discrepancies"], el, nov, pl, note, F, T])
for e in sorted(EXP6):
    el, nov, pl, rq = EXP6[e]
    r = EXP3[e]
    rows.append(["EXP", e, rq, r["observed_vs_synthetic"], r["p3_scope"], r["evidence_tier"], el, nov, pl, r["role_and_reason"], F, T])
wcsv("05_FND_EXP_JOURNAL1_INCLUSION.csv", ["record_type", "id", "rq", "polarity_or_data_kind", "p4_verdict_or_p3_scope_verbatim", "linked_discrepancies_or_evidence_tier",
     "p6_eligibility", "p6_novelty_label", "candidate_placement", "note"] + FIX, rows)

# 07 prior-art ledger
pa = []
for b, (cit, path) in PDF.items():
    items = [p for p in PLAN if p["pdf"].startswith(b)]
    labels = "; ".join(f"{p['pc_id']}:{RES[p['pc_id']][0]}" for p in items)
    target = {"B1": "autonomous AI safety function with human supervisor", "B2": "AI systems generally; verification of autonomous policies", "B3": "ML-enabled system architecture", "B4": "autonomous RL agent actions"}[b]
    dim = {"B1": "three-level index; what the intermediate level governs", "B2": "verification gate and fallback", "B3": "architectural tactics and quality trade-offs", "B4": "per-action reactive filtering"}[b]
    pa.append([b, cit, path, [x for x in EXT if x["path"].endswith(path.split("/")[-1])][0]["sha256"] if any(x["path"].endswith(path.split("/")[-1]) for x in EXT) else "",
               "TARGETED_EXCERPT_REVIEWED", labels, target, dim, "comparison only on examined passages; not FULL_TEXT_REVIEWED", "SOURCE_LIMITED_GAP", F, T])
for nm, st, note in [
 ("FAA AC 20-151C / TCAS II advisory inhibition", "SECONDARY_SUMMARY_ONLY", "notes file only; supports the lock section A concession only"),
 ("FAA TSO-C151c section 5.6 (TAWS)", "NOT_LOCATED", "concession only; never a comparison dimension (M5)"),
 ("Bauer et al. 2011", "NOT_LOCATED", "concession only (M5)"), ("Taleb et al. 2023", "NOT_LOCATED", "concession only (M5)"),
 ("Manski 1990", "NOT_LOCATED", "concession only (M5)"), ("Manski 1997", "NOT_LOCATED", "concession only (M5)"), ("Manski & Pepper 2000", "NOT_LOCATED", "concession only (M5)"),
 ("Kwon & Kim 2026 (selective prediction with deferral)", "SECONDARY_SUMMARY_ONLY", "notes row only"),
 ("Other shielding/runtime-enforcement/governance works named in citation-notes-map.md", "CITATION_PRESENT_ONLY", "filename identity only"),
 ("Category: action masking / admissible-action RL", "NOT_LOCATED", "no comparator content supplied (M6)"),
 ("Category: learning to defer", "NOT_LOCATED", "no comparator content supplied (M6)"),
 ("Category: situation-aware recommendation", "NOT_LOCATED", "no comparator content supplied (M6)"),
 ("Category: context-dependent safety envelopes", "NOT_LOCATED", "no comparator content supplied (M6)")]:
    pa.append(["", nm, "", "", st, "", "", "", note, "PRIOR_ART_UNREVIEWED", F, T])
wcsv("07_PRIOR_ART_AND_NEAREST_BASELINE.csv", ["pdf_id", "citation", "path", "sha256_before_reading", "source_status", "passage_results", "target_human_advice_vs_autonomous",
     "nearest_comparison_dimension", "limits_of_comparison", "novelty_label"] + FIX, pa)
wcsv("outputs/p6_passage_results.csv", ["pc_id", "pdf", "frozen_comparison", "frozen_locator", "result", "pdf_location", "paraphrased_finding"],
     [[p["pc_id"], p["pdf"], p["comparison_documented_in_frozen_source"], p["frozen_locator"], *RES[p["pc_id"]]] for p in PLAN])

# 09 domain boundary
dom = [
 ("DB-01", "LOA < 10 m (Korea) transferred to < 10 GRT", "TRANSFER_EXTRAPOLATED", "FND-31; A5-002/A5-003; P5D-08"),
 ("DB-02", "Yaakob 1.25 m is the SS3 band ceiling, not a tested value", "CONFLICTING", "P5D-01; A5-005"),
 ("DB-03", "2.8 m medium UNSAFE boundary has no recorded derivation", "UNVERIFIED", "FND-32; N-018"),
 ("DB-04", "marine warning pinned SAFE (D = {m}); figures are lower bounds", "NOT_IMPLEMENTED (no archive)", "FND-21"),
 ("DB-05", "night => UNSAFE is a conservative designer choice", "RESEARCHER_DEFINED", "FND-14; A5-029"),
 ("DB-06", "Ribut Petir persistence condition not applied by g_r", "NOT_IMPLEMENTED", "P5D-06"),
 ("DB-07", "{Go, Delay} CAUTION vocabulary rationale", "CONFLICTING", "CLM-09; A5-039/A5-040; P5D-03/P5D-04"),
 ("DB-08", "no Sabah expert threshold authority", "UNVERIFIED", "EQ-01..05 (P5)"),
 ("DB-09", "Delay usefulness without a forecast of improvement", "UNVERIFIED", "A5-043b"),
 ("DB-10", "source/designer split", "WITHHELD", "N-017; CLM-08"),
]
wcsv("09_DOMAIN_OPERATIONALISATION_BOUNDARY.csv", ["id", "item", "status", "links"] + FIX, [list(d) + [F, T] for d in dom])

# 10 open decisions and barriers
od = [
 ("D-007/D-010", "decision", "supervisor confirmation of RQ authority", "OPEN", "(c) supervisor authority"),
 ("D-009", "decision", "A18.2 and CLM-10", "OPEN", "(b)/(d) researcher scope"),
 ("N-017", "decision", "CLM-08 source vs designer split", "OPEN", "(b) researcher normative/domain"),
 ("N-018", "decision", "2.8 m medium-vessel boundary", "OPEN", "(b) researcher domain; (e) new evidence"),
 ("DR-01", "decision request", "Should Journal 1 be an empirical case-study and limitations paper under current evidence, or defer a stronger safety/governance contribution until policy validity or real proposals are measured?", "OPEN (not decided by agent)", "(d) paper scope"),
 ("DR-02", "decision request", "How should the four-layer gap argument be treated given P6D-01..P6D-04 (layer 2 contradicted; layers 3 and 4 qualified)?", "OPEN", "(b)/(d)"),
 ("DR-03", "decision request", "Whether 'graduated' wording remains in titles or contribution statements given P3D-09 and the Drive wording difference (P6D-05)", "OPEN", "(b)/(c)"),
]
for r in DSC5:
    od.append((r["id"], "discrepancy (carried by reference, P5 10)", r["summary"][:160], r["status_verbatim"], r["origin"]))
for i, (sev, txt) in enumerate([
 ("Medium", "Indykov et al. (2025): frozen 'AT11 -> Safety = 0' contradicted; Safety has no Table 3 row and is not a common quality attribute in the synthesised model"),
 ("Low", "Flehmig et al. (2024): intermediate-level 'identical full scope' is an inference; levels driven by AI performance degradation; AI is a safety function; preliminary framework without evaluation"),
 ("Low", "Dalrymple et al. (2024): disable/backup and finite-horizon safe mode confirmed; 'binary at verification level' is the project's characterisation; graded assurance spectra exist"),
 ("Low", "Odriozola-Olalde et al. (2023): per-action filtering confirmed; 'no method conditions on states' overstated (state-subspace shields)"),
 ("Info", "Drive control document wording differs from lock on primary contribution ('graduated advisory-scope governance') and wind ('structural zero')"),
 ("Info", "Flehmig et al.'s own priority statement concerns their index and cannot support this project's contribution")], 1):
    od.append((f"P6D-0{i}", "discrepancy (new, P6)", txt, "OPEN", sev))
wcsv("10_OPEN_DECISIONS_AND_RELEASE_BARRIERS.csv", ["id", "kind", "summary_verbatim_p5_truncated_or_p6_text", "status", "category_or_origin_or_severity"] + FIX, [list(o) + [F, T] for o in od])

# 11 claim release matrix
need = {"CLM-01": "independent numerator recount; issued-forecast data; validated thresholds", "CLM-02": "threshold authority (EQ-01..05)",
        "CLM-03": "provenance-matched, co-located comparison", "CLM-04": "derivation of 2.8 m (N-018)", "CLM-05": "researcher decision on time policy framing",
        "CLM-06": "multi-site replay; measured warning archive", "CLM-07": "implemented operational fail-safe and Layer 2-3 wiring with independent tests",
        "CLM-08": "N-017 decision", "CLM-09": "real proposal data; content-validity evidence for {Go, Delay}", "CLM-10": "D-009 decision", "CLM-11": "forecast input; real episodes",
        "CLM-12": "outcome data not available", "CLM-13": "none (withdrawn)"}
rows = [[c, CLM6[c][4], "false", CLM6[c][6], CLM6[c][5], CLM6[c][7], need[c], "YES" if c in ("CLM-01", "CLM-02", "CLM-06", "CLM-07") else "AS NEEDED", F, T] for c in sorted(CLM6)]
wcsv("11_JOURNAL1_CLAIM_RELEASE_MATRIX.csv", ["claim_id", "rq", "approved", "permitted_conditional_scope", "weakest_link", "prohibited_extrapolation", "evidence_that_would_change_status", "supervisor_confirmation"] + FIX, rows)

# effective view output
wcsv("outputs/p6_effective_p5_view.csv", ["id", "p5_status", "source", "assumption"], [[r["id"], r["p5_status"], r["source"], r["assumption"]] for r in eff])
wcsv("outputs/p6_rq_text_comparison.csv", ["item", "local_lock", "drive_control_doc"], M11_DIFFS)

# ---------------------------------------------------------------- 15 claims json
claims = []
for c in sorted(CLM6):
    claims.append(dict(claim_id=c, rq=CLM6[c][4], p4_verdict=CLM4[c]["claim_verdict"], p6_eligibility=CLM6[c][0], p6_novelty_label=CLM6[c][2],
                       candidate_placement=CLM6[c][3], scientific_approval=False, eligibility_is_not_approval=True))
json.dump(dict(package="J1_P6_EVIDENCE_v0.1", authority="D-035 (N-064); J1_P6_TASK_v0.3", scientific_claims_approved=0, claims=claims),
          open(os.path.join(R, "15_CLAIMS.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)

# ---------------------------------------------------------------- markdown deliverables
def wmd(name, body):
    open(os.path.join(R, name), "w", encoding="utf-8").write(HDR_MD + "\n\n" + body)


prim = [c for c in sorted(CLM6) if CLM6[c][3] == PR]
wmd("06_BASELINE_IDENTIFIABILITY_AND_NEGATIVE_RESULT.md", """# 06 Baseline identifiability and negative result (P6-04)

| Condition | SAFE | CAUTION | UNSAFE |
|---|---|---|---|
| C0 unrestricted | FULL | FULL | FULL |
| C1 participation-only | FULL | FULL | EMPTY |
| C2 proper CAUTION subset | FULL | {Go, Delay} | EMPTY |
| C3 | FULL | FULL | EMPTY (structurally identical to C1) |

## The identity
C1 and C2 differ only in the CAUTION cell. Δ_L2 therefore equals P(CAUTION) for **all 15 proper subsets** of FULL at CAUTION, including ∅ (P3D-09; P3 A04: 15 of 16 subsets give identical divergence).

The measured 531/9,135 = 5.8128% (PRIMARY) and 266/5,935 = 4.4819% (RESOLUTION) are **occupancy of the CAUTION state under the configured rules**.

## What it cannot show
- It cannot single out {Go, Delay}.
- It cannot show superiority over abstention at CAUTION, or any policy quality.
- It is **never reported as a governance or safety effect** (D-033 constraint 4).

No AI proposal generator exists in the replay (FND-16). Any "improvement" or "interception" statement is therefore NOT_SUPPORTED.

## C3
C3 = C1 is an identity, not an implementation of Flehmig et al. (2024). The targeted passages (PC-02, PC-06) qualify the C3 label further: in Flehmig et al. the levels are driven by AI performance degradation, and the AI is a safety function in control. C3 reproduces only the three-level shape (P6D-02).

## Alternative hypothesis
The hypothesis that restriction at CAUTION improves decisions or safety is withheld. Testing it would need real proposals and outcome evidence.
""")
REJ = [
 "REJECTED: 'The intermediate state produces a governance or safety effect beyond CAUTION occupancy.' Reason: Δ_L2 = P(CAUTION) for every proper CAUTION subset (P3D-09); there are no proposals (FND-16).",
 "REJECTED: 'This is the first (or a novel) graduated state-gated architecture or mechanism.' Reason: lock section A concedes every mechanism (KNOWN_MECHANISM); there is no systematic search.",
 "REJECTED: 'Graduated gating is safer or better than a participation-only gate.' Reason: no outcome data; C1 and C2 differ only by an identity; P3D-09.",
 "REJECTED: 'Indykov et al. show rule-based tactics score 0 for Safety, confirming the gap.' Reason: Table 3 has no Safety row (PC-11, P6D-01).",
 "REJECTED: 'Flehmig et al. verifiably give identical AI output scope at the orange level.' Reason: the paper does not discuss output scope; this is an inference (PC-02, P6D-02).",
]
wmd("08_NOVELTY_AND_CONTRIBUTION_STRESS_TEST.md", """# 08 Novelty and contribution stress test (P6-10)

**Prior-art status (C1, section 7.1 of the task).** See section 4 below. The prior-art status is separate from the audit outcome.

## 1. Locked hierarchy reviewed
| Rank | Contribution |
|---|---|
| Primary | Empirical characterisation |
| Secondary | Domain operationalisation; G(S)/A_AI(S) specification |
| Supporting | Formal contract-conformance analysis; reproducibility |

All lock section A mechanisms are **KNOWN_MECHANISM**.

Gap A (operationalisation) and Gap B (empirical characterisation) both remain **SOURCE_LIMITED_GAP**.

Any Gap B wording ("changes the admissible set relative to a participation-only gate") must carry this qualifier: *the frequency equals P(CAUTION) for every proper CAUTION subset (P3D-09).*

## 2. Conservative contribution statement (candidate, not approved)
For one site and vessels under 10 GRT, a multi-year reanalysis replay was run under researcher-defined thresholds and a researcher-defined CAUTION vocabulary. It characterises three things:
- **Occupancy:** how often the intermediate state is occupied, 5.8128% / 4.4819% of eligible window grid-hours.
- **Sensitivity:** how that occupancy varies across sourced thresholds, 5.6705-9.5567% / 4.2628-6.6386%.
- **Attribution:** which components determine it. Wave binds 518/531 and rainfall 13/531 (PRIMARY); 253/266 and 13/266 (RESOLUTION).

The frequency equals P(CAUTION) by construction. It is an occupancy statistic, not a governance or safety effect.

Within the reviewed corpus (targeted passages of four PDFs plus project summaries), no comparable multi-year occupancy characterisation was identified. This is source-limited.

## 3. Stronger statements (all rejected)
""" + "\n".join("- " + r for r in REJ) + """

## 4. Prior-art status
- **(a) B1-B4 passage results:** see 07 and `outputs/p6_passage_results.csv`.
  - CONFIRMED_IN_PASSAGE: 9.
  - QUALIFIED_BY_PASSAGE: 5.
  - CONTRADICTED_BY_PASSAGE: 1.
  - NOT_FOUND_IN_EXAMINED_PASSAGES: 0 as a primary label; partial not-found remarks are inside PC-08 and PC-14.
- **(b) Standing statement:** "Prior-art review in Pass 6 is limited to targeted passages of four approved PDFs plus project summaries. It is not a systematic or complete literature review; the wider literature has not been verified."
- **(c) Unresolved prior-art limitations, carried open under any outcome:**
  - TSO-C151c, Bauer 2011, Taleb 2023, Manski 1990/1997 and Manski & Pepper 2000 are NOT_LOCATED.
  - AC 20-151C is SECONDARY_SUMMARY_ONLY.
  - Four comparison categories are NOT_LOCATED: action masking, learning to defer, situation-aware recommendation, context-dependent envelopes.
  - All other summary-only or citation-only works.
  - F-065.
  - P6D-01..P6D-04.
- **(d) Novelty ceiling:** SOURCE_LIMITED_GAP.
""")
wmd("12_RQ1_RQ2_RQ3_CONTRIBUTION_SYNTHESIS.md", """# 12 RQ1-RQ3 contribution synthesis (no manuscript prose)

RQ text is quoted verbatim in 03, and matches the Drive control document (check M11-rq). RQ authority stays pending **D-007/D-010**.

| RQ | What saved evidence supports | What is missing |
|---|---|---|
| **RQ1**: partially answered at specification level | G(S) and A_AI(S) are specified separately. Totality and containment are formal. Formal properties: FND-26/27/28. Implementation-limited: 139 tests, 292 synthetic episodes. | Operational totality, w/r/o fail-safe and Layer 2-3 wiring (P3D-10). The designer-element question is withheld (CLM-08, N-017). Thresholds N-018 and P5D-01. |
| **RQ2**: answered descriptively | Occupancy 5.8128% / 4.4819%. Sourced envelope. Wave-onset dominance. Daylight-denominator dependence. | Any reading beyond occupancy (P3D-09). Data-configuration comparison is imported and confounded (A5-036b). Selection bias UNVERIFIED (A5-035b). Hindsight data only (FND-35). |
| **RQ3**: partially answered | At this site wave binds 518/531 and rain 13/531 (PRIMARY), and 253/266 and 13/266 (RESOLUTION). | Whether the multi-component structure is warranted: g_t has a forced zero, g_m is unmeasured, and the wind zero is data-specific. One site; transferred threshold. |

**Candidate placements (P6-11).** The primary-result claims are """ + ", ".join(prim) + """. Placements for every row are in 04 and 05. No claim is approved.
""")
NONC = ["first-ever gate", "novel nested mask", "novel graduated or state-gating algorithm", "validated safer advice", "incident reduction", "validated harm thresholds",
        "causal weather-product or resolution effect", "proposal interception", "policy optimality", "human trust or acceptance", "Sabah-wide generalisation",
        "full end-to-end assurance", "independently verified forecast performance", "Δ_L2 as an independent governance or safety effect"]
wmd("13_LIMITATIONS_AND_NEGATIVE_RESULTS.md", """# 13 Limitations and negative results

| Kind | Limitations |
|---|---|
| **Structural** | Δ_L2 = P(CAUTION) (P3D-09); C1 = C3; g_t emits no CAUTION; nested sets by construction |
| **Data-specific** | Zero wind binding; rain boundary has minimal effect; wave dominance at one site |
| **Unmeasured** | g_m pinned SAFE (all figures are lower bounds); no issued forecasts (FND-35); provider identity unverified (FND-36); no fisher or accident data |
| **Unimplemented** | Operational fail-safe; Layer 2-3 interface; forecast input for DepartureTime/Duration (FND-34) |
| **Statistical** | Autocorrelated hours (FND-17); deterministic ranges, not intervals; selection bias and comparability UNVERIFIED (A5-035b, A5-036b) |
| **Domain** | 09 (DB-01..DB-10) |
| **Prior-art** | 08 section 4 (c) |

All 31 P4 negative and null results are carried by reference (`p4/06`).

## Required non-claims
""" + "\n".join("- NONCLAIM: " + n for n in NONC) + "\n")

# ---------------------------------------------------------------- 17 external working files
tbl = "\n".join(f"| `{x['path']}` | {x['bytes']} | `{x['sha256']}` | {x['purpose']} | {x['final_status']} |" for x in EXT)
open(os.path.join(R, "17_EXTERNAL_WORKING_FILES.md"), "w", encoding="utf-8").write(f"""# 17 External working files (Option B and OI-1)

All of these files are in the agent container, outside the repository and the device. None was uploaded to Drive, and no paper text is reproduced in this package.

| Path | Bytes | SHA-256 | Purpose | Final status |
|---|---|---|---|---|
{tbl}

The staged copies have the same SHA-256 values as the device originals recorded in `logs/integrity_before.tsv` (check X-copy).
""")
IB = {r["path"]: r for r in csv.DictReader(open(f"{R}/logs/integrity_before.tsv", encoding="utf-8"), delimiter="\t")}
orig = sorted(IB[p]["sha256"] for p in IB if p.startswith("notes/") or p in [v[1] for v in PDF.values()])
copy = sorted(x["sha256"] for x in EXT if "staged copy" in x["purpose"])
chk("X-copy", "staged PDF and notes copies equal device originals", copy, orig, "integrity_before; external_working_files")
chk("X-scope", "integrity baseline includes B1-B4 and the four notes", sum(1 for p in IB if p.startswith("notes/") or p in [v[1] for v in PDF.values()]), 8, "integrity_before")

# ---------------------------------------------------------------- C2 schema validation and M9 wording rules
ROWF = ["03_RQ1_RQ2_RQ3_REQUIREMENTS_AND_EVIDENCE.csv", "04_CLM_CONTRIBUTION_ELIGIBILITY.csv", "05_FND_EXP_JOURNAL1_INCLUSION.csv", "07_PRIOR_ART_AND_NEAREST_BASELINE.csv",
        "09_DOMAIN_OPERATIONALISATION_BOUNDARY.csv", "10_OPEN_DECISIONS_AND_RELEASE_BARRIERS.csv", "11_JOURNAL1_CLAIM_RELEASE_MATRIX.csv"]
bad = []
for n in ROWF:
    rr = list(csv.DictReader(open(os.path.join(R, n), encoding="utf-8")))
    for r in rr:
        if r.get("scientific_approval") != "false" or r.get("eligibility_is_not_approval") != "true":
            bad.append(n)
        if n.startswith("11_") and r.get("approved") != "false":
            bad.append(n + ":approved")
cj = json.load(open(os.path.join(R, "15_CLAIMS.json"), encoding="utf-8"))
jok = cj["scientific_claims_approved"] == 0 and all(c.get("scientific_approval") is False and c.get("eligibility_is_not_approval") is True for c in cj["claims"])
mdok = all(open(os.path.join(R, m), encoding="utf-8").readline().strip() == HDR_MD for m in ("06_BASELINE_IDENTIFIABILITY_AND_NEGATIVE_RESULT.md", "08_NOVELTY_AND_CONTRIBUTION_STRESS_TEST.md",
           "12_RQ1_RQ2_RQ3_CONTRIBUTION_SYNTHESIS.md", "13_LIMITATIONS_AND_NEGATIVE_RESULTS.md"))
chk("C2-schema", "row-level fields in 7 CSVs, JSON booleans, Markdown header lines (00 checked by finaliser)", [sorted(set(bad)), jok, mdok], [[], True, True], "section 6.1")
FORB = re.compile(r"\b(first|novel|unprecedented|gap closed|unique|no prior work)\b", re.I)
hits = []
for n in ROWF + ["outputs/p6_passage_results.csv"]:
    rdr = csv.reader(open(os.path.join(R, n), encoding="utf-8"))
    hh = next(rdr)
    for row in rdr:
        for col, v in zip(hh, row):
            if "verbatim" in col:  # frozen text quoted verbatim is exempt and recorded as such
                continue
            if FORB.search(v):
                hits.append((n, col, FORB.search(v).group(0)))
for m in ("06_BASELINE_IDENTIFIABILITY_AND_NEGATIVE_RESULT.md", "08_NOVELTY_AND_CONTRIBUTION_STRESS_TEST.md", "12_RQ1_RQ2_RQ3_CONTRIBUTION_SYNTHESIS.md", "13_LIMITATIONS_AND_NEGATIVE_RESULTS.md"):
    for ln in open(os.path.join(R, m), encoding="utf-8"):
        if "REJECTED" in ln or "NONCLAIM" in ln:
            continue
        if FORB.search(ln):
            hits.append((m, FORB.search(ln).group(0)))
for c in cj["claims"]:
    for v in c.values():
        if isinstance(v, str) and FORB.search(v):
            hits.append(("15", v))
chk("M9-words", "forbidden wording outside rejected/non-claim lines", hits, [], "M9(c)")
km = all("KNOWN_MECHANISM" in FND6[f][1] for f in ("FND-26", "FND-27", "FND-28")) and "KNOWN_MECHANISM" in CLM6["CLM-07"][2]
ecc = all("SOURCE_LIMITED_GAP" in v for v in [x[2] for x in CLM6.values()] + [x[1] for x in FND6.values()] + [x[1] for x in EXP6.values()] if "EMPIRICAL_CHARACTERISATION_CANDIDATE" in v)
chk("M9-labels", "KNOWN_MECHANISM on conceded mechanisms; every EMPIRICAL_CHARACTERISATION_CANDIDATE paired with SOURCE_LIMITED_GAP", [km, ecc], [True, True], "M9(a)(b)")

# ---------------------------------------------------------------- 01 manifest, checks
HB = {}
for line in open(f"{R}/logs/git_blobs.tsv", encoding="utf-8"):
    meta, path = line.rstrip("\n").split("\t", 1)
    HB[path] = meta.split()[1]
seen = set()
with open(os.path.join(R, "01_SOURCE_MANIFEST.csv"), "w", encoding="utf-8", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["path", "read_scope", "sha256_before", "bytes", "git_blob"])
    extra = [(f"{ER}/p5/SHA256SUMS.txt", "hash list"),
             ("docs/canonical/discussion-notes-governance-gap-precedents-and-formal-foundations.md", "lines 1-230 (frozen comparison locators)"),
             ("docs/canonical/review-protocol.md", "lines 27, 52, 54, 59, 124"), ("docs/justification/unified-governance.md", "line 183")]
    extra += [(p, "full (OI-1, passage location only)") for p in IB if p.startswith("notes/")]
    extra += [(v[1], "targeted passages per 07b: " + "; ".join(f"{p['pc_id']} {RES[p['pc_id']][1]}" for p in PLAN if p["pdf"].startswith(k))) for k, v in PDF.items()]
    for p, s in read + extra:
        if p in seen:
            continue
        seen.add(p)
        h = IB.get(p, {})
        w.writerow([p, s, h.get("sha256", "P6_FILE" if p.startswith(R) else "NOT_IN_SCOPE"), h.get("bytes", ""), HB.get(p, "")])
with open(os.path.join(R, "outputs", "p6_checks.csv"), "w", encoding="utf-8", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(checks[0]))
    w.writeheader()
    w.writerows(checks)
nb = [c["check_id"] for c in checks if c["outcome"] != "MATCH"]
summ = dict(checks=len(checks), mismatch=nb, clm=dict((k, v[0]) for k, v in CLM6.items()),
            fnd_eligibility={k: sum(1 for v in FND6.values() if v[0] == k) for k in sorted({v[0] for v in FND6.values()})},
            exp_eligibility={k: sum(1 for v in EXP6.values() if v[0] == k) for k in sorted({v[0] for v in EXP6.values()})},
            fnd_placement={k: sum(1 for v in FND6.values() if v[2] == k) for k in sorted({v[2] for v in FND6.values()})},
            exp_placement={k: sum(1 for v in EXP6.values() if v[2] == k) for k in sorted({v[2] for v in EXP6.values()})},
            passage={k: sum(1 for v in RES.values() if v[0] == k) for k in sorted({v[0] for v in RES.values()})}, effective_p5_rows=len(eff))
json.dump(summ, open(os.path.join(R, "outputs", "p6_summary.json"), "w"), indent=1, sort_keys=True)
print(len(checks), "checks;", len(checks) - len(nb), "MATCH; MISMATCH", nb)
print(json.dumps({k: summ[k] for k in ("fnd_eligibility", "exp_eligibility", "passage")}))
