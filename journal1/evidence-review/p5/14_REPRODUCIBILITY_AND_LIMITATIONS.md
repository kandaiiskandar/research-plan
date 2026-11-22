# 14 Reproducibility and limitations

## Commands (repository root, Python 3.10.12, stdlib, `python3 -I -B`)
1. `checks/p5_hash_tree.py logs/integrity_before.tsv`. Scope: the P4 protected scope plus the 39 P4 files and the four approved PDFs.
2. `GIT_OPTIONAL_LOCKS=0 git ls-files -s > logs/git_blobs.tsv`
3. `checks/p5_build.py`. This asserts the Q10 hashes (P4 03 `c8ebc730e16f1c9d7d14c4db46f7270c60a98c9a2b64f98221515b0fcd8a2b8c`; P3 checks `f334dd5445588bc712fa3c3019aa3a4ec71003e0dcdbcb18a308e95c3cf53d42`), then writes 00-15.
4. `checks/p5_hash_tree.py logs/integrity_after.tsv`, then `checks/p5_finalise.py`.
5. After the commit: `checks/p5_hash_tree.py /tmp/p5_post_commit.tsv`.

## Literature reading (L3)
- Copies of the four PDFs were staged to the agent workspace (container `/mnt/user-data/uploads/...`, outside the repository). Copy SHA-256 equalled the original (`logs/pdf_copy_verification.tsv`).
- To locate cited passages, `pdftotext -layout` was run on the copies, writing to container `/tmp/p5_pdf/` (outside the repository). Only the pages listed in 09 were examined.
- No converted file was written into the repository.
- The extraction is a reading aid. Page numbers refer to PDF page order.

## Limitations
- **Partial reading.** Only the passages cited by frozen documents were read. A claim marked NOT_FOUND means not found in the examined passages, not absent from the paper.
- **Originals not reviewed:** MET, JPS/DID and COLREGs. Yunus (2007) was not located. Other citations are citation-only.
- **No expert was consulted.** EQ-01..EQ-05 are questions only.
- **No new arithmetic** beyond reading saved rows. P3/P4 values are reused by hash.
- **Record-level checks are not independent reproduction.**
