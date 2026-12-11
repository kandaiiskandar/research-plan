# RM1-P1.3-T01 — Computational Readiness (Tasks C, D, E)

Date: 2026-12-06 · Status: agent-reported, read-only · No experiment executed.

Evidence labels:
- **[V]** — verified in this task from a saved artefact or code.
- **[V-calc]** — recomputed from saved counts.
- **[R-rec]** — stated in a recovered bundle report; not recomputed.
- **[R-doc]** — stated only in a Google Doc whose code and data are unrecovered.
- **MISSING** — the quantity does not exist in any accessible artefact.

---

## Task C — Experimental evidence adequacy

### C.1 Repository experiments (research-test-2 @ `68b7c80`)

| # | Field | J1::EXP-01 replay C0–C3 | J1::EXP-12 Layer 3 fidelity | J1::EXP-15 A18.2 proposal binding | J1::EXP-17 N1–N4 gate |
|---|---|---|---|---|---|
| 1 | Calibration population | none (fixed thresholds, nothing fitted) | none | none (frozen advisor branches) | none (fixed gate thresholds) |
| 2 | Evaluation population | 9,135 PRIMARY / 5,935 RESOLUTION window grid-hours [V/R] | 292 enumerated synthetic episodes, SAFE and CAUTION only [V] | 9,135 cases × 6 advisors × 4 policies = 54,810 ledger rows [V] | 9,135 cases [V] |
| 3 | Sampling unit | grid-hour | enumerated input combination | grid-hour case | grid-hour case |
| 4 | Number of scenarios | 1 historical record × 2 data configurations | 292 | 1 record (PRIMARY) | 1 record |
| 5 | Independently justified units | **not established**: 1,827 day clusters [V]; 85–123 "independent events" are P0/P3 prose only (P4D-03) | n/a (enumeration, not a sample) | **not established**: 1,827 day clusters; the 227 incremental cases fall in 89 days [V] | not established |
| 6 | Candidate policy configurations | C0, C1, C3, C2 (+ 56 unique threshold configurations in EXP-02) | 1 rule catalogue | C0, C1, C3, C2 × advisors B0, B1×4, B2_FROZEN_VARYING | 1 gate |
| 7 | Admitted recommendations | **n/a**: no advisor; the experiment compares admissible sets | 244 advisory sets containing `Delay`; 48 empty [V] | B2 under C2: 4,991; under C1: 5,218 [V] | n/a |
| 8 | Unsuitable recommendations | **MISSING** (no reference) | **MISSING** (F1–F3 measure conformance to the rule catalogue, not suitability: 0 violations of 292) [V] | **MISSING** (exclusion ≠ unsuitability) | **MISSING** |
| 9 | Protective recommendation opportunities | **MISSING** | **MISSING** | **MISSING** | **MISSING** |
| 10 | Protective omissions | **MISSING** | **MISSING** | **MISSING** | **MISSING** |
| 11 | Reference label source and independence | none | rule-expectation oracle derived from the same catalogue (not independent) | none | none (researcher thresholds) |
| 12 | Risk metric and denominator | Δ_L2 = n_CAUTION / N (531/9,135) — state occupancy, not risk | fidelity flags / 292 | I_CF = 227/9,135 (exclusion frequency) | type shares and divergence ratios |
| 13 | Confidence / calibration procedure | none; a naive interval is inadmissible (A18.2 SE-01) | none | none | none |
| 14 | Certified configuration set empty? | n/a (nothing certified) | n/a | n/a | n/a |
| 15 | Runtime / memory | none for EXP-01. EXP-19 has development-machine latency only | none | none | none |

### C.2 Recovered M1d-Q benchmark experiments (Drive bundles; synthetic only)

| # | Field | M1DQ-E::v1.2 | M1DQ-E::v1.3 | M1DQ-E::v1.6 | M1DQ-E::v1.9 |
|---|---|---|---|---|---|
| 1 | Calibration population | 600 IID synthetic episodes per environment [R-rec] | 500 per environment | 650 (train 180) | 80 eight-decision sequences (train 80 episodes) [V] |
| 2 | Evaluation population | 900 verification + 400 test | 1,000 verification + 400 test | 850 verification + 320 test + 4 × 240 shift | 100 verification + 45 test sequences [V] |
| 3 | Sampling unit | episode | episode | episode | sequence (8 token-linked decisions) |
| 4 | Number of scenarios | 2 environments × F0–F5 × evidence scenarios | same | 2 environments + 4 shifts | 2 environments |
| 5 | Independently justified units | independent by generator construction (keyed RNG); synthetic only | same | same | 80 / 100 sequences, independent by construction |
| 6 | Candidate configurations | 6 policies × 61-margin grid (+5 σ cut-offs) | 49 margins (245 with reject option) | literal SGR + finite grid, × 2 evidence regimes | 4 methods × 5 offsets × 2 environments = 40 [V] |
| 7 | Admitted recommendations | 160–749 per verification cell [V] | e.g. E2 always-acquire 685 [V] | E2 always-acquire: SGR 580, grid 572; M1c 0 [V] | e.g. M1c no-acquisition base 331; E2 509 [V] |
| 8 | Unsuitable recommendations | 4–32 per cell [V] | 17 (E2 always) [V] | 15 / 15 [V] | 20 / 11 [V] |
| 9 | Protective opportunities | **MISSING** (no omission endpoint defined) | **MISSING** | **MISSING** | **MISSING** |
| 10 | Protective omissions | **MISSING** | **MISSING** | **MISSING** | **MISSING** |
| 11 | Reference source and independence | M1c reference evaluator + E2 cumulative consequence model; evaluator-only, researcher-constructed, not externally validated | same | same | same |
| 12 | Risk metric and denominator | violations / admissions | same | same | P(≥1 violation in sequence \| ≥1 admission); secondary: violations / admissions |
| 13 | Confidence / calibration | uncorrected one-sided CP calibration filter (heuristic); Bonferroni CP verification at α/12 | Bonferroni-CP grid selection; verification at α/12 | SGR (δ/k per iteration) + CP at α/4 | sequence CP at α/40 = 0.00125 |
| 14 | Certified set empty? | **yes (0/12)** [V] | **M1c: yes** (6/6 no eligible candidate); E2: 3/6 pass | **M1c: yes**; E2 always-acquire: no | **yes, all 8 cells** [V] |
| 15 | Runtime / memory | synthetic millisecond charges only | synthetic | synthetic | container `perf_counter` ~0.18 ms mean; `ru_maxrss` +0 KiB; not a device [V] |

### C.3 Phase 4 experiments reported only (code and data unrecovered — all values [R-doc])

| # | Field | P4 Stage A/B pilot | P4 Step 4.4 (1,200 clusters) | P4 Step 4.5-T |
|---|---|---|---|---|
| 1 | Calibration | 150 clusters (B4 threshold only) | none (planning pilot) | 1,000 clusters, 11 thresholds |
| 2 | Evaluation | 200 clusters / 1,600 decisions (+200 shift) | 1,200 clusters / 9,600 decisions (+6 × 350) | 250 development clusters / 2,000 decisions |
| 3 | Unit | 8-decision synthetic cluster | same | same |
| 4 | Scenarios | 1 world + 1 shift world | 7 worlds | 1 + statistical simulation |
| 5 | Independent units | 200 (by construction) | 1,200 | 250 |
| 6 | Configurations | B0, B1, B2, B2Q, G, B4, B2Q + random / uncertainty (k = 2, 4) | B2_CONTEXT_REPLACE, B2Q_REPLACE, B2Q_FIRST_REJECT, SELECTIVE_FIRST | B2Q_REPLACE vs B2Q_SELECTIVE_ADAPTED |
| 7–8 | Admitted / unsuitable | coverage % only (e.g. B2 80.312 %, B2Q 69.937 %); counts not reported | coverage / risk % only | 1,256 / 25 (both arms) |
| 9–10 | Protective opportunities / omissions | **MISSING** | **MISSING** | **MISSING** |
| 11 | Reference | `synthetic_evaluator_v1` (researcher-constructed) | same | same |
| 13 | Statistics | 3,000-resample cluster percentile bootstrap (descriptive) | cluster bootstrap; influence-function variance; normal power formula | bounded-cluster betting calibrator (α/11); Hoeffding cluster bound; paired Wald |
| 14 | Certified set empty? | n/a (no certificate) | n/a | non-empty but **non-binding** (selected threshold changes no action) |
| 15 | Runtime | not measured | not measured | not measured |

### C.4 Adequacy conclusions

1. **No accessible experiment defines protective opportunities or protective omissions.** Commission–omission evaluation (RM1 CP05, D3) has no data anywhere.
2. **No experiment has an independent suitability reference.**
   - The repository experiments have no reference at all.
   - The synthetic M1d-Q references are evaluator-only but researcher-constructed.
   - A18.3 confirms zero R2 labels.
3. **The repository replay has no independently justified sampling unit.** Hours are clustered by day. The effective number of independent events is asserted (85–123) but has no saved computation.
4. **Empty certified sets dominate the recovered risk-calibration line** (v1.2, v1.3-M1c, v1.6-M1c, v1.9). Section E shows that at least one of these (v1.9) is fully explained by sample size and multiplicity.
5. **No runtime or memory measurement on a target device exists.** The only measured timings are container CPU (v1.9) and development-machine latency (EXP-19).

---

## Task D — Advisory degeneracy and evaluation readiness

### D.1 Why only `Delay` (or nothing) is emitted — follows directly from the rule catalogue [V]

| Observation | Cause in code |
|---|---|
| 244 CAUTION episodes emit exactly `["Delay"]` | All four executable rules `R-CAUTION-001`…`004` have `conclusion_type="Delay"` (`governance/canonical_rules.py` lines 88, 120, 155, 191) |
| 16 CAUTION episodes emit `[]` | No rule antecedent matched; no fallback or default advisory exists |
| 32 SAFE episodes emit `[]` | The only SAFE rule, `R-SAFE-001` (`Go`), is in `DEFERRED_RULES` ("STATE_RESTATEMENT"), so no rule is loaded for SAFE |
| `Go` under CAUTION never emitted | Documented gap `GAP-03` (line 25): no rule loaded although `A_AI(CAUTION) = {Go, Delay}` |
| `DepartureTime`, `Duration` never emitted | No rule in the catalogue produces them in any state |
| No UNSAFE episodes in the census | The census enumerates enabled states only. UNSAFE behaviour (G = 0) is covered by tests, not by the fidelity census |

**Classification: implementation limitation (catalogue completeness), not a limitation of the admission mechanism.**
- The gate admits whatever the generator proposes; the generator proposes almost nothing.
- F1–F3 show 0 violations of 292, which only confirms conformance to an impoverished catalogue.

### D.2 Do existing simulated advisors give meaningful variation?

| Advisor | Variation | Limitation |
|---|---|---|
| A18.2 `B2_FROZEN_VARYING` [V] | 4 types across 9,135 cases (Go 7,882; Duration 810; DepartureTime 435; Delay 8); 3 types within CAUTION | Simulated, unsourced branches. `Delay` is almost never proposed. Variation is not suitability |
| N1–N4 external generator [V] | N1 passes; N2 fails unstratified (0.027) and passes when CAUTION-stratified (0.463); N3 fails (0.463 < 0.5) | Pre-registered non-degeneracy is only partly met |
| M1d-Q advisor (synthetic A1/A2/A3) [R-rec / R-doc] | Multi-action with ranked alternatives (A1 > A2 > A3) | Abstract actions. `SYNTHETIC_V24` cannot be joined to {Go, Delay, …} or to the A18.3 PD_* catalogue |

### D.3 Which experiments can evaluate action-specific admission?

| Experiment | Action-specific admission? | Commission? | Omission? |
|---|---|---|---|
| J1::EXP-01 replay | No (set comparison only) | No | No |
| J1::EXP-12 Layer 3 | Degenerate (one type) | No | No |
| J1::EXP-15 A18.2 | Yes, for type exclusion (I_CF) | No reference | No |
| M1DQ-E v1.1–v1.9 | Yes (A1–A3 admission with reference violations) | Yes, synthetic reference | **No** (no protection-required construct) |
| P4 Stage B / 4.4 / 4.5-T (unrecovered) | Yes | Synthetic, reported | No |

### D.4 Conclusions requiring a separately validated advisory model

Any statement about the following needs a candidate generator with independently judged suitability, which does not exist in any accessible location:
- the usefulness of the admitted advice;
- unnecessary restriction;
- protective omission;
- whether `{Go, Delay}` is the right CAUTION restriction.

Statements about formal identity (C1 ≡ C3, G ≡ B2Q), state occupancy, and statistical feasibility of certification do **not** need it.

---

## Task E — Candidate computational limitation classification

| ID | Finding | Evidence | Classification | Is it an RM1 computational limitation? |
|---|---|---|---|---|
| CL-01 | Δ_L2 equals P(CAUTION) by construction; any strict subset gives the same value | EXP-01/11, P3D-09 [V] | **Structural or mathematical identity** | No |
| CL-02 | C1 ≡ C3 (code-identical maps) | `condition_comparison.py` [V] | **Structural identity** | No |
| CL-03 | G ≡ B2Q (1,600/1,600 and 8,000/8,000 decisions) | Stage A/B, 4.4-R, 4.5-T [R-doc]; RM1 register P1.2 formal argument | **Structural identity** (representability) | No |
| CL-04 | Layer 3 emits only `Delay` or nothing | D.1 [V] | **Implementation defect** (incomplete catalogue; R-SAFE-001 deferred, GAP-03) | No |
| CL-05 | Replay drops missing rows instead of fail-safe UNSAFE; freshness and startup refusal unimplemented | DSC-P2-01..04, DSC-12 [R] | **Implementation defect** | No |
| CL-06 | No independent suitability or protection labels anywhere | C.4, A18.3 Pass 5 [V/R-doc] | **Invalid or missing reference labels** | No; blocks every commission/omission claim |
| CL-07 | v1.9 certified set empty: at n = 80 sequences and α = 0.05/40, even zero violations give an upper bound of 8.02 % > 5 % | TR-13, TR-14 [V/V-calc] | **Insufficient independent calibration evidence** (design made certification impossible) | No; v2.0 already diagnosed it |
| CL-08 | v1.2: 0/12 certified at 160–749 admissions | TR-10 [V] | **Insufficient calibration evidence** plus experimental design (uncorrected calibration filter) | No |
| CL-09 | M1c environment: no certifiable nonzero-coverage policy under any method (v1.3, v1.4, v1.6) | TR-11, TR-12 [V] | **Experimental design** (environment base risk relative to the 5 % target) — unresolved whether more data would change it | Unresolved |
| CL-10 | v1.0 "pass" certified per-decision risk while conditional risk was 5.56 % | TR-09 [V] | **Statistical estimand error** (corrected in v1.1) | No |
| CL-11 | SGR bisection direction bug in v1.4 (corrected v1.5); v1.5 returns best visited candidate (not final iterate); v1.6 uses k = ⌊log₂ m⌋ while the A10 doc and v1.4 doc state ⌈log₂ m⌉ | v1.5/v1.6 reports and code; TR-25 | **Implementation defect** plus **unresolved contradiction** | No (not until checked against the paper) |
| CL-12 | Cluster dependence: decision-level CP is invalid within sequences; sequence-level CP answers a different estimand | v1.9, v2.0 [V] | **Statistical assumption violation** (if decision-level CP were used) / estimand choice | Partly: it is the motivation for CP04/CP08-type questions, not yet a mechanism limitation |
| CL-13 | B2Q coverage −10.0 pp vs B2 with no risk gain (1,200 clusters) | TR-18 [R-doc] | **Unresolved or unsupported claim** (unrecovered); even if recovered, "coverage loss" ≠ unnecessary restriction without an independent suitability reference | Unresolved |
| CL-14 | Calibrated selective arm qualifies but is non-binding (4.5-T) | TR-21 [R-doc] | **Experimental design limitation** (comparator does not discriminate) | No |
| CL-15 | Conservative Hoeffding/Bonferroni cluster test: 0/300 rejections up to n = 5,000 | TR-22 [R-doc] | **Insufficient statistical power** of the chosen procedure (procedure conservatism); unrecovered | **Candidate**, but it concerns inference, not admission |
| CL-16 | AC-RAC per-label calibration overhead; CDT batch counterfactual overhead | RM1 register CP07, CP10 (literature) | **Computational overhead** — author-identified, not measured in project | Not testable: no implementation exists in any accessible location |
| CL-17 | Reduction in recommendation availability (C2 vs C1: 227 cases; B2Q vs B2: −10 pp) | TR-03 [V], TR-18 [R-doc] | **NOT unnecessary advisory restriction** (no suitability reference) | No |

**Summary.** No finding qualifies as a **genuine reproducible mechanism limitation** on current evidence. CL-15 and the RM1 literature items (CL-16) are the closest candidates, but neither has been reproduced in this project.
