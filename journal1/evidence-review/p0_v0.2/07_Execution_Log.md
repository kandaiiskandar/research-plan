# 07 — Execution Log

Task J1-P0 · executed 2026-11-22 from 05:42:55Z (13:42 +08:00) · local agent: Claude
Repository: `/Users/iskandar/Documents/my_stuff/research-test-2` (mounted in the Cowork VM), branch `main`, HEAD `bb0dfc9b28e4c35f4c17dfd2afb8d230ae291813`
Environment: Linux 6.8.0-149-generic · Python 3.10.12 · pandas 2.3.3 · numpy 2.2.6 · git 2.34.1
All git commands ran with `GIT_OPTIONAL_LOCKS=0`, so git did not rewrite its index. No fetch, no branch creation, no checkout, no commit, no push.
**No experiment was re-run.** `canonical_figures.py`, `condition_comparison.py` and `threshold_sensitivity.py` were read, not executed.

## Checks

| ID | Purpose | Command | Return code | Output |
|---|---|---|---|---|
| CHK-01 | Git state and baseline | `git branch --show-current; git rev-parse HEAD; git remote get-url origin; git status --porcelain=v1 -uall; git stash list; git show-ref \| grep j1/; git ls-remote --heads https://github.com/kandaiiskandar/research-plan.git main 'j1/*'; git cat-file -t bb0dfc9…` | 0 for each (grep 1 = no match) | `checks/git_status.log`: on `main`, HEAD = baseline, tree clean, no stash, no `j1/*` branch locally or on GitHub, GitHub `main` = `bb0dfc9` |
| CHK-02 | Locate RQ definitions | `git grep -l -E '^\|? *\**(RQ[1-5]\|RQ-J[0-9])\** *[—\|:-]' -- '*.md'`, then `grep -n` per file | 0 | Recorded in `01_RQ_Authority_Matrix.md` §2 |
| CHK-03 | Hash every cited file and confirm it equals the baseline | For each of 60 paths: `git diff --quiet bb0dfc9 -- <path>; sha256sum <path>; git log -1 bb0dfc9 -- <path>` | 0 | `checks/cited_file_hashes.csv`; no file differs from `bb0dfc9` |
| CHK-04 | Verify the six audit-package manifests | `python3 checks/p0_verify_manifests.py <pkg>:<manifest> …` (parses the custom manifest format; resolves paths from the repo root, the package and `research_audits/`) | 0 | `checks/manifest_check.log`: 154 of 156 lines match; mismatches `A18_1_step2…/audit_status.json`, `A18_4_pass3A_r2/README.md` (DSC-06). The first run without the `research_audits/` path reported 19 A18.2-R lines as missing; the rerun with it found all 30 |
| CHK-05 | Small independent recount of headline figures | `python3 -I checks/p0_small_checks.py` | 0 | `checks/p0_small_checks_output.json` (stderr empty) |
| CHK-06 | Recount A18.2 incremental binding from the frozen ledger | `python3 -I checks/p0_icf_recount.py` | 0 | `checks/icf_recount.log`: B2 227/9,135 = 2.4849% |
| CHK-07 | Compare RQ1–RQ3 wording across documents | `python3 -I checks/p0_rq_text_compare.py <lock> <others…>` plus two controls | 0 | `checks/rq_compare.log`: four documents MATCH on all three RQs; a copy of `rq-finalisation.md` with one word changed reports RQ3 DIFFERS, so the check can fail |
| CHK-08 | Confirm the scripts that were read do not write files by default | `grep -n -E 'open\(\|to_csv\|write\|savefig\|json.dump' scripts/canonical_figures.py scripts/condition_comparison.py` | 0 | `canonical_figures.py` writes nothing; `condition_comparison.py` writes the register only with `--write-register` |

## What CHK-05 does

`checks/p0_small_checks.py` re-implements the join and drop rule and the `g_w`, `g_r` and `g_o` functions independently of `canonical_figures.py`, using the thresholds and operators read from the code. It imports `g_t` from `scripts/canonical_gt.py` rather than re-implementing it, as CLAUDE.md requires, so it is **not independent of `canonical_gt.py`**. It reads four input files and writes only to stdout. Its results:

| Quantity | PRIMARY | RESOLUTION | Agrees with |
|---|---|---|---|
| Joined / usable rows | 43,848 / 43,848 | 28,512 / 28,501 | Step 4 POP-01/02 |
| Window SAFE / CAUTION / UNSAFE | 4,687 / 531 / 3,917 | 3,231 / 266 / 2,438 | Step 4 OCC, lock §I |
| Δ_L2 | 5.8128% | 4.4819% | Step 4 POL-*-C1C2 |
| Window CAUTION binding `g_o` / `g_r` / `g_w` / `g_t` / ties | 518 / 13 / 0 / 0 / 0 | 253 / 13 / 0 / 0 / 0 | Step 4 DEC, lock §K |
| Daylight CAUTION hours and `g_o` share | 2,091, 98.71% | 1,110, 97.66% | CLAUDE.md F-7 |
| `g_w` activations (all hours), sole-decisive | 2, 0 | 1, 0 | Lock §K (PRIMARY only) |
| Daylight-only window n and Δ_L2 | 5,536, 9.5918% | 3,594, 7.4012% | Step 4 SENS-018/058 |
| O_C 0.80→1.25 slope, O_U = 1.25 | −1.422 pp / 0.05 m | −1.378 pp / 0.05 m | Lock §J says −1.4 (DSC-02) |
| Input SHA-256 | match the Source Register | match | CHK-03 |

## Files written

Only new files inside `journal1/evidence-review/p0/` (listed in `SHA256SUMS.txt`). No existing file was modified. Intermediate files were kept outside the repository in the VM's scratch folder.

## Known gaps in this execution

- `tests/test_governance_engine.py` was not run.
- No A18.1 report was audited sentence by sentence against its CSVs (DSC-07).
- Hysteresis figures (EXP-18) were not traced to an artefact.
- The A18.3 design was not found (DSC-09).


---

## v0.2 execution (2026-11-22, from 17:36 +08:00)

Local agent: Claude (a later session than the v0.1 build). Same repository and environment as above. **No experiment was re-run.**

| ID | Purpose | Command | Return code | Output |
|---|---|---|---|---|
| CHK-09 | Re-verify the baseline before branching | `GIT_OPTIONAL_LOCKS=0 git branch --show-current; git rev-parse HEAD; git status --porcelain=v1 -uall; git ls-remote --heads …/research-plan.git main 'j1/*'` | 0 | On `main`; HEAD = `bb0dfc9` = GitHub `main`; only untracked change was `journal1/`; no `j1/*` branch anywhere |
| CHK-10 | Create the branch and commit v0.1 (authorised D-003, D-004) | `git switch -c j1/manuscript-v2-evidence-review bb0dfc9…`; `git add journal1/evidence-review/p0`; `git commit` (author identity from repository history, passed per command) | 0, 0, 0 | Branch created; v0.1 commit `cdb096f` (22 files); re-check commit `a681090`; no lock files left; tree clean |
| CHK-11 | Byte-verify the v0.1 Drive copies (C-08) | Drive download of all 22 files; SHA-256 of each against the committed `SHA256SUMS.txt` (and its own hash for the manifest file) | n/a | 22 of 22 match. Native Sheet exported to CSV and compared cell by cell: 0 differences. `09_Drive_Byte_Verification.csv` |
| CHK-12 | Read the provenance sources for the inventory (C-02) | `sed`/`grep` over the lock §F and §Q, `rq-finalisation.md` line 59, Appendix C (lines 21–611), `canonical_figures.py`, `canonical_gt.py`, `condition_comparison.py` | 0 | `08_Source_vs_Designer_Inventory.csv` (34 elements). Three code-line citations corrected during authoring (SD-20, SD-21, SD-25) |
| CHK-13 | Establish tier independence (C-01) | `grep` of `research_audits/A18_1_step4_20261121/independent_reproduce.py` and `A18_1_step3_20261121/08_reconstruction_reference.py` | 0 | Path B imports no original module; `g_t` is transcribed from `canonical_gt.py:105` and reads the frozen solar artefact with `csv`. P0 CHK-05 imports `canonical_gt.py` |
| CHK-14 | Build v0.2 | `python3 -I journal1/evidence-review/p0_v0.2/checks/v02_build.py` | 0 | 20 files written, 78 change records; every edit matched exactly once. v0.1 manifest re-checked afterwards: OK |
| CHK-15 | Check v0.2 against its sources | See the v0.2 check block below | see below | see below |

### CHK-15 — v0.2 check against sources

- **CSV integrity:** every CSV in the package parses with a constant row width.
- **Corrections landed (field-level, not keyword search):** 14 of 14 checks pass. No `REPRODUCED_3_PATHS` remains in a finding; every finding has a `verification_tier`; FND-01 states that T3 imports canonical `g_t`; CLM-08 readiness is `WITHHELD`; the inventory has 34 rows; FND-09 holds both sweeps with their definitions; CLM-02 is no longer blocked on the slope; CLM-03 no longer says "contributes"; FND-12 is descriptive; neither CLM-06 nor FND-18 claims transferability; CLM-01 to CLM-06 carry the byte-integrity limit; CLM-10 cites D-009; FND-38 is present; every claim is still Candidate or Excluded. The dossiers no longer contain the five superseded phrases checked.
- **Number binding:** numbers in 04, 05, 06 and the dossiers were looked up as values in computed artefacts. The ones not found are line numbers or locators (607, 906, 138, 1136), counts found outside the searched folders (292 and 244 in `data/journal1-layer3-prototype/batch5-fidelity-evaluation/fidelity-results.json`), counts made during this task (154 of 156 manifest lines, 126 compared cells), and documented counts marked as not recomputed (201 days and 85–123 events, from the 17 Nov handover). Numbers in the inventory were also looked up in Appendix C, CLAUDE.md, the lock and the cited scripts; the only ones not found are line numbers.
- **Re-run:** `python3 -I p0_v0.2/checks/p0_small_checks.py` exits 0, and its output is identical to the saved output after key-sorted JSON normalisation.
