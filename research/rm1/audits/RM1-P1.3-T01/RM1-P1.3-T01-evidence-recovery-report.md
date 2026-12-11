# RM1-P1.3-T01 — Experimental Evidence Recovery and LQ02-D Alignment

| Field | Value |
|---|---|
| Task | RM1-P1.3-T01 |
| Milestone | RM1 — Computational Limitation Established (not achieved; see §7) |
| Executor | Claude (local repository investigation and technical verification) |
| Date | 2026-12-06 |
| Repository state | `research-test-2`, branch `j1/manuscript-v2-evidence-review`, HEAD `68b7c80`; no repository file modified, no branch change, no commit |
| Drive | read-only access; 22 bundles downloaded into the agent workspace, extracted outside the repository, **not executed** |
| Scientific approval | none; no novelty claimed |

**Companion deliverables**

| File | Contents |
|---|---|
| `RM1-P1.3-T01-experiment-inventory.csv` | 63 rows |
| `RM1-P1.3-T01-evidence-traceability.csv` | 27 claims |
| `RM1-P1.3-T01-unrecovered-assets.md` | Task A, unrecovered side |
| `RM1-P1.3-T01-computational-readiness.md` | Tasks C, D, E |
| `RM1-P1.3-T01-shared-state-proposal.md` | Task F |

Evidence labels:
- **[V]** — verified from a saved artefact or code in this task.
- **[V-calc]** — recomputed from saved counts.
- **[R-rec]** — stated in a recovered bundle's own report.
- **[R-doc]** — stated only in a Google Doc whose code and data are unrecovered.
- **[I]** — interpretation.

---

## 1. Executive summary

1. **A large part of the "missing" M1d-Q evidence was recovered.**
   - Drive folder `1m9aBQCC5lV3uDXoJtAOb9Q13AkU3FUJf` holds 20 versioned M1d-Q code bundles (v0.1–v2.0, 20–21 Nov 2026) and two M1c bundles.
   - Each bundle contains code, the shared synthetic generator, results JSON, logs, tests and a report.
   - They show a sequence of synthetic selective-admission and acquisition experiments with Clopper–Pearson verification, Bonferroni families, a literal SGR implementation and a cluster (sequence)-level calibration.
2. **The Phase 4 experiments are not recovered.** No code or data was found on Drive, in Downloads, or in the repository on any branch. This covers:
   - B2 / B2Q / G / B4 / B5 as named in QualiTact and RM1;
   - the 1,200-cluster pilot;
   - Steps 4.1–4.5-T, including the 112 tests and Step 4.5-P;
   - the A10 SGR reproduction;
   - the v2.1 pilot.
   The reports state these ZIPs were sandbox downloads not uploaded to Drive. Their figures are **reported only** (traceability TR-17 to TR-24, TR-26).
3. **A18.3 is a protocol, not an experiment.** It records zero R1 cases and zero R2 labels.
4. **No accessible implementation uses Learn Then Test by name.** Two recovered calibration procedures, however, have the structure of LTT with Bonferroni familywise control and exact binomial tests:
   - M1d-Q v1.3 finite-grid calibration;
   - M1d-Q v1.9 sequence-level calibration.
   They are not labelled or verified as LTT (§4).
5. **No accessible experiment defines protective opportunities or omissions, and none has an independent suitability reference.** Commission–omission and unnecessary-restriction claims are unsupported everywhere.
6. **No finding currently qualifies as a genuine reproducible mechanism limitation.** The strongest recovered negative results are empty certified sets. At least one of them (v1.9) is fully explained by sample size and multiplicity: zero violations in 80 sequences at α = 0.05/40 still gives an upper bound of 8.02 % > 5 % [V-calc].

---

## 2. Task A — Recovery results

Full rows are in the inventory CSV; unrecovered items are in the unrecovered-assets file.

| Requested item | Finding | Kind | Status |
|---|---|---|---|
| M1d-Q experimental packages | 20 bundles v0.1–v2.0 (`m1dq-*.zip`) | reproducible implementation + report + raw results | **RECOVERED** (Drive; SHA-256 in CSV) |
| B2 contextual mask | Phase 4 `B2_CONTEXT_REPLACE`, reported in Stage A/B and Step 4.4 docs | report | **UNRECOVERED** code. The repository "B2" is a different object (A18.2 simulated advisor) |
| B2-Q evidence-quality mask | Phase 4 `B2Q_REPLACE` | report | **UNRECOVERED** code |
| G graduated admission | Phase 4 `G`; defined as identical to B2Q ("equality is true by definition") | report | **UNRECOVERED** code; a structural identity in any case |
| B4 selective admission | Phase 4 heuristic rejector and later cluster-betting adapted selector | report | **UNRECOVERED** |
| SGR experiments | M1d-Q v1.4 (adapted, bisection bug), v1.5 (best-visited variant), v1.6 (literal Algorithm 1 port); A10 original reproduction | implementations + results (v1.4–v1.6); report only (A10) | v1.4–v1.6 **RECOVERED**; A10 **UNRECOVERED** |
| B5 evidence acquisition | Phase 4 B5 never integrated (T12 PARTIAL). Acquisition experiments under other names: M1d-Q v0.7–v1.9 (`always/random/proximity/uncertainty` E2 requests) | implementations + results | Phase 4 B5 **UNRECOVERED**; earlier acquisition line **RECOVERED** |
| 1,200-cluster pilot | Step 4.4 Doc | report | **UNRECOVERED** (source of the RM1 "69.44 % vs 79.45 %" figure) |
| Step 4.5-P verification artefacts | Step 4.5-P Doc | report | **UNRECOVERED** (`freeze_gate.py`, approval register, YAML) |
| A18.3 reference design | Plan + Pass 1–5 Docs | protocol | **RECOVERED as protocol**; machine-readable CSVs **UNRECOVERED**; no experiment exists |

**Provenance notes for recovered bundles**
- **Origin.** Bundle code references `/mnt/data/...`, which indicates the ChatGPT sandbox [V].
- **Dependencies.** numpy, scipy, jsonschema.
- **Consistency across bundles.** Identically named source files are byte-identical across bundles; only `run.log` and `tests.log` differ [V].
- **Data.** All data are synthetic, generated in code by `m1dq_generator_v04.py` with SHA-256-keyed RNG streams per (seed, split, episode, stream).
- **Reference labels.** Produced by the M1c reference evaluator and a second "E2_cumulative" consequence model. Both are researcher-constructed.
- **Action catalogue.** Abstract `SYNTHETIC_V24` actions A1–A3 (+ A4 NO_OPERATION, A5, ABSTAIN), which cannot be joined to the AAI or A18.3 catalogues.

**Distinguishing evidence kinds** (as the task requires):
- *Protocol*: A18.3, Phase 3 contract, A14.5.
- *Experiment report*: every Phase 4 doc.
- *Reported result*: the 1,200-cluster figures.
- *Reproducible implementation*: the 22 recovered bundles and the repository experiments marked as such in the CSV.

None of the recovered implementations was re-run.

---

## 3. LQ02-D comparator alignment

| RM1 ID | Comparator | Implementation in any accessible location? | Closest existing project code |
|---|---|---|---|
| LR14 | Learn Then Test | **No** (not named or verified anywhere) | M1d-Q v1.3 `best_from_calibration` and v1.9 `calibrate`: Bonferroni-corrected exact binomial tests over a fixed finite grid, then pick maximal coverage among passing configurations. This is the Bonferroni special case of LTT's structure (§4). Equivalence has not been verified |
| LR20 | Recommendation systems with distribution-free reliability guarantees | **No** | none |
| LR22 | Conformal risk control for non-monotonic losses | **No** | v1.3 report explicitly states its grid rule is "not conformal risk control" |
| LR01 | AC-RAC | **No** | none (no utility function, no per-label calibration) |
| LR03 | CDT | **No** | none (no online λ update with observed loss) |
| (prior) | SGR (Geifman & El-Yaniv 2017) | **Yes, synthetic only** | v1.6 `literal_sgr`; v1.4/v1.5 variants; A10 unrecovered |

The repository itself (`research-test-2`) contains **no statistical inference code at all**. A search for binomial / beta / Bonferroni / bootstrap / Pareto / conformal / Hoeffding returned nothing except one descriptive `quantile` call in `scripts/compare_v1_v2.py` [V].

---

## 4. Task B — Statistical mechanism inventory

All paths below are inside the recovered bundles (Drive). The shared module copies in `m1dq-risk-coverage-deadline-v1.9.zip` and `m1dq-risk-target-power-baseline-v2.0.zip` are the latest.

| # | Mechanism | Exact source | Procedure | Assumptions | Intended guarantee | Classification |
|---|---|---|---|---|---|---|
| S-01 | **Exact binomial / Clopper–Pearson upper bound** | v0.9 `evaluate_v09.py::cp_upper` (l.76); v1.0 `evaluate_v10.py::cp_upper` (l.146); v1.2 `evaluate_v12.py::conditional_cp` (l.46); v1.3 `evaluate_v13.py::cp_up` (l.23); v1.4 `evaluate_v14.py::cp_up` (l.18); v1.8 `evaluate_v18.py::seq_upper` (l.107); v2.0 `power_and_baseline_v20.py::upper_cp` | U = `beta.ppf(1−α, k+1, n−k)`; U = 1 if n = 0 or k = n | IID Bernoulli outcomes from a fixed population; policy frozen before verification; from v1.1, conditional on the observed admission count | P(true risk ≤ U) ≥ 1−α for one prespecified fixed policy | Exact binomial test (equivalent to a one-sided exact p-value < α) |
| S-02 | **Bonferroni correction** | v1.0 (α/3 policies, `ALPHA_FAMILY/len(POLICIES)`); v1.1 (α/10); v1.2 (`ALPHA=.05/12`); v1.3 (verification α/12); v1.4 ((α/4)/10 per SGR check); v1.5 (α/8); v1.6 (α/4 = 0.0125); v1.7 (α/6); v1.9 (α/40 = 0.00125); v2.0 planning families (.05, .025, .00625, .00125) | Split α equally across a predeclared family | Family fixed in advance; no data-dependent family growth | Familywise coverage of all bounds in the family | Bonferroni |
| S-03 | **Finite-grid multiple-testing calibration** | v1.3 `evaluate_v13.py::best_from_calibration` (l.65–85) | For each of up to 245 (margin, reject) configurations: CP upper at α/nc; keep those with upper ≤ 5 % and admissions > 0; select maximal coverage; empty set ⇒ no policy | Independent calibration episodes; grid fixed before calibration | Simultaneous validity of all passing configurations at FWER α | **LTT-structured (Bonferroni FWER + binomial tests)**, not named LTT, not verified against Angelopoulos et al. |
| S-04 | **Cluster (sequence)-level calibration** | v1.9 `evaluate_v19.py::calibrate` (l.63–79) using `seq_upper` | Sequence-event CP upper at α/40 over 4 methods × 5 offsets × 2 environments; choose max coverage among passing | Independent 8-decision sequences; within-sequence dependence allowed because the unit is the sequence | Bound on P(≥1 violation \| ≥1 admission) per sequence, not on decision-level risk | **Cluster-aware; LTT-structured at the cluster unit**; result: empty set in all 8 cells [V] |
| S-05 | **Selective risk calibration — SGR** | v1.4 `evaluate_v14.py::sgr_original_binary` (l.42; direction defect per v1.5 report); v1.5 corrected, best-passing-visited output; v1.6 `evaluate_v16.py::literal_sgr` (l.20–43) | Ascending confidence sort; binary search on rank; δ/k per iteration with k = ⌊log₂ m⌋ (v1.6 code); output final iterate; no qualifying iterate ⇒ zero coverage | IID labelled calibration sample; fixed predictor and scoring function (Geifman & El-Yaniv) | Selective risk ≤ target with probability ≥ 1−δ | Published method, adapted (the project's deterministic action selector replaces the classifier). **k-rule contradiction:** A10 doc and v1.4 doc state ⌈log₂ m⌉ (TR-25) |
| S-06 | **Earlier calibration heuristics** | v0.7–v0.9 and v1.2 calibration filters | Maximise admission subject to empirical risk ≤ 5 %, or an uncorrected CP filter | none valid after selection | none (reports say so) | Heuristic, not a guarantee |
| S-07 | **Bootstrap stability / CI** | v0.6 `audit_v06.py::bootstrap` (episode bootstrap of AUROC); v0.7 `bootstrap_paired`; v0.8 `bootstrap_delta`; v1.0 `paired_bootstrap` (B = 1000); v1.1 `paired_conditional_bootstrap` (B = 1600); v1.8 `bootstrap_decision_risk_delta` (sequence resampling, B = 500); v1.9 `cluster_ci` (whole-sequence, B = 250) | Percentile intervals of resampled paired differences or ratios | Independent resampling units (episodes or sequences) | Descriptive intervals only (reports say "not certification") | Bootstrap; **cluster-aware** in v1.8/v1.9 |
| S-08 | **Exact binomial power and sample size** | v2.0 `power_and_baseline_v20.py::min_n_zero`, `success_power` (`binom.cdf`) | Minimum n with zero events and P[Binomial(n,p) ≤ k_max] | IID sessions; fixed true p | Planning only | Exact binomial power |
| S-09 | **Runtime / memory** | v1.9 `evaluate_v19.py::profile` (l.83–97): `perf_counter_ns`, `ru_maxrss` | 500 repeats of one sequence | Container CPU; excludes I/O, network, generator | none | Measurement, not device-representative |
| S-10 | Cluster-betting calibrator (α/11, λ = 0.5); Hoeffding cluster bound; paired Wald; influence-function variance | Phase 4 Steps 4.4, 4.4-R, 4.5-T | as reported | IID clusters | as reported | **REPORTED ONLY — code unrecovered** |
| — | **Fixed-sequence testing** | — | — | — | — | **Not found** in any accessible code |
| — | **Sequential / graphical testing** (Holm, Hochberg, graphical) | — | — | — | — | **Not found** |
| — | **Pareto-constrained policy selection** | — | — | — | — | **Not found** in code. v2.2 doc gives a descriptive "no strict dominance" remark only. M1c "Pareto protocol" doc located, not read |
| — | **Learn Then Test** (named) | — | — | — | — | **Not found**; see S-03/S-04 for structural similarity |

[I] Under the task's instruction not to classify a method as LTT merely because it uses a risk threshold: S-03 and S-04 go beyond a threshold. They test every configuration in a pre-fixed finite grid with exact tail bounds under a Bonferroni family and keep the passing set. That is the procedural shape of LTT-Bonferroni. Whether they *are* LTT still depends on two things that have not been checked:
- a formal p-value statement;
- that the grid and family were truly fixed before calibration.

---

## 5. Summary of Tasks C–E (details in the readiness file)

- **Adequacy.** All 15 quantities are tabulated for 4 repository experiments, 4 recovered M1d-Q experiments and 3 reported Phase 4 experiments. Fields 9–10 (protective opportunities and omissions) are **MISSING in every experiment**. Field 11 (independent reference) is absent or researcher-constructed everywhere.
- **Degeneracy.** The Layer 3 output follows directly from the executable catalogue:
  - four CAUTION rules, all `Delay`;
  - the SAFE rule `R-SAFE-001` deferred;
  - no `Go`-under-CAUTION rule (GAP-03);
  - no rule produces DepartureTime or Duration.
  The 48 empty outputs are 32 SAFE + 16 CAUTION; the census contains no UNSAFE episodes [V]. This is an implementation limitation.
- **Classification.** 17 candidate findings were classified (CL-01…CL-17). None is a genuine reproducible mechanism limitation. The nearest candidates are:
  - CL-15, conservative cluster-valid inference that never rejects (reported only);
  - CL-16, literature-identified calibration overhead (not implemented).

---

## 6. Discrepancies found in this task

| ID | Discrepancy | Evidence |
|---|---|---|
| X-T01-1 | The RM1 register's "≈69.44 % vs 79.45 %" B2-Q/B2 figure comes from the **Step 4.4 1,200-cluster** pilot. QualiTact Phase 5 quotes the same figures. A **different** Stage B 200-cluster pilot gives 69.937 % vs 80.312 %. Two pilots, both unrecovered | TR-17, TR-18 |
| X-T01-2 | SGR iteration count: v1.6 code uses ⌊log₂ m⌋, A10 doc and v1.4 doc use ⌈log₂ m⌉ | TR-25 |
| X-T01-3 | v1.0 reports a 5 % "pass" for the uncertainty policy, but that certificate is on violations per *all* decisions. The same JSON gives conditional risk 20/360 = 5.56 %. Corrected from v1.1 onward, but the v1.0 report was not annotated | TR-09 |
| X-T01-4 | RM1-T00 described the Layer 3 census as "244 Delay, 48 empty". This task finds that the census covers SAFE and CAUTION only (no UNSAFE), and the 48 = 32 SAFE + 16 CAUTION | TR-06 |
| X-T01-5 | Phase 4 reports describe B4 as "NOT SGR". A18.3 Pass 5 describes B4 as "source-faithful SGR adaptation". QualiTact describes B4 as a "calibrated selective rejector". Three meanings of one ID | shared-state proposal §4 |
| X-T01-6 | B5 means "acquisition" (QualiTact, Phase 4) and "uncertainty-aware contextual mask" (A18.3) | shared-state proposal §4 |
| X-T01-7 | v1.8 bundle contains the v1.7 report rather than its own; the v1.8 report exists as a separate Drive markdown file `1hYjmDC9XmvWrQqss0okOnse0HbIgUZNJ` | bundle listing [V] |

No contradiction was silently resolved. Each is recorded for decision.

---

## 7. Recommendations (not executed)

### 7.1 Independently reproduce (existing code is available)

| Priority | Experiment | Why | What reproduction must check |
|---|---|---|---|
| 1 | **M1DQ-E v1.9 + v2.0** (cluster-level calibration, empty set, power) | Most mature dependence-aware design; its negative result is mechanistically explained | Re-run in a pinned environment; confirm `selected_margins = null` and the 8.02 % zero-event bound; confirm the 40-test family was fixed in advance |
| 2 | **M1DQ-E v1.6** (literal SGR vs finite-grid CP) | Only executable published selective-risk baseline | Check `literal_sgr` against Geifman & El-Yaniv (2017) Algorithm 1, including the k = ⌊⌋ / ⌈⌉ rule; re-run; compare SGR vs grid at the E2 operating point |
| 3 | **M1DQ-E v1.3** (finite-grid Bonferroni-CP) | Closest existing analogue of LTT-Bonferroni | Formal comparison with the LTT procedure (p-values, FWER, grid fixity) before calling it LTT |
| 4 | **J1::EXP-15 (A18.2)** | Only repository experiment with action-type variation | Already hash-verified; reproduce I_CF = 227 and the 89-cluster dependence from the run script |
| 5 | **J1::EXP-12 Layer 3 census** | Confirms the degeneracy cause | Reproduce the state × output crosstab; no catalogue change |

### 7.2 Require a new experimental specification (cannot be reproduced or does not exist)

| Need | Reason |
|---|---|
| **B2 vs B2-Q (Phase 4) comparison** | Code unrecovered. If the ZIPs are not found, re-implementation is a new experiment with a new ID (`RM1::E-...`), not a recovery |
| **Commission + omission evaluation (RM1 D3, CP05)** | No experiment defines protection-required opportunities, effective protective offers or omissions |
| **Any LQ02-D comparator (LTT, CRC non-monotonic, recommendation reliability, AC-RAC, CDT)** | None is implemented. Each needs its own loss, label and exchangeability or IID contract before it can be compared |
| **Computational-overhead claims (CP07, CP10)** | No device or offline-versus-online cost measurement exists. v1.9 container timing is not sufficient |
| **Independent suitability reference (R2)** | A18.3 design exists but has zero labels. Without it, "unnecessary restriction" (CL-17) cannot be evaluated |
| **Power-adequate calibration for any certification claim** | v2.0 shows at least 131 independent zero-event sessions for a 40-test family at 5 %. Any new study must size calibration before running |

### 7.3 Immediate non-experimental actions

1. **Ask ChatGPT and check your own downloads for the Phase 4 and A10 ZIPs.** Exact file names are in the unrecovered-assets file.
2. **Approve an output location** (e.g. `research/rm1/`) so recovered bundles and these deliverables can be committed with hashes.
3. **Approve the namespace scheme** before any further experiment uses B2, B4, B5 or G.

---

## 8. Constraint compliance

| Constraint | Status |
|---|---|
| Historical experiments preserved | yes |
| No new mechanism or comparator implemented | none |
| No thresholds or labels changed | none |
| `CLAUDE.md` and historical docs untouched | yes |
| No experiments re-run | yes (recovered code was read, not executed) |
| No push, commit or branch change | yes |
| No novelty claimed | yes |
| Contradictions recorded, not resolved | yes (§6) |
| Deliverables written outside the repository | yes, to the agent output folder |

Read-only checks run against the repository were:
- recounts of saved CSVs;
- `git grep`;
- file listings.
