# 02 Execution log (J1_P5_EVIDENCE_v0.1)

**Authority.** D-029 (N-051, approved 2026-11-23 00:20 +08:00): J1_P5_TASK_v0.2 with Q1-Q13, L1-L6 and Option B. Executed by Claude, the local agent, on the device bridge, with PDF viewing in the agent workspace.

## Git and environment before
```
2026-11-22T16:21:23+00:00
ecc9d7eec96b0192705306f926688a358cd50c5a
8d1f19d09fd46c0f87383c79fc58e89b08ceca3e
j1/manuscript-v2-evidence-review
ancestor_ok
fatal: no upstream configured for branch 'j1/manuscript-v2-evidence-review'
?? journal1/evidence-review/p5/checks/p5_hash_tree.py
?? journal1/evidence-review/p5/logs/git_state_before.txt
Python 3.10.12
```

## Commands
1. `mkdir -p journal1/evidence-review/p5/{checks,logs,outputs}`
2. `checks/p5_hash_tree.py` was created as a text copy of the frozen P4 hash-tree source, with `sed` plus a short stdin Python string replacement (run with `python3 -I -B`) that adds the four approved PDFs. The P4 file was read, not run.
   - **Disclosure:** the same shell call also contained an empty `python3 -` invocation that received no input, executed no code and imported nothing. It was not run with `-I -B`. Cache inventories before and after are identical.
3. `python3 -I -B journal1/evidence-review/p5/checks/p5_hash_tree.py journal1/evidence-review/p5/logs/integrity_before.tsv`, covering 1,141 protected files plus the four approved PDFs. Paths, sizes, SHA-256 and mtimes were recorded **before any page was read** (L1).
4. Cache directories and hashes were written to `logs/cache_dirs_before.txt` and `logs/caches_before.txt`. `GIT_OPTIONAL_LOCKS=0 git ls-files -s` was written to `logs/git_blobs.tsv`.
5. **PDF reading (Option B, L3):**
   - The four PDFs were staged as copies to the agent workspace (container, outside the repository), and their SHA-256 values were verified equal to the originals (`logs/pdf_copy_verification.tsv`, `logs/staged_copy_sha.json`).
   - `pdftotext -layout` ran on the copies into container `/tmp/p5_pdf/`, as a locating aid outside the repository.
   - Only the pages listed in 09 were examined.
   - No other PDF, `notes/` or Markdown conversion was opened.
6. `python3 -I -B journal1/evidence-review/p5/checks/p5_build.py`. rc 0; stdout `built {'assumptions': 63, 'status': {'RESEARCHER_DEFINED': 12, 'DOCUMENTED_SOURCE': 11, 'TRANSFER_EXTRAPOLATED': 5, 'UNVERIFIED': 11, 'CONFLICTING': 11, 'DIRECTLY_VERIFIED_WITHIN_RECORD': 6, 'NOT_IMPLEMENTED': 5, 'NOT_APPLICABLE': 2}, 'priority': {'MEDIUM': 19, 'HIGH': 15, 'CRITICAL': 8, 'LOW': 21}, 'literature_passages': 18, 'other_citations': 10, 'expert_questions': 5, 'new_p5d': 9, 'inherited': 29, 'linked': 8, 'claims': 13}`; stderr `(empty)`
7. After-snapshot of integrity, caches and git state.
8. `python3 -I -B journal1/evidence-review/p5/checks/p5_finalise.py`

Read-only text tools (`sed -n`, `grep`, `ls`, `find`) were used on frozen documents at the line ranges listed in 01.

## Prohibited actions NOT performed
- No pre-existing repository `.py` was run or imported. P0-P4 scripts were read as text only.
- No experiment, classifier, simulation, network call, URL visit, install or raw data rows.
- No frozen file, package, manuscript or code changed; no cache cleaned.
- `/tmp/p3_post_commit.tsv` and `/tmp/p4_post_commit.tsv` were not touched. No push or merge.

## Integrity
- **Files:** 1145 before, 1145 after, including 4 approved PDFs.
- **Per root:** {".pytest_cache": 4, "CLAUDE.md": 1, "data": 405, "docs": 206, "governance": 9, "journal1/evidence-review (other)": 173, "journal1/evidence-review/p4": 39, "papers": 4, "publications": 121, "requirements-aai-2026.txt": 1, "research": 47, "research_audits": 101, "scripts": 31, "tests": 3}.
- **Changes:** hash or size changed 0; mtime changed 0; missing 0; added 0.
- **Cache directories:** 6, identical True.
- **Cache files:** 11, identical True.
- **Verdict:** UNCHANGED.

## Git after (before the commit)
```
2026-11-22T16:30:07+00:00
ecc9d7eec96b0192705306f926688a358cd50c5a
j1/manuscript-v2-evidence-review
untracked p5 files: 33
```

## Temporary file
`/tmp/p5_post_commit.tsv` is a post-commit integrity re-hash on the device VM. Its final status is recorded in the hand-off. It is left in place.

## Result summary
{
 "assumptions": 63,
 "claims": 13,
 "expert_questions": 5,
 "inherited": 29,
 "linked": 8,
 "literature_passages": 18,
 "new_p5d": 9,
 "other_citations": 10,
 "priority": {
  "CRITICAL": 8,
  "HIGH": 15,
  "LOW": 21,
  "MEDIUM": 19
 },
 "status": {
  "CONFLICTING": 11,
  "DIRECTLY_VERIFIED_WITHIN_RECORD": 6,
  "DOCUMENTED_SOURCE": 11,
  "NOT_APPLICABLE": 2,
  "NOT_IMPLEMENTED": 5,
  "RESEARCHER_DEFINED": 12,
  "TRANSFER_EXTRAPOLATED": 5,
  "UNVERIFIED": 11
 }
}
