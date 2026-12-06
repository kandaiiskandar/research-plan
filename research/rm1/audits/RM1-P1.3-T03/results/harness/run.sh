#!/bin/bash
# T03 execution wrapper: runs ORIGINAL commands (from bundle reports) unmodified; logs everything.
T=/home/claude/t03; PY=$T/venv/bin/python; LOG=$T/logs/execution.log
step(){ local dir=$1; shift; local name=$1; shift
  echo "=== [$name] $(date -u +%FT%TZ) cwd=$dir cmd: OPENBLAS_NUM_THREADS=1 python $*" | tee -a $LOG
  ( cd $dir && OPENBLAS_NUM_THREADS=1 PYTHONHASHSEED=0 $PY $T/tools/timed.py $PY "$@" ) > $T/logs/$name.stdout 2> $T/logs/$name.stderr
  local rc=$?; echo "    exit=$rc  $(date -u +%FT%TZ)" | tee -a $LOG
  grep -E "\[harness\]" $T/logs/$name.stderr | sed 's/^/    /' | tee -a $LOG
}
step $T/run_v19 10_test_v18 -m unittest -q test_v18.py
step $T/run_v19 11_test_v19 -m unittest -q test_v19.py
step $T/run_v19 12_evaluate_v19 evaluate_v19.py
step $T/run_v20 20_test_v20 -m unittest -q test_v20.py
cp $T/run_v20/results_v20.json $T/logs/results_v20_written_by_test_roundtrip.json
step $T/run_v20 21_power_v20 power_and_baseline_v20.py
