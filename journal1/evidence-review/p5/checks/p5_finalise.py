"""J1-P5 finaliser (new script, D-029). Stdlib only; imports no repository code.
Compares logs/integrity_before.tsv with logs/integrity_after.tsv and the cache inventories, writes 16_INTEGRITY_COMPARISON.json,
02_EXECUTION_LOG.md and SHA256SUMS.txt (all files under p5/ except SHA256SUMS.txt).
Usage (repository root): python3 -I -B journal1/evidence-review/p5/checks/p5_finalise.py
"""
import csv, hashlib, json, os

P5 = os.path.join("journal1", "evidence-review", "p5")
L = os.path.join(P5, "logs")


def tsv(p):
    return {r["path"]: r for r in csv.DictReader(open(p, encoding="utf-8"), delimiter="\t")}


def rd(n):
    p = os.path.join(L, n)
    return open(p, encoding="utf-8").read().strip() if os.path.exists(p) else "(absent)"


b, a = tsv(os.path.join(L, "integrity_before.tsv")), tsv(os.path.join(L, "integrity_after.tsv"))
changed = sorted(p for p in b if p in a and (b[p]["sha256"] != a[p]["sha256"] or b[p]["bytes"] != a[p]["bytes"]))
mtime = sorted(p for p in b if p in a and b[p]["mtime"] != a[p]["mtime"])
missing, added = sorted(set(b) - set(a)), sorted(set(a) - set(b))
cb, ca, db, da = rd("caches_before.txt"), rd("caches_after.txt"), rd("cache_dirs_before.txt"), rd("cache_dirs_after.txt")
roots = {}
for p in b:
    if p.startswith("journal1/evidence-review/p4/"):
        k = "journal1/evidence-review/p4"
    elif p.startswith("journal1"):
        k = "journal1/evidence-review (other)"
    else:
        k = p.split("/")[0]
    roots[k] = roots.get(k, 0) + 1
cmp_ = dict(files_before=len(b), files_after=len(a), per_root=roots, approved_pdfs_in_scope=sum(1 for p in b if p.startswith("papers/sources/")),
            hash_or_size_changed=changed, mtime_changed=mtime, missing=missing, added=added, cache_dirs=db.splitlines(), cache_dirs_identical=db == da,
            cache_files=len(cb.splitlines()), caches_identical=cb == ca,
            verdict="UNCHANGED" if not (changed or mtime or missing or added) and cb == ca and db == da else "CHANGED")
json.dump(cmp_, open(os.path.join(P5, "16_INTEGRITY_COMPARISON.json"), "w"), indent=1)
s = json.load(open(os.path.join(P5, "outputs", "p5_summary.json")))
log = f"""
# 02 Execution log (J1_P5_EVIDENCE_v0.1)

**Authority.** D-029 (N-051, approved 2026-11-23 00:20 +08:00): J1_P5_TASK_v0.2 with Q1-Q13, L1-L6 and Option B. Executed by Claude, the local agent, on the device bridge, with PDF viewing in the agent workspace.

## Git and environment before
```
{rd('git_state_before.txt')}
```

## Commands
1. `mkdir -p journal1/evidence-review/p5/{{checks,logs,outputs}}`
2. `checks/p5_hash_tree.py` was created as a text copy of the frozen P4 hash-tree source, with `sed` plus a short stdin Python string replacement (run with `python3 -I -B`) that adds the four approved PDFs. The P4 file was read, not run.
   - **Disclosure:** the same shell call also contained an empty `python3 -` invocation that received no input, executed no code and imported nothing. It was not run with `-I -B`. Cache inventories before and after are identical.
3. `python3 -I -B journal1/evidence-review/p5/checks/p5_hash_tree.py journal1/evidence-review/p5/logs/integrity_before.tsv`, covering 1,141 protected files plus the four approved PDFs. Paths, sizes, SHA-256 and mtimes were recorded **before any page was read** (L1).
4. Cache directories and hashes were written to `logs/cache_dirs_before.txt` and `logs/caches_before.txt`. `GIT_OPTIONAL_LOCKS=0 git ls-files -s` was written to `logs/git_blobs.tsv`.
5. **PDF reading (Option B, L3):**
   - The four PDFs were staged as copies to the agent workspace (container, outside the repository), and their SHA-256 values were verified equal to the originals (`logs/pdf_copy_verification.tsv`, `logs/staged_copy_sha.json`).
   - `pdftotext -layout` ran on the copies into container `/tmp/p5_pdf/`, as a locating aid outside the repository.
   - Only the pages listed in 09 were examined.
   - No other PDF, `notes/` or Markdown conversion was opened.
6. `python3 -I -B journal1/evidence-review/p5/checks/p5_build.py`. rc {rd('build.rc')}; stdout `{rd('build.stdout')}`; stderr `{rd('build.stderr') or '(empty)'}`
7. After-snapshot of integrity, caches and git state.
8. `python3 -I -B journal1/evidence-review/p5/checks/p5_finalise.py`

Read-only text tools (`sed -n`, `grep`, `ls`, `find`) were used on frozen documents at the line ranges listed in 01.

## Prohibited actions NOT performed
- No pre-existing repository `.py` was run or imported. P0-P4 scripts were read as text only.
- No experiment, classifier, simulation, network call, URL visit, install or raw data rows.
- No frozen file, package, manuscript or code changed; no cache cleaned.
- `/tmp/p3_post_commit.tsv` and `/tmp/p4_post_commit.tsv` were not touched. No push or merge.

## Integrity
- **Files:** {cmp_['files_before']} before, {cmp_['files_after']} after, including {cmp_['approved_pdfs_in_scope']} approved PDFs.
- **Per root:** {json.dumps(roots, sort_keys=True)}.
- **Changes:** hash or size changed {len(changed)}; mtime changed {len(mtime)}; missing {len(missing)}; added {len(added)}.
- **Cache directories:** {len(cmp_['cache_dirs'])}, identical {cmp_['cache_dirs_identical']}.
- **Cache files:** {cmp_['cache_files']}, identical {cmp_['caches_identical']}.
- **Verdict:** {cmp_['verdict']}.

## Git after (before the commit)
```
{rd('git_state_after.txt')}
```

## Temporary file
`/tmp/p5_post_commit.tsv` is a post-commit integrity re-hash on the device VM. Its final status is recorded in the hand-off. It is left in place.

## Result summary
{json.dumps(s, indent=1, sort_keys=True)}
"""
open(os.path.join(P5, "02_EXECUTION_LOG.md"), "w", encoding="utf-8").write(log.strip() + "\n")
lines = []
for dp, dn, fn in os.walk(P5):
    dn.sort()
    for f in sorted(fn):
        p = os.path.join(dp, f)
        rel = os.path.relpath(p, P5)
        if rel != "SHA256SUMS.txt":
            lines.append(f"{hashlib.sha256(open(p, 'rb').read()).hexdigest()}  {rel}")
open(os.path.join(P5, "SHA256SUMS.txt"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
print(cmp_["verdict"], len(lines), "files summed")
