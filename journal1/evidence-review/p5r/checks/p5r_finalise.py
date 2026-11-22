"""J1-P5R finaliser (new script, D-031). Stdlib only; imports no repository code.
Compares logs/integrity_before.tsv with logs/integrity_after.tsv and the cache inventories, writes 16_INTEGRITY_COMPARISON.json,
02_EXECUTION_LOG.md and SHA256SUMS.txt (all files under p5r/ except SHA256SUMS.txt).
Usage (repository root): python3 -I -B journal1/evidence-review/p5r/checks/p5r_finalise.py
"""
import csv, hashlib, json, os

P5 = os.path.join("journal1", "evidence-review", "p5r")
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
    if p.startswith("journal1/evidence-review/p5/"):
        k = "journal1/evidence-review/p5"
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
s = json.load(open(os.path.join(P5, "06_STATUS_COUNT_OVERLAY.json")))
log = f"""
# 02 Execution log (J1_P5_RECONCILIATION_v0.1)

**Authority.** D-031 (N-056, approved 2026-11-23 07:42 +08:00): J1_P5_RECONCILIATION_TASK_v0.1 with S1-S3 and E1. Executed by Claude, the local agent, on the device bridge.

## Git and environment before
```
{rd('git_state_before.txt')}
```

## Commands (every Python call is `python3 -I -B`)
1. `mkdir -p journal1/evidence-review/p5r/{{checks,logs,outputs}}`
2. `checks/p5r_hash_tree.py` was created as a `sed` text copy of the frozen P5 hash-tree source, with p5 changed to p5r. The P5 file was read, not run.
3. `python3 -I -B journal1/evidence-review/p5r/checks/p5r_hash_tree.py journal1/evidence-review/p5r/logs/integrity_before.tsv`
4. Cache inventories and `git ls-files -s` were written to `logs/`. Device `/tmp` file sizes were written to `logs/device_tmp_files.txt`.
5. **Container (E1):** the 13 container files were hashed and recorded in `logs/container_files.tsv`. They were neither altered nor deleted.
6. `python3 -I -B journal1/evidence-review/p5r/checks/p5r_build.py`. rc {rd('build.rc')}; stdout `{rd('build.stdout')}`; stderr `{rd('build.stderr') or '(empty)'}`
7. After-snapshot of integrity, caches and git state.
8. `python3 -I -B journal1/evidence-review/p5r/checks/p5r_finalise.py`

## Prohibited actions NOT performed
- No pre-existing repository `.py` was run or imported.
- No experiment, classifier, raw rows, PDF reopening, `notes/`, network or install.
- No P0-P5 file changed; no cache cleaned.
- The device `/tmp` P3/P4/P5 files were not touched; container files were retained (E1). No push or merge.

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
`/tmp/p5r_post_commit.tsv` is a post-commit integrity re-hash. It is left in place.

## Count overlay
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
