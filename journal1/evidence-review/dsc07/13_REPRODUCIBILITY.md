# DSC-07 reproducibility

All commands run from the repository root, on branch `j1/manuscript-v2-evidence-review`, base HEAD `2b916aed49f9e30f991813c12f53432153143fb9`.

```
# 1. integrity snapshot (before and after)
python3 -I -B journal1/evidence-review/dsc07/checks/dsc07_hash_tree.py journal1/evidence-review/dsc07/logs/integrity_before.tsv
# 2. git provenance table (read-only git, GIT_OPTIONAL_LOCKS=0): blob ids and first/last commits
#    (shell loop recorded in 02_EXECUTION_LOG.md, output logs/git_provenance.tsv)
# 3. audit build: evaluates every unit and writes 01, 03, 04, 05, 08, 09 and outputs/*
PYTHONDONTWRITEBYTECODE=1 python3 -I -B journal1/evidence-review/dsc07/checks/dsc07_build.py
```

- **Standard library only:** `csv`, `json`, `re`, `math`, `ast`, `subprocess` (read-only git), `datetime`, `collections`, `hashlib`.
- **No import or execution of any A18.1 file.** `ast.parse` is used only to read the mask literals from `scripts/condition_comparison.py` as text. `audit_step2.py`, `08_reconstruction_reference.py`, `09_test_reconstruction.py` and `independent_reproduce.py` were opened as text only.
- **No fresh raw-data recount, no classifier and no `g_t` run.** Raw data files are not opened; their hashes come from `logs/integrity_before.tsv`. Population, daylight and state figures come from saved A18.1 artefacts and the accepted P1 (`p1_results.json`) and P2 (`p2_gt_slot_audit.json`) outputs.
- **383/5,935 has frozen-only status.** It is traced to Step 4 `08_sensitivity_and_secondary_results.csv` SENS-081. The only other trace is `pathA_threshold_sensitivity.log`, which prints "Delta_L2 6.45%". RC-08 shows 383 is the unique integer numerator over 5,935 that rounds to 6.45%. It is labelled IMPORTED_FROZEN_RESULT, not independently reproduced.
- **Daylight denominators:** RC-01 `5536 = Σ_{h=5..9} g_t_SAFE(h) = 0 + 55 + 1827 + 1827 + 1827` and RC-02 `3594 = 0 + 33 + 1187 + 1187 + 1187`, from `p2_gt_slot_audit.json` `configs.<cfg>.slots.<h>.g_t_SAFE`. This is arithmetic over saved P2 outputs, not a classification run.
- **Determinism:** the build has no randomness. It ran four times: runs 1 and 2 surfaced check-expression and coverage fixes to the unit files, run 3 produced the packaged outputs, and run 4 (a determinism check) reproduced 01, 03, 04, 05, 08, 09 and outputs/* byte-for-byte (`sha256sum -c` against run 3).
- **Evidence tiers:** COMPUTED_FROM_ARTIFACT (saved CSV/JSON/log), VERIFIED_FROM_CODE (source text), FORMAL_PROPERTY, DOCUMENTED_ONLY, IMPORTED_FROZEN_RESULT, ARITHMETIC_OVER_SAVED_OUTPUT, NOT_CHECKABLE.
