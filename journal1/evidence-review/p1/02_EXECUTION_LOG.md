# 02 — Execution Log (J1-P1)

Task: `J1_P1_TASK_v0.2`, approved by the researcher on 2026-11-22 at 18:18 +08:00 (ledger D-017, N-016). Executor: Claude (local agent).
Repository: `/Users/iskandar/Documents/my_stuff/research-test-2`, mounted in the Cowork VM.
Environment: Linux 6.8.0-149-generic · Python 3.10.12 · pandas 2.3.3, used only by `10b` · numpy 2.2.6, not used · git 2.34.1. Every git command ran with `GIT_OPTIONAL_LOCKS=0`.
Times are UTC as the VM reported them; add 8 hours for +08:00.

## Prohibited scripts: none run
`collect_raw_v2.py`, `openmeteo_raw_download.py`, `solar/build_solar_artefacts.py`, `sensitivity/threshold_sensitivity.py`, `condition_comparison.py`, `canonical_figures.py`, `canonical_gt.py` and every other canonical program were **read only**. `/tmp/sens_out.txt` did not exist after execution (CHK-P1-08).

## Commands

| ID | When (UTC) | Command | Exit | Output |
|---|---|---|---|---|
| CHK-P1-01 | 10:19:20 | `git branch --show-current; git rev-parse HEAD; git status --porcelain=v1 -uall; ls .git/*.lock` | 0 | `j1/manuscript-v2-evidence-review`, `9e8b73b2113503b25e75e46ea69db412b984cfea`, 0 changes, no locks. Matches task v0.2 §2, so no HOLD |
| CHK-P1-02 | 10:21 | `find data scripts research_audits docs -type f … \| xargs sha256sum > ~/p1run/before.sha` | 0 | Baseline hashes of 735 files, kept outside the repository |
| CHK-P1-03 | 10:21–10:23 | Per input: `git hash-object <f>`, `git rev-parse bb0dfc9:<f>`, `git rev-parse HEAD:<f>`, `git log -1` and `--diff-filter=A` | 0 | Blob identical on disk, at base and at HEAD for D01–D04; D01–D03 added and last changed in `21695e0` (2026-09-06), D04 in `edde171` (2026-09-08) |
| CHK-P1-04 | 10:21:34–10:21:35 | `python3 -I journal1/evidence-review/p1/10_INDEPENDENT_CHECK.py` | 0 | stderr empty; 71 records; 32 comparisons, 32 MATCH; `10_outputs/p1_results.json`, `p1_computed_rows.csv` |
| CHK-P1-05 | 10:22:40 | `python3 -I journal1/evidence-review/p1/10b_PANDAS_SEMANTICS_CHECK.py` | 0 | stderr empty; pandas agrees on joined, usable and window counts and on the dropped timestamps, for both configurations; `10_outputs/p1_pandas_semantics.json` |
| CHK-P1-06 | 10:22 | Re-run CHK-P1-04; `cmp` against the first run's `p1_results.json` | 0 | Byte-identical: deterministic |
| CHK-P1-07 | 10:22–10:23 | `grep`/`sed`/`awk` reads of `historical_replay.py`, `diagnostic_binding.py`, `hysteresis_analysis.py` (flag gating); `build_solar_artefacts.py` lines 28–31, 64–85; `sensitivity/solar.py` line 34; `data/solar-citation-closure/validation-check.json`; `docs/canonical/data-provenance.md` lines 22–50; `collect_raw_v2.py` lines 51–59, 100–150 | 0 | See 09 and 04 |
| CHK-P1-08 | 10:23 | Recompute the 735 hashes; `cmp before.sha after.sha`; `git status`; `ls /tmp/sens_out.txt` | 0 | All 735 identical; only `journal1/evidence-review/p1/` new; no `/tmp/sens_out.txt` |
| CHK-P1-09 | 10:23 | `git ls-files \| grep` for response, request, acquisition, download and fetch logs; `git grep` for the API endpoints outside `scripts/`; read of `data/c8/aai-2026-reproducibility-manifest.json` | 0 / 1 (no match) | No acquisition log; endpoints only in documentation (DSC-P1-08) |
| CHK-P1-10 | 10:24:07 | `python3 -I journal1/evidence-review/p1/10c_BUILD_TABLES.py` | 0 | Wrote 01 (23 rows), 03 (73 rows), 07 (4 rows) and 08. One label in 08 corrected (next line) |
| CHK-P1-11 | 10:25 | `10c` re-run after correcting the label for the first D03 wave-period gap (those rows are dropped because wave height is missing, not kept) | 0 | 08 regenerated; no number changed |
| CHK-P1-12 | after authoring | Package check, manifest, commit and upload: see "Final steps" | | |

## Inputs (SHA-256)
| ID | File | SHA-256 |
|---|---|---|
| D01 | `data/raw_weather_sea.csv` | `96850d7547189ffa5ccc02a36cf69987bfae742e54b61597c2ca7d251e84c424` |
| D02 | `data/raw_marine_era5_sea.csv` | `6754e2c2ee5586ee864e590f1ccf363bbd8840b364763e01e8c9eb05e5d63888` |
| D03 | `data/raw_marine_mfwam.csv` | `e9f323e086a3e9dddd29129bda6dbbea7590bbdcc9a1500c0460ca18233bf60f` |
| D04 | `data/solar/solar-events-daily.csv` | `057c46a19d0e8ea7956cdc38ae3d7615cf43cf800e7bc33ab286dfdc20ce1894` |

Every other source that was read is hashed in `01_SOURCE_MANIFEST.csv`.

## Worktree changes
Only new files under `journal1/evidence-review/p1/`. Scratch files (`before.sha`, `after.sha`, stdout and stderr captures) were kept in the VM home folder, outside the repository.

## Final steps
Recorded in `00_README.md` and the ledger: package check, `SHA256SUMS.txt`, the one authorised local commit (SHA reported in the handoff, since a commit cannot contain its own SHA), and the Drive upload.
