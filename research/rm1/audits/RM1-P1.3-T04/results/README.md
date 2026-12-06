# RM1-P1.3-T04 results/

- `v1.3/`: reproduced `results_v13.json` from `run(n_cal=500,n_ver=1000,n_test=400)` (PYTHONHASHSEED=0). Historical results remain only in the preserved bundle.
- `v1.3-rerun-no-hashseed/`: the same run without PYTHONHASHSEED (determinism check).
- `v1.3-smoke-default-entrypoint/`: output of `python evaluate_v13.py` (80/180/80 default; not the reported experiment).
- `logs/`: stdout and stderr of commands 01–06 (unittest output, harness timing lines).
- `instrumented/`: **newly instrumented execution**. Output of `harness/candidate_harness.py`, which imports the unmodified v1.3 modules and calls their own functions: candidate-level calibration counts (`candidates.csv`), the selection and verification re-derivation (`selection_check.json`), label diagnostics (`diagnostics.json`) and the E2 construction check (`e2_construction_check.json`). Not historical output.
- `independent-checks/`: independent statistics that do not import v1.3 code. The script `independent_stats_t04.py` reproduces all four tables byte for byte.
- `harness/`: execution wrapper `run.sh`, `timed.py` (from T03), `compare.py` (field comparison) and `candidate_harness.py`.

No original source file is included or modified; the source is the preserved bundle `research/rm1/evidence/m1dq/m1dq-risk-coverage-information-parity-v1.3.zip`.
