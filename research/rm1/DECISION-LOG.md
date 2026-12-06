# RM1 Decision Log

Append-only. Each entry records who decided, what, the evidence and what it supersedes. Journal 1 ledger IDs (D-xxx, N-xxx in *J1_00 — Review Ledger*) are referenced, never renumbered.

Status values:
- `DECIDED` — made by the researcher, or by the researcher and ChatGPT.
- `RECORDED` — an agent records an instruction received.
- `PROPOSED` — awaiting a decision.

---

### D-RM1-001 — RM1-T00 accepted as repository orientation
- **Date:** 2026-12-06 · **Decider:** researcher + ChatGPT (as stated in the RM1-P1.3-T01 task text) · **Status:** DECIDED (recorded by Claude)
- **Decision:** RM1-T00 provisionally accepted as a repository-orientation deliverable.
- **Evidence:** `audits/RM1-T00/RM1-T00-repository-orientation.md`
- **Supersedes:** nothing.

### D-RM1-002 — RM1-P1.3-T01 provisionally accepted
- **Date:** 2026-12-06 · **Decider:** researcher + ChatGPT (RM1-P1.3-T02 task text §1) · **Status:** DECIDED (recorded by Claude)
- **Decision:** accepted as an evidence-recovery and orientation deliverable. **This is not scientific approval of the historical experiments.** No reproducible mechanism limitation is established.
- **Evidence:** `audits/RM1-P1.3-T01/*`
- **Supersedes:** nothing.

### D-RM1-003 — Independent arithmetic confirmation of the v1.9 zero-event bound
- **Date:** 2026-12-06 · **Decider:** ChatGPT check, reported in the RM1-P1.3-T02 task text · **Status:** RECORDED
- **Content:** the Clopper–Pearson upper bound with zero events, n = 80 and α = 0.05/40 is ≈ 8.0162 %. This matches Claude's recomputation (0.0801619).
- **Evidence:** `EVIDENCE-TRACEABILITY.md` TR-14

### D-RM1-004 — Initialise `research/rm1/` and preserve recovered evidence
- **Date:** 2026-12-06 · **Decider:** researcher (RM1-P1.3-T02 task) · **Status:** RECORDED; files prepared, **commit not yet approved**
- **Decision:** create the RM1 coordination structure, and copy the 22 recovered bundles and the RM1-T00 and RM1-P1.3-T01 deliverables without modification.
- **Evidence:** `audits/RM1-P1.3-T02/RM1-P1.3-T02-evidence-preservation-report.md`

### D-RM1-005 — Qualified namespaces for identifiers
- **Date:** 2026-12-06 · **Decider:** researcher (RM1-P1.3-T02 task §6) · **Status:** RECORDED
- **Decision:** resolve identifier collisions with qualified namespaces (`AAI::`, `A18::`, `J1::`, `M1DQ-E::`, `M1DQ-P4::`, `M1DQ-A18.3::`, `QT::`, `RM1::`, …). Historical artefacts are not renamed.
- **Evidence:** `ID-REGISTRY.csv`, `UNRESOLVED-REGISTER.csv` (AMBIGUOUS_IDENTIFIER rows)

### D-RM1-006 — Current RM1 priorities
- **Date:** 2026-12-06 · **Decider:** researcher (RM1-P1.3-T02 task §5) · **Status:** RECORDED
- **Content:**
  - priority candidate baseline: LTT;
  - preliminary investigation priorities: D2 and D4;
  - LQ02-D core investigation complete.
- **Open:** D4 is not defined in register v1.0 (AI-01). The definition must be added before D4 work starts.

### D-RM1-007 — RM1-P1.3-T02 accepted; commit of `research/rm1/` authorised
- **Date:** 2026-12-06 · **Decider:** researcher · **Status:** DECIDED (recorded by Claude)
- **Decision:** RM1-P1.3-T02 is accepted as an evidence-preservation and research-state initialisation deliverable. Commit is authorised for the 40 new files under `research/rm1/` only, using a path-specific commit. The 24 previously staged files outside `research/rm1/` stay staged and uncommitted. No push.
- **Nature:** **administrative acceptance only.** This is not scientific approval of any historical experiment, result or claim. Every `independently_reproduced`, `statistical_assumptions_validated` and `scientific_claim_approved` field remains NO.
- **Evidence:** `audits/RM1-P1.3-T02/RM1-P1.3-T02-evidence-preservation-report.md`
- **Resolves:** P-RM1-01.

### D-RM1-008 — RM1-P1.3-T03 accepted with qualifications
- **Date:** 2026-12-06 · **Decider:** researcher + ChatGPT scientific review · **Status:** DECIDED (recorded by Claude)
- **Decision:** RM1-P1.3-T03 accepted as a controlled historical reproduction deliverable, with qualifications R01-Q1…Q8 (`audits/RM1-P1.3-T03-R01/scientific-review-reconciliation.md` §3).
- **Nature:** review acceptance only. No operational safety claim is approved. **RM1 not established.**
- **Evidence:** `audits/RM1-P1.3-T03/` (manifest 36/36)

### D-RM1-009 — RM1-P1.3-T03-R01 accepted; final review of T03 + R01
- **Date:** 2026-12-06 · **Decider:** researcher + ChatGPT scientific review · **Status:** DECIDED (recorded by Claude)
- **Decision:**
  - T03 and T03-R01 accepted as controlled historical reproduction and statistical verification deliverables, with qualifications Q1–Q8 and supplementary Q09–Q11.
  - The conditional-risk proof is accepted under its explicit assumptions.
  - v1.9 is mathematically consistent with an LTT-Bonferroni conditional-risk procedure under those assumptions. It is **not** a source-faithful reproduction of the published LTT experiments.
  - The eight v1.9 verification outcomes are NOT_EXECUTED_NO_SELECTION.
- **Status by dimension:**
  - computational reproduction: supported;
  - arithmetic verification: supported;
  - mathematical validity under assumptions: supported;
  - historical pre-specification: **unverified**;
  - external validity: **unverified**;
  - scientific claim approval: **NO**.
- **Not approved:** any original computational mechanism, real-world safety claim or research novelty.
- **Authorised:** register updates (R01 §6), TR-28…TR-32, `STATE.md` update, and a path-specific commit of the T03, T03-R01 and final-acceptance directories plus registers. No push. T04 not started.
- **Evidence:** `audits/RM1-P1.3-T03-R01/` (manifest 4/4), `audits/RM1-P1.3-T03-FINAL/final-review-acceptance.md`

### D-RM1-010 — RM1-P1.3-T04 accepted with qualifications; evidence registration
- **Date:** 2026-12-06 · **Decider:** researcher + ChatGPT scientific review · **Status:** DECIDED (recorded by Claude)
- **Decision:** RM1-P1.3-T04 is accepted with qualifications T04-Q01…Q09 as a controlled historical reproduction and baseline-verification deliverable for M1d-Q v1.3.
- **Status by dimension (v1.3):**
  - computational reproduction: YES;
  - arithmetic verification: YES;
  - mathematical validity: PARTIAL, qualified by policy family;
  - historical pre-specification: UNVERIFIED;
  - external validity: UNVERIFIED;
  - scientific claim approval: NO.
- **Key qualifications:**
  - The calibration-dependent families (boundary_50, uncertainty_50, selective_reject) lack the fixed-family guarantee. It is not claimed that their FWER exceeds the target.
  - 28 adjusted E2 passes = 19 in code-fixed families + 9 numerical certification-rule passes.
  - Historical verification is not unconditionally independent confirmatory evidence.
  - Seven verification outcomes are NOT_EXECUTED_NO_SELECTION.
- **Registered:**
  - RM1-T04::CL-18…25 (none is an original mechanism-level limitation);
  - future baseline requirements FB-01…08 (recorded, not implemented);
  - TR-33…TR-41;
  - CX-07, OQ-02…OQ-05.
- **Not approved:** any original mechanism, operational safety claim or research novelty. **RM1 not achieved.**
- **Authorised:** a path-specific commit of `audits/RM1-P1.3-T04/`, `audits/RM1-P1.3-T04-FINAL/` and the RM1 registers and STATE.md. No push. T05 not started.
- **Evidence:** `audits/RM1-P1.3-T04/` (manifest 38/38), `audits/RM1-P1.3-T04-FINAL/final-review-acceptance.md`

### D-RM1-011 — RM1-P1.3-T05 accepted with qualifications; evidence registration; D5 provisional
- **Date:** 2026-12-06 · **Decider:** researcher + ChatGPT scientific review · **Status:** DECIDED (recorded by Claude)
- **Decision:** RM1-P1.3-T05 is accepted with qualifications T05-Q01…Q10 as a controlled historical reproduction and SGR baseline-verification deliverable for M1d-Q v1.6. v1.4 and v1.5 were inspected statically.
- **Status by dimension (v1.6):**
  - computational reproduction: YES;
  - arithmetic verification: YES;
  - source fidelity: ADAPTED;
  - mathematical validity: PARTIAL (fixed-policy calculations supported; adaptive guarantee unresolved);
  - historical pre-specification: UNVERIFIED;
  - external validity: UNVERIFIED;
  - scientific claim approval: NO.
- **Supplementary analysis:** a corrected-convention replay over the saved threshold counts (ceil(log2 m), ceiling midpoint, δ/10) also misses the numerically passing region in E2 no_acquire. ChatGPT's values were independently confirmed by Claude. It is not a new historical result and not a source-faithful SGR reproduction.
- **Registered:**
  - RM1-T05::CL-26…32. CL-30 is a *potential* mechanism-level limitation, not an established research gap.
  - TR-42…TR-50.
  - CX-01 RESOLVED; CX-08; OQ-06…OQ-08; OQ-03 updated.
  - **RM1::D5 PROVISIONAL** — Efficient Non-Monotonic Risk-Constrained Policy Search. Not the selected PhD contribution.
- **Baseline:** historical v1.6 stays in Category E. It is not to be adopted as a guarantee-matched baseline without a separate approved specification (T05-Q10).
- **P1.3:** the historical reproduction tasks (T03–T05) are completed with qualifications. P1.3 consolidation remains subject to final scientific review. **RM1 not achieved.**
- **Authorised:** a path-specific commit of `audits/RM1-P1.3-T05/`, `audits/RM1-P1.3-T05-FINAL/` and the RM1 registers and STATE.md. No push. T06 not started.
- **Evidence:** `audits/RM1-P1.3-T05/` (manifest 39/39), `audits/RM1-P1.3-T05-FINAL/`

---

### Pending decisions (PROPOSED)

| ID | Question | Raised in |
|---|---|---|
| ~~P-RM1-01~~ | ~~Approve commit of `research/rm1/`~~ — resolved by D-RM1-007 | RM1-P1.3-T02 |
| P-RM1-02 | Define `RM1::D4`; confirm the D2/D4 scope | AI-01 |
| P-RM1-03 | Pursue recovery of the Phase 4 / A10 / v2.1 bundles, or formally close them as UNRECOVERED? | U-01…U-13 |
| P-RM1-04 | Authorise P1.4 independent reproduction (M1DQ-E v1.9/v2.0, v1.6, v1.3) in a pinned environment? — **v1.9 and v2.0 done in T03 (D-RM1-008/009); v1.3 done in T04 (D-RM1-010); v1.6 done in T05 (D-RM1-011) — all four complete** | T01 §7.1 |
| P-RM1-05 | Rule that Drive working documents cite the Git commit they describe | T01 shared-state proposal |
