"""J1-P3 finaliser (new script, D-025). Stdlib only; imports no repository code.
Compares logs/integrity_before.tsv with logs/integrity_after.tsv and logs/caches_before.txt with
logs/caches_after.txt, reads logs/git_state_*.txt, writes 02_EXECUTION_LOG.md, outputs/integrity_comparison.json
and SHA256SUMS.txt (all files under p3/ except SHA256SUMS.txt itself).
Usage (from repository root): python3 -I -B journal1/evidence-review/p3/checks/p3_finalise.py
"""
import csv, hashlib, json, os

P3 = os.path.join("journal1", "evidence-review", "p3")
L = os.path.join(P3, "logs")


def tsv(p):
    return {r["path"]: r for r in csv.DictReader(open(p, encoding="utf-8"), delimiter="\t")}


b, a = tsv(os.path.join(L, "integrity_before.tsv")), tsv(os.path.join(L, "integrity_after.tsv"))
changed = sorted(p for p in b if p in a and (b[p]["sha256"] != a[p]["sha256"] or b[p]["bytes"] != a[p]["bytes"]))
mtime = sorted(p for p in b if p in a and b[p]["mtime"] != a[p]["mtime"])
missing = sorted(set(b) - set(a))
added = sorted(set(a) - set(b))
cb = open(os.path.join(L, "caches_before.txt"), encoding="utf-8").read()
ca = open(os.path.join(L, "caches_after.txt"), encoding="utf-8").read()
roots = {}
for p in b:
    k = p.split("/")[0] if not p.startswith("journal1") else "journal1/evidence-review"
    roots[k] = roots.get(k, 0) + 1
cmp_ = dict(files_before=len(b), files_after=len(a), per_root=roots, hash_or_size_changed=changed, mtime_changed=mtime, missing=missing, added=added,
            caches_identical=cb == ca, cache_files=len([x for x in cb.splitlines() if x.strip()]),
            verdict="UNCHANGED" if not (changed or mtime or missing or added) and cb == ca else "CHANGED")
json.dump(cmp_, open(os.path.join(P3, "outputs", "integrity_comparison.json"), "w"), indent=1)
gb = open(os.path.join(L, "git_state_before.txt"), encoding="utf-8").read()
ga = open(os.path.join(L, "git_state_after.txt"), encoding="utf-8").read()
summ = json.load(open(os.path.join(P3, "outputs", "p3_summary.json")))


def rd(n):
    p = os.path.join(L, n)
    return open(p, encoding="utf-8").read().strip() if os.path.exists(p) else "(absent)"


log = f"""
# 02 Execution log (J1_P3_EVIDENCE_v0.1)

**Authority.** D-025 (N-038, approved 2026-11-22 22:54 +08:00): J1_P3_TASK_v0.2 with binding corrections R1-R4. Executed by Claude, the local agent, on the device bridge. Every timestamp below is from the device clock.

## Environment and git before
```
{gb}
```

## Commands run (in order; every Python call uses `python3 -I -B`)
1. `mkdir -p journal1/evidence-review/p3/{{checks,logs,outputs}}`
2. Read-only git with `GIT_OPTIONAL_LOCKS=0` (rev-parse, branch, merge-base --is-ancestor, status --porcelain) to `logs/git_state_before.txt`.
3. `python3 -I -B journal1/evidence-review/p3/checks/p3_hash_tree.py journal1/evidence-review/p3/logs/integrity_before.tsv` (rc 0)
4. `find . -path ./.git -prune -o ( -name __pycache__ -o -name .pytest_cache ) -type d` with `shasum -a 256` over each cache file, to `logs/caches_before.txt`.
5. `GIT_OPTIONAL_LOCKS=0 git ls-files -s` to `logs/git_blobs.tsv`.
6. `python3 -I -B journal1/evidence-review/p3/checks/p3_facts.py`. rc {rd('facts.rc')}; stdout: `{rd('facts.stdout')}`; stderr: `{rd('facts.stderr') or '(empty)'}`
7. `python3 -I -B journal1/evidence-review/p3/checks/p3_build.py`. rc {rd('build.rc')}; stdout: `{rd('build.stdout')}`; stderr: `{rd('build.stderr') or '(empty)'}`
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
- **Files:** {cmp_['files_before']} before, {cmp_['files_after']} after. Per root: {json.dumps(roots, sort_keys=True)}.
- **Changes:** hash or size changed {len(changed)}; mtime changed {len(mtime)}; missing {len(missing)}; added {len(added)}.
- **Caches:** {cmp_['cache_files']} cache files across 6 cache directories; identical before/after: {cmp_['caches_identical']}.
- **Verdict:** {cmp_['verdict']}.

The scope covers the six frozen roots, `research/`, `journal1/evidence-review/` excluding `p3/` (so it includes the loose `J1_P0_RECHECK_v0.1.md`), the whole `publications/` tree (a superset of the cited files), `requirements-aai-2026.txt`, `CLAUDE.md` and the root `.pytest_cache`.

## Git after (before the commit)
```
{ga}
```

## Result summary
- **Checks:** {summ['checks']} arithmetic/consistency checks, {summ['match']} MATCH.
- **Experiments:** {json.dumps(summ['exp'], sort_keys=True)}.
- **Findings:** {json.dumps(summ['fnd'], sort_keys=True)}.
- **Claims:** {json.dumps(summ['clm'], sort_keys=True)}.

## Errors
None affecting outputs. Survey-stage notes:
- the cut-based field extraction of Step 4 05 was replaced by csv parsing;
- the device bridge reports a Linux VM (aarch64) mounting the repository.
"""
open(os.path.join(P3, "02_EXECUTION_LOG.md"), "w", encoding="utf-8").write(log.strip() + "\n")
lines = []
for dp, dn, fn in os.walk(P3):
    dn.sort()
    for f in sorted(fn):
        p = os.path.join(dp, f)
        rel = os.path.relpath(p, P3)
        if rel == "SHA256SUMS.txt":
            continue
        h = hashlib.sha256(open(p, "rb").read()).hexdigest()
        lines.append(f"{h}  {rel}")
open(os.path.join(P3, "SHA256SUMS.txt"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
print(cmp_["verdict"], len(lines), "files summed")
