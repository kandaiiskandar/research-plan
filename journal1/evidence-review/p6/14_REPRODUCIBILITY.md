# 14 Reproducibility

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

**Integrity:** UNCHANGED over 1216 files, plus caches.
