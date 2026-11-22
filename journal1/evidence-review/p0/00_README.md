# J1-P0 Evidence Package — Research Question and Evidence Baseline (v0.1)

**Task:** J1-P0, Journal 1 Manuscript V2 · **Prepared:** 2026-11-22 by Claude (local agent) · **Status:** UNDER_REVIEW once uploaded — **agent-reported, not independently reviewed, not approved**
**Git baseline (proposed, ledger D-003):** `main` at `bb0dfc9b28e4c35f4c17dfd2afb8d230ae291813`, remote `git@github.com:kandaiiskandar/research-plan.git`
**Branch:** `j1/manuscript-v2-evidence-review` does **not** exist and was **not** created, because branch creation is not yet authorised (ledger D-004 is Proposed). The files sit uncommitted in the working tree under `journal1/evidence-review/p0/`. Nothing was committed or pushed.

## Purpose and scope

Establish a traceable evidence baseline for the locked RQ1–RQ3 before Pass 1 and before any Manuscript V2 writing: who defines the RQs, what evidence exists for each, which findings it supports, and what is missing or contradictory. Read-only investigation plus small recounts; no experiment was re-run, no source file was changed, no new experiment was designed.

## Contents

| File | What it holds |
|---|---|
| `01_RQ_Authority_Matrix.md` | All 11 RQ definitions found, exact locked text, version differences, authority assessment, items for confirmation (RQA, RQC) |
| `02_Research_Evidence_Inventory.csv` | 47 datasets, scripts, algorithms, formal sources, tests, audits and reports with SHA-256 at the baseline (INV) |
| `03_Experiment_to_RQ_Matrix.csv` | 21 experiments and checks mapped to RQ1–RQ3 with estimands, denominators and reproduction status (EXP) |
| `04_Findings_Register.csv` | 37 positive, negative and limitation findings with numerators, denominators, locators and evidence category (FND) |
| `05_Discrepancies_and_Limitations.md` | 11 open discrepancies, ledger findings resolved, 13 limitations, missing evidence (DSC, LIM) |
| `J1_RQ1_Evidence_Dossier_v0.1.md` | RQ1 operational specification |
| `J1_RQ2_Evidence_Dossier_v0.1.md` | RQ2 empirical characterisation and robustness |
| `J1_RQ3_Evidence_Dossier_v0.1.md` | RQ3 structural warrant |
| `06_Claims_Register.csv` | 13 candidate claims with scope limits and readiness (CLM); every claim is **Candidate — Not Yet Approved** |
| `07_Execution_Log.md` | Commands, environment, return codes (CHK) |
| `checks/` | The four check scripts and their raw outputs |
| `SHA256SUMS.txt` | Hashes of every file in this package except itself |

## Execution summary

- Git state verified; tree clean; HEAD equals the proposed baseline (CHK-01).
- All 60 cited files are byte-identical to `bb0dfc9` (CHK-03).
- Audit manifests: 154 of 156 hash lines match; two files changed after hashing (DSC-06).
- Independent recount reproduces every headline count in the lock exactly: 531/9,135, 266/5,935, 518 + 13 bindings, no ties, 9.59% / 7.40% daylight-only (CHK-05).
- A18.2 simulated incremental exclusion recounted from the frozen ledger: 227/9,135 = 2.4849% (CHK-06). This is I_CF, a different estimand from Δ_L2.
- Locked RQ wording identical in four documents; the comparison was shown able to fail (CHK-07).

## Main results for the reviewer

1. **RQ authority (DSC-01).** The lock's RQ1–RQ3 are used provisionally. CLAUDE.md's RQ1–RQ4 table is stale rather than a rival: `rq-finalisation.md` §B already maps each old RQ into the locked set. **No supervisor sign-off exists in the repository**, and rehearsal comments propose demoting RQ1.
2. **Three ledger findings resolved:** F-001 (two correct `g_o` shares with different denominators), F-006 (all three figures traced), F-009 (11 null wave hours).
3. **New discrepancy DSC-02:** the wave-onset slope is −1.2 or −1.4 per 0.05 m depending on how the sweep is defined; both are correct arithmetic. A definition must be chosen before CLM-02 is quoted.
4. **New discrepancy DSC-04:** the documents count sourced and researcher-defined elements inconsistently, which blocks CLM-08 (RQ1's second clause).
5. **Δ_L2 vs I_CF** are kept separate throughout. Neither is accident reduction, improved decisions or validated safety.

## Next decisions (for the researcher)

D-003 baseline · D-004 branch (with delete permission, so git can clean up its lock files) · D-005 first push · DSC-01 RQ sign-off · DSC-02 slope definition · DSC-04 enumeration · whether A18.2 (CLM-10) belongs in Journal 1 V2 · supply A18.3 (DSC-09).

Once D-004 is approved, the package will be committed as `j1(p0): establish RQ evidence baseline`, with the SHA recorded in the ledger.
