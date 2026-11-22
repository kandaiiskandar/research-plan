# DSC-07 execution log

- **Authority:** D-023 (N-030), approved by the researcher on 2026-11-22 at 20:19 +08:00 (re-sent at 22:12; not re-recorded). Task: J1_DSC07_TASK_v0.2.
- **Executor:** Claude (local agent), on the device VM with the repository mounted from the researcher's Mac. Python 3.10.12.
- **Repository:** branch `j1/manuscript-v2-evidence-review`; HEAD `2b916aed49f9e30f991813c12f53432153143fb9`; frozen base `bb0dfc9` verified as an ancestor; working tree clean at start.
- **Python flags:** every Python call used `python3 -I -B`. `-B` is the operative bytecode control, since `-I` ignores `PYTHONDONTWRITEBYTECODE`.

| Step | UTC | Action | Result |
|---|---|---|---|
| E-01 | 12:20:01 | `git rev-parse HEAD`, branch, `status --porcelain`, `merge-base --is-ancestor bb0dfc9 HEAD` (GIT_OPTIONAL_LOCKS=0) | 2b916ae, clean, ANCESTOR_OK |
| E-02 | 12:20 | `python3 -I -B checks/dsc07_hash_tree.py logs/integrity_before.tsv` (unchanged copy of the P2 hash script) | 755 files; byte-identical to the P2 baseline `p2/logs/integrity_before.tsv` |
| E-03 | 12:20 | cache inventory (.pytest_cache file hashes and every `__pycache__`/`.pyc`) | `logs/caches_before.txt`, identical to the P2 inventory |
| E-04 | 12:21 onward | Staged the 45 tracked files of the three Step folders into the cloud workspace for reading. R2, R3 and R4 read in full with a whole-file reader; supporting CSV/JSON/log files read; `.py` files read as text only | no execution of any A18.1 file |
| E-05 | — | Read-only checks of cited source lines (`sed -n`/`grep` on scripts, review v8, `requirements-aai-2026.txt`) | inputs to the facts library |
| E-06 | — | `logs/git_provenance.tsv`: for 61 files (45 Step 2–4 tracked files, 16 cited sources and inputs), `git rev-parse HEAD:<path>`, first and last commit via `git log` | read-only |
| E-07 | before 14:20:46 (runs 1–2) | `python3 -I -B checks/dsc07_build.py` | surfaced 1 check-expression error and 16 coverage gaps; unit files corrected |
| E-08 | 14:20:46 (run 3) | same build | exit 0; 361 units; 0 check errors; 0 unindexed lines; 643/643 numeric tokens assigned |
| E-09 | 14:24 (run 4) | same build, determinism check | outputs byte-identical to run 3 (`sha256sum -c`) |
| E-10 | 14:24:30 | `dsc07_hash_tree.py logs/integrity_after.tsv`; `cmp` with before | INTEGRITY_IDENTICAL: hashes, sizes and mtimes of all 755 files |
| E-11 | 14:24 | cache inventory after; `cmp` | CACHES_IDENTICAL; `git status` shows only `?? journal1/evidence-review/dsc07/`; `git diff --stat HEAD` empty |
| E-12 | after E-11 | hand-authored files 00, 02, 06, 07, 10, 11, 12, 13 written; SHA256SUMS.txt generated | p2 and frozen files untouched |

**Not run:** any `.py` file in the A18.1 Step 2–4 folders (`audit_step2.py`, `08_reconstruction_reference.py`, `09_test_reconstruction.py`, `independent_reproduce.py`); any canonical script; the classifier; `g_t`; `threshold_sensitivity.py`; acquisition or solar builders; tests; any package install or network call. No raw data row was opened.

**Deviation:** none from the approved task. The audit units in `checks/dsc07_units_r*.py` were corrected between build runs 1–3 (two check expressions; 16 token or line-coverage gaps). Those were edits to new P2-local code only.

**E-13 (final, after all package files were written):** the hash tree was recomputed to the VM scratch path `/tmp/dsc07_final.tsv`, outside the repository and the researcher's folders. It is byte-identical to `logs/integrity_before.tsv`. `SHA256SUMS.txt` was then regenerated over every file except itself (31 entries, 32 files). `logs/build.stderr` is a 0-byte file (no stderr).
