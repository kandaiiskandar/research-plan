# RM1 Research State

**Last updated:** 2026-12-06 by Claude (RM1-P1.3-T03 final review) · **Base commit before this update:** `602040704ff11bd0f9a87602e71bd455ce800087` (branch `j1/manuscript-v2-evidence-review`)

This page is the single current-state summary for RM1. It records status. It approves nothing.

---

## 1. Milestone and phase

| Item | Status |
|---|---|
| Current milestone | **RM1 — Computational Limitation Established: NOT ACHIEVED** |
| Current phase | Phase 1 |
| P1.1 mechanism inventory | provisional (RM1 register v1.0) |
| P1.2 rejected novelty claims | provisional (RM1 register v1.0) |
| **P1.3 evidence recovery** | **provisionally accepted** (RM1-T00, RM1-P1.3-T01; T02 preservation D-RM1-007). This is not scientific approval of the historical experiments |
| **P1.3-T03 controlled reproduction** | **completed; accepted with qualifications** (D-RM1-008) |
| **P1.3-T03-R01 review reconciliation** | **completed; accepted with qualifications Q1–Q11** (D-RM1-009) |
| **P1.4 validity audit** | **pending** |
| P1.5 requirements and resource budgets | pending |
| P1.6 problem register finalisation | pending |
| LQ02-D | core technical literature investigation completed (as reported by the researcher/ChatGPT; source documents for LR14–LR22 are not in this repository) |
| Priority candidate baseline | **LTT** (`RM1::LR14`) — not implemented anywhere accessible |
| Preliminary investigation priorities | **D2** and **D4**. ⚠ `RM1::D4` is **not defined** in register v1.0 (D1–D3 only); see `UNRESOLVED-REGISTER.csv` AI-01 |
| Independent reproduction | **M1DQ-E v1.9 and v2.0: reproduced exactly** (T03; 901/901 and 421/421 scientific fields). All other experiments: pending |
| Independent suitability references (R2) | **unavailable** (A18.3 Pass 5: zero R1 cases, zero R2 labels) |
| Target-device computational measurements | **unavailable** (only container CPU timing in M1DQ-E v1.9 and development-machine latency in J1::EXP-19) |

## 2. Authoritative sources

### 2a. Historical approved research specification — unchanged, not superseded by RM1

| Document | Holds |
|---|---|
| `docs/analysis/final-research-chain-lock.md` (2026-09-21) | `LOCK::RQ1`–`RQ3`, frozen gaps, governance contract `A_AI(CAUTION) = {Go, Delay}` (researcher-defined) |
| `docs/canonical/appendix-c-formalisation.md` | formal variables and thresholds |
| `journal1/evidence-review/p0`–`p6` | Journal 1 evidence passes (agent-reported; no claim approved) |

RM1 does **not** alter these research questions, thresholds or claims. Any change needs a researcher decision recorded in `DECISION-LOG.md`.

### 2b. Provisional RM1 research direction — working documents (Google Drive, not modified by Claude)

| Document | Link |
|---|---|
| PhD Research Roadmap — Mechanism-Level Limitation Investigation and Candidate Method Development | https://docs.google.com/document/d/1x2rOfX5a3WqoHjTdwE3fc5R-Ae4fJOtbzaP-T6PeCiQ/edit |
| RM1 Phase 1 — Research Evidence and Computational Problem Register v1.0 | https://docs.google.com/document/d/1C6hnHQrj1v4cUVilPPjifZRhmw98rklMTsn5C9rjBAQ/edit |
| Journal 1 Review Ledger (decision IDs D-xxx / N-xxx) | https://docs.google.com/spreadsheets/d/137uwLKhYSkHudfZmTyAyzJ5toq1MkyKA75xQ5zLcoDI/edit |

The working question in the register ("Can an admission procedure improve useful and protective advisory availability or computational efficiency under justified risk constraints…") is **a question, not a verified gap**. It is not a thesis RQ.

## 3. Evidence held in this folder

| Path | Contents |
|---|---|
| `evidence/m1dq/` | 22 recovered ZIP bundles (20 × M1DQ-E v0.1–v2.0, 2 × M1C), byte-identical to the Drive originals. Provenance: `BUNDLE-INVENTORY.csv`; hashes: `SHA256SUMS.txt`. **None independently reproduced.** |
| `audits/RM1-T00/` | repository orientation report |
| `audits/RM1-P1.3-T01/` | six evidence-recovery deliverables |
| `audits/RM1-P1.3-T02/` | evidence-preservation report |
| `audits/RM1-P1.3-T03/` | controlled reproduction of v1.9 and v2.0 (manifest 36/36) |
| `audits/RM1-P1.3-T03-R01/` | scientific review reconciliation, unadjusted analysis, conditional-risk proof (manifest 4/4) |
| `audits/RM1-P1.3-T03-FINAL/` | final review acceptance record (Q09–Q11, evidence status by dimension) |
| `ID-REGISTRY.csv` | 246 qualified identifiers |
| `EXPERIMENT-REGISTRY.csv` | 63 experiments with nine separate status fields (adds mathematical validity, historical pre-specification, external validity) |
| `EVIDENCE-TRACEABILITY.md` | 32 claims bound to artefact fields |
| `UNRESOLVED-REGISTER.csv` | 46 entries: missing artefacts, unaudited documents, ambiguous identifiers, contradictions and one open question, kept as separate categories |
| `DECISION-LOG.md` | RM1 decisions |

## 4. What the evidence currently shows (summary, not a claim)

- **No genuine reproducible mechanism limitation has been established.**
  - 17 candidate findings are classified (`RM1-T01::CL-01…17`).
  - Most are structural identities, implementation defects, missing references or insufficient calibration samples.
- **No accessible experiment defines protective opportunities or omissions, and none has an independent suitability reference.**
- **M1DQ-E v1.9 (reproduced exactly, T03):**
  - Under the original allocation (40 candidates, Bonferroni, α = 0.00125, exact one-sided binomial test, 5 % sequence-level conditional risk), all 40 calibration candidates fail. Sample-size infeasibility (eligible n ≤ 80 < 131) is sufficient to explain every failure.
  - Independently of multiplicity, all 40 also fail the unadjusted test at α = 0.05: 12 because n ≤ 49, and 28 because they observed k ≥ 1 where k = 0 was required.
  - No candidate was selected, so the 8 verification outcomes are NOT_EXECUTED_NO_SELECTION.
  - The procedure is mathematically consistent with an LTT-Bonferroni conditional-risk procedure under stated assumptions. It is not a source-faithful reproduction of published LTT experiments.
  - Failure to certify is not evidence that true risk exceeds 5 %.

## 5. Open blockers

1. Phase 4, A10 and v2.1 code and data unrecovered (`UNRESOLVED-REGISTER.csv` U-01…U-13). Their figures are **REPORTED_ONLY**.
2. `RM1::D4` undefined (AI-01).
3. No LTT, CRC or AC-RAC/CDT implementation exists. Comparing against them needs a new experimental specification.
4. SGR iteration-count contradiction (CX-01) must be checked against the primary source before any SGR result is used.
5. Supervisor confirmation of RQ authority (ledger D-007/D-010) remains open.

## 5a. Evidence status by dimension (M1DQ-E v1.9 / v2.0)

| Dimension | Status |
|---|---|
| Computational reproduction | supported (T03) |
| Arithmetic verification | supported (Claude T03/R01 + ChatGPT) |
| Mathematical validity under assumptions | supported (R01 proof; A1–A6 + Q09–Q11) |
| Historical pre-specification | **unverified** |
| External validity | **unverified** |
| Scientific claim approval | **NO** |

## 6. Do-not-cite list

Do not cite these as experimental evidence until their artefacts are recovered:
- B2Q-vs-B2 coverage figures (69.44 / 79.45 % and 69.937 / 80.312 %);
- Step 4.4-R / 4.5-P / 4.5-T test counts and calibration outcomes;
- A10 SGR demo results;
- v2.1 pilot table;
- "85–123 independent events".

## 7. Next actions (awaiting researcher approval)

1. T04 — not started; awaits separate instruction.
2. P1.4 validity audit: remaining reproductions (M1DQ-E v1.6, v1.3) pending approval (P-RM1-04).
3. Any comparison against stronger calibration mechanisms needs a separately approved specification (sample size from the feasibility bound, family and FWER scope fixed in advance, estimand stated) — T03 §8, R01-Q3/Q5.
3. Define D4 and confirm the D2/D4 investigation scope.
