# J1-P2 Execution Log

Authority: D-021 (N-024), approved by the researcher at 2026-11-22 19:38 +08:00 for J1_P2_TASK_v0.2.
Executor: Claude (local agent). Environment: the Linux VM behind the device bridge, with the repository mounted from the researcher's Mac. Python 3.10.12, pandas 2.3.3 and numpy 2.2.6 (system dist-packages), on Linux 6.8.0 aarch64.
Branch `j1/manuscript-v2-evidence-review`; HEAD `883ce920974e8446b48ac07ea1c6156cf0810957`; working tree clean before execution (only `journal1/evidence-review/p2/` was untracked once created).

**Bytecode control.** Every Python call used `python3 -I -B`. `-B` is the operative control. `-I` implies `-E`, which ignores `PYTHONDONTWRITEBYTECODE`; where that variable was also set, it was redundant. The audit run recorded `sys.dont_write_bytecode = True`, `sys.flags.isolated = 1` and `sys.flags.ignore_environment = 1` (`outputs/p2_gt_slot_audit.json`).

| Step | UTC (+08:00 = +8 h) | Command (from the repository root) | Exit | Outputs and notes |
|---|---|---|---|---|
| E-01 | 11:39:43 | `git rev-parse HEAD`; `git status --porcelain --ignored` (GIT_OPTIONAL_LOCKS=0) | 0 | HEAD 883ce92; only pre-existing ignored files (.DS_Store, caches); p2/ untracked |
| E-02 | 11:39 | `python3 -I -B journal1/evidence-review/p2/checks/p2_hash_tree.py journal1/evidence-review/p2/logs/integrity_before.tsv` | 0 | 755 files under data, docs, scripts, governance, tests, research_audits (tracked and ignored); sha256 of the TSV 0d8347f3… |
| E-03 | 11:39 | `find` cache inventory; `sha256sum` of .pytest_cache | 0 | `logs/caches_before.txt`, `logs/repo_caches_before.txt` (pre-existing: scripts/__pycache__/canonical_gt.cpython-310.pyc, scripts/sensitivity/__pycache__ ×2, two research_audits pycs, research/non-degeneracy pycs, root .pytest_cache with 4 files) |
| E-04 | 11:42:37–11:42:38 | `PYTHONDONTWRITEBYTECODE=1 python3 -I -B journal1/evidence-review/p2/checks/p2_gt_slot_audit.py` | 0 | Imports `canonical_figures` (load, components, CONFIGS, state constants) and `canonical_gt` (g_t, is_daylight, SOLAR_ARTEFACT, version constants) in process; no `__main__` run. stderr empty. `outputs/p2_gt_slot_audit.json`, `outputs/p2_gt_slot_rows.csv`. Printed: PRIMARY 531/9135 MATCH; RESOLUTION 266/5935 MATCH; binding MATCH for both |
| E-05 | 11:43:13 | `find` cache inventory (pre-test) | 0 | `logs/caches_pre_test.txt` |
| E-06 | 11:43:13 | `PYTHONDONTWRITEBYTECODE=1 python3 -I -B -c "import sys; sys.path.insert(0, '.'); import unittest; unittest.main(module='tests.test_governance_engine', argv=['unittest', '-v'], exit=True)"` | 0 | `Ran 139 tests in 0.078s`, `OK`. stdout empty; full verbose output in `logs/unittest.stderr`; times in `logs/unittest.time` |
| E-07 | 11:43 | `find` cache inventory (post-test); `diff` against pre-test | 0 | identical: no new `__pycache__` or `.pyc` |
| E-08 | after E-07 | read-only inspection scripts (stdin, not saved): A18.1 Step 3 CSV counts, test-class AST counts, Batch 5 fidelity files | 0 | results carried into 08, 10 and 11 |
| E-09 | after E-08 | `python3 -I -B journal1/evidence-review/p2/checks/p2_hash_tree.py journal1/evidence-review/p2/logs/integrity_after.tsv`; `cmp` with before | 0 | INTEGRITY_IDENTICAL: byte-identical TSV, so identical hashes, sizes and mtimes for all 755 files |
| E-10 | after E-09 | cache inventory after; `cmp` with before | 0 | CACHES_IDENTICAL; `git status --porcelain` shows only `?? journal1/evidence-review/p2/`; `git diff --stat HEAD` empty |
| E-11 | after E-10 | `python3 -I -B journal1/evidence-review/p2/checks/p2_build_tables.py` (run twice; the second run after one wording correction to row CE-14) | 0 | wrote 05, 08, 10 and `outputs/p2_static_checks.json`; read-only on the repository |
| E-12 | after E-11 | stdin Python writing the hand-authored tables 01, 02, 03, 06, 11 and 13 | 0 | p2/ only |

**Input hashes** (recomputed in E-04 and equal to P1). `data/raw_weather_sea.csv` 96850d75…c424; `data/raw_marine_era5_sea.csv` 6754e2c2…3888; `data/raw_marine_mfwam.csv` e9f323e0…f60f; `data/solar/solar-events-daily.csv` 057c46a1…1894 (solar-spec-v1 / solar-v1). The full values are in `outputs/p2_gt_slot_audit.json`.

**Cache provenance (R3).** `scripts/__pycache__/canonical_gt.cpython-310.pyc` (2026-09-21) exists. Its header matches the interpreter magic and the current source size (5,760 bytes) and mtime, so Python will have loaded it as a valid cache of the unchanged source. `canonical_figures.py` has no cache and was compiled in memory. Nothing was written (E-07, E-10).

**Not run.** Any canonical script as a top-level program; `condition_comparison.py` and `historical_replay.py` (read only); `scripts/sensitivity/threshold_sensitivity.py`; acquisition and solar builders; A18.1 `09_test_reconstruction.py` and Step 4 `independent_reproduce.py` (neither imported nor run); A18.1 `08_reconstruction_reference.py` (not imported; its CSV outputs were read); `tests/test_journal1_e5_benchmark.py`; pytest; test discovery; any package install; any network call. No synthetic fixtures were created.

**Deviation.** None from the approved task. One wording correction was made to a P2-generated table (row CE-14) before packaging. No frozen file was touched.

**E-13 (final check, after all tables were written).** The hash tree was recomputed to the VM scratch path `/tmp/p2_integrity_final.tsv`, which is outside the repository and the researcher's folders. It is byte-identical to `logs/integrity_before.tsv`, so the table builders changed no frozen file. `SHA256SUMS.txt` was then generated over every file in p2/ except itself.
