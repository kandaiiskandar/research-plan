# J1-P0 Re-check Record v0.1

Task J1-P0 · re-check run 2026-11-22, 17:16–17:25 +08:00 · by Claude (local agent, a later session than the one that built the package)
Package checked: `journal1/evidence-review/p0/` (21 files, built 13:42–13:58 +08:00) and its Drive copy `J1_P0_EVIDENCE_v0.1`
Baseline: `main` at `bb0dfc9b28e4c35f4c17dfd2afb8d230ae291813`

**Evidence level: agent-reported.** The same kind of agent built and re-checked the package, so this is **not** the independent review the protocol requires. ChatGPT's review (Stage D) and your decision (Stage E) are still to come.

## What was checked

| ID | Check | Result |
|---|---|---|
| RC-01 | Git state before any action | On `main`, HEAD = `bb0dfc9` = GitHub `main`. No `j1/*` branch locally or on GitHub. The only change to the tree is the untracked package. Ledger D-003 and D-004 are still Proposed, so **no branch was created and nothing was committed or pushed** |
| RC-02 | Package integrity: `sha256sum -c SHA256SUMS.txt` | 21 of 21 OK. No file in the folder is missing from the manifest |
| RC-03 | Re-run CHK-05 (`python3 -I checks/p0_small_checks.py`) | rc 0, empty stderr. Output is identical to the saved `p0_small_checks_output.json` after key-sorted JSON normalisation |
| RC-04 | Re-run CHK-06 (`python3 -I checks/p0_icf_recount.py`) | rc 0. Output is byte-identical to `icf_recount.log` (227/9,135 = 2.4849%) |
| RC-05 | Can CHK-07 pass vacuously? | No. All three reference paragraphs (RQ1–RQ3) were extracted from the lock as non-empty text, so a MATCH is a real word-for-word match, not two empty captures |
| RC-06 | Spot-check of RQ matrix locators | All confirmed against the files: lock line 4 (authority statement), lock lines 44–56 (§E RQ text), `rq-finalisation.md` lines 24–38 (§B mapping), `canonical-revision-report.md` line 27 (RQ5 strike), `CLAUDE.md` lines 45–51, supervisor memo and rehearsal-comment commits (d1c35e9, e14917b), and the "Not Prof. Rayner Alfred's views" disclaimers (line 5 of both rehearsal files) |
| RC-07 | Binding check: every number in the findings, claims, discrepancies and dossiers, looked up as a value in computed artefacts only (CSV, JSON, logs under `research_audits/`, `research/`, `data/c7/`, `data/prediction-register.csv` and `checks/`), not in report prose | 191 distinct numbers. All bind. The nine apparent misses were adjacent CSV fields (numerator, denominator, value) read as one token; the rows were inspected and their values are correct |
| RC-08 | Scan for superseded or prohibited figures and wording (7.72, 5.98%, 12.4%, 8.3%, 7.84, 6.15, 22 kn, 7.5 mm, "never fires", "structural zero", "wind is irrelevant", `g_v`, accident reduction) | Every hit is a disclaimer or a discrepancy record (DSC-03), never a claim |
| RC-09 | Drive copy completeness | 20 of 21 files were on Drive with matching sizes. `checks/cited_file_hashes.csv` was missing; uploaded at 17:22 +08:00 and confirmed to match its manifest hash (`57692162…`). Drive copies were compared by size, not re-hashed |

## What this re-check did not do

- No sentence-by-sentence audit of the dossiers' prose against their sources. RC-07 binds numbers, not wording.
- No re-run of the A18.1 Step 4 sensitivity grid. The sensitivity figures (FND-06 to FND-13) are bound to `SENS-*` rows in the Step 4 CSVs, not recomputed.
- `tests/test_governance_engine.py` still not run (the package's own known gap).
- DSC-07 is unchanged: the A18.1 Step 2–4 **reports** are still unaudited against their artefacts.

## Observations for the reviewer

1. There is an extra file on Drive, `06_Claims_Register` (a Google Sheets conversion of `06_Claims_Register.csv`), created at 14:04 +08:00 by the earlier session. It is a convenience copy outside the manifest. It was left in place.
2. The earlier session never wrote to the Review Ledger. This session adds the activity, findings, decisions and next actions (A-008 to A-011).
3. FND-18 gives a RESOLUTION `g_o` share of 95.1% (253/266) over the departure window. That is a different population from CLAUDE.md's 97.66%, which is over all daylight CAUTION hours. Both are correct at their own scope (ledger F-001).

## Commands

```
GIT_OPTIONAL_LOCKS=0 git branch --show-current; git rev-parse HEAD; git status --porcelain=v1 -uall; git show-ref | grep j1/; git ls-remote --heads https://github.com/kandaiiskandar/research-plan.git main 'j1/*'
sha256sum -c SHA256SUMS.txt
python3 -I checks/p0_small_checks.py > ~/p0rerun/small.json; diff <(json.tool --sort-keys …) <(json.tool --sort-keys checks/p0_small_checks_output.json)
python3 -I checks/p0_icf_recount.py > ~/p0rerun/icf.log; diff ~/p0rerun/icf.log checks/icf_recount.log
RC-07 binding script (inline Python, read-only, artefact token set vs package numbers)
```

Scratch outputs went to the VM home folder, outside the repository. No repository file was modified.
