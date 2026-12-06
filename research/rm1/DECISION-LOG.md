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

---

### Pending decisions (PROPOSED)

| ID | Question | Raised in |
|---|---|---|
| ~~P-RM1-01~~ | ~~Approve commit of `research/rm1/`~~ — resolved by D-RM1-007 | RM1-P1.3-T02 |
| P-RM1-02 | Define `RM1::D4`; confirm the D2/D4 scope | AI-01 |
| P-RM1-03 | Pursue recovery of the Phase 4 / A10 / v2.1 bundles, or formally close them as UNRECOVERED? | U-01…U-13 |
| P-RM1-04 | Authorise P1.4 independent reproduction (M1DQ-E v1.9/v2.0, v1.6, v1.3) in a pinned environment? | T01 §7.1 |
| P-RM1-05 | Rule that Drive working documents cite the Git commit they describe | T01 shared-state proposal |
