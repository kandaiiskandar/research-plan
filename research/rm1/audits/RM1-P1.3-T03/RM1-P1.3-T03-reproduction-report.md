# RM1-P1.3-T03 — Controlled Reproduction and Statistical Feasibility Audit

| Field | Value |
|---|---|
| Task | RM1-P1.3-T03 |
| Date | 2026-12-06 |
| Executor | Claude (computational execution and technical verification) |
| Source checkpoint | `j1/manuscript-v2-evidence-review` @ `602040704ff11bd0f9a87602e71bd455ce800087` |
| Inputs | `research/rm1/evidence/m1dq/m1dq-risk-coverage-deadline-v1.9.zip` (`40aa04434f8a9f5074444ff2d9c931993fdf42b854f310aca9b7a96d68ecfa33`) · `…/m1dq-risk-target-power-baseline-v2.0.zip` (`173a0e32a665d8fe9927092e6e09814b4b0d57c9e09efde4bc35616553019af5`) — both **match the committed manifest** |
| Executed | v1.8 tests (16), v1.9 tests (14), `evaluate_v19.py` (×2), v2.0 tests (6), `power_and_baseline_v20.py` |
| Source modified | **none** |
| Scientific approval | none; RM1 **not** achieved |

**Companion files**

| File | Contents |
|---|---|
| `RM1-P1.3-T03-environment-manifest.json` | environment, commands, seeds, deviations |
| `RM1-P1.3-T03-execution-log.txt` | full stdout/stderr and harness log |
| `RM1-P1.3-T03-result-comparison.csv` | 2,678 field-level comparisons |
| `RM1-P1.3-T03-certification-failure-analysis.csv` | 40 calibration candidates + 8 verification rows |
| `RM1-P1.3-T03-statistical-audit.md` | static audit (Task B) and feasibility checks (Task D) |
| `RM1-P1.3-T03-ltt-alignment.md` | Task F |
| `results/` | reproduced outputs, logs, independent checks, harness scripts |
| `SHA256SUMS.txt` | hashes of all of the above |

---

## 1. Summary

1. **Both experiments reproduce exactly.**
   - v1.9: 901 of 901 scientific fields are identical to the historical `results_v19.json`. The 17 differing fields are timing, RSS and platform values.
   - v2.0: 421 of 421 fields are identical to the historical `results_v20.json`.
   - All original tests pass: 16 + 14 + 6.
   - A second v1.9 run without `PYTHONHASHSEED` was identical to the first (905 exact fields, 13 timing fields differ).
2. **The empty certified set in v1.9 is reproduced.** All 40 calibration candidates fail, and no policy is selected in either environment.
3. **Every one of the 40 failures is classified E1 (sample-size infeasibility).**
   - Eligible calibration sequences per candidate are n = 22–80.
   - At α = 0.05/40 = 0.00125, even zero violations give an upper bound of at least 8.016 %, above the 5 % target.
   - Certification needs n ≥ 131.
   - Independently, every candidate observed at least one violating sequence (k = 1–12). 27 of 40 also have an observed sequence risk above 5 %. For the other 13, the observed risk is at or below 5 % and the failure is attributable to n and α alone.
4. **The v2.0 feasibility mathematics is correct**, checked by an independent method:
   - U(80, 0.00125) = **8.01619 %**;
   - minimum n = **131** (U(130) = 5.012 %, U(131) = 4.975 %);
   - all 60 power cells agree to 1.3 × 10⁻¹⁴.
5. **No implementation or statistical defect (E4) was found** in the v1.9 calibration path. Three design observations affect interpretation (§6).
6. **LTT.** The calibration is structurally a Bonferroni-corrected, exact-binomial, LTT-type procedure on a conditional sequence risk. It is not yet verifiable as source-faithful LTT.

---

## 2. Environment (Task A)

| | Original (from `results_v19.json`) | Reproduction |
|---|---|---|
| OS / platform | `Linux-6.18.57-x86_64-with-glibc2.41` | `Linux-6.18.44-…-x86_64-with-glibc2.39` (Ubuntu 24.04.5) |
| Architecture | x86_64 | x86_64 (Intel Xeon 2.1 GHz, 2 vCPU, 7.8 GiB) |
| Python | 3.13.5 | 3.13.18 (isolated venv) |
| numpy / scipy / jsonschema | **not recorded** | 2.5.5 / 1.18.1 / 4.26.0 (reconstructed, unpinned) |

**Where it ran.** An isolated workspace outside the repository (`/home/claude/t03`).
- Archives were transferred from the repository and re-verified by hash.
- Each archive was extracted to `src_*` and left untouched.
- Copies were placed in `run_*` without the historical result file, so the original code writes its output there.

The Cowork VM on your Mac (aarch64, Python 3.10) was *not* used. The cloud workspace matches the original architecture and Python minor version.

**Commands** — the original commands from the bundle reports, plus `PYTHONHASHSEED=0` (deviation D2):

```
OPENBLAS_NUM_THREADS=1 python -m unittest -q test_v18.py        # run_v19 (deviation D6: extra)
OPENBLAS_NUM_THREADS=1 python -m unittest -q test_v19.py        # run_v19
OPENBLAS_NUM_THREADS=1 python evaluate_v19.py                   # run_v19      21.5 s, peak RSS 131 MiB
OPENBLAS_NUM_THREADS=1 python -m unittest -q test_v20.py        # run_v20
OPENBLAS_NUM_THREADS=1 python power_and_baseline_v20.py         # run_v20      1.9 s
```

**Seeds.**
- Generator master seed 71027, with SHA-256-keyed `default_rng` streams per (seed, split, episode, stream, index).
- Split keys: train / calibration / selection / evaluation.
- Bootstrap seed 117.

**Deviations from the original procedure (all non-scientific):**

| ID | Deviation |
|---|---|
| D1 | First harness attempt failed (`/usr/bin/time` absent, exit 127) before any Python ran; replaced by a Python timing wrapper |
| D2 | `PYTHONHASHSEED=0` added; shown to be immaterial |
| D3 | Separate run directories |
| D4 | Dependency versions reconstructed |
| D5 | `build_report.py`, named in the v1.9 report, is not in the bundle, so the historical report-building step could not be run |
| D6 | `test_v18.py` also executed, because v1.9 depends on v1.8 |

No compatibility issue required a code change.

---

## 3. Static audit (Task B)

Full answers to the 15 questions are in `statistical-audit.md` §1. The key points:

- **Data.** Fully synthetic; deterministic keyed RNG.
- **Partitions.** Four disjoint splits keyed by name:
  - train: 80 episodes;
  - calibration: 80 sequences;
  - verification: 100 sequences;
  - test: 45 sequences.
- **Sampling unit.** The 8-decision sequence. Dependence within a sequence comes only through token state, and there is none for the `none` method.
- **Statistics.**
  - Exact one-sided Clopper–Pearson bound on P(unsafe sequence | eligible sequence).
  - Bonferroni over 40 candidates.
  - Highest-coverage selection among passing candidates.
  - Zero admissions ⇒ bound 1. An empty set ⇒ `None` with an explicit non-certificate status.
- **No leakage found.** This is enforced by assertions and tests (`oracle` is absent from `public_input`; calibration reads only calibration sequences).
- **Candidate family fixed before calibration?** Yes, by code: module constants plus a base margin fitted on the disjoint train split. That the constants were chosen in advance cannot be verified, because no pre-registration is available.

---

## 4. Reproduction of v1.9 (Task C)

### 4.1 Comparison against the historical results

| Comparison | Exact | Within 1e-12 | Machine-dependent (expected) | Mismatch | Missing |
|---|---:|---:|---:|---:|---:|
| historical vs reproduced | **901** | 0 | 17 | **0** | 0 |
| reproduced vs rerun (no `PYTHONHASHSEED`) | 905 | 0 | 13 | 0 | 0 |

The machine-dependent fields are `runtime_profile.*` (policy-timing milliseconds, RSS, platform, Python version) and `elapsed_seconds`.

**Not reproducible as historical values:** the timing and RSS measurements. They are machine properties, not scientific quantities.

### 4.2 Calibration quantities (reproduced = historical)

| Quantity | Value |
|---|---|
| Calibration sequences | 80 per environment |
| Decisions per sequence | 8 |
| Candidate configurations | 40 (2 environments × 4 methods × 5 offsets) |
| Eligible sequences per candidate | 22–80 (30 candidates < 80; 10 = 80) |
| Violating sequences per candidate | 1–12 |
| Admitted decisions per candidate | 24–384 |
| Exact upper bounds (α = 0.00125) | 11.4 %–40.8 % (smallest: E2 `proximity` +0.16, k = 1 of n = 75) |
| Selected margins | **`None` for all 4 methods in both environments** |
| Certified configuration set | **empty** (0 of 40) |
| Verification of selected policies | not executed (nothing selected). Status recorded as "NO ELIGIBLE CALIBRATION CANDIDATE" — not a 0 % risk certificate |

Every candidate's code bound matches the independent recomputation (max |Δ| 7.8 × 10⁻¹⁶). Per-candidate rows are in the certification-failure CSV.

---

## 5. Reproduction of v2.0 (Task D)

- The script reads the **archived** `results_v19.json`, byte-identical in both bundles and to the reproduced output except for timing fields. The 8 archived baseline rows are reproduced exactly.
- Output: 421 of 421 fields identical. The `test_roundtrip` output is also identical.

**Independent checks** (`statistical-audit.md` §2, without scipy):

| Check | Result |
|---|---|
| U(80, 0.00125) | 0.0801619403900326 = **8.0162 %** ✓ |
| Minimum n (k = 0) | **131** ✓ (ln δ / ln 0.95 = 130.32; boundary U(130) = 5.012 % fails, U(131) = 4.975 % passes) |
| Minimum n by family 0.05 / 0.025 / 0.00625 / 0.00125 | 59 / 72 / 99 / 131 ✓ |
| Power: k_max and pass probability, 60 cells | 60/60 k_max identical; max \|Δ\| 1.3 × 10⁻¹⁴ ✓ |
| Same estimand and eligibility as v1.9? | Same unit, estimand and families. **But** v2.0's "n = 80" is a best case: v1.9 candidates had n = 22–80 eligible sequences. v2.0's recommended *decision-level* primary estimand is **not** covered by its sequence-level power numbers (it acknowledges this) |

---

## 6. Certification failure decomposition (Task E)

| Class | Calibration candidates | Verification rows |
|---|---:|---:|
| **E1 — sample-size infeasibility** | **40 / 40** | 8 / 8 (inherited: nothing to verify) |
| E2 — observed-risk failure (certification possible at n, but data insufficient) | 0 as primary class. Every candidate also has k ≥ 1, and 27 have observed sequence risk > 5 % | — |
| E3 — no eligible admissions | 0 (n ≥ 22 everywhere) | — |
| E4 — implementation or statistical defect | 0 found | — |
| E5 — unresolved | 0 | — |

**What drives the failure** (all four contribute; the first is sufficient on its own):

1. **Insufficient independent calibration observations** — binding. n ≤ 80 is below 131.
2. **Multiplicity correction** — the 40-way Bonferroni family raises the requirement from 59 sequences (single test) to 131. With 2 tests, n = 80 would allow certification with zero violations (U = 4.51 %). No alternative family was run.
3. **Candidate policy risk** — every candidate had at least one violating sequence. At larger offsets risk falls, but n falls with it (eligible sequences drop to 22–49), which pushes the zero-event bound up to 12.8–26.2 %.
4. **Estimand choice** — the certified quantity is *sequence-level*: any violation in up to 8 decisions.
   - Its observed values (1.3 %–15.0 %) are several times the decision-level rates (0.5 %–8.3 %) for the same candidates.
   - The base margin was tuned on *decision-level* training risk with a 50 ms deadline. Certification then used *sequence-level* risk with a 15 ms deadline (design observation O-1).

Failure to certify is **not** evidence that any candidate's true risk exceeds 5 %.

---

## 7. LTT alignment (Task F)

The v1.9 calibration has every structural element of LTT with Bonferroni FWER control:
- a fixed finite family;
- per-candidate risk hypotheses;
- exact binomial tests, verified equivalent to the CP-bound rule for all 40 candidates;
- FWER control;
- selection among certified candidates.

The differences are:
- a conditional (ratio) risk with a random n;
- bounds rather than explicit p-values;
- a family that spans 8 selection problems;
- unverifiable pre-specification.

It is **not** labelled source-faithful LTT. Details: `ltt-alignment.md`.

---

## 8. Scientific interpretation (Task G)

| Category | Supported conclusion |
|---|---|
| **Reproduced historical results** | v1.9 calibration outcomes (all 40 candidates, empty certified set, verification fallback) and v2.0 power/sample-size outputs are reproduced exactly from the preserved code in a reconstructed environment |
| **Mathematical feasibility limitation** | With ≤ 80 eligible sequences and α = 0.05/40, certifying a 5 % sequence-risk target is impossible for *any* outcome. This is a property of the exact binomial bound, n and α, not of the admission policies |
| **Implementation limitations** | None affecting the certification outcome. Non-scientific gaps: undocumented dependency versions; missing `build_report.py`; timing values are container-specific |
| **Experimental design limitations** | Calibration n fixed at 80 while the design needs ≥ 131 eligible sequences. A Bonferroni family wider than the per-problem selection. Base margin tuned on a different estimand and deadline. Eligibility shrinks as margins tighten. Synthetic reference labels |
| **Unverified statistical assumptions** | IID sequences hold only by generator construction. Pre-specification of the candidate family is not evidenced. LTT validity for conditional risk with random n is not formally shown. Labels are not externally validated |
| **Potential computational limitations needing further investigation** | (a) The coupling between margin strictness and eligible sample size, which makes stricter candidates harder to certify. (b) How the family definition and multiplicity procedure change the minimum n. Both are candidates only. Neither is shown to be a limitation of any calibration *mechanism*, because v1.9 was never given enough data to succeed |

**Is there a justified basis for comparing against stronger statistical calibration mechanisms?**

*Partly.* The reproduction establishes a verified, exactly reproducible baseline and a precise, mathematically explained failure mode. But v1.9 failed for sample-size reasons that would defeat any valid procedure with this family, so a direct comparison on the v1.9 configuration would be uninformative.

A meaningful comparison needs a separately approved specification that, at minimum:
1. sets the calibration sample size from the feasibility bound (≥ 131 eligible sequences for a 40-test Bonferroni family, or the corresponding value for the family chosen);
2. defines the multiplicity family per selection problem *before* the data are seen;
3. states the estimand (sequence versus decision level) and its dependence handling;
4. keeps the v1.9 candidate family as the reference arm.

**RM1 is not achieved.** Nothing here establishes a mechanism-level computational limitation.

---

## 9. Remaining uncertainties

1. **Original dependency versions are unknown.** Exact agreement suggests no version-sensitive behaviour on this code path, but this is not a proof of environment equivalence.
2. **The historical report generator (`build_report.py`) is absent.** The v1.9 Markdown report's prose is not regenerated and was not re-verified line by line in this task.
3. **Pre-registration of `OFFSETS` / `METHODS` / family size cannot be verified.**
4. **The formal LTT validity argument for conditional risk with random n is not written.**
5. **Only the approved v1.9 and v2.0 paths were run.** The earlier versions they import (v0.7–v1.8 modules) were exercised only as dependencies.

## 10. Repository state

- No file in the repository was modified.
- The only new files are under `research/rm1/audits/RM1-P1.3-T03/`.
- Registries and `STATE.md` are unchanged.
- No commit, push or branch change.
- The index holds **30 staged files**: the 24 from before T02, plus the 6 `Claude outputs/RM1-P1.3-T01-*` copies, which were already staged when T03 started. All 30 are preserved unchanged.
