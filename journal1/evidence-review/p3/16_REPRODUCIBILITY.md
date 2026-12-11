# 16 Reproducibility

Run from the repository root at HEAD f05edd1033dce5239e180fb21b4f9f585ff6dc24 with Python 3.10.12. Use stdlib only and set no environment variables.

```
python3 -I -B journal1/evidence-review/p3/checks/p3_hash_tree.py journal1/evidence-review/p3/logs/integrity_before.tsv
GIT_OPTIONAL_LOCKS=0 git ls-files -s > journal1/evidence-review/p3/logs/git_blobs.tsv   # tab-separated: meta<TAB>path
python3 -I -B journal1/evidence-review/p3/checks/p3_facts.py
python3 -I -B journal1/evidence-review/p3/checks/p3_build.py
python3 -I -B journal1/evidence-review/p3/checks/p3_hash_tree.py journal1/evidence-review/p3/logs/integrity_after.tsv
python3 -I -B journal1/evidence-review/p3/checks/p3_finalise.py
```

- The four P3 scripts import no repository code.
- `p3_facts.py` reads only the saved artefacts listed in 01 (read_log in `outputs/p3_facts.json`). It parses `condition_comparison.py` as text.
- Every check has a formula, a reference locator and an outcome in `outputs/p3_arithmetic_checks.csv`.
- **Reproducible:** P3's own arithmetic (93 checks).
- **Not reproducible here:** the underlying saved numbers. Reproducing those would need the original programs, which D-025 forbids running.

**Key hashes** (sha256 before execution; see 01 for all inputs):
- Step 4 04 `475fbf6d9c43942e2a1cdec4d7515c1cfd185209036b46d91be861193d699ad5`
- Step 4 05 `984f186ca1c60ce1278f1ebacdbf4d9f29b8944dc8c5a48b838b1efce28b4a35`
- Step 4 06 `aa211d4742d5d0eee88111ff703bb1465723d8683e296ce02e238adc7ede5f49`
- Step 4 08 `d9971dfd639d12c03b46762e0ca92c80e124d6bdf6d737477508629d9534d2dd`
- P2 slot audit `417a10da92e560e04901def6590b32cffb6d3b31dbc849c80f512d4509739ea5`
- P0 CHK-05 output `7a68683cf55da584ea2131d44e462d9bf0f6c97ec89202b9d60dd8121b286a23`
