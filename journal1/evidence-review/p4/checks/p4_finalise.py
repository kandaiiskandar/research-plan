"""J1-P4 finaliser (new script, D-027). Stdlib only; imports no repository code.
Compares logs/integrity_before.tsv with logs/integrity_after.tsv and the cache inventories, writes 15_INTEGRITY_COMPARISON.json,
02_EXECUTION_LOG.md and SHA256SUMS.txt (all files under p4/ except SHA256SUMS.txt).
Usage (repository root): python3 -I -B journal1/evidence-review/p4/checks/p4_finalise.py
"""
import csv, hashlib, json, os

P4 = os.path.join("journal1", "evidence-review", "p4")
L = os.path.join(P4, "logs")


def tsv(p):
    return {r["path"]: r for r in csv.DictReader(open(p, encoding="utf-8"), delimiter="\t")}


def rd(n):
    p = os.path.join(L, n)
    return open(p, encoding="utf-8").read().strip() if os.path.exists(p) else "(absent)"


b, a = tsv(os.path.join(L, "integrity_before.tsv")), tsv(os.path.join(L, "integrity_after.tsv"))
changed = sorted(p for p in b if p in a and (b[p]["sha256"] != a[p]["sha256"] or b[p]["bytes"] != a[p]["bytes"]))
mtime = sorted(p for p in b if p in a and b[p]["mtime"] != a[p]["mtime"])
missing, added = sorted(set(b) - set(a)), sorted(set(a) - set(b))
cb, ca = rd("caches_before.txt"), rd("caches_after.txt")
db, da = rd("cache_dirs_before.txt"), rd("cache_dirs_after.txt")
roots = {}
for p in b:
    k = p.split("/")[0] if not p.startswith("journal1") else ("journal1/evidence-review/p3" if p.startswith("journal1/evidence-review/p3/") else "journal1/evidence-review (other)")
    roots[k] = roots.get(k, 0) + 1
cmp_ = dict(files_before=len(b), files_after=len(a), per_root=roots, hash_or_size_changed=changed, mtime_changed=mtime, missing=missing, added=added,
            cache_dirs_before=db.splitlines(), cache_dirs_identical=db == da, cache_files=len(cb.splitlines()), caches_identical=cb == ca,
            p3_files_in_scope=roots.get("journal1/evidence-review/p3", 0),
            verdict="UNCHANGED" if not (changed or mtime or missing or added) and cb == ca and db == da else "CHANGED")
json.dump(cmp_, open(os.path.join(P4, "15_INTEGRITY_COMPARISON.json"), "w"), indent=1)
s = json.load(open(os.path.join(P4, "outputs", "p4_summary.json")))
log = f"""
# 02 Execution log (J1_P4_EVIDENCE_v0.1)

**Authority.** D-027 (N-045, approved 2026-11-22 23:37 +08:00): J1_P4_TASK_v0.2 with M1-M12 and K1-K6. Executed by Claude, the local agent, on the device bridge.

## Git and environment before
```
{rd('git_state_before.txt')}
```

## Commands (every Python call is `python3 -I -B`)
1. `mkdir -p journal1/evidence-review/p4/{{checks,logs,outputs}}`
2. Read-only git with `GIT_OPTIONAL_LOCKS=0`, written to `logs/git_state_before.txt`.
3. `checks/p4_hash_tree.py` was written as a copy of the frozen P3 hash-tree source, made with `sed` and with p3 changed to p4. The P3 file was read, not run.
4. `python3 -I -B journal1/evidence-review/p4/checks/p4_hash_tree.py journal1/evidence-review/p4/logs/integrity_before.tsv`
5. Cache directories (`find`) and their file hashes (`shasum -a 256`) were written to `logs/cache_dirs_before.txt` and `logs/caches_before.txt`.
6. `GIT_OPTIONAL_LOCKS=0 git ls-files -s`, written to `logs/git_blobs.tsv`.
7. `python3 -I -B journal1/evidence-review/p4/checks/p4_facts.py`. rc {rd('facts.rc')}; stdout `{rd('facts.stdout')}`; stderr `{rd('facts.stderr') or '(empty)'}`
8. `python3 -I -B journal1/evidence-review/p4/checks/p4_build.py`. rc {rd('build.rc')}; stdout `{rd('build.stdout')}`; stderr `{rd('build.stderr') or '(empty)'}`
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
- **Files:** {cmp_['files_before']} before, {cmp_['files_after']} after, including {cmp_['p3_files_in_scope']} P3 files.
- **Per root:** {json.dumps(roots, sort_keys=True)}.
- **Changes:** hash or size changed {len(changed)}; mtime changed {len(mtime)}; missing {len(missing)}; added {len(added)}.
- **Cache directories:** {len(cmp_['cache_dirs_before'])}, identical {cmp_['cache_dirs_identical']}.
- **Cache files:** {cmp_['cache_files']}, identical {cmp_['caches_identical']}.
- **Verdict:** {cmp_['verdict']}.

## Git after (before the commit)
```
{rd('git_state_after.txt')}
```

## Temporary file (K6)
The single permitted `/tmp` file is `/tmp/p4_post_commit.tsv`. Its purpose is a post-commit integrity re-check. Its final status is recorded in the hand-off. It is left in place, because deletion is not authorised.

## Result summary
{json.dumps(s, indent=1, sort_keys=True)}
"""
open(os.path.join(P4, "02_EXECUTION_LOG.md"), "w", encoding="utf-8").write(log.strip() + "\n")
lines = []
for dp, dn, fn in os.walk(P4):
    dn.sort()
    for f in sorted(fn):
        p = os.path.join(dp, f)
        rel = os.path.relpath(p, P4)
        if rel != "SHA256SUMS.txt":
            lines.append(f"{hashlib.sha256(open(p, 'rb').read()).hexdigest()}  {rel}")
open(os.path.join(P4, "SHA256SUMS.txt"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
print(cmp_["verdict"], len(lines), "files summed")
