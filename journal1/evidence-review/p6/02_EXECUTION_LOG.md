# 02 Execution log (J1_P6_EVIDENCE_v0.1)

**Authority.** D-035 (N-064, approved 2026-11-23 08:52 +08:00): J1_P6_TASK_v0.3 (documentation correction r1), with conditions 1-9, D-033 and D-034 (OI-1, C1, C2). Executed by Claude, the local agent, on the device bridge.

## Git and environment before
```
2026-11-23T00:53:47+00:00
HEAD 56e41df83efc3a1b9f58bc0fcef60d21789330ed
parent a72a6244e497ec37fbd13959823cdb2ab776de47
branch j1/manuscript-v2-evidence-review
ancestor_ok
upstream: fatal: no upstream configured for branch 'j1/manuscript-v2-evidence-review'
porcelain lines excluding p6/: 0
untracked p6 files: 2
```

## Steps
Every Python call is `python3 -I -B` and runs a new p6/ script.

1. **Read-only git state.** `GIT_OPTIONAL_LOCKS=0`. HEAD `56e41df`, parent `a72a624`, clean, no upstream.
2. **Set up p6/.** `mkdir -p journal1/evidence-review/p6/{checks,logs,outputs}`. `checks/p6_hash_tree.py` is a new text derivative of the P5R hash-tree source, extended with B1-B4 and the four OI-1 notes files. The P5R file was read, not run.
3. **Integrity baseline.** `python3 -I -B journal1/evidence-review/p6/checks/p6_hash_tree.py journal1/evidence-review/p6/logs/integrity_before.tsv` gave **1,216 files**, as expected. The B1-B4 PDFs and the four notes files were hashed here, **before reading**.
4. **Cache and device inventories.** Cache inventories (6 directories, 11 files), `git ls-files -s` and the sizes of device `/tmp` files.
5. **Frozen checksums.** `shasum -c` over the P3, P4, P5 and P5R SHA256SUMS: 0 failing.
6. **Frozen matrices.** Staged into the agent container and read. The four OI-1 notes files were read for passage location only.
7. **Passage plan.** `07b_P6_PASSAGE_PLAN.csv` (15 comparisons, each with a frozen locator) was written and placed on the device at passage_plan_committed_utc 2026-11-23T00:55:30Z sha256 64e171ec44b44708147465323ddd3ad443fee4e46c0315262035fd00f7dbe04e. This was **before any PDF was opened**.
8. **PDF reading.** B1-B4 were staged into the container. The staged copies' hashes equal the originals. `pdftotext -layout` extraction was searched only for the planned targets. Working files are recorded in 17.
9. **M11 comparison.** The Drive control document (`143g1n57…`) section 2 was read via the Drive connector and compared with lock section E.
10. **Build.** `python3 -I -B journal1/evidence-review/p6/checks/p6_build.py`. rc 0; stdout `23 checks; 23 MATCH; MISMATCH []
{"fnd_eligibility": {"DOMAIN_CONTEXT_CONDITIONAL": 3, "EVIDENCE_SUPPORTED_DESCRIPTIVE": 20, "FORMAL_OR_STRUCTURAL_ONLY": 9, "IMPLEMENTATION_LIMITED": 2, "IMPORTED_OR_UNVERIFIED": 2, "WITHHELD_PENDING_DECISION": 2}, "exp_eligibility": {"DOMAIN_CONTEXT_CONDITIONAL": 1, "EVIDENCE_SUPPORTED_DESCRIPTIVE": 6, "EXCLUDED_OR_FUTURE": 4, "FORMAL_OR_STRUCTURAL_ONLY": 2, "IMPLEMENTATION_LIMITED": 3, "IMPORTED_OR_UNVERIFIED": 2, "NOT_SUPPORTED": 1, "WITHHELD_PENDING_DECISION": 2}, "passage": {"CONFIRMED_IN_PASSAGE": 9, "CONTRADICTED_BY_PASSAGE": 1, "QUALIFIED_BY_PASSAGE": 5}}`; stderr `(empty)`.
11. **After-snapshot** of integrity, caches and git state.
12. **Finalise.** `python3 -I -B journal1/evidence-review/p6/checks/p6_finalise.py`.

## Deviations (disclosed)
- **DEV-1.** The first git-state command wrote a transient file, `/tmp/p6_git_before_stage.txt` (git status text only), on the device. It was removed immediately with `rm -f`, and `ls /tmp/p6*` confirmed it was gone. The same content was re-captured in `logs/git_state_before.txt`. The only P6 temporary file kept is `/tmp/p6_post_commit.tsv`.
- **DEV-2.** One attempted read-only command included an inline `python3 -I -B -c` (to peek at JSON keys). The tool's permission check blocked it and it **did not run**. Plain `head`/`grep` was used instead. No inline Python ran during P6.
- **DEV-3.** The task §9 heading correction was made in `J1_P6_TASK_v0.3_r1.md` on Drive (documentation only; scope unchanged).

## Prohibited actions NOT performed
- No pre-existing repository `.py` was run or imported.
- No experiment, classifier, simulation or raw observation row.
- No network search and no install.
- No paper other than B1-B4, and no notes file other than the four OI-1 files.
- No citation chasing.
- No P0-P5R or frozen file changed; no cache cleaned.
- Device `/tmp` P3/P4/P5/P5R files were untouched.
- No push or merge.
- No manuscript text.

## Integrity
- **Files:** 1216 before, 1216 after (expected 1,216).
- **Per root:** {".pytest_cache": 4, "CLAUDE.md": 1, "data": 405, "docs": 206, "governance": 9, "journal1/evidence-review (other)": 248, "journal1/evidence-review/p5r": 27, "notes": 4, "papers": 8, "publications": 121, "requirements-aai-2026.txt": 1, "research": 47, "research_audits": 101, "scripts": 31, "tests": 3}.
- **Scope extensions:** Option B PDFs 4; OI-1 notes 4.
- **Changes:** hash or size changed 0; mtime changed 0; missing 0; added 0.
- **Caches:** 6 directories, identical True; 11 files, identical True.
- **Verdict:** UNCHANGED.

## Git after (before the commit)
```
2026-11-23T01:03:28+00:00
HEAD 56e41df83efc3a1b9f58bc0fcef60d21789330ed
branch j1/manuscript-v2-evidence-review
porcelain lines excluding p6/: 0
untracked p6 files: 38
```

## Checks
23 checks; 23 MATCH. See `outputs/p6_checks.csv`.
