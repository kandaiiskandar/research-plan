# J1-P0 Evidence Package v0.2: Research Question and Evidence Baseline

**Task:** J1-P0, Journal 1 Manuscript V2 · **Prepared:** 2026-11-22 by Claude (local agent) · **Status:** agent-reported amendment of v0.1, **not independently reviewed, not approved**
**Why v0.2 exists:** the ChatGPT review `J1_P0_REVIEW_CHATGPT_v0.1` recommended REVISE with corrections C-01 to C-10. On 22 Nov the researcher accepted REVISE (D-012) and decided D-003, D-004 and D-008, plus the handling of DSC-04 and C-08. **The Review Ledger does not record these decisions yet**, because the researcher asked that it be updated only after they confirm the authorising message.
**v0.1 is preserved unchanged** in `../p0/`, committed as `cdb096fb772b65f037093d06dc2d8e020e78bb1f`.

## Git

| Item | Value |
|---|---|
| Remote | `git@github.com:kandaiiskandar/research-plan.git` (not pushed; no push authorised) |
| Branch | `j1/manuscript-v2-evidence-review`, created from the agreed baseline |
| Baseline | `main` at `bb0dfc9b28e4c35f4c17dfd2afb8d230ae291813` (verified equal to GitHub `main` before branching) |
| v0.1 commit | `cdb096f` · `j1(p0): establish RQ evidence baseline (P0 v0.1, as reviewed)` |
| Re-check record | `a681090` · `j1(p0): add P0 v0.1 agent re-check record` |
| v0.2 commit | Reported in the handoff message and the ledger (a commit cannot contain its own SHA) |

## Contents

| File | v0.2 status |
|---|---|
| `01_RQ_Authority_Matrix.md` | Unchanged from v0.1 |
| `02_Research_Evidence_Inventory.csv` | Unchanged from v0.1 |
| `03_Experiment_to_RQ_Matrix.csv` | EXP-03 purpose requalified (C-04) |
| `04_Findings_Register.csv` | 38 findings (FND-38 new); `verification_tier` column added; FND-09, 12, 18, 29, 35, 36 amended |
| `05_Discrepancies_and_Limitations.md` | DSC-02 decided, DSC-04 addressed, DSC-12 new; sections E (corrections map) and F (Drive verification) added |
| `06_Claims_Register.csv` | 13 claims; CLM-02, 03, 06, 08 rewritten or requalified; CLM-08 **WITHHELD**; replay limits carried on CLM-01 to CLM-06 |
| `07_Execution_Log.md` | v0.1 log kept; v0.2 section appended |
| `08_Source_vs_Designer_Inventory.csv` | **New.** 34 specification elements, itemised (DSC-04, C-02) |
| `09_Drive_Byte_Verification.csv` | **New.** Byte-level check of the v0.1 Drive copies (C-08) |
| `10_CHANGELOG.md` | **New.** Every change, by correction |
| `J1_RQ1/2/3_Evidence_Dossier_v0.2.md` | Amended dossiers |
| `checks/` | v0.1 checks copied unchanged, plus `v02_build.py` (applies every amendment) and `v02_build_changes.csv` (its 78 change records) |
| `SHA256SUMS.txt` | Hashes of every file above except itself |

Every proposed answer and claim remains **Candidate — Not Yet Approved**.

## Verification tiers (C-01)

v0.1 used the label `REPRODUCED_3_PATHS`. v0.2 names each path. The tiers describe **who computed or checked a figure and how**, not whether the figure is scientifically correct.

| Tier | What it is | Independent of what | Not independent of |
|---|---|---|---|
| **T1** | The original computed result from the canonical scripts (`canonical_figures.py`, `condition_comparison.py`, `threshold_sensitivity.py`) | Nothing: this is the result being checked | It is the canonical code, including `canonical_gt.py` |
| **T2a** | A18.1 Step 4 Path A: the original scripts re-run read-only | Reproducibility only | The same code as T1 |
| **T2b** | A18.1 Step 4 Path B: a standard-library reimplementation via the Step 3 reference transcription (`independent_reproduce.py`) | The original modules, **including `canonical_gt.py`**: `g_t` is transcribed | The same raw input files, the same frozen solar artefact, and thresholds transcribed from the same source |
| **T2** | A18.1 Step 4, path not stated in v0.1 | Unknown | Unknown |
| **T3** | P0 CHK-05/CHK-06 recount (`checks/p0_small_checks.py`, `p0_icf_recount.py`) | The join, drop rule, `g_w`, `g_r` and `g_o` implementations | **`canonical_gt.py`, which it imports**, plus the same raw inputs |
| **T4** | ChatGPT review: script and output **inspected, not executed** | The authoring agent | It did not run anything |
| A / C / D | Audit report prose (not yet audited, DSC-07) / code or artefact read / documented only | | |

**No tier is independent of the raw input files or the solar artefact.** Matching hashes show those files are unchanged. They do not show that the providers are authentic, that forecasts were available at decision time, how timestamps should be read, or anything about ground truth or safety (C-06).

## How v0.2 handles each researcher decision

- **D-008 (slope).** Both wave-sensitivity calculations are kept, each with its exact sweep, and neither is called a universal slope. The Journal 1 finding to emphasise is the verified sourced-threshold range: 5.67–9.56% (PRIMARY) and 4.26–6.64% (RESOLUTION).
- **DSC-04 (enumeration).** `08_Source_vs_Designer_Inventory.csv` lists 34 elements. For each it gives the source class, the authority or basis, the source and code locators, whether it affects the formal contract, classification, evaluation or reporting, and its measured effect on the headline where one exists. **It does not assert a number of load-bearing choices.** CLM-08 is withheld until the inventory is reviewed.
- **C-08 (Drive integrity).** 22 of 22 Drive files of v0.1 are byte-identical to the committed files. The native Google Sheet is a convenience copy, cell-identical to the canonical CSV.

## Still unresolved (for the next review)

| ID | Item | Why it stays open |
|---|---|---|
| DSC-01 / C-10 | RQ authority | No supervisor approval is evidenced; RQ1 demotion is a rehearsal proposal |
| DSC-07 / C-09 | A18.1 Steps 2–4 reports not audited against their artefacts | **High priority.** Not in this task's scope |
| DSC-05 | 2.8 m medium-vessel UNSAFE boundary has no recorded derivation | Researcher decision |
| DSC-09 / C-07 | A18.3 design artefacts not in the repository | Researcher to supply |
| C-07 | Whether CLM-10 (A18.2 simulated I_CF) belongs in Journal 1 V2 | Researcher decision D-009 |
| DSC-03 | "Structural zero" wording for wind in the lock | Lock is a controlling document; not edited |
| DSC-06 | Two audit-manifest hashes do not match their committed files | No figure depends on them |
| DSC-10 | Duplicate A18.4 artefacts | Researcher confirms authoritative copy |
| DSC-11 | `g_w` count stated without configuration | Wording |
| DSC-12 (new) | Replay drops null-input rows instead of applying ⊥ → UNSAFE | Replay design choice; must be stated with RESOLUTION figures |
| — | `tests/test_governance_engine.py` not run; hysteresis figures not traced to an artefact | Carried from v0.1 |

## Not done in this task

No experiment was re-run. No manuscript was written. No frozen artefact, controlling document or v0.1 file was changed. Nothing was pushed.
