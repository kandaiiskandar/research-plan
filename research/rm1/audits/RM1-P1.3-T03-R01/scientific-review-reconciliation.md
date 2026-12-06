# RM1-P1.3-T03-R01 — Scientific Review Reconciliation

| Field | Value |
|---|---|
| Task | RM1-P1.3-T03-R01 |
| Date | 2026-12-06 |
| Executor | Claude (technical verification) |
| Review decision recorded | RM1-P1.3-T03 **accepted with qualifications** as a controlled historical reproduction deliverable (researcher + ChatGPT). Not an operational safety claim. **RM1 not established** |
| Repository | `j1/manuscript-v2-evidence-review` @ `6020407` (unchanged) |
| Experiments re-run | **none**. The analysis uses saved T03 counts only (`RM1-P1.3-T03/results/independent-checks/candidates_independent.json`: `n`, `k` per candidate) |
| T03 deliverables | **unchanged**. This document supplements them |

**Files in this directory**

| File | Contents |
|---|---|
| `unadjusted-candidate-analysis.csv` | 40 rows |
| `conditional-risk-proof.md` | proof sketch for the conditional-risk procedure |
| `unadjusted.py` | the analysis script (standard library only) |
| `SHA256SUMS.txt` | hashes of the files in this directory |

---

## 1. Local verification of the complete T03 manifest

`sha256sum -c research/rm1/audits/RM1-P1.3-T03/SHA256SUMS.txt`, run on your Mac:

| Check | Result |
|---|---|
| Manifest entries | **36 / 36 OK**, 0 failures |
| … of which under `results/` (not uploaded to ChatGPT) | 29 / 29 OK |
| Files present but not in the manifest (excluding `SHA256SUMS.txt`) | none |
| SHA-256 of the T03 manifest itself | `5c7672d2ace06638bfe2ea454feec68ccb770e3eac40f68dea3b67f8b4a31967` |

## 2. Independent verification of ChatGPT's additional analysis

Recomputed from saved counts with exact binomial tails in 60-digit Decimal arithmetic, without scipy. The script and its output are reproduced in §7.

| Quantity | ChatGPT | Claude (independent) | Agreement |
|---|---|---|---|
| Candidates passing the unadjusted exact binomial test (α = 0.05) | 0 / 40 | **0 / 40** | ✓ |
| Empirical sequence risk ≤ 5 % | 13 / 40 | **13 / 40** | ✓ |
| Empirical sequence risk > 5 % | 27 / 40 | **27 / 40** | ✓ |
| Minimum exact binomial p-value | ≈ 0.1055953148 | **0.105595314816447** | ✓ |
| Strongest candidate | E2_cumulative, proximity, +0.16 | **E2_cumulative, proximity, +0.16** | ✓ |
| Its eligible / violating sequences | 75 / 1 | **75 / 1** | ✓ |
| Its empirical sequence risk | 1.3333 % | **1.3333 %** | ✓ |
| Its unadjusted one-sided 95 % Clopper–Pearson upper bound | ≈ 6.16945 % | **6.169454289942646 %** | ✓ |
| Adjusted bounds (α = 0.00125) vs T03 | — | 40 / 40 identical (< 10⁻¹²) | ✓ |
| Rule "U ≤ t" ⟺ "p ≤ α" at α = 0.05 | — | 40 / 40 consistent | ✓ |

**Further result from the same counts.** The exact minimum eligible sample size to pass with k violations is:

| k violations | α = 0.05 | α = 0.00125 |
|---|---|---|
| 0 | 59 | 131 |
| 1 | 93 | 176 |
| 2 | 124 | 215 |
| 3 | 153 | 251 |

Applying this to the 40 candidates:
- **12 candidates** (eligible n = 22–49) are sample-size infeasible **even unadjusted**: U(n, 0.05) > 5 % at k = 0.
- **28 candidates** (n = 61–80) would be certifiable unadjusted **only with k = 0**. All 28 observed k ≥ 1, and k = 1 needs n ≥ 93.

**Conclusion (agreed with ChatGPT):** reducing multiplicity alone cannot rescue the observed historical calibration outcomes under the same exact binomial test. Under the original allocation, sample size alone explains every failure. Under an unadjusted single test, the observed violations become the binding constraint for 28 candidates.

---

## 3. Required qualifications — reconciliation against T03 wording

T03 files are **not edited**. Each qualification below is the reconciled statement that supersedes the cited T03 wording for interpretation.

| # | Qualification | T03 location affected | Reconciled statement |
|---|---|---|---|
| Q1 | Sample-size infeasibility is sufficient, not exclusive | `reproduction-report.md` §1 item 3 ("For the other 13 … attributable to n and α alone"); `certification-failure-analysis.csv` column `secondary_observation` (13 rows: "failure is attributable to n and alpha only") | Under α = 0.00125, sample-size infeasibility is **sufficient** to explain all 40 failures. It does **not** make the observed violations irrelevant: every candidate had k ≥ 1, and **no candidate would pass even at α = 0.05**. The phrase "attributable to n and α alone" is withdrawn for interpretation |
| Q2 | All 40 also fail unadjusted | (new) | All 40 fail the individual exact binomial test at α = 0.05. Minimum p = 0.1056 |
| Q3 | Per-problem ≠ global FWER | `statistical-audit.md` O-2; `ltt-alignment.md` §2 (FWER row) and §3.2 | A per-problem family (5 tests at α/5) controls error **within** each of the 8 selection problems. It does **not** provide the global guarantee across all 8 that the 40-test family provides. The two are not interchangeable; neither is "more correct" without a stated claim scope (`conditional-risk-proof.md` §4) |
| Q4 | Fixed-sequence validity does not need monotonicity | `ltt-alignment.md` §1 item 6 ("fixed-sequence testing for monotone families") and §3.2 ("would exploit monotonicity … monotonicity of risk … is not established anyway") | Fixed-sequence testing is valid for **any ordering fixed before seeing the calibration data**, with testing stopping at the first non-rejection. Monotonicity affects its **power**, not its **validity**. The T03 sentence implied a validity condition; it is withdrawn for interpretation |
| Q5 | 131 is procedure-specific | `reproduction-report.md` §1 item 3, §5, §8 ("design needs ≥ 131"); `ltt-alignment.md` §4 ("Any valid procedure needs n ≥ 131 …") | n ≥ 131 is the minimum for **the specified one-sided exact binomial (Clopper–Pearson) test at δ = 0.00125, target 5 %, k = 0**. It is not a bound on "any valid procedure". The phrase "any valid procedure" is withdrawn |
| Q6 | Not-selected ≠ failed verification | `reproduction-report.md` §6 table ("8 / 8 (inherited: nothing to verify)"); `certification-failure-analysis.csv` rows `stage = verification`, `primary_classification = E1 (inherited)` | The 8 verification rows are **NOT_EXECUTED_NO_SELECTION**. No verification test was run, because no candidate was selected. They are not failed verification tests and should not carry an E-class. Proposed relabel in registers: `verification_status = NOT_EXECUTED_NO_SELECTION` |
| Q7 | No universal monotone margin–n property | `statistical-audit.md` O-3 ("Larger offsets reduce violations but also reduce eligible sequences …"); `reproduction-report.md` §6 item 3 and §8 (a) | In **this** run, eligible n was non-increasing in offset in all 8 (environment, method) series (n = 80 → 22–49). Observed sequence risk was **non-monotone** in several series (e.g. M1c `none`: 0.138, 0.091, 0.063, 0.083, 0.087). This is an **observed association in one synthetic sample**, not a general property of margins |
| Q8 | Historical artefacts unchanged | — | Confirmed: no source code, raw output or T03 file was modified (§1; git status in §6) |

---

## 4. Revised certification-failure statement (for registers; supersedes T03 §6 for interpretation)

> Under the original v1.9 allocation (40 candidates, Bonferroni, α = 0.00125 each, exact one-sided binomial test, target 5 % sequence-level conditional risk), all 40 calibration candidates fail. Sample-size infeasibility (eligible n ≤ 80 < 131) is sufficient to explain every failure. Independently of multiplicity, all 40 candidates also fail the unadjusted exact binomial test at α = 0.05: 12 because n ≤ 49 is infeasible even with zero violations, and 28 because they observed at least one violating sequence where passing would have required zero. No candidate was selected, so no verification test was executed. Failure to certify is not evidence that any candidate's true risk exceeds 5 %.

## 5. Conditional-risk proof

See `conditional-risk-proof.md`. It covers:
- the conditional binomial law of the violating count given the eligible count (Lemma 1);
- validity of the conditional p-value and its preservation after averaging over random n, with the zero-eligibility case p = 1 (Lemma 2);
- equivalence with the code's Clopper–Pearson rule (Lemma 2c);
- Bonferroni FWER control across the fixed 40-candidate family with selection among certified candidates, and its global versus per-problem scope (Lemma 3).

All assumptions are listed (A1–A6). The IID assumption holds only by generator construction, and pre-specification (A2) is not evidenced.

---

## 6. Proposed registry updates — NOT APPLIED; for researcher approval

| Register | Entry | Proposed change |
|---|---|---|
| `DECISION-LOG.md` | new **D-RM1-008** | "RM1-P1.3-T03 accepted with qualifications Q1–Q8 as a controlled historical reproduction deliverable; administrative/scientific-review acceptance, not operational safety approval; RM1 not established." |
| `DECISION-LOG.md` | new **D-RM1-009** | Record R01 findings (§2, §4) once reviewed |
| `EXPERIMENT-REGISTRY.csv` | `M1DQ-E::v1.9` | `independently_reproduced`: NO → **YES — exact re-execution (T03, Claude; 901/901 scientific fields; arithmetic cross-verified by ChatGPT, R01)**. `statistical_assumptions_validated`: NO → **PARTIAL — conditional binomial + Bonferroni argument recorded (R01 proof sketch, pending review); IID by construction only; pre-specification unverified**. `arithmetic_verified`: → **RECOMPUTED (T03, R01) + CONFIRMED (ChatGPT)**. `scientific_claim_approved`: stays **NO** |
| `EXPERIMENT-REGISTRY.csv` | `M1DQ-E::v2.0` | `independently_reproduced` → **YES — exact (421/421)**. `arithmetic_verified` → **RECOMPUTED + CONFIRMED** (U(80, 0.00125) = 8.0162 %, n = 131, 60 power cells). `statistical_assumptions_validated` → **PARTIAL** (IID Bernoulli sessions; sequence-level estimand only). `scientific_claim_approved`: **NO** |
| `EVIDENCE-TRACEABILITY.md` | TR-13, TR-14 | annotate "reproduced exactly (T03)"; TR-14 "confirmed by Claude T03 + ChatGPT R01" |
| `EVIDENCE-TRACEABILITY.md` | new **TR-28** | 0/40 candidates pass the unadjusted exact binomial test at α = 0.05 (source: R01 CSV) |
| `EVIDENCE-TRACEABILITY.md` | new **TR-29** | strongest candidate E2_cumulative / proximity / +0.16: k = 1, n = 75, p = 0.10560, unadjusted U = 6.1695 % |
| `EVIDENCE-TRACEABILITY.md` | new **TR-30** | minimum n by k and α (table in §2) |
| `EVIDENCE-TRACEABILITY.md` | new **TR-31** | 12 / 28 split (unadjusted infeasible vs k ≥ 1 binding) |
| `EVIDENCE-TRACEABILITY.md` | new **TR-32** | T03 manifest 36/36 verified locally |
| `UNRESOLVED-REGISTER.csv` | new **CX-06** | T03 wording superseded by Q1, Q4, Q5, Q6, Q7 (status: RECONCILED in R01; T03 files intentionally unchanged) |
| `UNRESOLVED-REGISTER.csv` | new **AI-11** | "per-problem vs global FWER" scope must be stated in any future specification |
| `UNRESOLVED-REGISTER.csv` | new entry | LTT conditional-risk validity: **PARTIALLY ADDRESSED** by the R01 proof sketch, pending review. Source-faithful LTT label still withheld |
| `STATE.md` | §1 P1.3 | add "T03 controlled reproduction accepted with qualifications (D-RM1-008); R01 reconciliation pending review"; independent reproduction: v1.9 and v2.0 reproduced exactly, all others pending |
| `STATE.md` | §4 | replace the v1.9 sentence with the §4 statement above |

## 7. Execution record

```text
cd research-test-2
sha256sum -c research/rm1/audits/RM1-P1.3-T03/SHA256SUMS.txt                       # 36/36 OK
python3 -I unadjusted.py research/rm1/audits/RM1-P1.3-T03/results/independent-checks/candidates_independent.json \
        unadjusted-candidate-analysis.csv                                           # stdlib only (decimal, math, json, csv)
  candidates 40 | pass unadjusted 0 | pass adjusted 0 | emp<=5% 13 emp>5% 27
  min p 0.105595314816447  E2_cumulative proximity 0.16  n=75 k=1  risk 0.013333  U95 0.06169454289942646
  adjusted bounds match T03: True | zero-event feasible unadjusted: 28 of 40 | min n zero-event at 0.05: 59
  candidates where k=0 would pass unadjusted: 28 | any with max passing k >= 1: 0
```

Environment: Cowork VM on your Mac (Linux aarch64, Python 3.10.12, standard library only). The script is included verbatim in this directory as `unadjusted.py` and is covered by `SHA256SUMS.txt`.

**Repository state after R01:**
- no tracked file modified;
- T03 directory unchanged;
- 30 staged files unchanged;
- new untracked files only under `research/rm1/audits/RM1-P1.3-T03-R01/`;
- no commit, push or branch change.
