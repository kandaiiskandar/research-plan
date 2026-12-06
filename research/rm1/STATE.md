# RM1 Research State

**Last updated:** 2026-12-06 by Claude (RM1-P1.3-FINAL reconciliation, **accepted** — D-RM1-012) · **Base commit before this update:** `b2619e87f10a96eb067d2c202d9cb7e0c8b860ba` (branch `j1/manuscript-v2-evidence-review`)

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
| **P1.3-T04 v1.3 reproduction and LTT-Bonferroni baseline verification** | **completed; accepted with qualifications T04-Q01–Q09** (D-RM1-010) |
| **P1.3-T05 v1.6 SGR source fidelity and baseline verification** | **completed; accepted with qualifications T05-Q01–Q10** (D-RM1-011) |
| **P1.3 historical reproduction (T03–T05)** | **completed with qualifications** (D-RM1-008…011) |
| **P1.3 (overall)** | **consolidated and accepted with scientific qualifications** (`audits/RM1-P1.3-FINAL/`; D-RM1-012) |
| **P1.4 consolidated scientific validity assessment** | **ready to begin; not started, not completed**. Historical evidence recovery, preservation and reproduction belong to P1.3, not P1.4. The 15 unaudited documents (UD-01…15) are to be prioritised by relevance to material validity questions; auditing all 15 is not a P1.4 completion criterion (X4) |
| T06 | **NOT STARTED** (requires a separately approved protocol) |
| P1.5 requirements and resource budgets | pending |
| P1.6 problem register finalisation | pending |
| LQ02-D | Core extraction complete per Register v1.1 §21 (reported by ChatGPT). **Literature register entries:** LR14–LR22 in `ID-REGISTRY.csv` (from v1.1 §15). **Recovered source publications in this repository:** LR14 (LTT), LR20 and LR22 — PDF in `papers/sources/` and markdown conversion in `papers/sources/markdown/`; present in the working tree but **staged, not yet committed** (among the 30 previously staged files). Sources for LR15–LR19 and LR21 are **not** in the repository. **Review depth:** core extraction (LR14, LR20, LR22); prior targeted review (LR15); screened only (LR16–LR19, LR21). Full mathematical (proof) review has not been completed for any of them. Not every literature source has been recovered |
| Priority candidate baseline | **LTT** (`RM1::LR14`) — no source-faithful implementation exists. The fixed-policy components of M1DQ-E v1.3 are mathematically consistent with LTT-Bonferroni under assumptions; the calibration-dependent components need correction or a validity proof (T04-Q08) |
| Provisional investigation priorities | **D2, D4 and D5**. **D1** supporting. **D3** deferred, because independent protective-omission labels are missing. No final contribution selected (Register v1.1 §18) |
| `RM1::D4` | **Evidence-Efficient Risk Certification — PROVISIONAL** (RC01; D-RM1-012). Statistical evidence efficiency: certify more useful recommendations from limited independent calibration evidence without weakening the required risk guarantee. Distinct from D2 (less conservative risk-controlled policies), D5 (efficient non-monotonic risk-constrained policy search), maritime item D-4 and LQ02-D4. **Not the selected contribution; no novelty established** |
| `RM1::D5` | **Efficient Non-Monotonic Risk-Constrained Policy Search — PROVISIONAL** (D-RM1-011). Complements D1, D2, D4. **Not the selected PhD contribution** |
| Independent reproduction | **M1DQ-E v1.9 and v2.0: reproduced exactly** (T03; 901/901 and 421/421 scientific fields). **M1DQ-E v1.3: reproduced exactly** (T04; 5,533/5,534 leaves, the exception being wall-clock time). **M1DQ-E v1.6: reproduced exactly** (T05; 693/694 leaves, the exception being wall-clock time). All other experiments: pending |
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
| `evidence/m1dq/` | 22 recovered ZIP bundles (20 × M1DQ-E v0.1–v2.0, 2 × M1C), byte-identical to the Drive originals. Provenance: `BUNDLE-INVENTORY.csv`; hashes: `SHA256SUMS.txt`. **Four independently reproduced under P1.3, each with accepted qualifications:** M1d-Q v1.3 (T04, D-RM1-010), v1.6 (T05, D-RM1-011), v1.9 and v2.0 (T03, D-RM1-008/009). The other 18 bundles have not been reproduced |
| `audits/RM1-T00/` | repository orientation report |
| `audits/RM1-P1.3-T01/` | six evidence-recovery deliverables |
| `audits/RM1-P1.3-T02/` | evidence-preservation report |
| `audits/RM1-P1.3-T03/` | controlled reproduction of v1.9 and v2.0 (manifest 36/36) |
| `audits/RM1-P1.3-T03-R01/` | scientific review reconciliation, unadjusted analysis, conditional-risk proof (manifest 4/4) |
| `audits/RM1-P1.3-T03-FINAL/` | final review acceptance record (Q09–Q11, evidence status by dimension) |
| `audits/RM1-P1.3-T04/` | v1.3 reproduction, statistical audit, LTT correspondence, environment and v1.3–v1.9 comparisons (manifest 38/38) |
| `audits/RM1-P1.3-T04-FINAL/` | T04 final review acceptance record (T04-Q01–Q09, CL-18…25, FB-01…08) |
| `audits/RM1-P1.3-T05/` | v1.6 SGR reproduction, source correspondence, historical discrepancy audit, statistical audit, search trace, baseline comparison and readiness (manifest 39/39) |
| `audits/RM1-P1.3-T05-FINAL/` | T05 final review acceptance record (T05-Q01–Q10, CL-26…32, D5) and corrected-convention replay (supplementary numerical analysis) |
| `audits/RM1-P1.3-FINAL/` | P1.3 registry reconciliation and consolidation (RC01–RC07, X1–X5) — **accepted** (D-RM1-012) |
| `ID-REGISTRY.csv` | 335 qualified identifiers (adds LR15–LR19, LR21 and CP14–CP20; D4 defined in place) |
| `EXPERIMENT-REGISTRY.csv` | 63 experiments with nine separate status fields (adds mathematical validity, historical pre-specification, external validity) |
| `EVIDENCE-TRACEABILITY.md` | 50 claims bound to artefact fields |
| `UNRESOLVED-REGISTER.csv` | 55 entries: missing artefacts, unaudited documents, ambiguous identifiers, contradictions and eight open questions, kept as separate categories |
| `DECISION-LOG.md` | RM1 decisions |

## 4. What the evidence currently shows (summary, not a claim)

- **No genuine reproducible mechanism limitation has been established.**
  - 32 candidate findings are classified: `RM1-T01::CL-01…17`, `RM1-T04::CL-18…25` and `RM1-T05::CL-26…32`. The nearest to a mechanism-level finding is CL-30 (bisection miss under non-monotone bounds), a *potential* limitation from one synthetic configuration, not an established research gap.
  - Most are structural identities, implementation defects, missing references or insufficient calibration samples.
- **No accessible experiment defines protective opportunities or omissions, and none has an independent suitability reference.**
- **M1DQ-E v1.9 (reproduced exactly, T03):**
  - Under the original allocation (40 candidates, Bonferroni, α = 0.00125, exact one-sided binomial test, 5 % sequence-level conditional risk), all 40 calibration candidates fail. Sample-size infeasibility (eligible n ≤ 80 < 131) is sufficient to explain every failure.
  - Independently of multiplicity, all 40 also fail the unadjusted test at α = 0.05: 12 because n ≤ 49, and 28 because they observed k ≥ 1 where k = 0 was required.
  - No candidate was selected, so the 8 verification outcomes are NOT_EXECUTED_NO_SELECTION.
  - The procedure is mathematically consistent with an LTT-Bonferroni conditional-risk procedure under stated assumptions. It is not a source-faithful reproduction of published LTT experiments.
  - Failure to certify is not evidence that true risk exceeds 5 %.
- **M1DQ-E v1.3 (reproduced exactly, T04):**
  - Episode-level conditional risk, 500 calibration episodes per environment, 12 separate per-problem Bonferroni families (49 or 245 candidates).
  - M1c: 0/490 adjusted passes (4/490 unadjusted). The failures come from observed violation counts as well as sample size; they do not show that risk exceeds 5 %.
  - E2: 28/490 adjusted passes. Of these, 19 are in code-fixed families and 9 are **numerical certification-rule passes** in calibration-dependent families, whose validity is not established (T04-Q01, Q02).
  - Verification (within-version separate split; historical reuse unresolved): always_acquire, boundary_50 and uncertainty_50 pass; no_acquire and random_50 fail on insufficient evidence. 7 outcomes are NOT_EXECUTED_NO_SELECTION.
  - The causes of the M1c vs E2 difference are untested hypotheses (T04-Q05, Q06).
- **M1DQ-E v1.6 SGR (reproduced exactly, T05):**
  - Adapted SGR (Category E). It uses floor(log2 m) iterations and a floor midpoint, where the published Algorithm 1 uses ceiling.
  - M1c: no selection in either mode; no threshold numerically passes even when enumerated (insufficient evidence).
  - E2 always_acquire: the sentinel candidate (calibration 448/6), verification 580/15, U 4.485 %.
  - E2 no_acquire: no selection. The bisection misses a numerically passing region (80 thresholds at δ/9, coverage up to 0.58), and a replay of the published conventions also misses it (74 at δ/10, up to 0.489). These numerical passes are exploratory, not certified (T05-Q03).
  - The adaptive guarantee (Theorem 3.2 for data-dependent thresholds) is unresolved and has not been disproved (T05-Q04).
  - Zero-coverage fallbacks mean that no selected substantive policy was available for verification (T05-Q08).

## 5. Open blockers

1. Phase 4, A10 and v2.1 code and data unrecovered (`UNRESOLVED-REGISTER.csv` U-01…U-13). Their figures are **REPORTED_ONLY**.
2. ~~`RM1::D4` undefined (AI-01)~~ — defined by D-RM1-012 (PROVISIONAL). The D4 investigation itself remains open.
3. No LTT, CRC or AC-RAC/CDT implementation exists. Comparing against them needs a new experimental specification.
4. ~~SGR iteration-count contradiction (CX-01)~~ — resolved in T05: the published convention is ceil(log2 m) (Algorithm 1 lines 4–5, arXiv:1705.08500v2 p. 4).
5. Supervisor confirmation of RQ authority (ledger D-007/D-010) remains open.
6. Calibration-dependent candidate families in v1.3 need correction or a separate validity proof before baseline adoption (OQ-02).
7. Historical verification-split reuse, confirmed for v1.3–v1.6 from saved sizes (OQ-03, CL-32).
8. Validity of SGR Theorem 3.2 for adaptive order-statistic thresholds is unresolved (OQ-06). Historical v1.6 is not a guarantee-matched baseline (T05-Q10).

## 5a. Evidence status by dimension (M1DQ-E v1.9 / v2.0)

| Dimension | Status |
|---|---|
| Computational reproduction | supported (T03) |
| Arithmetic verification | supported (Claude T03/R01 + ChatGPT) |
| Mathematical validity under assumptions | supported (R01 proof; A1–A6 + Q09–Q11) |
| Historical pre-specification | **unverified** |
| External validity | **unverified** |
| Scientific claim approval | **NO** |

## 5b. Evidence status by dimension (M1DQ-E v1.3)

| Dimension | Status |
|---|---|
| Computational reproduction | YES (T04) |
| Arithmetic verification | YES (Claude T04 + ChatGPT) |
| Mathematical validity | PARTIAL, qualified by policy family: supported under assumptions for no_acquire, always_acquire, random_50; not established for boundary_50, uncertainty_50, selective_reject calibration |
| Historical pre-specification | **unverified** |
| External validity | **unverified** |
| Scientific claim approval | **NO** |

## 5c. Evidence status by dimension (M1DQ-E v1.6)

| Dimension | Status |
|---|---|
| Computational reproduction | YES (T05) |
| Arithmetic verification | YES (Claude T05 + ChatGPT) |
| Source fidelity | ADAPTED |
| Mathematical validity | PARTIAL: fixed-policy calculations supported; adaptive guarantee unresolved |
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

1. P1.3 is consolidated (D-RM1-012). T06 — NOT STARTED; requires a separately approved protocol.
2. P1.4 consolidated scientific validity assessment — ready to begin; not started (awaits separate instruction). The four historical reproductions (v1.3, v1.6, v1.9, v2.0) were completed under P1.3 (P-RM1-04 resolved). Carry OQ-02, OQ-03, OQ-06 and OQ-07 into P1.4.
3. Any comparison against stronger calibration mechanisms needs a separately approved specification (sample size from the feasibility bound, family and FWER scope fixed in advance, estimand stated) — T03 §8, R01-Q3/Q5; future baseline requirements `RM1-T04::FB-01…08` (recorded, not implemented).
4. Confirm the D2/D4/D5 investigation scope (D4 definition proposed in RC01; D4 and D5 PROVISIONAL only; D1 supporting; D3 deferred).
5. A future SGR or exhaustive-search comparator needs an approved specification: published conventions, an optimised enumeration comparator (T05-Q09), a clarified adaptive guarantee, and matched estimand and FWER scope (T05-Q10; FB-01…08).
