# RM1-P1.4-T05-P1-S01-FINAL — Repository Acceptance and Evidence Preservation Record

Date: 7 December 2026 (UTC+8). Prepared by: Claude (repository evidence preservation only).

**Status:** RM1 **NOT ACHIEVED** · T06 **NOT STARTED** · researcher acceptance **PENDING** · nothing staged, committed or pushed · no governing register, approval flag or locked research question changed.

## 1. Scientific acceptance authority

| Item | Value |
|---|---|
| Scientific acceptance record | *RM1-P1.4-T05-P1-S01-FINAL — Scientific Acceptance and Evidence Reconciliation v1.0* (7 December 2026) |
| Drive URL | https://docs.google.com/document/d/1LfMEtBEFXhsfAw02R-DV35N8zw0EaNg6A8NgEPJyB5s/edit |
| Recommended disposition | **ACCEPT WITH QUALIFICATIONS**, bounded to P1-S01, not to RM1 |
| Snapshot preserved here | `RM1-P1.4-T05-P1-S01-FINAL-scientific-acceptance-v1.0-snapshot.md`: the uploaded export, byte-for-byte, SHA-256 `bdf1a7b607c5aa7bb828c42be28d33d5efba0304ef7d6319fee8fe7d9682f884` |
| Consistency check | Claude read the Drive document (read-only) on 7 December 2026. Its 13 sections have the same wording as the uploaded export, apart from Markdown escape characters. This was a reading comparison, not a byte comparison. The Drive document is authoritative. |

## 2. Repository state

| | Recorded 7 December 2026, before this task's writes |
|---|---|
| Branch | `j1/manuscript-v2-evidence-review` |
| HEAD | `ecd00c3dcdc85ec4bdbb0ca6cee16303117f9b4e` |
| Staged (`A `) | 30 files, identical to the baseline list (`~/t05f_staged_before.txt`) |
| Modified, unstaged | 0 |
| Untracked | 43 files: 6 paper files (3 PDFs in `papers/sources/`, 3 Markdown files in `papers/sources/markdown/`) and 37 files under `research/rm1/audits/RM1-P1.4-T05-P1-S01/` |
| Stash entries | 0 |

The full porcelain listings are in `git-status-before.txt` and `git-status-after.txt` in this folder. All pre-existing staged, modified and untracked files were left untouched. No `git add`, reset, clean, checkout, stash, commit or push was performed.

## 3. Integrity of the P1-S01 audit directory

The directory is `research/rm1/audits/RM1-P1.4-T05-P1-S01/`. It was not modified by this task.

- **Manifest:** `SHA256SUMS.txt` (SHA-256 `49b39b91b960d7fad3507078e13aff106645afd6d30c0f8b0b084cdd1ff96749`). It lists 36 entries, and the directory contains 36 files plus the manifest. `sha256sum -c` gives **36/36 OK, 0 failures**.
- **Original package manifest:** `chatgpt-original/extracted/P1-S01/SHA256SUMS.txt` passes **8/8 OK**.
- **Original ZIP:** `chatgpt-original/RM1-P1-S01-verification-record.zip`, SHA-256 `60ca2aab9f7759cb2aeec0de78c22a18b5f6cae60923205b29ea0641c507ce96`. This is unchanged from the upload.
- **No integrity discrepancy was found**, so the verification suite was not rerun.

The evidence strata are kept in separate subfolders:

| Stratum | Location |
|---|---|
| ChatGPT original package (unmodified) | `chatgpt-original/`: the ZIP, the extracted files and `MANIFEST-CHECK.txt` |
| Claude independent evidence | `claude-independent/`: `scripts/`, `raw-outputs/`, `package-rerun/` and `source-notes/` |
| Claude reports | top-level `RM1-P1.4-T05-P1-S01-*.md`, `.csv`, `.json` and `.txt` files |
| Scientific acceptance (this task) | the separate sibling folder `RM1-P1.4-T05-P1-S01-FINAL/` |

## 4. VP01–VP12 dispositions

These follow the scientific acceptance record, §4. Locators point into the S01 audit directory.

| VP | Disposition | Qualification | Evidence locator |
|---|---|---|---|
| VP01 | **Accept** conditional-binomial p-values and CP examples | 22,500 exact-p vs SciPy decision comparisons and 199 near-boundary checks at 60 digits, with 0 disagreements. Not a general proof or a safety guarantee. | `claude_results.json` VP01; comparison CSV |
| VP02 | **Accept** 24 exact minimum eligibility values and predecessor checks | For J = 40 and ε = δ = .05, the zero-event minimum is 131. Feasibility is not power. | `claude_results.json` VP02 |
| VP03 | **Accept** 18 power cells | Assumes IID units with fixed eligibility and risk. N = 100 is exactly zero. At N = 2000, q = 1, the value rounds to 1, with 1 − power ≈ 1.10671e-19. Not a domain sample-size recommendation. | `claude_results.json` VP03 |
| VP04 | **Accept** separate T02 and T04 Bonferroni, Holm and fixed-sequence examples and the acyclic graph illustration | The ordering must be fixed independently. No general graph implementation is approved. | `claude_results.json` VP04 |
| VP05 | **Accept** the constructed CIC-style illustration | P1 (99,1) p = .0387048448; P2 (100,2) p = .1182629812; P3 (180,2) p = .0053876375. Fixed sequence returns P1; equal Bonferroni returns P3. Statistical stopping is not a numerical defect. | `claude_results.json` VP05; source-correspondence F2/F6 |
| VP06 | **Accept** the exact boundary recurrence under common allocation | 3,000 values across 6 configurations, 0 discrepancies. Finite tests supplement the proof. | `claude_results.json` VP06; package `results.json` VP06 |
| VP07 | **Accept** descending and constant-count block search within the fixed nested-count specification | 1,279 cases. | `comparison_summary.json` |
| VP08 | **Accept** count-envelope correctness within the same assumptions and the rightmost tie rule | No runtime advantage, general sublinear complexity or novelty is demonstrated. | `comparison_summary.json` |
| VP09 | **Accept** the routing count identities and the original prefix implementation within the tested scope | 7,200 original pairs, plus 4,000 additional checks by corner sums. The corner sums are not an independent prefix-array implementation. | comparison CSV VP09 |
| VP10 | **Accept** the exchangeable LEC counterexample as an **internal** mathematical finding | See §5. | `lec_counterexamples_output.json` |
| VP11 | **Accept** the IID LEC counterexample as an **internal** mathematical finding | See §5. | `lec_counterexamples_output.json` |
| VP12 | **Accept identifier completeness only** | T02: MF 18, MA 12, MR 16, SV 10. T03: 57 → 25. T04: 76 → 30. Semantic preservation is deferred to Pass 2. | `claude_results.json` VP12; package `mapping_results.json` |

### Qualification on the comparison CSV (acceptance record §5, acknowledged)

The 61 "AGREE" rows in `RM1-P1.4-T05-P1-S01-result-comparison.csv` are **not 61 independent automated tests**. Several rows have the AGREE label assigned directly in `s01_compare.py` rather than computed by a comparison:
- the VP01 equivalence-grid row;
- the .99⁵⁹ row;
- the two 1 − .95⁴⁰ / Bonferroni rows;
- the VP05 selection row;
- the VP10/VP11 supremum-reading rows.

Also, the zip-based pairings in that script do not by themselves guarantee equal lengths.

The specific documented comparisons are accepted. The CSV as a whole is **not** a blanket automated proof.

Pruning counts (2,787 interval prunes in 919 cases) are not runtime improvements. No benchmark was executed.

## 5. LEC findings — internal, qualified

### Theorem 3.1

Scope: the supplied arXiv:2512.01556v3 (Eq. 7, Theorem 3.1, Appendix A.1 Eq. 17, Algorithm 2).

- **Exchangeable case** (scores 0..5, error only at 0, α = 1/5, n = 5): P(accept) = P(error, accept) = 1/6, so the conditional risk is 1.
- **IID case** ((0, err) with probability 3/10; (1, correct) with probability 7/10): q = 16807/100000 and v = 50421/1000000, so the conditional risk is 3/10.
- Both exceed α = 1/5. The results hold under both the Algorithm 2 reading and the supremum reading.
- The Eq. 17 equality fails: 2/15 vs −1/180 (exchangeable) and 16807/1000000 vs −50421/2000000 (IID).
- The general construction for 1/α ≤ n < 2/α is algebraically supported, for appropriate integer n.
- These are constructed examples, not measured performance.

**Status:** internal mathematical finding, accepted with qualifications.

### Theorem 3.2 (routing extension)

This uses a degenerate secondary model (score 0, error 1) with the primary model as above.

- **Exchangeable:** 720 outcomes, of which 600 have no feasible routing. q = v = 1/6, so the conditional risk is 1.
- **IID:** 64 outcomes, of which 62 have no feasible routing. q = 16807/100000 and v = 50421/1000000, so the conditional risk is 3/10.
- All maximisers give identical test decisions in each outcome.
- The per-outcome min/max selection code is not a general optimiser of a ratio of probabilities. This does not affect these examples, because the decisions coincide.

**Status:** internally reproduced finding, conditional on the source assumptions.

### Boundaries for both theorems

- **No claim** that the final published theorems are invalid.
- **No contact** with the authors.
- **No public or manuscript statement.**
- LEC must not be used as a guarantee-matched comparator until LEC-Q01 and LEC-Q03 are resolved.
- CP29 and CP30 have stronger internal evidence.

## 6. RFL20 — partially resolved within the specified numerical scope

- **Resolved for the specified scope.** P1-S01 provides new, traceable evidence for the VP01–VP12 calculations and correctness cases. That evidence includes the hash-verified original package, Claude's rerun and Claude's independent methods.
- **Unchanged.** The earlier execution assertions in T02, T03 and T04 v1.0 remain **unsupported** as historical provenance. These are the 2000/1274/1278/7200 checks, the 2296-test claim and the T02/T03 "executed" statements. Agreement of new calculations cannot establish that those earlier runs occurred.
- **Register handling.** RFL20 is to be retained unchanged as a historical entry, with the acceptance record's §8 supplement attached. The proposed identifiers RFL23 (independent verification), RFL24 (Theorem 3.1 internal counterexamples), RFL25 (Theorem 3.2 extension) and RFL26 (strong exact baseline verification) are **proposals, not approved repository decisions**. They have not been added to any register.

## 7. Outstanding items

| ID | Item | Status |
|---|---|---|
| LEC-Q01 | Independent **human** mathematical review of the Theorem 3.1 and 3.2 findings | **OUTSTANDING**; no review recorded |
| LEC-Q03 | Correspondence with the **final published** LEC source (ICML 2026 camera-ready); only arXiv v3 was examined | **OUTSTANDING** |
| Pass 2 | Semantic reconciliation of MA01–12, MR01–16, EDR01–25 and CBL01–30 | Not started (acceptance record §12) |
| Researcher acceptance | Of P1-S01 and of this repository record | **PENDING** |
| Commit | Of the S01 and S01-FINAL folders | Requires separate explicit approval |

## 8. Files in this folder

`research/rm1/audits/RM1-P1.4-T05-P1-S01-FINAL/` contains:

- `RM1-P1.4-T05-P1-S01-FINAL-repository-acceptance-record.md` (this record)
- `RM1-P1.4-T05-P1-S01-FINAL-scientific-acceptance-v1.0-snapshot.md` (verbatim upload)
- `git-status-before.txt`
- `git-status-after.txt`
- `SHA256SUMS.txt`

`git-status-after.txt` is captured after the other files are written and before the manifest is generated. It therefore lists this folder's files except `git-status-after.txt` itself and `SHA256SUMS.txt`. Both of those files exist and are untracked.
