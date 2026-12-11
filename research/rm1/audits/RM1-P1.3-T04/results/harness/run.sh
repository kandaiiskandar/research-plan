#!/bin/bash
# T04 execution wrapper. Runs ORIGINAL v1.3 code unmodified, in copies of the bundle; logs everything.
# The full experiment call is the one the v1.3 report (section 8) states was used: run(n_cal=500,n_ver=1000,n_test=400).
T=/home/claude/t04; PY=/home/claude/t03/venv/bin/python; LOG=$T/logs/execution.log
step(){ local dir=$1; shift; local name=$1; shift; local hs=$1; shift
  echo "=== [$name] $(date -u +%FT%TZ) cwd=$dir PYTHONHASHSEED=${hs:-unset} cmd: OPENBLAS_NUM_THREADS=1 python $*" | tee -a $LOG
  if [ -n "$hs" ]; then ( cd $dir && OPENBLAS_NUM_THREADS=1 PYTHONHASHSEED=$hs $PY $T/tools/timed.py $PY "$@" ) > $T/logs/$name.stdout 2> $T/logs/$name.stderr
  else ( cd $dir && unset PYTHONHASHSEED && OPENBLAS_NUM_THREADS=1 $PY $T/tools/timed.py $PY "$@" ) > $T/logs/$name.stdout 2> $T/logs/$name.stderr; fi
  local rc=$?; echo "    exit=$rc  $(date -u +%FT%TZ)" | tee -a $LOG
  grep -E "\[harness\]" $T/logs/$name.stderr | sed 's/^/    /' | tee -a $LOG
}
FULL='import evaluate_v13 as v; v.run(n_cal=500,n_ver=1000,n_test=400)'
# 1. Original tests against the historical results file (as archived)
rm -rf $T/run_v13_tests_historical; mkdir $T/run_v13_tests_historical; cp $T/orig/* $T/run_v13_tests_historical/
step $T/run_v13_tests_historical 01_test_v13_on_historical_results 0 -m unittest -v test_v13.py
# 2. Full reported experiment
step $T/run_v13 02_evaluate_v13_full 0 -c "$FULL"
# 3. Original tests against the reproduced results file
step $T/run_v13 03_test_v13_on_reproduced_results 0 -m unittest -v test_v13.py
# 4. Determinism check: full re-run without PYTHONHASHSEED
step $T/run_v13_rerun_nohashseed 04_evaluate_v13_full_rerun_nohashseed "" -c "$FULL"
# 5. Documented default entry point (80/180/80 smoke run), then tests on its output
step $T/run_v13_smoke 05_evaluate_v13_default_entrypoint 0 evaluate_v13.py
step $T/run_v13_smoke 06_test_v13_on_smoke_results 0 -m unittest -v test_v13.py
