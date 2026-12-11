"""J1-P6 finaliser (new script, D-035). Stdlib only; imports no repository code.
Compares logs/integrity_before.tsv with logs/integrity_after.tsv and the cache inventories; writes 16_INTEGRITY_COMPARISON.json,
02_EXECUTION_LOG.md, 00_README.md, 14_REPRODUCIBILITY.md and SHA256SUMS.txt (all files under p6/ except SHA256SUMS.txt).
Usage (repository root): python3 -I -B journal1/evidence-review/p6/checks/p6_finalise.py
"""
import csv, hashlib, json, os

R = os.path.join("journal1", "evidence-review", "p6")
L = os.path.join(R, "logs")
HDR_MD = "scientific_approval: false | eligibility_is_not_approval: true | No statement in this document is an approved scientific claim."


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
    k = "journal1/evidence-review/p5r" if p.startswith("journal1/evidence-review/p5r/") else ("journal1/evidence-review (other)" if p.startswith("journal1") else p.split("/")[0])
    roots[k] = roots.get(k, 0) + 1
cmp_ = dict(files_before=len(b), files_after=len(a), expected=1216, per_root=roots,
            option_b_pdfs_in_scope=sum(1 for p in b if p.startswith("papers/sources/") and ("Implementing" in p or "Guaranteed" in p or "Architectural tactics" in p or "Shielded" in p)),
            oi1_notes_in_scope=sum(1 for p in b if p.startswith("notes/")), p5_approved_pdfs_in_scope=sum(1 for p in b if p.startswith("papers/sources/")) - 4,
            hash_or_size_changed=changed, mtime_changed=mtime, missing=missing, added=added, cache_dirs=db.splitlines(), cache_dirs_identical=db == da,
            cache_files=len(cb.splitlines()), caches_identical=cb == ca,
            verdict="UNCHANGED" if not (changed or mtime or missing or added) and cb == ca and db == da and len(b) == 1216 else "CHANGED_OR_SCOPE_MISMATCH")
json.dump(cmp_, open(os.path.join(R, "16_INTEGRITY_COMPARISON.json"), "w"), indent=1)
s = json.load(open(os.path.join(R, "outputs", "p6_summary.json")))
ck = list(csv.DictReader(open(os.path.join(R, "outputs", "p6_checks.csv"), encoding="utf-8")))
nm = sum(1 for c in ck if c["outcome"] == "MATCH")

log = f"""# 02 Execution log (J1_P6_EVIDENCE_v0.1)

**Authority.** D-035 (N-064, approved 2026-11-23 08:52 +08:00): J1_P6_TASK_v0.3 (documentation correction r1), with conditions 1-9, D-033 and D-034 (OI-1, C1, C2). Executed by Claude, the local agent, on the device bridge.

## Git and environment before
```
{rd('git_state_before.txt')}
```

## Steps
Every Python call is `python3 -I -B` and runs a new p6/ script.

1. **Read-only git state.** `GIT_OPTIONAL_LOCKS=0`. HEAD `56e41df`, parent `a72a624`, clean, no upstream.
2. **Set up p6/.** `mkdir -p journal1/evidence-review/p6/{{checks,logs,outputs}}`. `checks/p6_hash_tree.py` is a new text derivative of the P5R hash-tree source, extended with B1-B4 and the four OI-1 notes files. The P5R file was read, not run.
3. **Integrity baseline.** `python3 -I -B journal1/evidence-review/p6/checks/p6_hash_tree.py journal1/evidence-review/p6/logs/integrity_before.tsv` gave **1,216 files**, as expected. The B1-B4 PDFs and the four notes files were hashed here, **before reading**.
4. **Cache and device inventories.** Cache inventories (6 directories, 11 files), `git ls-files -s` and the sizes of device `/tmp` files.
5. **Frozen checksums.** `shasum -c` over the P3, P4, P5 and P5R SHA256SUMS: 0 failing.
6. **Frozen matrices.** Staged into the agent container and read. The four OI-1 notes files were read for passage location only.
7. **Passage plan.** `07b_P6_PASSAGE_PLAN.csv` (15 comparisons, each with a frozen locator) was written and placed on the device at {rd('passage_plan_timestamp.txt')}. This was **before any PDF was opened**.
8. **PDF reading.** B1-B4 were staged into the container. The staged copies' hashes equal the originals. `pdftotext -layout` extraction was searched only for the planned targets. Working files are recorded in 17.
9. **M11 comparison.** The Drive control document (`143g1n57…`) section 2 was read via the Drive connector and compared with lock section E.
10. **Build.** `python3 -I -B journal1/evidence-review/p6/checks/p6_build.py`. rc {rd('build.rc')}; stdout `{rd('build.stdout')}`; stderr `{rd('build.stderr') or '(empty)'}`.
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
- **Files:** {cmp_['files_before']} before, {cmp_['files_after']} after (expected 1,216).
- **Per root:** {json.dumps(roots, sort_keys=True)}.
- **Scope extensions:** Option B PDFs {cmp_['option_b_pdfs_in_scope']}; OI-1 notes {cmp_['oi1_notes_in_scope']}.
- **Changes:** hash or size changed {len(changed)}; mtime changed {len(mtime)}; missing {len(missing)}; added {len(added)}.
- **Caches:** {len(cmp_['cache_dirs'])} directories, identical {cmp_['cache_dirs_identical']}; {cmp_['cache_files']} files, identical {cmp_['caches_identical']}.
- **Verdict:** {cmp_['verdict']}.

## Git after (before the commit)
```
{rd('git_state_after.txt')}
```

## Checks
{len(ck)} checks; {nm} MATCH. See `outputs/p6_checks.csv`.
"""
open(os.path.join(R, "02_EXECUTION_LOG.md"), "w", encoding="utf-8").write(log)

readme = f"""{HDR_MD}

# J1_P6_EVIDENCE_v0.1: Journal 1 contribution eligibility and RQ mapping (Pass 6)

**Status:** agent-reported. Executed under D-035 against J1_P6_TASK_v0.3. Awaiting the N-066 independent review and the researcher's decision.

## Audit outcome (C1)
**Agent-proposed outcome: ACCEPT_WITH_PRIOR_ART_LIMITATION** (contribution-eligibility audit only).
- All 15 planned passages of B1-B4 were read and checked.
- The non-identification wording for Gap A and Gap B still rests on project summaries plus four targeted PDFs, not on a systematic review.
- This outcome classifies the audit only. It does **not** verify the wider literature, and it approves no claim.

## Prior-art status (C1, section 7.1; reported separately)
- **(a) Passage results:** {json.dumps(s['passage'])} (07; `outputs/p6_passage_results.csv`).
  - PC-11 is CONTRADICTED: Indykov et al. Table 3 has no Safety row, so "AT11 -> Safety = 0" is unsupported (P6D-01).
  - PC-02, PC-06, PC-08, PC-09 and PC-14 are QUALIFIED (P6D-02..P6D-04).
- **(b) Standing statement:** "Prior-art review in Pass 6 is limited to targeted passages of four approved PDFs plus project summaries. It is not a systematic or complete literature review; the wider literature has not been verified."
- **(c) Unresolved, carried open:**
  - TSO-C151c, Bauer 2011, Taleb 2023, Manski 1990/1997 and Manski & Pepper 2000 are NOT_LOCATED.
  - AC 20-151C is SECONDARY_SUMMARY_ONLY.
  - Four comparison categories are NOT_LOCATED.
  - Summary-only and citation-only works.
  - F-065.
  - P6D-01..P6D-06.
- **(d) Novelty ceiling:** SOURCE_LIMITED_GAP. Every lock section A mechanism is KNOWN_MECHANISM.

## Coverage
- **Claims:** 13 CLM (04, 11, 15).
- **Findings and experiments:** 38 FND and 21 EXP (05).
- **Locked RQs:** three, verbatim (03).
- **Assumptions:** 66-row effective P5 view, with P5R supersession and D-032 conditions (`outputs/p6_effective_p5_view.csv`).
- **Negative and null results:** 31 P4 entries carried by reference (13).
- **Discrepancies:** all P5 10 discrepancies carried by reference, plus new P6D-01..06 (10).

## Eligibility summary
- **CLM:** {json.dumps(s['clm'])}
- **FND:** eligibility {json.dumps(s['fnd_eligibility'])}; placement {json.dumps(s['fnd_placement'])}
- **EXP:** eligibility {json.dumps(s['exp_eligibility'])}; placement {json.dumps(s['exp_placement'])}

## C2 approval-field schema
| Applies to | Rule |
|---|---|
| CSVs 03, 04, 05, 07, 09, 10, 11 | `scientific_approval=false` and `eligibility_is_not_approval=true` on every row; 11 also has `approved=false` |
| 15 | Both fields as JSON booleans on every claim, plus `scientific_claims_approved: 0` |
| Markdown 00, 06, 08, 12, 13 | Header line |
| Exempt (provenance and integrity records) | 01, 02, 07b, 14, 16, 17, SHA256SUMS.txt, checks/, logs/, outputs/ |

The builder validated these fields (check C2-schema). The finaliser checks the 00 header.

## Open decisions (not resolved)
- D-007/D-010
- D-009
- N-017
- N-018
- Decision requests DR-01..DR-03 (10).

**No scientific claim is approved.** No algorithmic novelty is inferred. Δ_L2 = P(CAUTION) is not interpreted as a governance or safety effect.

## Files
| File | Contents |
|---|---|
| 01 | Sources |
| 02 | Execution log and deviations |
| 03 | RQ clauses |
| 04 | CLM eligibility |
| 05 | FND/EXP inclusion |
| 06 | Baseline identity |
| 07 / 07b | Prior art / passage plan |
| 08 | Stress test |
| 09 | Domain boundary |
| 10 | Open decisions and barriers |
| 11 | Claim release |
| 12 | Synthesis |
| 13 | Limitations and non-claims |
| 14 | Reproducibility |
| 15 | Claims JSON |
| 16 | Integrity |
| 17 | External working files |
"""
open(os.path.join(R, "00_README.md"), "w", encoding="utf-8").write(readme)
assert open(os.path.join(R, "00_README.md"), encoding="utf-8").readline().strip() == HDR_MD
open(os.path.join(R, "14_REPRODUCIBILITY.md"), "w", encoding="utf-8").write(f"""# 14 Reproducibility

To rebuild, run from the repository root:

```
python3 -I -B journal1/evidence-review/p6/checks/p6_build.py
python3 -I -B journal1/evidence-review/p6/checks/p6_finalise.py
```

**Inputs.** Frozen saved evidence only (listed in 01 with sha256 and git blob), plus two agent records:
- `07b_P6_PASSAGE_PLAN.csv`, written before any PDF was opened;
- `logs/external_working_files.tsv`, the hashes of working copies.

The B1-B4 passage results are embedded in `p6_build.py` as paraphrases with page locators. They are the agent's reading, not a computation.

**What was not done.**
- No model reruns.
- No P3 or P4 numeric recheck; values are taken from frozen matrices.
- No independent classifier replication.
- The frozen P3, P4, P5 and P5R packages were verified by checksum (checks I-p3, I-p4, I-p5, I-p5r).

**Integrity:** {cmp_['verdict']} over {cmp_['files_before']} files, plus caches.
""")
lines = []
for dp, dn, fn in os.walk(R):
    dn.sort()
    for f in sorted(fn):
        p = os.path.join(dp, f)
        rel = os.path.relpath(p, R)
        if rel != "SHA256SUMS.txt":
            lines.append(f"{hashlib.sha256(open(p, 'rb').read()).hexdigest()}  {rel}")
open(os.path.join(R, "SHA256SUMS.txt"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
print(cmp_["verdict"], cmp_["files_before"], len(lines), "files summed")
