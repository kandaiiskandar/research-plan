# RM1 Evidence Traceability

Seeded on 2026-12-06 from `audits/RM1-P1.3-T01/RM1-P1.3-T01-evidence-traceability.csv` (27 claims). Values are copied from that file without change; only the status columns below were added.

**Rule:** every reportable number binds to an artefact field. Prose is never a source. A claim whose code and raw data are unrecovered stays `REPORTED_ONLY`, whatever its plausibility.

**Status columns**

| Column | Meaning |
|---|---|
| `artefact` | whether the source artefact is held (repo or `research/rm1/evidence/`) |
| `arith` | arithmetic verified (recomputed / read from artefact / no) |
| `repro` | independently reproduced by re-execution |
| `stats` | statistical assumptions validated |
| `approved` | scientific claim approved |

| ID | Claim | Value | Num / Den | Source (field) | Trace status | artefact | arith | repro | stats | approved |
|---|---|---|---|---|---|---|---|---|---|---|
| TR-01 | Window CAUTION occupancy PRIMARY (Delta_L2) | 5.8128% | 531 / 9135 | research-test-2 @68b7c80 research_audits/A18_2_CFB_v0_1_20261121/06b_type_by_state_crosstab.csv; research/non-degeneracy/n1-n4-results.json (B0-UNRESTRICTED CAUTION row_total=531; state rows sum 4687+531+3917=9135; P_S_CAUTION_pct=5.8128) | VERIFIED_FROM_ARTEFACT | YES | READ_FROM_ARTEFACT | NO | NO | NO |
| TR-02 | Window CAUTION occupancy RESOLUTION | 4.48% | 266 / 5935 | research-test-2 @68b7c80 research_audits/A18_1_step4_20261121/04_state_occupancy.csv (state occupancy rows) | REPO_ARTEFACT_VERIFIED_BY_DSC07 | YES | READ_FROM_ARTEFACT | NO | NO | NO |
| TR-03 | A18.2 B2_FROZEN_VARYING incremental binding (C1-admitted, C2-excluded) | 2.4849% | 227 / 9135 | research-test-2 @68b7c80 A18_2 06b_type_by_state_crosstab.csv (B2 CAUTION DepartureTime 24 + Duration 203 = 227) | VERIFIED_RECOMPUTED | YES | RECOMPUTED | NO | NO | NO |
| TR-04 | Clustering of the 227 incremental cases | 89 of 1827 day-clusters; max 3 per day | 89 / 1827 | research-test-2 @68b7c80 A18_2 08_sensitivity_and_cluster_summary.csv (CL-01, CL-03, CL-04) | VERIFIED_FROM_ARTEFACT | YES | READ_FROM_ARTEFACT | NO | NO | NO |
| TR-05 | B2 proposal-type totals | Go 7882; Duration 810; DepartureTime 435; Delay 8 | – / 9135 | research-test-2 @68b7c80 A18_2 07_static_controls_and_nondegeneracy.csv ND-01; 06b crosstab (column sums of 06b reproduce ND-01) | VERIFIED_RECOMPUTED | YES | RECOMPUTED | NO | NO | NO |
| TR-06 | Layer 3 fidelity census advisory output | CAUTION ["Delay"] 244; CAUTION [] 16; SAFE [] 32; UNSAFE 0 episodes | 244 / 292 | research-test-2 @68b7c80 data/journal1-layer3-prototype/batch5-fidelity-evaluation/fidelity-traces.csv (state x advisory_conclusion_types recount) | VERIFIED_FROM_ARTEFACT | YES | READ_FROM_ARTEFACT | NO | NO | NO |
| TR-07 | Executable rule catalogue conclusions | 4 CAUTION rules, all conclusion_type Delay; R-SAFE-001 (Go) DEFERRED | – / – | research-test-2 @68b7c80 governance/canonical_rules.py (lines 38-60 (DEFERRED_RULES), 88/120/155/191 (conclusion_type="Delay"); GAP-03 line 25) | VERIFIED_FROM_CODE | YES | READ_FROM_ARTEFACT | NO | NO | NO |
| TR-08 | N1-N4 gate outcome | N1 PASS; N2 FAIL unstratified (0.0269) / PASS CAUTION-stratified (0.4633); N3 FAIL (0.4633 < 0.5) | – / 9135 | research-test-2 @68b7c80 research/non-degeneracy/n1-n4-results.json (N1_PASS, N2_*, N3_*) | VERIFIED_FROM_ARTEFACT | YES | READ_FROM_ARTEFACT | NO | NO | NO |
| TR-09 | M1DQ-E v1.0 uncertainty-policy certificate | PASS at 4.52% upper bound | 20 / 700 | Drive 1v-LfcLk8dZ14kTcVaBV8XQgG7pV7HCJl results_v10.json (/policies/uncertainty/verification_certificate) | VERIFIED_FROM_ARTEFACT | YES | READ_FROM_ARTEFACT | NO | NO | NO |
| TR-10 | M1DQ-E v1.2 conditional-risk verification | 0 of 12 policy x env checks certified; e.g. M1c no_acquire upper 7.67% | 4 / 163 | Drive 1mxZsSTNgo6R39k0PeD6gO2w8denviYFA results_v12.json (/results/<env>/<policy>/verification/certificate) | VERIFIED_FROM_ARTEFACT + CP RECOMPUTED (beta.ppf(1-0.05/12,5,159)=0.076718) | YES | RECOMPUTED | NO | NO | NO |
| TR-11 | M1DQ-E v1.3 finite-grid calibration | M1c: no eligible candidate for 6/6 policies; E2: 3/6 pass (always 17/685, U=4.50%) | 17 / 685 | Drive 1RuI8ESDpHkW42uD5YCLrRXPnsqsyyDIc results_v13.json + report table (/environments/E2_cumulative/policies/always_acquire/verification) | VERIFIED_FROM_ARTEFACT (E2 always row); other rows REPORT_IN_RECOVERED_BUNDLE | YES | READ_FROM_ARTEFACT | NO | NO | NO |
| TR-12 | M1DQ-E v1.6 literal SGR vs finite-grid CP (E2, always acquire) | SGR 15/580 U=4.49% PASS; grid 15/572 U=4.55% PASS; M1c 0 admissions both | 15 / 580 | Drive 1pu2j1zwXMAk559nQS_OahqCN-8W1Pyi- results_v16.json (/environments/E2_cumulative/published_method/always_acquire/results/*/verification) | VERIFIED_FROM_ARTEFACT | YES | READ_FROM_ARTEFACT | NO | NO | NO |
| TR-13 | M1DQ-E v1.9 certified configuration set | EMPTY for all 4 methods x 2 environments | 0 / 8 | Drive 1R9YUPiFrlSolwhOew5QLD8XACpMR9aB_ results_v19.json (/environments/*/selected_margins = null) | VERIFIED_FROM_ARTEFACT; REPRODUCED_EXACTLY (T03) | YES | RECOMPUTED (T03, R01) + CONFIRMED (ChatGPT) | YES (T03 exact re-execution) | PARTIAL (R01 proof, under assumptions) | NO |
| TR-14 | Best achievable CP upper bound in v1.9 calibration (zero events) | 8.02% | 0 / 80 | recomputed; also v2.0 results_v20.json (sample_size_calculations.forty_calibration_candidates_bonferroni.zero_event_upper_n80=0.0802) | VERIFIED_RECOMPUTED; REPRODUCED_EXACTLY (T03) | YES | RECOMPUTED (Claude T03, R01) + CONFIRMED (ChatGPT T03, R01; 8.0162 %) | YES (T03 exact re-execution of v2.0) | PARTIAL (exact binomial formula; IID assumption) | NO |
| TR-15 | Minimum zero-event sample sizes | 59 / 72 / 99 / 131 for alpha .05 / .025 / .00625 / .00125 | – / – | Drive 1H5mQgUbsPYkMX8fSaSIxtGJ2qkj1KsCb results_v20.json (sample_size_calculations.*.minimum_n_zero_events) | VERIFIED_FROM_ARTEFACT | YES | READ_FROM_ARTEFACT | NO | NO | NO |
| TR-16 | v1.9 policy-logic runtime | mean ~0.18 ms; p99 0.38-0.41 ms; RSS increment 0 KiB | – / 500 repeats | Drive results_v19.json (/environments/*/runtime_profile) | VERIFIED_FROM_ARTEFACT | YES | READ_FROM_ARTEFACT | NO | NO | NO |
| TR-17 | Phase 4 Stage B coverage / conditional violation | B2 80.312%/2.023%; B2Q 69.937%/2.324%; G identical to B2Q; B4 70.750%/2.385% | – / 1600 | Drive Doc 1bGRHnqOvPeoeorrGyfzhG4aV4TSQv-5pyVY3GONygZI §5 (report text) | REPORTED_ONLY_CODE_AND_DATA_UNRECOVERED | NO (report only) | NO | NO | NO | NO |
| TR-18 | 1,200-cluster pilot B2Q vs B2 | coverage 69.44% vs 79.45% (diff -10.01 pp, boot CI [-10.58,-9.41]); risk 1.62% vs 1.53% (diff +0.086 pp, CI [-0.072,+0.231]) | – / 9600 | Drive Doc 1T3NozkpOamMTvLSJEqq58xAl-sBvMHoZB1ndQS45urs §3 (report text) | REPORTED_ONLY_CODE_AND_DATA_UNRECOVERED | NO (report only) | NO | NO | NO | NO |
| TR-19 | Power planning for B2Q-B2 coverage effect | n = 824 / 206 / 92 / 33 clusters for d = 1/2/3/5 pp | – / – | Drive Doc 4.4 §5 (formula with SD 0.10245) | REPORTED; ARITHMETIC_RECOMPUTED_FROM_REPORTED_INPUTS | NO (report only) | RECOMPUTED | NO | NO | NO |
| TR-20 | Step 4.4-R calibration | NO QUALIFIED POLICY; G=B2Q on 1,600/1,600; B2Q admissions 1,064/1,600; 112/112 tests | 1064 / 1600 | Drive Doc 1pc8foDnBxsGpUbBt3gH1ks4kWKkJ7aiWDoQKyJHV1tA §3 (report text) | REPORTED_ONLY_CODE_AND_DATA_UNRECOVERED | NO (report only) | NO | NO | NO | NO |
| TR-21 | Step 4.5-T selective arm | QUALIFIED at threshold -0.4 on 1,000 clusters but NONBINDING: 1,256/2,000 admissions and 25 violations in both arms | 25 / 1256 | Drive Doc 1BWKBf-vAFNew-S7ekQ1QXv4xIvuckq_w1DofUk8ynpE §3 (report text) | REPORTED_ONLY_CODE_AND_DATA_UNRECOVERED | NO (report only) | NO | NO | NO | NO |
| TR-22 | Step 4.5-T Hoeffding/Bonferroni joint test | 0/300 rejections in all 12 scenario x n cells (n up to 5,000) | 0 / 300 | Drive Doc 4.5-T §5 (report text) | REPORTED_ONLY_CODE_AND_DATA_UNRECOVERED | NO (report only) | NO | NO | NO | NO |
| TR-23 | Step 4.5-P readiness | 112/112 rerun; 10/10 audit tests; HOLD_NOT_FROZEN; 0 of 16 approvals | – / – | Drive Doc 1ShY_H5-RnrWIo9GLZyjoawppumnsyxcf5pWLCv42jbw §1, §8 (report text) | REPORTED_ONLY_CODE_AND_DATA_UNRECOVERED | NO (report only) | NO | NO | NO | NO |
| TR-24 | A10 literal SGR demo (target 0.05) | held-out error 56/1,282 = 4.37% | 56 / 1282 | Drive Doc 1PmfsPk6qFumsau0A1i_vjwAX4rYlw3nude3oHbDyNms (report text) | REPORTED_ONLY; ARITHMETIC_CONSISTENT | NO (report only) | RECOMPUTED | NO | NO | NO |
| TR-25 | SGR iteration count rule | v1.6 code: k=floor(log2 m); A10 doc: k=ceil(log2 m); v1.4 doc: ceil(log2 700)=10 | – / – | Drive v1.6 evaluate_v16.py line 27; A10 Doc; v1.4 md (code + docs) | CONTRADICTION_UNRESOLVED (historical; RESOLVED in T05 — see CX-01, TR-44) | n/a | NO | NO | NO | NO |
| TR-26 | v2.1 pilot verification table | e.g. M1c no-acquisition 61.5% coverage / 10.4% risk | – / 1280 per env | Drive Doc 1kNj5dUqexdqAENyUe0zi4NdH5Cr1W-etis-S-8O0doA §3 (user-supplied summary table) | REPORTED_ONLY; RAW_UNAVAILABLE_SINCE_2026-11-21 | NO (report only) | NO | NO | NO | NO |
| TR-27 | Independent weather events behind window CAUTION | 85-123 events (17-25/yr) | – / – | P0 / P3 documents only (P4D-03) | REPORTED_ONLY (no saved computation) | NO (report only) | NO | NO | NO | NO |
| TR-28 | Candidates passing the unadjusted exact binomial test (α = 0.05), v1.9 calibration | 0 of 40 | 0 / 40 | research/rm1/audits/RM1-P1.3-T03-R01/unadjusted-candidate-analysis.csv (pass_unadjusted_alpha_0.05) | VERIFIED_RECOMPUTED | YES | RECOMPUTED (Claude R01) + CONFIRMED (ChatGPT) | n/a (from saved T03 counts) | PARTIAL | NO |
| TR-29 | Strongest v1.9 candidate (min p) | E2_cumulative / proximity / +0.16: k=1, n=75, risk 1.3333 %, p=0.105595, unadjusted U95=6.1695 % | 1 / 75 | research/rm1/audits/RM1-P1.3-T03-R01/unadjusted-candidate-analysis.csv (row E2_cumulative,proximity,0.16) | VERIFIED_RECOMPUTED | YES | RECOMPUTED (Claude R01) + CONFIRMED (ChatGPT) | n/a | PARTIAL | NO |
| TR-30 | Minimum eligible n to pass with k violations (one-sided exact binomial, target 5 %) | α=0.05: 59/93/124/153; α=0.00125: 131/176/215/251 (k=0–3) | – / – | research/rm1/audits/RM1-P1.3-T03-R01/scientific-review-reconciliation.md §2 | VERIFIED_RECOMPUTED | YES | RECOMPUTED (Claude R01) + CONFIRMED (ChatGPT) | n/a | YES (exact formula) | NO |
| TR-31 | Unadjusted failure decomposition of 40 candidates | 12 infeasible even with k=0 (n=22–49); 28 feasible only at k=0, all observed k≥1 (n=61–80) | 12+28 / 40 | research/rm1/audits/RM1-P1.3-T03-R01/unadjusted-candidate-analysis.csv (zero_event_feasible_unadjusted, violating_sequences_k) | VERIFIED_RECOMPUTED | YES | RECOMPUTED (Claude R01) + CONFIRMED (ChatGPT) | n/a | PARTIAL | NO |
| TR-32 | T03 audit manifest verified locally | 36/36 OK, 0 unlisted (29 under results/) | 36 / 36 | research/rm1/audits/RM1-P1.3-T03/SHA256SUMS.txt (sha256 5c7672d2…31967) | VERIFIED_FROM_ARTEFACT | YES | n/a | n/a | n/a | NO |
| TR-33 | M1DQ-E v1.3 exact reproduction | 5,533 / 5,534 JSON leaves identical (exception: elapsed_s); rerun without PYTHONHASHSEED identical; 12/12 original tests | 5533 / 5534 | research/rm1/audits/RM1-P1.3-T04/RM1-P1.3-T04-result-comparison.csv | REPRODUCED_EXACTLY | YES | n/a | YES (T04) | n/a | NO |
| TR-34 | v1.3 candidate-level recomputation | 980 / 980 certification decisions agree; maximum absolute CP difference 6.66e-16 | 980 / 980 | research/rm1/audits/RM1-P1.3-T04/results/independent-checks/candidate_level_independent.csv (newly instrumented counts) | VERIFIED_RECOMPUTED | YES | RECOMPUTED (Claude T04) + CONFIRMED (ChatGPT) | YES | PARTIAL (by family, T04-Q01) | NO |
| TR-35 | v1.3 adjusted calibration passes | M1c 0 / 490; E2 28 / 490 = 19 code-fixed (no_acquire 2, always_acquire 8, random_50 9) + 9 calibration-dependent numerical certification-rule passes (boundary_50 6, uncertainty_50 3) | 28 / 490 | research/rm1/audits/RM1-P1.3-T04/RM1-P1.3-T04-candidate-certification-analysis.csv (certified_by_pvalue_rule) | VERIFIED_RECOMPUTED | YES | RECOMPUTED (Claude T04) + CONFIRMED (ChatGPT) | YES | PARTIAL (by family) | NO |
| TR-36 | v1.3 unadjusted passes at α = 0.05 (exploratory; no FWER) | M1c 4 / 490; E2 117 / 490; E2 selective_reject 0 / 245 adjusted vs 36 / 245 unadjusted | 117 / 490 | research/rm1/audits/RM1-P1.3-T04/RM1-P1.3-T04-candidate-certification-analysis.csv (pass_unadjusted_alpha05) | VERIFIED_RECOMPUTED | YES | RECOMPUTED (Claude T04) + CONFIRMED (ChatGPT) | n/a | n/a (exploratory) | NO |
| TR-37 | v1.3 fixed-policy results (E2) | Calibration: no_acquire 0.000 (223/2, U 4.922 %), always_acquire −0.100 (342/5, 4.723 %), random_50 −0.100 (323/4, 4.496 %). Verification U(α/12): always_acquire 685/17 4.503 % pass; no_acquire 455/13 5.600 % fail; random_50 667/20 5.198 % fail (insufficient evidence) | 17 / 685 | research/rm1/audits/RM1-P1.3-T04/results/independent-checks/policy_level_certification_summary.csv | VERIFIED_RECOMPUTED | YES | RECOMPUTED (Claude T04) + CONFIRMED (ChatGPT) | YES | PARTIAL (fixed-policy assumptions; verification reuse T04-Q03) | NO |
| TR-38 | v1.3 calibration-dependent numerical passes (E2) | Calibration: boundary_50 −0.100 (318/3, U 4.035 %), uncertainty_50 −0.025 (253/2, 4.349 %) — numerical certification-rule passes, validity not established. Verification of fixed selected policy: 638/16 4.628 % pass; 522/12 4.634 % pass | 16 / 638 | research/rm1/audits/RM1-P1.3-T04/results/independent-checks/policy_level_certification_summary.csv | VERIFIED_RECOMPUTED | YES | RECOMPUTED (Claude T04) + CONFIRMED (ChatGPT) | YES | NO (calibration, T04-Q01); PARTIAL (verification, T04-Q03) | NO |
| TR-39 | Minimum eligible n, one-sided exact test, target 5 %, k = 0…3 | α 0.05: 59/93/124/153; α/12: 107/150/187/221; α/49: 135/181/220/256; α/245: 166/215/257/295 | – / – | research/rm1/audits/RM1-P1.3-T04/results/independent-checks/independent_summary.json (min_n_by_k) | VERIFIED_RECOMPUTED | YES | RECOMPUTED (Claude T04) + CONFIRMED (ChatGPT) | n/a | YES (exact formula) | NO |
| TR-40 | v1.3 verification outcomes without selection | 7 NOT_EXECUTED_NO_SELECTION (M1c × 6; E2 selective_reject) | 7 / 12 | research/rm1/audits/RM1-P1.3-T04/results/v1.3/results_v13.reproduced.json (verification = null) | VERIFIED_FROM_ARTEFACT | YES | n/a | YES | n/a | NO |
| TR-41 | T04 audit manifest verified | 38 / 38 OK, 0 unlisted | 38 / 38 | research/rm1/audits/RM1-P1.3-T04/SHA256SUMS.txt (sha256 8e872224…bcabc1) | VERIFIED_FROM_ARTEFACT | YES | n/a | n/a | n/a | NO |
| TR-42 | M1DQ-E v1.6 exact reproduction | 693 / 694 JSON leaves identical (exception: elapsed_seconds); rerun without PYTHONHASHSEED identical; 14/14 original tests | 693 / 694 | research/rm1/audits/RM1-P1.3-T05/RM1-P1.3-T05-result-comparison.csv | REPRODUCED_EXACTLY | YES | n/a | YES (T05) | n/a | NO |
| TR-43 | v1.6 bound recomputation | 1,660 bounds agree (114 trace incl. v1.4/v1.5 static, 1,410 enumerated thresholds, 128 grid, 8 verification); B* ≡ CP | 1660 / 1660 | research/rm1/audits/RM1-P1.3-T05/results/independent-checks/independent_summary.json | VERIFIED_RECOMPUTED | YES | RECOMPUTED (Claude T05: all 1,660) + CONFIRMED (ChatGPT: 114 historical search-trace bounds, 1,410 enumerated threshold bounds and selected verification calculations — not every grid bound) | YES | PARTIAL (fixed-policy only) | NO |
| TR-44 | Published SGR index conventions vs v1.6 | Published: k = ceil(log2 m), ceiling midpoint, δ/k (Algorithm 1 lines 4–5, arXiv:1705.08500v2 p.4; Theorem 3.2 p.5). v1.6: floor(log2 650) = 9, floor midpoint | – / – | research/rm1/audits/RM1-P1.3-T05/RM1-P1.3-T05-sgr-source-correspondence.md §2 | VERIFIED_FROM_SOURCE | YES | n/a | n/a | n/a | NO |
| TR-45 | v1.6 SGR outcomes | M1c ×2: no selection (0 enumerated thresholds numerically pass); E2 no_acquire: no selection; E2 always_acquire: sentinel candidate, cal 448/6 U 3.874 %, verification 580/15 U 4.485 % pass. Zero-coverage fallbacks: no selected substantive policy available for verification | 15 / 580 | research/rm1/audits/RM1-P1.3-T05/RM1-P1.3-T05-statistical-audit.md §4; results/independent-checks/verification_bounds_independent.csv | VERIFIED_RECOMPUTED | YES | RECOMPUTED (Claude T05) + CONFIRMED (ChatGPT) | YES | PARTIAL (adaptive guarantee unresolved) | NO |
| TR-46 | E2 no_acquire bisection miss (historical floor convention) | first test 326/6 U 5.2985 % fail; final 3/0 U 88.84 %; 80 enumerated thresholds numerically pass at δ/9 (exploratory), max coverage 377/650 = 0.58 (377/7, U 4.993 %), never visited | 80 / 416 | research/rm1/audits/RM1-P1.3-T05/RM1-P1.3-T05-search-trace.csv; results/independent-checks/threshold_enumeration_summary.csv | VERIFIED_RECOMPUTED | YES | RECOMPUTED (Claude T05) + CONFIRMED (ChatGPT) | YES | n/a (exploratory; not certified) | NO |
| TR-47 | Corrected-convention replay (supplementary numerical analysis; saved counts only) | ceil(log2 650) = 10, ceiling midpoint, δ/10: first 325/6 U 5.3598 %; second 163/2 U 6.5430 %; final 1/0 U 99.875 %; no passing iterate; 74 thresholds numerically pass, max coverage 318/650 = 0.4892 (318/5, U 4.9881 %), never visited | 74 / 416 | research/rm1/audits/RM1-P1.3-T05-FINAL/corrected-search-replay.csv; corrected-threshold-summary.csv | VERIFIED_RECOMPUTED | YES | RECOMPUTED (ChatGPT) + CONFIRMED (Claude) | n/a (replay of saved counts) | n/a (exploratory) | NO |
| TR-48 | Repeated evaluations, E2 always_acquire | floor: 9 evaluations over 2 distinct thresholds (7 redundant); ceiling replay: 10 over 2 (8 redundant) | 7 / 9 | research/rm1/audits/RM1-P1.3-T05/RM1-P1.3-T05-search-trace.csv; research/rm1/audits/RM1-P1.3-T05-FINAL/corrected-threshold-summary.csv | VERIFIED_FROM_ARTEFACT | YES | RECOMPUTED (Claude T05) + CONFIRMED (ChatGPT) | YES | n/a | NO |
| TR-49 | Cross-version evaluation reuse | v1.6 selection indices 0–849 used as verification in v1.3, v1.4, v1.5 (saved n = 1,000 each); calibration/train/test overlap similarly | – / – | research/rm1/audits/RM1-P1.3-T05/RM1-P1.3-T05-statistical-audit.md §3; results_v14.json, results_v15.json (sizes) | VERIFIED_FROM_ARTEFACT | YES | n/a | n/a | n/a | NO |
| TR-50 | T05 audit manifest verified | 39 / 39 OK, 0 unlisted | 39 / 39 | research/rm1/audits/RM1-P1.3-T05/SHA256SUMS.txt (sha256 b78d4724…261636) | VERIFIED_FROM_ARTEFACT | YES | n/a | n/a | n/a | NO |

## Notes carried from the source file

- **TR-01** — Definitionally equal to C1-vs-C2 divergence (EXP-11/P3D-09); not an admission-quality metric
- **TR-03** — Advisor is simulated, threshold branches unsourced (02_advisor_manifest.json)
- **TR-04** — Effective independent units << 9,135
- **TR-05** — Delay is 8/9135 proposals: B2 almost never proposes Delay
- **TR-06** — RM1-T00 reported 244 Delay / 48 empty; this task adds the state split (48 = 32 SAFE + 16 CAUTION)
- **TR-08** — Thresholds 0.1/0.2/0.5 are researcher-set; no statistical inference
- **TR-09** — Same JSON gives conditional violation 0.0556 (20/360 admitted). The pass is on the unconditional estimand; corrected in v1.1
- **TR-14** — Exceeds the 5% target: certification was impossible by design at n=80
- **TR-16** — ChatGPT container CPU, not a target device; excludes I/O, generator, network
- **TR-17** — Do not use as evidence until bundle recovered
- **TR-18** — Source of the RM1 register figure. Distinct from the Stage B 200-cluster pilot (TR-17)
- **TR-19** — Arithmetic reproduces; the SD itself is unrecovered. Also 341 clusters for delta_R=0.5 pp reproduces
- **TR-23** — Source of QualiTact Phase 5 statement
- **TR-24** — Bundle m1dq_phase_A10_reproduction_bundle.zip unrecovered
- **TR-25** — Must be checked against Geifman & El-Yaniv (2017) Algorithm 1 before any SGR result is cited
- **TR-26** — The v2.2 audit itself had no raw data
- **TR-27** — Open discrepancy P4D-03

- **TR-13** — The 8 verification outcomes are NOT_EXECUTED_NO_SELECTION (no candidate selected), not failed statistical tests.
- **TR-28–TR-31** — Computed from saved T03 counts only; no experiment re-run. Sample-size infeasibility at α=0.00125 is sufficient, not exclusive (R01-Q1).

- **TR-11** — Superseded in detail by TR-33–TR-40 (T04). The "E2: 3/6 pass" figure is the verification outcome; it mixes fixed-policy and calibration-dependent families (T04-Q02).
- **TR-34–TR-38** — Candidate-level counts are newly instrumented (calls to unmodified v1.3 functions), not recovered historical outputs (T04-Q09). "Numerical certification-rule pass" is used where validity is not established.

- **TR-12** — Reproduced exactly in T05 (TR-42, TR-45). The "literal SGR" label is qualified: v1.6 is an ADAPTED implementation (T05-Q01).
- **TR-46–TR-47** — Numerically passing thresholds are exploratory; a per-iteration allocation applied to every threshold gives no simultaneous validity (T05-Q03). TR-47 is supplementary numerical analysis of saved counts, not a new historical result.

- **TR-25** — Historical contradiction preserved. Resolved in T05: the published convention is ceil(log2 m) with ceiling midpoint (TR-44; CX-01 RESOLVED). Reconciliation RC04.
- **TR-43** — Verification scopes: Claude independently recomputed all 1,660 bounds in the T05 audit. ChatGPT independently verified the 114 historical search-trace bounds, the 1,410 enumerated threshold bounds and selected verification calculations; it is not credited with every grid bound. The 76 supplementary replay bounds (TR-47) are a separate analysis, verified by both, and are not part of the 1,660. Reconciliation RC05.

## Change log

- 2026-12-06 — initial seed (RM1-P1.3-T02). TR-14 annotated with the ChatGPT arithmetic confirmation reported in the T02 task text.

- 2026-12-06 — RM1-P1.3-T03 / T03-R01 final review (D-RM1-008, D-RM1-009): TR-13, TR-14 annotated as reproduced exactly; TR-28–TR-32 added.

- 2026-12-06 — RM1-P1.3-T04 final review (D-RM1-010): TR-33–TR-41 added; TR-11 note added.

- 2026-12-06 — RM1-P1.3-T05 final review (D-RM1-011): TR-42–TR-50 added; TR-12 note added.

- 2026-12-06 — RM1-P1.3-FINAL reconciliation (accepted, D-RM1-012): TR-25 cross-referenced to CX-01/TR-44; TR-43 verification scopes clarified. No numerical evidence changed.
