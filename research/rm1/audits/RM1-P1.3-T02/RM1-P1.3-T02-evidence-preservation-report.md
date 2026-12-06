# RM1-P1.3-T02 — Evidence Preservation and State Initialisation Report

| Field | Value |
|---|---|
| Task | RM1-P1.3-T02 |
| Date | 2026-12-06 |
| Executor | Claude (local repository investigation and technical verification) |
| Repository | `research-test-2`, branch `j1/manuscript-v2-evidence-review` (unchanged), HEAD `68b7c8082b8bebadd296857ef8c343655d7f721a` (unchanged) |
| Status | Files prepared under `research/rm1/`. **Not committed, not pushed.** Awaiting researcher approval |
| Experiments executed | none. No historical bundle was unzipped inside the repository or run |
| Scientific claims approved | none |

---

## 1. Created files and directories

All new, all under `research/rm1/`. 40 files, ≈1.1 MB. No file outside `research/rm1/` was created or modified.

```text
research/rm1/
  STATE.md                       current RM1 state (milestone, phase, priorities, blockers, do-not-cite list)
  ID-REGISTRY.csv                230 qualified identifiers, collisions cross-referenced
  EXPERIMENT-REGISTRY.csv        63 experiments/protocols, six separate status fields
  DECISION-LOG.md                D-RM1-001…006 recorded; P-RM1-01…05 pending
  EVIDENCE-TRACEABILITY.md       27 claims bound to artefact fields, with status columns
  UNRESOLVED-REGISTER.csv        43 entries in 4 separate categories (added; see §5)
  evidence/
    m1dq/
      22 × original recovered ZIP bundles (byte-identical)
      SHA256SUMS.txt
      BUNDLE-INVENTORY.csv       Drive ID, filename, version, size, Drive-reported size, SHA-256, members, CRC test, recovery date, evidence status, reproduced flag
  audits/
    RM1-T00/
      RM1-T00-repository-orientation.md
      SHA256SUMS.txt
    RM1-P1.3-T01/
      6 × T01 deliverables
      SHA256SUMS.txt
    RM1-P1.3-T02/
      RM1-P1.3-T02-evidence-preservation-report.md   (this file)
```

**Notes on the layout:**
- `UNRESOLVED-REGISTER.csv` and `audits/RM1-P1.3-T02/` are additions to the specified layout.
  - The first meets §7: missing artefacts, unaudited documents and ambiguous identifiers are recorded separately.
  - The second holds this report.
- `evidence/m1dq/` also holds the two M1C bundles, as instructed (the 22 bundles go together). Their namespace in every register is `M1C::`, not `M1DQ-E::`.

## 2. Recovered bundle inventory

- **Recovery:** 2026-12-06, by Claude through the Google Drive connector (read-only download).
- **Source folder:** Drive folder `1m9aBQCC5lV3uDXoJtAOb9Q13AkU3FUJf`.
- **Evidence status (all 22):** recovered artefact, synthetic benchmark, code and saved results present, **not re-executed**.
- **Independently reproduced (all 22):** **NO**.
- Full provenance fields are in `evidence/m1dq/BUNDLE-INVENTORY.csv`.
- Total: 757,169 bytes.

| # | Qualified ID | Original filename | Drive file ID | Bytes | SHA-256 |
|---|---|---|---|---:|---|
| 1 | `M1DQ-E::v0.1` | `m1dq-prototype-v0.1.zip` | `1vOTSOJijH85o9uMLx0EltgASy4z-tr6G` | 12,166 | `fa2c46afc3cfcd31236fd2faef5da900bf75a19ec0a7619e81452eed10c68065` |
| 2 | `M1DQ-E::v0.2` | `m1dq-f6-prototype-v0.2.zip` | `1yIepAev5t81qHyqSO-zTGBSwy6wn1wXX` | 27,787 | `2950b3b0cccc22d7c9b9fbbf81816a8239860d0435f0b7ca3196f55bdbd36033` |
| 3 | `M1DQ-E::v0.3` | `m1dq-evidence-integrity-audit-v0.3.zip` | `18pADmiMCqR8Arx0kUW0PJ6fKWtu-cbUY` | 7,139 | `d38b196898afada711b752ec0aeb8aec9abb65b109dcd72c6b903e83ffbeb0ae` |
| 4 | `M1DQ-E::v0.4` | `m1dq-matched-metadata-v0.4.zip` | `12pNWtkQIH5KFJ1RWzc26p9YT2Zzi1A5H` | 14,037 | `b9cf8b20407d4fd12de5d5b570dabdb34f311e78c57ad83243beeae56c5addec` |
| 5 | `M1DQ-E::v0.5` | `m1dq-full-fault-suite-audit-v0.5.zip` | `15wGg_PEuevzmvsoxCAswEMEGBOJo5rPS` | 16,229 | `b52f5c1aa3f949f5473b00e9daa2b6b7b71c5589d440f8e531f1183541b81c7c` |
| 6 | `M1DQ-E::v0.6` | `m1dq-temporal-evidence-audit-v0.6.zip` | `1iPhnKZ35xUem1Xda7N6FxGIGMLNxK8M-` | 17,537 | `efce7d9f3e1debbf64c25da090591c6bd10f21828409da2896f5eef040855d35` |
| 7 | `M1DQ-E::v0.7` | `m1dq-evidence-cost-action-level-v0.7.zip` | `1QEXezH2Nu-7Hz-bhhoUXW8SDjVmW27_m` | 20,115 | `92428e2f8a78cb06556f37dd394a46e1b75e88da55cfafb70a76bba732d45df4` |
| 8 | `M1DQ-E::v0.8` | `m1dq-pooled-selective-acquisition-v0.8.zip` | `1GMtfFvb-MYtoJZUBuO_o_J7-PR4BAOMJ` | 24,330 | `5fae76a7c8dce404d153802d4e7ee251d5295bfe86ba8a8fb4c81fb1d0b33828` |
| 9 | `M1DQ-E::v0.9` | `m1dq-exact-budget-risk-shift-v0.9.zip` | `1A4pwJud0NvtqnoTXMDtQOdJc9VuzcWq_` | 28,500 | `200bcbd15aadea3e617a2c8208e7ebba31a6f02a036cace69c1fcbb8aaee90b9` |
| 10 | `M1DQ-E::v1.0` | `m1dq-independent-episode-risk-and-sensor-shift-v1.0.zip` | `1v-LfcLk8dZ14kTcVaBV8XQgG7pV7HCJl` | 31,535 | `4f62018d00a20ff88532b6b151a9cec1cf1e1fcd166095ba39c8d94987b241e8` |
| 11 | `M1DQ-E::v1.1` | `m1dq-conditional-risk-multi-environment-v1.1.zip` | `17ZdquCRJlajtYA8yeSnJqw5Eooqrnkdu` | 35,244 | `0c72ca76f94a1ef89621e7285d3f3503954ee5303402ee002c683c3e9927173e` |
| 12 | `M1DQ-E::v1.2` | `m1dq-conditional-risk-selective-baselines-v1.2.zip` | `1mxZsSTNgo6R39k0PeD6gO2w8denviYFA` | 39,872 | `e13267dd9ff8d8015ff162bdc979c531a7a5891b300f38778547a597bb5a9285` |
| 13 | `M1DQ-E::v1.3` | `m1dq-risk-coverage-information-parity-v1.3.zip` | `1RuI8ESDpHkW42uD5YCLrRXPnsqsyyDIc` | 53,071 | `c14f4a84c0111f40482eb1d99bb4a3d2a5db493afdc23b40dfd8281ac697ba52` |
| 14 | `M1DQ-E::v1.4` | `m1dq-sensor-consistent-sgr-v1.4.zip` | `1N7xsWQgiEVmc1xY6WUdeYS-kLMmozJmj` | 46,783 | `e3425e2e64bc1ec438860b30f9a9146db4d516d37de5b542759d43b2cf26204b` |
| 15 | `M1DQ-E::v1.5` | `m1dq-model-transfer-risk-control-v1.5.zip` | `1YLCwl1Mw3gr6p3v4iSeyiA17DLddaL4y` | 52,776 | `83ebfcd7e907fc6aae133cbca9aafd45ae37ba950e96ebf3a74b6c0e1f6d233c` |
| 16 | `M1DQ-E::v1.6` | `m1dq-sgr-budget-shift-v1.6.zip` | `1pu2j1zwXMAk559nQS_OahqCN-8W1Pyi-` | 53,230 | `100b16143d8923ca6b26779817c6059db094c08ce7cb348246bc1174f37d5928` |
| 17 | `M1DQ-E::v1.7` | `m1dq-online-causal-acquisition-v1.7.zip` | `1CbN0DOLOPBqqXYzJsMZtE0gTA6k7-Rge` | 54,065 | `f212c3d81e20b68c44725982d60bcc420cdd82ddef98052c9974696ee77e9ec6` |
| 18 | `M1DQ-E::v1.8` | `m1dq-token-bucket-budget-dependence-v1.8.zip` | `1EIIbRpCgBhKmfW6XZ4hGU0UZVHj3uLyq` | 66,084 | `7a3db9ba74b14688af4959f3a88a6f436fbca95e2e17116a980edec6f4454279` |
| 19 | `M1DQ-E::v1.9` | `m1dq-risk-coverage-deadline-v1.9.zip` | `1R9YUPiFrlSolwhOew5QLD8XACpMR9aB_` | 63,173 | `40aa04434f8a9f5074444ff2d9c931993fdf42b854f310aca9b7a96d68ecfa33` |
| 20 | `M1DQ-E::v2.0` | `m1dq-risk-target-power-baseline-v2.0.zip` | `1H5mQgUbsPYkMX8fSaSIxtGJ2qkj1KsCb` | 30,569 | `173a0e32a665d8fe9927092e6e09814b4b0d57c9e09efde4bc35616553019af5` |
| 21 | `M1C::phase-E` | `m1c_phase_e_reproducibility_bundle_v0.1.zip` | `1lOxARqJABrW3bOwt-656m1f433jWt_fi` | 29,152 | `ab5f416c968125ec9a81349f4cadf905d94cdeec68419bc7ae98ae0bae892a85` |
| 22 | `M1C::tradeoff` | `m1c_tradeoff_robustness_reproducibility_bundle_v0.1.zip` | `1bCp2Cjh0fWnVMYo76EsGo04bBm9LmZTP` | 33,775 | `8d3bdcd7a9f692c847160a314dcb2f366710caab014cf5a93c3195ce121546c1` |

**Content screening before copying.**
- All 272 members across the 22 bundles are `.py`, `.json`, `.log` or `.md` files.
- A pattern scan for credentials (API key, secret, password, private-key headers, Authorization headers) found no credentials. All 77 hits for "token" refer to the token-bucket budget design.
- No credentials, access tokens, private configuration or unrelated material was copied.
- `~/Downloads/mv-intel-bq-client-sa.json` and similar files were not touched.

## 3. Hash verification results

| Check | Result |
|---|---|
| Local bundle size = Drive-reported `fileSize` | **22 / 22 match** |
| SHA-256 of staged copies = SHA-256 recorded at recovery in RM1-P1.3-T01 | **22 / 22 match** |
| `sha256sum -c evidence/m1dq/SHA256SUMS.txt`, run on your Mac after writing | **22 / 22 OK, 0 failures** |
| ZIP CRC integrity (`zipfile.testzip`), run on your Mac | **22 / 22 pass** |
| `sha256sum -c audits/RM1-T00/SHA256SUMS.txt` | **1 / 1 OK** |
| `sha256sum -c audits/RM1-P1.3-T01/SHA256SUMS.txt` | **6 / 6 OK** |
| Audit copies vs your existing copies in `Claude outputs/` (`cmp`) | RM1-T00 and all 6 T01 files **byte-identical** |

**Limits of these checks.**
- Drive's own checksum was not available through the connector, so Drive identity rests on the file ID, the size match, and the hash taken at download time.
- The hashes prove the copies are unaltered. They do not prove the bundles' contents are correct.

## 4. Registry completeness

| Register | Rows | Source | Completeness check |
|---|---:|---|---|
| `EXPERIMENT-REGISTRY.csv` | 63 | T01 inventory (63 rows), all original columns kept | 63 / 63 carried over. Six status fields added to every row |
| `ID-REGISTRY.csv` | 230 | T01 shared-state proposal, T01 inventory, RM1 register v1.0, lock, A18.2, Phase 4 / A18.3 docs | every `qualified_id` in the experiment registry is present (63 / 63) |
| `EVIDENCE-TRACEABILITY.md` | 27 | T01 traceability CSV | 27 / 27 carried over with values unchanged. Status columns added; TR-14 annotated with the ChatGPT confirmation (8.0162 %) |
| `UNRESOLVED-REGISTER.csv` | 43 | T01 unrecovered assets and §6 discrepancies | 13 MISSING_COMPUTATIONAL_ARTEFACT (U-01…U-13), 15 UNAUDITED_DOCUMENT (UD-01…UD-15), 10 AMBIGUOUS_IDENTIFIER (AI-01…AI-10), 5 CONTRADICTION (CX-01…CX-05) |
| `DECISION-LOG.md` | 6 recorded + 5 pending | T01 and T02 task texts | — |
| `STATE.md` | — | T02 §5 | all ten required state items present; Drive roadmap, register and ledger linked; historical specification separated from provisional RM1 direction |

**Status field distribution (experiment registry):**

| Field | Values |
|---|---|
| `artefact_recovered` | YES 42 · NO (report only / not in repo) 11 · PROTOCOL_ONLY 6 · DOC_LOCATED_NOT_AUDITED 3 · LOCATED_ON_DRIVE_NOT_DOWNLOADED 1 |
| `source_inspected` | PARTIAL 15 · LISTING_AND_REPORT_ONLY 12 · PRIOR_AUDIT_ONLY 16 · NO 20 |
| `arithmetic_verified` | 15 entries verified (recomputed 5, read from artefact 4, prior audit 3, read + recomputed 1, reported inputs recomputed 1, consistent 1) · NO 48 |
| `independently_reproduced` | **NO for all 63.** Prior agent re-executions (A18.1 Step 4, P2 tests) are noted, not counted |
| `statistical_assumptions_validated` | NO for all 63 |
| `scientific_claim_approved` | NO for all 63 |

**Naming.** Historical artefacts keep their original filenames and IDs. Collisions are resolved only through qualified IDs, for example:
- `A18::B2_FROZEN_VARYING` vs `M1DQ-P4::B2` vs `M1DQ-A18.3::B2`;
- the four B4 meanings;
- the two B5 meanings.

## 5. Remaining unresolved issues

1. **Missing computational artefacts (U-01…U-13).** Phase 4 Steps 4.1–4.5-T, the 1,200-cluster pilot, Stage A/B, A10 SGR, the v2.1 pilot and the A18.3 machine-readable files are absent. Their results remain **REPORTED_ONLY** and are on the STATE do-not-cite list. Nothing was reconstructed.
2. **`RM1::D4` is undefined (AI-01).** T02 names D4 as a priority, but register v1.0 defines only D1–D3. A Drive search for RM1/LQ02-D documents modified after the register (2026-12-05 12:22 UTC) found none.
3. **LR15–LR19 and LR21 are not visible to Claude (AI-09).** Only LR14, LR20 and LR22 are known, from the T01 task text.
4. **SGR iteration-count contradiction (CX-01)** and the other contradictions CX-02…CX-05 are open, not resolved.
5. **15 located but unaudited Drive documents** (UD-01…UD-15).
6. **Recorded but not independently confirmed by Claude:** the T00/T01 acceptance decisions and the ChatGPT arithmetic confirmation come from the task texts. Claude cannot see the source conversations.
7. **Pending decisions:** RQ-authority confirmation (ledger D-007/D-010) and P-RM1-01…05.

## 6. Git working-tree changes

| | Before T02 | After T02 |
|---|---|---|
| HEAD / branch | `68b7c80` / `j1/manuscript-v2-evidence-review` | unchanged |
| Tracked files modified (unstaged) | 0 | **0** |
| Index (staged) | **24 files already staged before this task** (not by Claude in this task): 11 PDFs in `papers/sources/` (shielding and conformal papers), 12 Markdown conversions in `papers/sources/markdown/`, and `Claude outputs/RM1-T00-repository-orientation.md` | unchanged — Claude did not touch the index |
| Untracked | 6 (`Claude outputs/RM1-P1.3-T01-*`) | 6 + **40 new files under `research/rm1/`** (39 written and verified, plus this report) |

`git status --porcelain -uall` before and after differs only by additions under `research/rm1/`; no line was removed. `.gitignore` does not exclude the ZIPs.

## 7. Proposed commit scope and message

**Scope.** Only `research/rm1/` (40 files, ≈1.1 MB).

Because 24 other files are already staged, a plain `git commit` would also commit them. To commit only the RM1 folder without changing your existing staging:

```bash
git add research/rm1
git commit -m "<message below>" -- research/rm1
```

(`git commit -- <pathspec>` commits only those paths and leaves the other staged entries in the index.) Whether the staged papers and the `Claude outputs/` copies are committed separately is your decision.

**Proposed message**

```text
rm1(p1.3-t02): preserve recovered M1d-Q evidence and initialise RM1 state

Add research/rm1/ coordination structure for milestone RM1 (not achieved):
- STATE.md, DECISION-LOG.md, ID-REGISTRY.csv (230 qualified IDs),
  EXPERIMENT-REGISTRY.csv (63 entries, six status fields),
  EVIDENCE-TRACEABILITY.md (27 claims), UNRESOLVED-REGISTER.csv (43 entries)
- evidence/m1dq/: 22 recovered Drive bundles (M1d-Q v0.1-v2.0, M1c x2),
  byte-identical to originals; SHA256SUMS.txt and BUNDLE-INVENTORY.csv
- audits/: RM1-T00, RM1-P1.3-T01 (6 files), RM1-P1.3-T02 report

No historical file modified. No experiment executed. No bundle reproduced.
No scientific claim approved. Thresholds, RQs and CLAUDE.md unchanged.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01NdZoQXEyv5GGEm9crW6FVm
```

**Stopping here.** No commit, push, branch change or computational experiment will be made without your separate approval.
