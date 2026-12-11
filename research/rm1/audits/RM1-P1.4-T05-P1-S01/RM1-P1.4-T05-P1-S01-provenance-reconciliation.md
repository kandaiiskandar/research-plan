# RM1-P1.4-T05-P1-S01 — Provenance Reconciliation with RFL20 (Task H)

Date: 7 December 2026. Author: Claude. This is a recommendation only. No register, approval flag or Decision Log entry has been changed.

## 1. RFL20 as recorded (SOURCE)

The RFL Decision Log v1.0 (Google Doc `1opj6lMWvgrizBwhYdt0ZGb_oFYayCRuBv7T5OQoiL3U`, read-only) records RFL20 as an open integrity issue. Earlier ChatGPT assertions of numerical execution in T02, T03 and T04 are not supported by execution records. The assertions are:

- T02-FINAL: "executed Python/SciPy in the current turn".
- T03 §§11–12: fresh power and bound checks.
- T04-FINAL §24:
  - 2000 boundary checks;
  - 1274 and 1278 search cases;
  - 7200 count-equation comparisons;
  - exact-arithmetic LEC enumeration;
  - "reopened" CIC/COIN/LEC text.

Resolution requires a fresh, traceable run. T04 v1.0 §1 and §24 already carry the self-correction that "numerical agreement … does not retrospectively establish execution".

## 2. Four evidence strata — kept separate

| Stratum | What it is | Status after S01 |
|---|---|---|
| **S-A. Historical Claude-executed evidence** | Claude's P1.3 audits, reproductions and saved-count replays (T03, T04 and T05 audit folders, `evidence/m1dq`), committed at ecd00c3 and earlier. | Unaffected by S01. These remain the authority for historical M1d-Q results. Not rerun (constraint). |
| **S-B. Earlier ChatGPT execution assertions** | Execution claims inside T02, T03 and T04 v1.0 (list above). The earlier 2296-test claim (referenced in T04 §24 as not reproduced) belongs here too. | **Still without execution records.** The S01 package states that it "does not prove or disprove that earlier executions occurred". I found nothing that establishes them. |
| **S-C. The new ChatGPT package** | `RM1-P1-S01-verification-record.zip`, SHA-256 `60ca2aab9f7759cb2aeec0de78c22a18b5f6cae60923205b29ea0641c507ce96`. Contains 9 files: README, `verify.py`, `results.json`, `execution.log`, `mapping_snapshot.json`, `verify_mapping.py`, `mapping_results.json`, `mapping_execution.log`, `SHA256SUMS.txt`. | **Traceable and reproduced.** (1) All 8 manifest entries pass `sha256sum -c`, and no unlisted file exists besides the manifest itself. (2) Claude re-ran both scripts on a copy, with exit 0 and empty stderr. Of 152,962 `results.json` leaves, 152,953 are byte-identical. 4 are environment fields. 3 floats differ at ≤1e-12 relative (last digit: VP03 N400 q.5, N400 q.25, N2000 q.25). 2 source-hash entries are absent only because the PDFs were not placed beside the package in the rerun; the recorded hashes match the repository PDFs. `mapping_results.json` is byte-identical. (3) The README discloses its own limits: shared predicate in VP07/08, recorded (not computed) graph example, manually transcribed mapping snapshot, no benchmark. |
| **S-D. Claude's current independent results** | `s01_independent_verify.py`, `s01_compare.py`, `lec_counterexamples.py`, `lec_routing_check.py`. These use different numerical methods: 60-digit mpmath CP and power, exact-integer boundaries, an exact-CDF oracle independent of the package's boundary table, and Claude's own extraction of Drive identifiers. | **61/61 comparison rows AGREE** (`result-comparison.csv`). One new finding beyond the package: the LEC construction extends to Theorem 3.2 (see the LEC audit). |

## 3. How the counts reconcile (no silent harmonisation)

| Check | T04 v1.0 §24 assertion (S-B) | S01 package (S-C) | Claude (S-D) |
|---|---|---|---|
| Rejection-boundary checks | 2000 (4 pairs × n = 1..500) | 3000 (6 configs × 500) | 3000 exact; 0 mismatches; 0 step-inequality violations |
| Search-equivalence cases | 1274 (533/741) and 1278 (526/752/165) | 1279 (527/752/166) | 1279 (527/752/166); exact-CDF oracle agrees on all |
| 2D count identities | 7200 via boolean masks; no prefix implementation | 7200 via actual 2D prefix arrays | 7200 recomputed (brute-force corner sums plus direct routing) and 4000 on Claude's own inputs |
| LEC enumeration | 720 and 64 (asserted) | 720 and 64 | 720 and 64 (script written before the package arrived); identical rationals |
| Power cells | 15 (T03) and 12 (T02) | 18 | 18 at 60 digits |

The S-C and S-D counts are **new executions of different, specified cases**. They do not reproduce the S-B counts, which differ. The S-B numbers must not be cited as verified just because related mathematics now checks out.

## 4. Recommendation

**RFL20: PARTIALLY RESOLVED.**

- **Resolved, for forward use.** Every numerical value the S01 package reports for VP01–VP12 now has:
  - a traceable execution record, with hash-verified scripts, outputs and logs;
  - a successful rerun by Claude;
  - independent confirmation by different methods.
  
  Those values may be cited with locators to this audit folder, together with the README's scope qualifications.
- **Retained, as a historical provenance note.** The earlier execution assertions in T02, T03 and T04 v1.0 (S-B), including 2000/1274/1278/7200 and 2296, remain unsupported by execution records. The documents should keep their existing correction text. Any statement that those specific earlier runs occurred should stay withdrawn.
- **Not addressed by S01.** Earlier T01 CL classifications, and source-reopening assertions beyond the CIC/LEC PDFs whose hashes match, are not covered. The package's "fresh connector readback" of the Drive documents cannot be verified as an event. Claude's independent readback produces an identical identifier set and mapping, which supports the *content* but not the *event*.

The decision to change RFL20's status belongs to the researcher. I have not amended it.
