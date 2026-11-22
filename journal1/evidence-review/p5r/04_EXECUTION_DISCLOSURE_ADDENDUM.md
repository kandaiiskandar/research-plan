# 04 Execution disclosure addendum (R5-04)

## (a) Original empty-invocation record, preserved verbatim
The P5 execution log (`journal1/evidence-review/p5/02_EXECUTION_LOG.md`, unchanged, sha `83d2d3c73037471c2e62663c261b19fabfc8acfde7374d8bebf2c0007b40e864`) contains:

> - **Disclosure:** the same shell call also contained an empty `python3 -` invocation that received no input, executed no code and imported nothing. It was not run with `-I -B`. Cache inventories before and after are identical.

Nothing is reworded or removed. In summary, the call received no input, executed no code, imported nothing, and was not run with `-I -B`. P5 cache inventories before and after were identical (P5 16).

## (b) External PDF text-extraction files and staged copies (E1: retained and documented)
Each file was hashed in the agent container before this run, which takes no other action on them. None is inside the repository or on the device, and none was uploaded to Drive.

The eight extraction files were produced by `pdftotext -layout` from the staged copies, plus page-numbered `.tsv` reading helpers. `/tmp/p5_staged_sha.txt` holds the copy hashes. The four PDFs are the staged copies, and their SHA-256 values equal the originals (check C6-pdf).

| Path | Bytes | SHA-256 | mtime (UTC) | Final status |
|---|---|---|---|---|
| `/tmp/p5_pdf/g.tsv` | 165096 | `8c8c158a0042281759fe2f104a81438fe4cc8749535c70b6533516d517fe03df` | 2026-11-22T16:22:53Z | RETAINED_UNCHANGED (E1) |
| `/tmp/p5_pdf/gao.txt` | 158354 | `39a533a58976b374bbe5c9197ff20b191c5b258462e8ea077e41cc651f8af6c8` | 2026-11-22T16:22:08Z | RETAINED_UNCHANGED (E1) |
| `/tmp/p5_pdf/j.tsv` | 150065 | `9fbeb83897ffa605148feeb609e980a88ae2a9fcad4a0de6632b114b46273e80` | 2026-11-22T16:22:15Z | RETAINED_UNCHANGED (E1) |
| `/tmp/p5_pdf/jeong.txt` | 146479 | `1e39cb000dc6adcff7c5ab5b1f73b3cddbd1d0a067cb5fb261d83928661edafa` | 2026-11-22T16:22:08Z | RETAINED_UNCHANGED (E1) |
| `/tmp/p5_pdf/r.tsv` | 88317 | `f192a66e00d3d0c4726958e120ed6b4f70be2740c7e5e3d507fed931663e42bc` | 2026-11-22T16:23:11Z | RETAINED_UNCHANGED (E1) |
| `/tmp/p5_pdf/rahim.txt` | 85422 | `b56a836eb6285eb2fa806eaf09d5bcccaf6b91b43c322f2f851af8eb6d259843` | 2026-11-22T16:22:08Z | RETAINED_UNCHANGED (E1) |
| `/tmp/p5_pdf/y.tsv` | 72849 | `f9efa898b174cb9efabbed9740d9abdf89eefbac12c0e5e7d90abb5336ca6a0b` | 2026-11-22T16:22:31Z | RETAINED_UNCHANGED (E1) |
| `/tmp/p5_pdf/yaakob.txt` | 70662 | `4cdd599d0dc5c3ead7a21e3a5703f1a432b4ecea5034cc8cb9cbc88643183057` | 2026-11-22T16:22:08Z | RETAINED_UNCHANGED (E1) |
| `/tmp/p5_staged_sha.txt` | 701 | `f254490e25772f30bb09a2cb95e20fccf588d2b3e0ce7a4c20dce8392ac50d37` | 2026-11-22T16:22:00Z | RETAINED_UNCHANGED (E1) |
| `/mnt/user-data/uploads/research-test-2/papers/sources/Mapping the Decision-Making Factors of Small-Scale Fishers- A Case Study of Penang.pdf` | 1253242 | `960dd2e97b322acabebbda0620433fa1e2ef89323d39b460856dd296b1c9d545` | 2026-11-22T16:21:50Z | RETAINED_UNCHANGED (E1) |
| `/mnt/user-data/uploads/research-test-2/papers/sources/Proposal of Restrictions on the Departure of Korea Small Fishing Vessel according to Wave Height.pdf` | 4912040 | `6a5a98127129f6c6f225d8c575bd232b57d5d9d9eb26efcad571bd1af3303b1d` | 2026-11-22T16:21:53Z | RETAINED_UNCHANGED (E1) |
| `/mnt/user-data/uploads/research-test-2/papers/sources/STABILITY, SEAKEEPING AND SAFETY ASSESSMENT OF SMALL FISHING BOATS OPERATING IN SOUTHERN COAST OF PENINSULAR MALAYSIA.pdf` | 1399677 | `6b9f2d427731d3c3fe7e85d6868e24e4b623b6eb84e6655e24d7657eaa7d9bb2` | 2026-11-22T16:21:50Z | RETAINED_UNCHANGED (E1) |
| `/mnt/user-data/uploads/research-test-2/papers/sources/Survival Decisions and Adaptation Strategies of Smallscale Fishers in the Face of Extreme Weather Impacts in Coastal Areas.pdf` | 353135 | `b6e175e9ed20de01ab21d5364972432f948b4795fce642a812f5a4cf6e72be6f` | 2026-11-22T16:21:50Z | RETAINED_UNCHANGED (E1) |

## (c) Device temporary files (untouched)
```
147972 /tmp/p3_post_commit.tsv
153167 /tmp/p4_post_commit.tsv
159189 /tmp/p5_post_commit.tsv
```
This run adds only `/tmp/p5r_post_commit.tsv`. The hand-off records its final status.
