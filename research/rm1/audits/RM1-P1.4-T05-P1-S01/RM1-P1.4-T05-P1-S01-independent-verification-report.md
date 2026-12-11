# RM1-P1.4-T05-P1-S01 — Independent Technical and Mathematical Verification Report

Date: 7 December 2026. Verifier: Claude. Subject: ChatGPT package `RM1-P1-S01-verification-record.zip`.

**Status: RM1 NOT ACHIEVED · T06 NOT STARTED · nothing committed or pushed · no register or approval field changed.**

Evidence labels: SOURCE / RUN / CALC / REPORTED / INTERPRETATION / UNRESOLVED.

## 1. Repository state

| | Initial (before S01) | Final (after placing this folder) |
|---|---|---|
| Branch | `j1/manuscript-v2-evidence-review` | unchanged |
| HEAD | `ecd00c3dcdc85ec4bdbb0ca6cee16303117f9b4e` | unchanged |
| Staged (`A `) | 30 unrelated files | the same 30, verified against the baseline list |
| Untracked | 6 PDF/Markdown files from the earlier conversion (3 PDFs in `papers/sources/`, 3 Markdown files in `papers/sources/markdown/`) | the same 6, plus `research/rm1/audits/RM1-P1.4-T05-P1-S01/` |

No branch switch, reset, clean or commit was made, and no historical artefact was touched.

## 2. Where the work ran

All computation ran in Claude's cloud workspace, not on your computer. That is where the package upload and the source PDF copies were.

| Run | Environment |
|---|---|
| Package rerun | Python 3.13.18, NumPy 2.5.5, SciPy 1.18.1 (T03 venv) |
| Claude's independent scripts | Claude Science compute service: Python 3.13.18, NumPy 2.5.3, SciPy 1.18.1, mpmath 1.4.1 |

The package itself reports Python 3.13.5, NumPy 2.3.5 and SciPy 1.17.0. Details are in `environment-manifest.json`.

The repository was read, and this folder written, through the linked computer's shell (read-only Git commands plus file placement).

## 3. Task A — Package integrity (RUN)

- **ZIP.** SHA-256 `60ca2aab9f7759cb2aeec0de78c22a18b5f6cae60923205b29ea0641c507ce96`, 130,164 bytes, 9 files under `P1-S01/`.
- **Manifest.** `sha256sum -c SHA256SUMS.txt` gives 8/8 OK. The only unlisted file is the manifest itself, which is excluded by design.
- **Scripts inspected before execution.** `verify.py` uses only `itertools`, `math`, `json`, `fractions`, `numpy` and `scipy`, plus the standard library. It reads nothing beyond PDFs in its parent folder (for hashing) and writes only `results.json`. `verify_mapping.py` reads `mapping_snapshot.json` and writes `mapping_results.json`. Neither script uses the network or a shell.
- **Rerun.** Both scripts were run on a *copy*, using the documented commands, and exited 0 with empty stderr.
  - `results.json`: of 152,962 leaves, 152,953 are identical. 4 are environment fields. 3 floats differ in the last digit (relative difference ≤ 1e-12). 2 source-hash entries are absent because the PDFs were not beside the copy.
  - `mapping_results.json`: byte-identical.
- **Source PDFs.** The hashes recorded in the package equal the hashes of the repository PDFs (CIC `ec1e740d…`, LEC `e5a25777…`).
- **Preservation.** The original package is preserved unmodified in `chatgpt-original/`.

## 4. VP01–VP12 outcomes

Every row of `RM1-P1.4-T05-P1-S01-result-comparison.csv` is **AGREE** (61/61). There were no numerical disagreements and no mathematical errors in the package.

| VP | Claude method (independent of `verify.py`) | Outcome |
|---|---|---|
| VP01 | Exact `Fraction` lower tails; one-sided CP by 60-digit bisection of the regularised incomplete beta; SciPy cross-check | 7 cases agree. p ≤ α ⇔ U ≤ ε on a 22,500-case grid with 0 disagreements, and 0 in 199 near-boundary cases at 60 digits. m = 0 gives p = 1 by convention (non-certifying). |
| VP02 | Binary search over m, exact integers | All 24 minima agree. Each minimum qualifies and each predecessor fails. |
| VP03 | 60-digit sums with exact integer boundaries | All 18 agree. N = 100 is **exactly zero** (the first feasible m is 131). N = 200, q = .25 is a **tiny positive** 5.6888e-34. N = 2000, q = 1 is **positive**, with 1 − power = 1.1e-19, so it displays as 1. These are fixed-candidate values, not family-selection power. |
| VP04 | Exact `Fraction` procedures | T02 (p_B = .018): Bonferroni A; Holm A; FST ABCDEF → A, B; ABDECF → A, B, D, E. T04 (p_B = .009): Holm → A, B, D; all else the same. The two examples are kept separate. T02 does not itself state Holm. The graph example (A, B, C) is hand-recorded in the package and was computed by Claude. |
| VP05 | Exact `Fraction` plus 60-digit CP | P1 passes and P2 fails, so FST stops and returns P1. Bonferroni (.05/3) certifies only P3 and selects it. P3 passes individually but FST never tests it. |
| VP06 | Forward exact-integer boundary for all 6 configs, n ≤ 500 | 3,000 values match the package's incremental and complete columns, with 0 violations of c(n) ≤ c(n+1) ≤ c(n)+1. This is a finite check of a proved recurrence. |
| VP07/08 | Exact-CDF oracle (no boundary table) and Claude-written scan, block and right-first envelope, on the package's recorded instances | Counts: 1,279 = 1,024 + 250 + 5; 527 selected / 752 NULL / 166 pass–fail–pass. 0 mismatches for oracle, scan, block or envelope. 0 nesting violations. 1,069 instances have n = 0. 251 have duplicate (n, k). 13 have a duplicate at the selected index, and the rightmost index was chosen in all 13. The envelope pruned 2,787 multi-candidate intervals. No runtime measured. |
| VP09 | Brute-force corner sums and direct routing on the package inputs; plus 4,000 pairs on Claude's own tied and empty inputs | 7,200 and 4,000 pairs, 0 mismatches. Code inspection confirms genuine 2D prefix arrays: histogram, `cumsum` on both axes, +1 offset, and λ = −1 empty. 103 pairs have an empty region. |
| VP10/11 | `lec_counterexamples.py` (written from the paper) | Identical rationals: 1/6, 1/6, 1, 2/15; and 16807/100000, 50421/1000000, 3/10, 16807/1000000. See the LEC audit. |
| VP12 | Claude's own Drive readback and regex extraction | T02: MF 18, MA 12, MR 16, SV 10, no duplicates. T03: 57 → 25 EDR. T04: 76 → 30 CBL. Missing, unknown and duplicate are all 0. Both mappings are identical to the package snapshot. **This shows identifier completeness only, not semantic preservation.** |

## 5. LEC disposition (Task E — highest priority)

The full audit is in `…-lec-mathematical-audit.md`.

- **Theorem 3.1 (supplied arXiv v3).** An exact counterexample is **confirmed**, both exchangeable (conditional risk 1 vs α = 1/5) and IID (3/10). It holds under both the Algorithm 2 and Eq. (7) readings. The proof gap is at Appendix A.1 Eq. (17): λ̂ is computed from calibration only, so the W_i(λ̂) are not exchangeable. In E2, LHS = 2/15 but RHS = −1/180. A general family violates the bound for all 1/α ≤ n < 2/α.
- **Theorem 3.2.** This is **new and beyond the package.** Embedding the same construction with a degenerate secondary model (u_b ≡ 0, err_b ≡ 1) gives conditional risk 1 (exchangeable) and 3/10 (IID) under **every** argmax solution of Eq. (11). The analogous proof step is Eq. (22). This is established by Claude's exact enumeration only. It is pending ChatGPT and independent expert review, and it is **not** an external claim.
- **Limits.** These findings cover v3 only (v3 is the latest on arXiv; the ICML camera-ready was not available). Nobody contacted the authors. The paper's experiments were not reproduced.

## 6. CIC and LTT correspondence (Task F)

See `…-source-correspondence.md`. Every property checked is consistent with T02 and T04:

- grid independence;
- fixed-sequence stopping;
- no monotonicity assumption;
- selected-threshold guarantee;
- prefix-wide guarantee (derived from the proof's event inclusion, not stated as a theorem);
- stopping (CP21) distinct from numerical search miss (CL-30);
- LTT FWER: Theorem 1 and Propositions 2–5.

One locator detail: in the repository's LTT v5, fixed sequence is **Proposition 3**. Holm was not re-read from source.

## 7. RFL20 recommendation (Task H)

**PARTIALLY RESOLVED.**

- The values in the new package are now traceable, have been reproduced by rerun, and have been independently confirmed.
- The earlier T02, T03 and T04 execution assertions remain unsupported: 2000, 1274, 1278 and 7200 (masks), and 2296. They must not be cited as verified.

Details are in `…-provenance-reconciliation.md`.

## 8. Issues and qualifications in the package

None of these is a numerical error.

1. VP07/08 oracle and algorithms share one boundary table. The README discloses this, and Claude's exact-CDF oracle removes the dependence.
2. The VP04 graph example is recorded rather than computed in `verify.py`. The README discloses this, and Claude computed it.
3. VP12 relies on a "manually transcribed" snapshot. Claude's independent readback matches it exactly, but the readback event itself cannot be verified.
4. The 1 − .95⁴⁰ comparison differs at 3e-16 (float versus exact rational). This is immaterial.
5. The package does not address Theorem 3.2. Claude's extension (§5) supersedes its statement "Theorem 3.2 not independently disproved here", subject to review.

## 9. Missing sources and limitations

- ICML camera-ready LEC: unavailable.
- Holm (1979), COIN appendix and code, and SCRC were not re-read.
- LTT formulas were read from the glyph-extracted Markdown.
- All numerical checks are finite. They complement proofs and do not replace them.
- No runtime benchmarks were run, no published simulations were reproduced, and no historical M1d-Q runs were repeated (all per constraints).
- Drive documents were read only. Identifier extraction was done from Claude's own readback, saved as text excerpts in `claude-independent/source-notes/`.

## 10. Files created

Folder: `research/rm1/audits/RM1-P1.4-T05-P1-S01/` (untracked, not staged).

- **Top level.** The seven deliverables:
  - `independent-verification-report.md`
  - `result-comparison.csv`
  - `lec-mathematical-audit.md`
  - `source-correspondence.md`
  - `provenance-reconciliation.md`
  - `environment-manifest.json`
  - `execution-log.txt`

  Plus `SHA256SUMS.txt`, covering every file in the folder except itself.
- **`chatgpt-original/`.** The unmodified ZIP, its extracted files and the manifest check.
- **`claude-independent/scripts/`.** Four scripts.
- **`claude-independent/raw-outputs/`.** Claude results JSON, comparison summary, the LEC outputs and the routing output.
- **`claude-independent/package-rerun/`.** Rerun outputs and the leaf-diff record.
- **`claude-independent/source-notes/`.** Drive identifier extracts.

## 11. Readiness for acceptance

The package is **technically ready for researcher acceptance** within its stated scope: it is reproducible, complete as claimed, and has no disagreement.

Before acceptance, the researcher should decide two things:

1. Whether to accept the RFL20 "partially resolved" disposition.
2. How to treat the new Theorem 3.2 finding. I recommend ChatGPT review followed by independent expert review before it enters any document. It must stay internal.

LEC-Q01 remains open. RM1 remains NOT ACHIEVED, and T06 remains NOT STARTED.
