# 02 Execution log (J1_P4_EVIDENCE_v0.1)

**Authority.** D-027 (N-045, approved 2026-11-22 23:37 +08:00): J1_P4_TASK_v0.2 with M1-M12 and K1-K6. Executed by Claude, the local agent, on the device bridge.

## Git and environment before
```
2026-11-22T15:38:36+00:00
8d1f19d09fd46c0f87383c79fc58e89b08ceca3e
f05edd1033dce5239e180fb21b4f9f585ff6dc24
j1/manuscript-v2-evidence-review
ancestor_ok
fatal: no upstream configured for branch 'j1/manuscript-v2-evidence-review'
?? journal1/evidence-review/p4/checks/p4_hash_tree.py
?? journal1/evidence-review/p4/logs/git_state_before.txt
Python 3.10.12
```

## Commands (every Python call is `python3 -I -B`)
1. `mkdir -p journal1/evidence-review/p4/{checks,logs,outputs}`
2. Read-only git with `GIT_OPTIONAL_LOCKS=0`, written to `logs/git_state_before.txt`.
3. `checks/p4_hash_tree.py` was written as a copy of the frozen P3 hash-tree source, made with `sed` and with p3 changed to p4. The P3 file was read, not run.
4. `python3 -I -B journal1/evidence-review/p4/checks/p4_hash_tree.py journal1/evidence-review/p4/logs/integrity_before.tsv`
5. Cache directories (`find`) and their file hashes (`shasum -a 256`) were written to `logs/cache_dirs_before.txt` and `logs/caches_before.txt`.
6. `GIT_OPTIONAL_LOCKS=0 git ls-files -s`, written to `logs/git_blobs.tsv`.
7. `python3 -I -B journal1/evidence-review/p4/checks/p4_facts.py`. rc 0; stdout `P3 reuse: 93 checks, sha OK; new arith 14; text locators 32; register rows 11; not MATCH/FOUND: []; FND-17 hits: 3`; stderr `(empty)`
8. `python3 -I -B journal1/evidence-review/p4/checks/p4_build.py`. rc 0; stdout `built {'fnd_verdicts': {'VERIFIED_WITHIN_SAVED_SCOPE': 16, 'IDENTITY_ONLY': 4, 'QUALIFY': 10, 'NEGATIVE_SUPPORTED': 5, 'WITHHOLD': 2, 'IMPORTED_ONLY': 1}, 'claim_verdicts': {'QUALIFY': 7, 'VERIFIED_WITHIN_SAVED_SCOPE': 1, 'WITHHOLD': 2, 'IDENTITY_ONLY': 1, 'NOT_SUPPORTED': 2}, 'negative_rows': 31, 'p3_reused': 93, 'new_arith': 14, 'text_locators': 32, 'text_found': 32, 'register_rows': 11, 'inherited_discrepancies': 25, 'new_p4d': 4}`; stderr `(empty)`
9. After-snapshot of integrity, cache directories, cache hashes and git state.
10. `python3 -I -B journal1/evidence-review/p4/checks/p4_finalise.py`

The survey used read-only text tools only (`sed -n`, `grep`, `ls`, `find`, `wc`), at the line ranges recorded in 01.

## Prohibited actions NOT performed
- No pre-existing repository `.py` was run or imported. The P3 and earlier check scripts were read as text only.
- No pytest, unittest, classifier, `g_t`, generator, benchmark, network call or dependency install.
- No raw dataset rows read. `notes/` was not opened (K4). No literature review.
- No frozen file, P0-P3 package, manuscript or code changed; no cache cleaned.
- `/tmp/p3_post_commit.tsv` was not touched (K6). No push or merge.

## Integrity (M6)
- **Files:** 1102 before, 1102 after, including 39 P3 files.
- **Per root:** {".pytest_cache": 4, "CLAUDE.md": 1, "data": 405, "docs": 206, "governance": 9, "journal1/evidence-review (other)": 134, "journal1/evidence-review/p3": 39, "publications": 121, "requirements-aai-2026.txt": 1, "research": 47, "research_audits": 101, "scripts": 31, "tests": 3}.
- **Changes:** hash or size changed 0; mtime changed 0; missing 0; added 0.
- **Cache directories:** 6, identical True.
- **Cache files:** 11, identical True.
- **Verdict:** UNCHANGED.

## Git after (before the commit)
```
2026-11-22T15:46:32+00:00
8d1f19d09fd46c0f87383c79fc58e89b08ceca3e
j1/manuscript-v2-evidence-review
untracked p4 files: 36
```

## Temporary file (K6)
The single permitted `/tmp` file is `/tmp/p4_post_commit.tsv`. Its purpose is a post-commit integrity re-check. Its final status is recorded in the hand-off. It is left in place, because deletion is not authorised.

## Result summary
{
 "claim_verdicts": {
  "IDENTITY_ONLY": 1,
  "NOT_SUPPORTED": 2,
  "QUALIFY": 7,
  "VERIFIED_WITHIN_SAVED_SCOPE": 1,
  "WITHHOLD": 2
 },
 "fnd_verdicts": {
  "IDENTITY_ONLY": 4,
  "IMPORTED_ONLY": 1,
  "NEGATIVE_SUPPORTED": 5,
  "QUALIFY": 10,
  "VERIFIED_WITHIN_SAVED_SCOPE": 16,
  "WITHHOLD": 2
 },
 "inherited_discrepancies": 25,
 "negative_rows": 31,
 "new_arith": 14,
 "new_p4d": 4,
 "p3_reused": 93,
 "register_rows": 11,
 "text_found": 32,
 "text_locators": 32
}
