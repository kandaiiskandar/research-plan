# RM1-P1.3-T01 — Unrecovered Assets

Date: 2026-12-06 · Executor: Claude (local repository investigation) · Status: agent-reported, read-only.

## 1. Locations searched

| # | Location | Method | Scope |
|---|---|---|---|
| L1 | `research-test-2` working tree @ `68b7c80` | `find`, `grep -rI` for M1d-Q, B2Q, SGR, pilot, `freeze_gate`, `repair_contract`, `benchmark.py`, `step45`, `A18_3` | all folders, including `Claude outputs/`, `.superpowers/`, `research/`, `research_audits/` |
| L2 | `research-test-2`, all 43 local and all remote-tracking branches | `git grep` over every ref; `git log --all` commit messages | text content of every branch |
| L3 | `~/Downloads` on your Mac | `find -maxdepth 6` by file-name pattern; listing of `.zip/.py/.json/.csv/.tar.gz` | 1,331 top-level entries |
| L4 | Google Drive (your account) | title and full-text searches; full listing of M1d-Q folder `1m9aBQCC5lV3uDXoJtAOb9Q13AkU3FUJf`; searches for `zip`, `x-python`, `json`, `csv`, `text/plain` files created after 2026-11-21 02:22 UTC | all files visible to the connector |
| L5 | Claude project documents (`research-status-handover.md`, `claude/*.md`) | read | 5 documents |

**Not searchable from this session:**
- other folders on your Mac (only `research-test-2` and `Downloads` are connected);
- the ChatGPT sandbox (`/mnt/data/...`), where most Phase 4 and A-phase bundles were built;
- ChatGPT conversation download links;
- email.

## 2. Unrecovered items

"Report" means a Google Doc that describes the run; the code and data it names were not found.

| ID | Item | Report location | Artefacts named in the report but not found | Searched | Status |
|---|---|---|---|---|---|
| U-01 | **v2.1 pilot** (110 / 160 / 60 clusters per environment) | Drive Doc `1kNj5dUqexdqAENyUe0zi4NdH5Cr1W-etis-S-8O0doA` (v2.2 audit) | per-cluster records, thresholds, reference labels, code | L1–L5 | **UNRECOVERED** — the v2.2 audit itself states the raw records were not accessible on 2026-11-21 |
| U-02 | **Phase 4 Step 4.1** strong selective baseline | Drive Doc `1ctMYGDNJ7yAN_g3A0hkFW8dVka080_45rWikKZPlWLY` | `benchmark.py`, original reference labels | L1–L4 | **UNRECOVERED** |
| U-03 | **Step 4.2** synthetic reference and action parity | Drive Doc `1LE6c83BSeZWff3XiXX6SlEHxPmlJqssiLk3F2DpYVS4` | `reference_v1.py` (`synthetic_evaluator_v1_2026_11_21`), `action_parity.py` | L1–L4 | **UNRECOVERED** |
| U-04 | **Step 4.3** T01–T20 conformance audit | Drive Doc `1F7m1I0XWYLaidb9Mo06AZYGCw7umPSpnWXaUqj85_ws` | audit scripts and matrix | L1–L4 | **UNRECOVERED** |
| U-05 | **Phase 4 Stage A/B pilot** (B0, B1, B2, B2Q, G, B4, B2Q+acquisition; 200 verification clusters) | Drive Doc `1bGRHnqOvPeoeorrGyfzhG4aV4TSQv-5pyVY3GONygZI` | `benchmark.py`, `analyze.py`, `test_benchmark.py` (12 tests), `manifest.json`, results CSV/JSON | L1–L4 | **UNRECOVERED** — the report states the ZIP was "provided to the user separately" and not uploaded to Drive |
| U-06 | **1,200-cluster pilot** (Step 4.4) | Drive Doc `1T3NozkpOamMTvLSJEqq58xAl-sBvMHoZB1ndQS45urs` | independent-cluster CSV, `planning_results.json`, `power_grid.csv`, `variance_sensitivity.csv`, YAML pre-registration draft, 10 tests | L1–L4 | **UNRECOVERED** |
| U-07 | **Step 4.4-R** repair (112 tests, cluster-betting calibrator) | Drive Doc `1pc8foDnBxsGpUbBt3gH1ks4kWKkJ7aiWDoQKyJHV1tA` | directory `m1dq_v24_phase4_step44R/`: `repair_contract.py`, `test_repair_44r.py`, `test_calibration_44r.py`, `audit_44r.py`, `calibration_diagnostics.json`, `manifest_step44R.json` | L1–L4 | **UNRECOVERED** |
| U-08 | **Step 4.5-P** freeze-readiness artefacts | Drive Doc `1ShY_H5-RnrWIo9GLZyjoawppumnsyxcf5pWLCv42jbw` | `freeze_gate.py`, 10 audit tests, `approval_register.json`, `preregistration_candidate.yaml`, `freeze_gate_result.json`, `step45p_report.md` | L1–L4 | **UNRECOVERED** |
| U-09 | **Step 4.5-T** matched selective arm and test simulation | Drive Doc `1BWKBf-vAFNew-S7ekQ1QXv4xIvuckq_w1DofUk8ynpE` | `step45t.py`, `test_step45t.py` (13), `strong_baselines.py`, JSON/CSV results | L1–L4 | **UNRECOVERED** |
| U-10 | **Phase A10** original SGR reproduction | Drive Doc `1PmfsPk6qFumsau0A1i_vjwAX4rYlw3nude3oHbDyNms` | `m1dq_phase_A10_reproduction_bundle.zip` (`sgr_original.py`, `test_sgr.py`, `run_demo.py`, `synthetic_demo.csv/json`) | L1–L4 | **UNRECOVERED** |
| U-11 | **A18.3 reference design** local artefacts | Drive Docs Pass 1–5 + plan (located) | `/mnt/data/A18_3_pass5/*` (`endpoint_identifiability_matrix.csv`, `baseline_eligibility_matrix.csv`, `readiness_contract.json`), Pass 2 `versioned_action_catalog.csv`, Pass 4 `case_eligibility_matrix.csv`, `source_provenance_register.csv` | L1–L4 | **Protocol RECOVERED (Drive); machine-readable artefacts UNRECOVERED.** A18.3 is design-only: it reports zero R1 cases and zero R2 labels, so no experiment exists to recover |
| U-12 | **B5 evidence-acquisition experiment** (Phase 4 meaning) | Stage A/B and 4.4-R reports | B5 integration code | L1–L4 | **UNRECOVERED.** The Phase 4 reports say B5 was never integrated with the acquisition ledger (T12 PARTIAL). Earlier acquisition experiments under different names *are* recovered (M1DQ-E v0.7–v1.9) |
| U-13 | **SGR "B4" experiments** (Phase 4 meaning) | Stage A/B, 4.4-R, 4.5-T | — | L1–L4 | **UNRECOVERED.** Phase 4 B4 is described as a heuristic or cluster-betting rejector, "NOT SGR". The literal-SGR implementations that *are* recovered are M1DQ-E v1.4 / v1.5 / v1.6 |
| U-14 | Step 4.5-R, 4.5-S, 4.5-U1; A3, A9, A12, A14.3, A14.5, A14.6; E3.9 | Drive Docs (located; most not read in this task) | unknown | L4 | **DOC LOCATED, NOT AUDITED** — carry to the next pass |
| U-15 | "SGR" as an experiment identifier | — | — | L1–L5 | "SGR" is the Geifman & El-Yaniv (2017) method name used across several experiments (v1.4–v1.6, A10, Phase 4 discussions), not one experiment |

## 3. What was recovered instead

These items are listed in full in `RM1-P1.3-T01-experiment-inventory.csv`.

- **22 code bundles from Drive** (downloaded read-only, extracted outside the repository, not executed):
  - M1d-Q v0.1–v2.0 (20 bundles, created 2026-11-20/21);
  - M1c Phase E;
  - M1c trade-off robustness.
- Each bundle contains code, the shared generator `m1dq_generator_v04.py`, wire schema v0.4, `results_*.json`, run logs, test files and a report.
- Code files with the same name are byte-identical across bundles; only `run.log` and `tests.log` differ.
- M1b loose files are located on Drive but were not downloaded.

## 4. Recommendations

1. **Ask ChatGPT, or check your local downloads, for the Phase 4 and A10 ZIPs.** Their exact names are in U-05 to U-10. If they exist, place them in an approved evidence folder before P1.3 continues.
2. **If they cannot be found, record them formally as UNRECOVERED** in the decision log (proposed in `RM1-P1.3-T01-shared-state-proposal.md`). Do not cite their figures (TR-17 to TR-24 in the traceability CSV) as experimental evidence.
3. **Do not regenerate them from the reports.** A re-implementation is a new experiment with a new identifier, not a recovery.
