# 02 Execution log (J1_P3_EVIDENCE_v0.1)

**Authority.** D-025 (N-038, approved 2026-11-22 22:54 +08:00): J1_P3_TASK_v0.2 with binding corrections R1-R4. Executed by Claude, the local agent, on the device bridge. Every timestamp below is from the device clock.

## Environment and git before
```
2026-11-22T14:55:40+00:00
f05edd1033dce5239e180fb21b4f9f585ff6dc24
2b916aed49f9e30f991813c12f53432153143fb9
j1/manuscript-v2-evidence-review
ancestor_ok
?? journal1/evidence-review/p3/checks/p3_hash_tree.py
?? journal1/evidence-review/p3/logs/git_state_before.txt
Python 3.10.12
Linux claude 6.8.0-149-generic #149~22.04.1-Ubuntu SMP PREEMPT_DYNAMIC Wed Oct 28 21:13:09 UTC  aarch64 aarch64 aarch64 GNU/Linux

```

## Commands run (in order; every Python call uses `python3 -I -B`)
1. `mkdir -p journal1/evidence-review/p3/{checks,logs,outputs}`
2. Read-only git with `GIT_OPTIONAL_LOCKS=0` (rev-parse, branch, merge-base --is-ancestor, status --porcelain) to `logs/git_state_before.txt`.
3. `python3 -I -B journal1/evidence-review/p3/checks/p3_hash_tree.py journal1/evidence-review/p3/logs/integrity_before.tsv` (rc 0)
4. `find . -path ./.git -prune -o ( -name __pycache__ -o -name .pytest_cache ) -type d` with `shasum -a 256` over each cache file, to `logs/caches_before.txt`.
5. `GIT_OPTIONAL_LOCKS=0 git ls-files -s` to `logs/git_blobs.tsv`.
6. `python3 -I -B journal1/evidence-review/p3/checks/p3_facts.py`. rc 0; stdout: `93 checks; 93 MATCH; 0 MISMATCH []`; stderr: `(empty)`
7. `python3 -I -B journal1/evidence-review/p3/checks/p3_build.py`. rc 0; stdout: `built {'exp': {'IN_SCOPE_CORE': 11, 'IN_SCOPE_SUPPORTING': 3, 'DEVELOPMENTAL_CONDITIONAL': 2, 'EXCLUDED': 4, 'UNVERIFIED': 1}, 'fnd': {'ELIGIBLE_FOR_LATER_REVIEW': 23, 'QUALIFY': 13, 'WITHHOLD': 2}, 'clm': {'ELIGIBLE_FOR_LATER_REVIEW': 3, 'QUALIFY': 6, 'WITHHOLD': 2, 'NOT_SUPPORTED': 2}, 'checks': 93, 'match': 93}`; stderr: `(empty)`
8. After-snapshot of integrity (`p3_hash_tree.py`), caches and git state, as in steps 2-4.
9. `python3 -I -B journal1/evidence-review/p3/checks/p3_finalise.py`, which writes this file, `outputs/integrity_comparison.json` and `SHA256SUMS.txt`.

Read-only text inspection (`grep`, `sed -n`, `head`, `ls`, `find`) was used during the survey. It is listed in 01 by read scope.

## Prohibited actions NOT performed
- **No pre-existing `.py` run or imported anywhere.** This covers canonical_figures, canonical_gt, condition_comparison, historical_replay, threshold_sensitivity, hysteresis_analysis, diagnostic_binding, the A18.1 Step 2-4 scripts, A18.2 15_run_experiment, A18.2-R recompute_diagnostics, A18.4 audit_report_against_artifacts and reproduce_acquisition, the c5/c6/c8 builders, the collectors, the e5 benchmark and its test, the non-degeneracy gate and causal scripts, p0_small_checks.py, and every P1/P2/DSC-07 check.
- **No pytest, test discovery or unittest.**
- **No network call, dependency install, raw-row reading, classification, reconstruction or new experiment.**
- **No change to frozen files, P0/P1/P2/DSC-07 packages, manuscripts or code.** No cache cleaning.
- **No push or merge.** The only commit is the single local p3/ commit authorised by D-025.

## Integrity (R1/R2 scope)
- **Files:** 1063 before, 1063 after. Per root: {".pytest_cache": 4, "CLAUDE.md": 1, "data": 405, "docs": 206, "governance": 9, "journal1/evidence-review": 134, "publications": 121, "requirements-aai-2026.txt": 1, "research": 47, "research_audits": 101, "scripts": 31, "tests": 3}.
- **Changes:** hash or size changed 0; mtime changed 0; missing 0; added 0.
- **Caches:** 11 cache files across 6 cache directories; identical before/after: True.
- **Verdict:** UNCHANGED.

The scope covers the six frozen roots, `research/`, `journal1/evidence-review/` excluding `p3/` (so it includes the loose `J1_P0_RECHECK_v0.1.md`), the whole `publications/` tree (a superset of the cited files), `requirements-aai-2026.txt`, `CLAUDE.md` and the root `.pytest_cache`.

## Git after (before the commit)
```
2026-11-22T15:06:11+00:00
f05edd1033dce5239e180fb21b4f9f585ff6dc24
j1/manuscript-v2-evidence-review
untracked p3 files: 36

```

## Result summary
- **Checks:** 93 arithmetic/consistency checks, 93 MATCH.
- **Experiments:** {"DEVELOPMENTAL_CONDITIONAL": 2, "EXCLUDED": 4, "IN_SCOPE_CORE": 11, "IN_SCOPE_SUPPORTING": 3, "UNVERIFIED": 1}.
- **Findings:** {"ELIGIBLE_FOR_LATER_REVIEW": 23, "QUALIFY": 13, "WITHHOLD": 2}.
- **Claims:** {"ELIGIBLE_FOR_LATER_REVIEW": 3, "NOT_SUPPORTED": 2, "QUALIFY": 6, "WITHHOLD": 2}.

## Errors
None affecting outputs. Survey-stage notes:
- the cut-based field extraction of Step 4 05 was replaced by csv parsing;
- the device bridge reports a Linux VM (aarch64) mounting the repository.
