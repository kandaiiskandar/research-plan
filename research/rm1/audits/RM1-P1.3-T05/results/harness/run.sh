#!/bin/bash
# T05 execution wrapper. Runs ORIGINAL v1.6 code unmodified, in copies of the bundle; logs everything.
# Commands are those stated in the v1.6 report section D: `python -m unittest test_v16 -v` and `python evaluate_v16.py`
# (compare() hard-codes train 180 / calibration 650 / verification 850 / test 320 / shift 240).
T=/home/claude/t05; PY=/home/claude/t03/venv/bin/python; LOG=$T/logs/execution.log
step(){ local dir=$1; shift; local name=$1; shift; local hs=$1; shift
  echo "=== [$name] $(date -u +%FT%TZ) cwd=$dir PYTHONHASHSEED=${hs:-unset} cmd: OPENBLAS_NUM_THREADS=1 python $*" | tee -a $LOG
  if [ -n "$hs" ]; then ( cd $dir && OPENBLAS_NUM_THREADS=1 PYTHONHASHSEED=$hs $PY $T/tools/timed.py $PY "$@" ) > $T/logs/$name.stdout 2> $T/logs/$name.stderr
  else ( cd $dir && unset PYTHONHASHSEED && OPENBLAS_NUM_THREADS=1 $PY $T/tools/timed.py $PY "$@" ) > $T/logs/$name.stdout 2> $T/logs/$name.stderr; fi
  local rc=$?; echo "    exit=$rc  $(date -u +%FT%TZ)" | tee -a $LOG
  grep -E "\[harness\]" $T/logs/$name.stderr | sed 's/^/    /' | tee -a $LOG
}
step $T/run_v16_tests_historical 01_test_v16 0 -m unittest test_v16 -v
step $T/run_v16 02_evaluate_v16 0 evaluate_v16.py
step $T/run_v16 03_test_v16_after_run 0 -m unittest test_v16 -v
step $T/run_v16_rerun_nohashseed 04_evaluate_v16_rerun_nohashseed "" evaluate_v16.py
