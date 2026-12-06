# RM1-P1.3-T05 — SGR Source Fidelity and Selective-Risk Baseline Verification: Reproduction Report

**Task:** RM1-P1.3-T05 · **Date:** 2026-12-06 · **Executor:** Claude (cloud workspace) · **Status:** deliverables produced; awaiting ChatGPT scientific review and separate researcher approval. **Not committed.**
**Checkpoint:** branch `j1/manuscript-v2-evidence-review`, commit `171da75dd1cbb8ae4c65ddded8dbcbdf149d2456`. RM1 — Computational Limitation Established: **NOT ACHIEVED**.

## 0. Summary

1. **Source.** The original publication was obtained: arXiv:1705.08500v2, SHA-256 `91899dfc…2022b`, with Algorithm 1 checked on the rendered p. 4. **No blocker.** The NeurIPS proceedings host was refused from the workspace and was read only through a summarising fetch, which agrees on Algorithm 1. Its exact wording is unverified.
2. **Reproduction.**
   - v1.6 was re-executed unmodified: **693 of 694 JSON leaves are identical**; the only difference is `elapsed_seconds`.
   - A rerun without `PYTHONHASHSEED` is identical, and stdout equals `run.log` on all 4 lines.
   - The 14 original tests pass before and after the run.
   - The default entry point *is* the reported experiment here (sizes hard-coded in `compare()`). This was checked rather than assumed.
3. **Source fidelity.** `literal_sgr` follows Algorithm 1's structure: sort, interval, order-statistic θ, B* at δ/k, strict test, update direction, final iterate. It deviates in **two lines**:
   - **line 4:** ⌊log₂ m⌋ = 9, where the paper specifies ⌈log₂ m⌉ = 10;
   - **line 5:** a ⌊·⌋ midpoint, where the paper uses ⌈·⌉.

   It also adds non-admitted episodes to the index space at κ = −1e100. Its documentation misattributes ⌊log₂ m⌋ to the paper. **It is not source-faithful at line level.**
4. **Historical discrepancies.**
   - **C1:** v1.4's search direction is reversed; v1.5 corrected it and v1.6 preserves the correction. The evidence is v1.4's own saved trace.
   - **C2:** the published convention is ⌈log₂ m⌉. In all versions δ/k covers every executed test; v1.6's floor convention reduces search resolution (511 of 650 indices reachable).
   - **C3:** v1.4 and v1.5 return the highest-coverage passing candidate; v1.6 returns the final iterate. Under Theorem 3.2's uniform statement, both preserve validity.
5. **Guarantee.**
   - Individual fixed-θ tests are valid.
   - The adaptive, order-statistic threshold search is not covered by the fixed-policy argument.
   - Theorem 3.2's published proof sketch treats g_i as fixed. **This requires mathematical clarification.** T05 neither establishes nor refutes the theorem.
   - The adapted implementation's guarantee is **unresolved**.
   - Verification is valid within v1.6, but its episodes were **confirmed reused** as verification in v1.3–v1.5.
6. **Outcomes.**
   - **M1c:** none in either mode. This is insufficient evidence: no threshold passes, even when every threshold is enumerated.
   - **E2 always-acquire:** returns "all base-admitted" (448 / 6, U 3.87%), and verification passes (580 / 15, 4.485%).
   - **E2 no-acquire:** returns nothing, a **search-procedure limitation**. The first test fails (U 5.30%), and bisection never revisits the 80 lower-threshold passing candidates (coverage up to 0.58).
7. **Baseline classification:** **E**, requiring correction before adoption, with an unresolved guarantee (D characteristics). The finite-grid comparison is reported descriptively; neither method has an established guarantee here.
8. **No scientific claim is approved. RM1 is not established. T06 has not been started.**

## 1. Inputs

| Item | SHA-256 | Manifest match |
|---|---|---|
| `m1dq-sgr-budget-shift-v1.6.zip` (executed) | `100b16143d8923ca6b26779817c6059db094c08ce7cb348246bc1174f37d5928` | yes |
| `m1dq-sensor-consistent-sgr-v1.4.zip` (static only) | `e3425e2e64bc1ec438860b30f9a9146db4d516d37de5b542759d43b2cf26204b` | yes |
| `m1dq-model-transfer-risk-control-v1.5.zip` (static only) | `83ebfcd7e907fc6aae133cbca9aafd45ae37ba950e96ebf3a74b6c0e1f6d233c` | yes |
| Geifman & El-Yaniv, arXiv:1705.08500v2 | `91899dfcbc41553f571f7a491839733e4d16f81d82e9274278e8f06ffc42022b` | external, not in the repository (copyright); fetched from arxiv.org |

Existing literature notes: none for this paper in `notes/`, and no PDF in `papers/`. Drive (read-only search) holds project reports about SGR, but not the paper itself. Per-member hashes for all three bundles are in the environment manifest; all members were unchanged after all runs.

## 2. Controlled reproduction (Task A)

The environment is the T03/T04 venv: Python 3.13.18, numpy 2.5.5, scipy 1.18.1; Ubuntu 24.04.5 x86_64; `OPENBLAS_NUM_THREADS=1`. The original environment is unknown (not recorded in the bundle).

**Configuration** (from `compare()`, `results_v16.json` and the report):

| Parameter | Value |
|---|---|
| Seed | 71027 (`v10`; `v16.SEED` is the same) |
| Episodes per environment | train 180 / calibration 650 / verification 850 / test 320 / shift 4 × 240 |
| Risk target | 0.05 |
| δ | 0.05/4 per configuration |
| SGR per-test level | δ/9 |
| Grid | 32 quantiles at δ/32 |
| Verification | 0.05/4 |
| Margins (from `train`) | M1c 0.05, E2 −0.10 |

| # | Command | Exit | Result |
|---|---|---|---|
| 01 | `python -m unittest test_v16 -v` (pristine copy) | 0 | 14 / 14 OK |
| 02 | `python evaluate_v16.py` | 0 | 33.2 s; stdout equals `run.log` |
| 03 | `python -m unittest test_v16 -v` (after run) | 0 | 14 / 14 OK |
| 04 | as 02, `PYTHONHASHSEED` unset, separate copy | 0 | identical to 02 except elapsed time |
| 05 | supplementary harness (§4) | 0 | traces identical to saved; sources unchanged |

**Deviations:**
- **D1** — T03 timing wrapper.
- **D2** — the historical results file was renamed in the run copies.
- **D3** — the supplementary harness.
- **D4** — the NeurIPS proceedings were unreachable from the shell, so their wording was cross-checked only through a summarising fetch.
- **D5** — the source PDF is not stored in the repository.

## 3. Field-by-field comparison

`RM1-P1.3-T05-result-comparison.csv` has 1,392 rows.

| Comparison | EXACT | Tolerance | Machine-dependent | Missing | Unexplained |
|---|---|---|---|---|---|
| `results_v16.json`: historical vs reproduction | 693 | 0 | 1 (`elapsed_seconds` 28.40 → 32.42 s) | 0 | 0 |
| reproduction vs rerun without `PYTHONHASHSEED` | 693 | 0 | 1 | 0 | 0 |
| `run.log` vs stdout | 4 lines | — | — | 0 | 0 |

## 4. Search traces (Task E)

- **v1.6:** `results_v16.json` saves each SGR iteration (`visited`), so its 36 trace rows are **recovered historical outputs**.
  - The search interval (z_min, z_max before each step) is **reconstructed** by replaying the saved indices and pass flags through the v1.6 update rule, and labelled as such. The replay matches the floor-midpoint rule at every step.
  - Bounds were recomputed independently.
- **v1.4 / v1.5:** their 78 trace rows come from their own saved results files, read **statically** and never re-executed.
- **Newly instrumented** (`results/instrumented/`): `harness/sgr_harness.py` calls the unmodified v1.6 functions to produce:
  - n and k for **every** distinct threshold (1,410), as a diagnostic only, with nothing certified from it;
  - the 32 grid candidates per configuration;
  - verification counts at each visited threshold;
  - per-configuration block and tie counts;
  - a re-executed SGR trace (identical to the saved trace).

## 5. Companion documents

| Topic | Document |
|---|---|
| Line-by-line correspondence with Algorithm 1 | `RM1-P1.3-T05-sgr-source-correspondence.md` |
| Historical discrepancies C1–C4 | `RM1-P1.3-T05-historical-discrepancy-audit.md` |
| Statistical validity layers, overlap, outcomes (Tasks D, F) | `RM1-P1.3-T05-statistical-audit.md` |
| Search trace (Task E) | `RM1-P1.3-T05-search-trace.csv` (114 rows: v1.6 historical with reconstructed interval; v1.4 and v1.5 static) |
| SGR vs finite grid (Task G) | `RM1-P1.3-T05-baseline-comparison.md` |
| Classification and reuse (Task H) | `RM1-P1.3-T05-baseline-readiness.md` |

## 6. Remaining uncertainties

- U1: the exact NeurIPS camera-ready wording, including the footnote on infeasible inputs (summary only).
- U2: the rigorous validity of Theorem 3.2 for data-dependent order-statistic thresholds; the literature was not searched.
- U3: whether v1.6's design was shaped by earlier versions' results on the same verification episodes.
- U4: how general the non-monotone-bound search miss is (one synthetic configuration).
- U5: the authors' own source code was not compared.

## 7. Constraints honoured

- **Executed:** only v1.6 and its original tests. v1.4 and v1.5 were read statically.
- **Not changed:** no source, threshold, dataset or candidate family; no SGR correction; no alternative algorithm; no new comparative experiment.
- **Not started or touched:** T06, the RM1 registers, `STATE.md`, Google Drive (read-only search only).
- **Repository:** the 30 staged files are preserved. No commit, no push, no branch change.
