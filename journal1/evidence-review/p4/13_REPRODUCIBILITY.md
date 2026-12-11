# 13 Reproducibility

Run from the repository root at HEAD 8d1f19d09fd46c0f87383c79fc58e89b08ceca3e with Python 3.10.12. Use stdlib only.

```
python3 -I -B journal1/evidence-review/p4/checks/p4_hash_tree.py journal1/evidence-review/p4/logs/integrity_before.tsv
GIT_OPTIONAL_LOCKS=0 git ls-files -s > journal1/evidence-review/p4/logs/git_blobs.tsv
python3 -I -B journal1/evidence-review/p4/checks/p4_facts.py
python3 -I -B journal1/evidence-review/p4/checks/p4_build.py
python3 -I -B journal1/evidence-review/p4/checks/p4_hash_tree.py journal1/evidence-review/p4/logs/integrity_after.tsv
python3 -I -B journal1/evidence-review/p4/checks/p4_finalise.py
python3 -I -B journal1/evidence-review/p4/checks/p4_hash_tree.py /tmp/p4_post_commit.tsv   # K6: the one permitted /tmp file, after the commit
```

- **Formulas:** every check carries its formula in `outputs/p4_new_checks.csv`. Reused P3 checks keep their formulas in the P3 file (sha `f334dd5445588bc712fa3c3019aa3a4ec71003e0dcdbcb18a308e95c3cf53d42`).
- **Text locators** record the file sha256, the line range and the exact pattern.
- **No existing repository code was run.**
