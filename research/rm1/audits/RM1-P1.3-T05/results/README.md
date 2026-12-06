# RM1-P1.3-T05 results/

- `v1.6/`: reproduced `results_v16.json` from `python evaluate_v16.py` (PYTHONHASHSEED=0). Historical results remain only in the preserved bundle.
- `v1.6-rerun-no-hashseed/`: the same run without PYTHONHASHSEED (determinism check).
- `logs/`: stdout and stderr of commands 01–04 (unittest output, timing lines).
- `instrumented/`: **newly instrumented execution**. Output of `harness/sgr_harness.py`, which imports the unmodified v1.6 modules and calls their own functions: n and k at every distinct threshold (diagnostic only; nothing certified from it), finite-grid candidate internals, the re-executed SGR trace (identical to the saved trace), verification counts at visited thresholds, and per-configuration block and tie counts. Not historical output.
- `independent-checks/`: independent statistics, with no M1d-Q code imported. `independent_stats_t05.py` regenerates every table here and the search-trace deliverable.
- `harness/`: execution wrapper `run.sh`, `timed.py` (from T03), `compare.py` and `sgr_harness.py`.

v1.4 and v1.5 were not executed. Their saved traces are read statically into `../RM1-P1.3-T05-search-trace.csv`. The publication PDF (arXiv:1705.08500v2, SHA-256 91899dfc…2022b) is not stored here.
