# RM1-T00 — Repository Orientation and Research State Audit

| Field | Value |
|---|---|
| Task | RM1-T00 (read-only repository orientation) |
| Milestone | RM1 — Computational Limitation Established |
| Executor | Claude (local repository investigation) |
| Date | 2026-12-06, 15:26–16:30 +08:00 |
| Repository | `/Users/iskandar/Documents/my_stuff/research-test-2` (remote `git@github.com:kandaiiskandar/research-plan.git`) |
| Git state audited | branch `j1/manuscript-v2-evidence-review`, HEAD `68b7c8082b8bebadd296857ef8c343655d7f721a` |
| Scientific approval | **None.** This report approves no claim and changes no research decision. |

## 0. Method, constraints and evidence labels

**What was done.** Directory listing, `git` read commands, reading of documents and source code, SHA-256 checks of existing manifests (read-only, output to stdout only), static grep checks of code against documentation. In addition, the Google Drive connector was used read-only to locate the RM1 coordination documents referenced by the task (they are not in the repository).

**What was not done.** No file in the repository was created, modified, moved or deleted. No experiment, replay, sensitivity grid, test suite or analysis script was executed. No package was installed. Nothing was committed, pushed or fetched. The report itself was written outside the repository.

**Environment note.** Shell commands ran in the Cowork Linux VM on your Mac (aarch64, Python 3.10.12), which mounts the repository folder. Your native macOS Python environment was **not** inspected.

**Evidence labels used throughout.**

| Label | Meaning |
|---|---|
| **[V]** | Verified in this audit directly from repository files, code, `git` output or hash computation |
| **[R]** | Reported by an existing repository artefact (a prior agent or researcher record); not re-verified here |
| **[D]** | Read from a Google Drive document (outside the repository) |
| **[I]** | Interpretation by this audit; not evidence |

Previous conclusions are treated as **[R]** unless this audit re-checked them.

---

## 1. Current repository directory structure

### 1.1 Top level [V]

| Path | Tracked files | Role |
|---|---:|---|
| `CLAUDE.md` | 1 | Agent instructions for Claude (31 KB, last modified 2026-09-23) |
| `README.md`, `index.md`, `_config.yml`, `_layouts/`, `_includes/`, `assets/`, `.github/workflows/jekyll-gh-pages.yml` | — | Jekyll GitHub Pages site scaffolding |
| `PhD-ORGANIZATION-SYSTEM.md`, `PUBLICATION-THESIS-SYNC.md` | 2 | Organisation and publication tracking (2026-08/09) |
| `data/` | 404 | Raw environmental data, solar artefact, prediction register, per-task output folders (17 MB) |
| `scripts/` | 28 | Data collection, canonical replay/analysis, sensitivity, register management, PDF→Markdown converters |
| `governance/` | 9 | Layer 3 rule-based engine (Python package) |
| `tests/` | 3 | `test_governance_engine.py` (139 test functions), `test_journal1_e5_benchmark.py` |
| `docs/` | 180 + 25 | Canonical, analysis, justification, chapter, implementation, reproducibility, superpowers plans |
| `journal1/evidence-review/` | 318 | Journal 1 evidence passes P0–P6, P5R, DSC-07 (newest work) |
| `research_audits/` | 98 | Verification chain A18.1 Steps 2–4, A18.2, A18.2-R, A18.4 Pass 3A r2 |
| `research/` | 43 | Next-research planning, Path B, non-degeneracy gate N1–N4, causal replication, supervisor memoranda |
| `Claude outputs/` | 31 | Earlier A18.4 Pass 3A outputs and tarballs, novelty-branch copies |
| `publications/` | 118 | AAI 2026, IPSci 2026, Journal 1, Journal 2 drafts and submissions |
| `papers/` | 243 + 3 | Source PDFs, Scopus reports, Markdown conversions, review plan, comparison table |
| `notes/` | 120 + 5 | Per-paper extraction notes |
| `.claude/` | 11 | Claude commands, prompts, `humanizer` skill, `settings.local.json` |
| `.superpowers/sdd/` | (untracked by `.gitignore` in that folder) | July 2026 subagent task briefs, reports and review diffs |
| `requirements-aai-2026.txt` | 1 | Retrospective pin file (pandas 2.3.3, numpy 2.2.6) |

Total tracked files: **1,653** [V].

### 1.2 Key second-level folders [V]

- `data/`: seven raw CSVs (§5), `prediction-register.csv`, `solar/`, `c5/`–`c8/` (SDR-001 closure), and 24 task folders such as `journal1-layer3-prototype/batch5-fidelity-evaluation/`, `journal1-e5-benchmark/`, `canonical-repository-drift-sync/`.
- `scripts/`: top-level analysis scripts; `sensitivity/` (`threshold_sensitivity.py`, `gt_counterfactual.py`, `solar.py`); `solar/build_solar_artefacts.py`; `c5/`, `c6/`, `c8/` (register and hysteresis closure scripts).
- `journal1/evidence-review/`: `p0/`, `p0_v0.2/`, `p1/`, `p2/`, `p3/`, `p4/`, `p5/`, `p5r/`, `p6/`, `dsc07/`, plus `J1_P0_RECHECK_v0.1.md`.
- `research_audits/`: `A18_1_step2_20261121/`, `A18_1_step3_20261121/`, `A18_1_step4_20261121/`, `A18_2_CFB_v0_1_20261121/`, `A18_2_R_reconciliation_20261122/`, `A18_4_pass3A_r2/`.

---

## 2. Existing research documentation

### 2.1 Authority chain as recorded in the repository [V]

| Rank | Document | Status in repo |
|---|---|---|
| 1 | `docs/analysis/final-research-chain-lock.md` (2026-09-21) | Self-declared authoritative. Freezes literature position (§A), problems (§B), Gap A (§C), Gap B (§D), **RQ1–RQ3** (§E), framing (§F), governance contract (§G) |
| 2 | `docs/analysis/canonical-revision-report.md` | Present |
| 3 | `docs/analysis/experiment-report-delta-l2.md` (+ `.pdf`) | Present; the canonical experiment report |
| 4 | `docs/analysis/rq-finalisation.md` | Present |
| 5 | `docs/analysis/threshold-sensitivity-analysis.md` | Present |
| — | `docs/canonical/appendix-c-formalisation.md` | Formal definitions (CLAUDE.md names it single source of truth for variables) |
| — | `docs/analysis/SESSION-HANDOVER-2026-09-21.md` | Agent handover; "Next major task: Journal 1 Manuscript V2" |
| — | `docs/analysis/open-issues-log.md` | ISSUE-1 resolved; ISSUE-2 and ISSUE-3 open (gap-claim wording) |

### 2.2 Newest documentation (November 2026) [V]

- `journal1/evidence-review/p0…p6`, `p5r`, `dsc07`: the Journal 1 evidence review. Every package carries a README, execution log, claims JSON, discrepancy register, limitations file and `SHA256SUMS.txt`. P6 (2026-11-23) is the latest: agent-proposed outcome **ACCEPT_WITH_PRIOR_ART_LIMITATION**, `scientific_approval: false`, novelty ceiling **SOURCE_LIMITED_GAP** [R].
- `research/next-research-decision-package.md`, `research/next-research-plan.md`, `research/path-b-*.md`, `research/supervisor-decision-memorandum.md`, `research/supervisor-comments-path-b*.md`, `research/d4-*.md`, `research/n1-n4-causal-replication-spec*.md`.

### 2.3 RM1 coordination documents — on Drive, not in the repository [D]

| Drive document | Date | Relevance |
|---|---|---|
| *PhD Research Roadmap — Mechanism-Level Limitation Investigation and Candidate Method Development* | 2026-12-05 | Defines the mechanism-driven transition and RM1–RM5 |
| *RM1 Phase 1 — Research Evidence and Computational Problem Register v1.0* | 2026-12-05 | P1.1 mechanism inventory (CM01–CM17), P1.2 rejected novelty claims (NC01–NC06), literature LR01–LR13, problem register CP01–CP13, directions D1–D3, and the **P1.3 definition** |
| `J1_00 — Review Ledger` (Google Sheet) | last modified 2026-11-23 | Decision/finding ledger used by P0–P6 (D-xxx, N-xxx, F-xxx IDs) |
| *M1d-Q v2.4 / v2.5* documents (A18.1–A18.4 plans and agent instructions) | 2026-11-21/22 | Task specifications for the `research_audits/` packages |
| *QualiTact Assessment Phases 4–6* | 2026-11-23 | Contain the M1d-Q baseline family B0/B1/B2/B2-Q/G/B4/B5 and a 1,200-cluster pilot |

**No file in the repository mentions RM1, P1.3, "mechanism-driven" or "Computational Limitation"** (full-text search, all non-paper folders) [V].

---

## 3. Implemented computational mechanisms and baselines

### 3.1 Safety-state classifier `f` / `F_{D,τ}` [V]

- Implemented as `max(g_w, g_r, g_m, g_o, g_t)` with thresholds `W_CAUTION, W_UNSAFE = 21.6, 27.0`, `R_CAUTION, R_UNSAFE = 10.0, 20.0`, small-vessel `LO, HI = 1.0, 1.25` (`scripts/condition_comparison.py` lines 63, 72, 76, 160–166). Thunderstorm codes `{95, 96, 99}` escalate `g_r` to UNSAFE. These values match CLAUDE.md.
- `g_t` is shared: `scripts/canonical_gt.py` reads `data/solar/solar-events-daily.csv`. The superseded fixed-clock `g_t` in `scripts/historical_replay.py` line 97 raises `NotImplementedError` [V].
- **The rest of the classifier is not shared.** Independent `classify`/`g_*` implementations exist in at least ten scripts: `canonical_figures.py`, `condition_comparison.py`, `compare_v1_v2.py`, `diagnostic_binding.py`, `historical_replay.py`, `hysteresis_analysis.py`, `threshold_decision.py`, `threshold_comparison.py`, `sensitivity/threshold_sensitivity.py`, `c5/three_stage_hysteresis.py`, `c6/reresolve_predictions.py` [V].
- `g_m` is held at `none` (declared exclusion `D = {m}`); the replay **drops rows with missing wave/wind/precip** (`dropna`, `condition_comparison.py` line 148; `canonical_figures.py` line 127) instead of resolving them to UNSAFE [V].

### 3.2 Governance policies and baselines (deterministic replay) [V]

Defined in `scripts/condition_comparison.py` lines 81–104:

| ID | Policy | SAFE | CAUTION | UNSAFE |
|---|---|---|---|---|
| C0 | Ungated | FULL | FULL | FULL |
| C1 | Binary participation gate | FULL | FULL | ∅ |
| C3 | "Flehmig-style" traffic light | FULL | FULL | ∅ |
| C2 | Proposed graduated gate | FULL | {Go, Delay} | ∅ |

FULL = {Go, Delay, DepartureTime, Duration}. **C1 and C3 are the same map** — the C3 baseline is identical to C1 by construction, not by measurement [V].

### 3.3 Layer 3 rule-based engine (`governance/`) [V]

- Modules: `rule.py`, `rule_repository.py`, `rule_set_provider.py` (`get_governance_config`, `select_rule_set`, `validate_rule_set`), `reasoning_engine.py`, `reasoning_episode.py` (`DecisionContext`, `execute_episode`), `fidelity_trace.py`, `advisory.py`, `canonical_rules.py`.
- Rules loaded: `R-CAUTION-001`…`R-CAUTION-004`. `R-SAFE-001` is listed in `DEFERRED_RULES` ("STATE_RESTATEMENT") and is not executable (`canonical_rules.py` lines 8–68).
- The engine receives the safety state from the caller; it does not compute `f` [V by reading `reasoning_episode.py`; also P3D-17 [R]].
- Advisory output across the saved 292-episode fidelity census: `["Delay"]` × 244, `[]` × 48; zero Go, DepartureTime or Duration (`data/journal1-layer3-prototype/batch5-fidelity-evaluation/fidelity-traces.csv`, recounted) [V].

### 3.4 Other mechanisms and comparators

| Mechanism | Location | Nature |
|---|---|---|
| Hysteresis (two- and three-stage) | `scripts/hysteresis_analysis.py`, `scripts/c5/three_stage_hysteresis.py` | Implemented [V] |
| Simulated advisors B0_UNRESTRICTED, B1_CONSTANT, B2_FROZEN_VARYING | `research_audits/A18_2_CFB_v0_1_20261121/15_run_experiment.py`, `02_advisor_manifest.json` | **Simulated** deterministic heuristic, "NOT a validated advisor" (manifest text) [V] |
| External candidate-advice generator + N1–N4 gate | `research/non-degeneracy/non_degeneracy_gate.py`; `research/non-degeneracy/causal/causal_replication.py` | Implemented, results saved [V]; not checked by P3 [R] |
| E5 latency benchmark harness | `scripts/journal1_e5_benchmark.py` | Development-machine reference only [R] |
| Shielding, RAC, AC-RAC, CDT, selective prediction, risk-controlled admission (RM1 CM04, CM07–CM17) | — | **No implementation found in the repository** [V by search] |
| Contextual mask B2, evidence-quality mask B2-Q, graduated map G, selective rejector B4, acquisition B5 (M1d-Q family) | — | **No code found in the repository on any branch** [V by `git grep` across all local and remote-tracking refs] |

---

## 4. Existing experiments and their current status

The P3 experiment register (`journal1/evidence-review/p3/03_EXPERIMENT_SCOPE_AND_ELIGIBILITY.csv`) is the most complete inventory in the repository. Primary artefacts listed below were checked for existence [V]; scope and tier are as recorded [R].

| ID | Experiment | RQ | P3 scope | Primary artefact (exists) |
|---|---|---|---|---|
| EXP-01 | Canonical replay C0–C3, PRIMARY and RESOLUTION | RQ2 | Core | `research_audits/A18_1_step4_20261121/04_state_occupancy.csv`, `06_policy_pairwise_divergence.csv` ✓ |
| EXP-02 | Threshold sensitivity grid | RQ2 | Core | Step 4 `08_sensitivity_and_secondary_results.csv`, `pathA_threshold_sensitivity.log` ✓ |
| EXP-03 | Common-period comparison (383/5,935) | RQ2 | Core | Step 4 `08` SENS-081/082 ✓ (single-path; DSC07-17) |
| EXP-04 | Daylight-only denominator | RQ2 | Core | Step 4 `08`; `p2/outputs/p2_gt_slot_audit.json` ✓ |
| EXP-05 | Vessel-class wave bands | RQ2 | Supporting | Step 4 `08` ✓ |
| EXP-06 | Component attribution (window CAUTION) | RQ3 | Core | Step 4 `05_component_risk_decomposition.csv` ✓ |
| EXP-07 | `g_o` share of all daylight CAUTION | RQ3 | Supporting | `p0_v0.2/checks/p0_small_checks_output.json` ✓ (P0-only; P3D-01) |
| EXP-08 | `g_w` activation count | RQ3 | Core | Step 4 `05`; P0 checks ✓ |
| EXP-09 | Governance contract reconstruction, fixtures | RQ1 | Core | Step 3 `_test_summary.json`, `audit_status.json` ✓ |
| EXP-10 | Formal properties (Totality, Containment, Safety Dominance) | RQ1 | Core | `appendix-c-formalisation.md`; `p2/09_FORMAL_PROPERTIES.md` ✓ (documented, not re-derived) |
| EXP-11 | C1 = C3 identity | RQ1/RQ2 | Core | `condition_comparison.py` ✓ |
| EXP-12 | Layer 3 fidelity F1–F3 | RQ1 | Supporting | `data/journal1-layer3-prototype/batch5-fidelity-evaluation/` ✓ |
| EXP-13 | Governance engine unit tests | RQ1 | Core | `p2/08_TEST_RESULTS.json` (139 run, 139 passed, exit 0) ✓ |
| EXP-14 | A18.1 Step 2 data provenance audit | all | Core | `research_audits/A18_1_step2_20261121/` ✓ |
| EXP-15 | A18.2 counterfactual proposal binding (B2 = 227/9,135 = 2.4849%) | separate | Developmental | A18.2 `05_exclusion_and_incremental_binding.csv` ✓ |
| EXP-16 | A18.2-R reconciliation | separate | Developmental | A18.2-R `audit_status.json` ✓ |
| EXP-17 | Non-degeneracy gate N1–N4, causal replication | none | Excluded | `research/non-degeneracy/n1-n4-results.json`, `causal/results-causal-replication.json` ✓ |
| EXP-18 | Transitions and hysteresis | none | Excluded | `data/journal1-canonical-consistency-sync/empirical-verification.json` ✓ (documentary) |
| EXP-19 | E5 benchmark harness | none | Excluded | `data/journal1-e5-benchmark/latency-results.json` ✓ |
| EXP-20 | A18.3 reference design | none | Unverified | **No A18_3 folder exists** [V] |
| EXP-21 | A18.4 Pass 3A source acquisition | none | Excluded/HOLD | `research_audits/A18_4_pass3A_r2/raw/` holds only `README.md` [V] |

**Experiments referenced by the RM1 register but absent from the repository** [V by search; existence on Drive D]:

| RM1 P1.3 target | What the repository contains |
|---|---|
| M1 | Only as a row label in `research/novelty-branch/g4-minimum-evaluation-design.md` ("Formalise τ_t grounding"). No experiment of that name. |
| M1d-Q | Not an experiment in the repo. It is the **version name of the Drive protocol family** (v2.4, v2.5) under which A18.1–A18.4 were specified; the A18.2 contract carries `experiment_id: "M1dQ-A18.2-CFB-v0.1"`. |
| B2 | In the repo, `B2_FROZEN_VARYING` = a simulated advisor in A18.2. In the Drive QualiTact Phase 5 doc, "B2" = an *ordinary context mask* baseline. **Same identifier, different objects.** |
| B2-Q | **Not found** in the repo on any branch. Drive reports an exploratory 1,200-cluster pilot (≈69.44% B2-Q coverage vs ≈79.45% B2; "no persuasive reference-risk gain") and a Step 4.5-P audit (112/112 software tests, 10/10 audit tests, HOLD_NOT_FROZEN) [D]. No code, data or result file for these was located. |
| SGR | **Not found** in the repo or in a Drive full-text search. |

---

## 5. Available datasets and scenario generators

### 5.1 Observed (reanalysis) data [V]

| File | Rows (A18.1 Step 2 record) | Role | Hash vs Step 2 manifest |
|---|---:|---|---|
| `data/raw_weather_sea.csv` | 43,848 | RAW_SOURCE (wind, gusts, precip, WMO code; sea cell) | match |
| `data/raw_marine_era5_sea.csv` | 43,848 | RAW_SOURCE, PRIMARY (ERA5-Ocean ~50 km) | match |
| `data/raw_marine_mfwam.csv` | 28,512 | RAW_SOURCE, RESOLUTION (MFWAM ~8 km); 11 NaN wave rows on 2021-10-01 dropped → 28,501 (P1 `08_MISSINGNESS_AND_DSC12.csv`) | match |
| `data/raw_weather.csv`, `data/raw_marine.csv` | 43,848 each | RAW_SUPERSEDED (v1 land cell) | match |
| `data/raw_rainfall.csv` | — | Superseded v1 rainfall | match |
| `data/raw_tide_marea.csv` | — | Tide; not read by any canonical analysis script | match |
| `data/solar/solar-events-daily.csv` | — | Frozen solar artefact for `g_t` | (in C-series records) |
| `data/prediction-register.csv` | — | Pre-registered predictions P01–P24 | — |

All 27 non-self entries of the A18.1 Step 2 manifest hash-match the current files; the one mismatch is the manifest's own `audit_status.json` (known: DSC-06 / DSC07-12) [V]. **The raw data have not changed since 2026-11-21.**

Not available: any marine-warning archive (`m`), any issue-time forecast archive, any incident register, any independent advice-suitability or harm label (R2), any Copernicus/NOAA retrieval for A18.4 (0 bytes) [V for repo contents; R for the reasons].

### 5.2 Scenario generators and synthetic sources [V]

| Generator | Output | Grounding |
|---|---|---|
| `scripts/journal1_layer3_fidelity_evaluation.py` (`classify_combination`) | 292 enumerated synthetic episodes | Synthetic state-space enumeration |
| A18.2 `15_run_experiment.py` | Proposal ledger, case × advisor × policy | Simulated advisors over the real replay cases |
| `research/non-degeneracy/non_degeneracy_gate.py`, `causal/causal_replication.py`, `run_replication.py` | `n1-n4-case-table.csv`, case tables G-A/G-B/G-L | External candidate-advice generator over the real replay; N1 pass, N2 fails unstratified / passes CAUTION-stratified, N3 fails (`n1-n4-results.json`) |
| A18.1 Step 3 `08_reconstruction_reference.py`, `09_test_reconstruction.py` | 62 boundary fixtures, 164 parity rows | Constructed fixtures |
| `scripts/collect_raw_v2.py`, `openmeteo_raw_*.py`, `tide_marea_download.py` | Raw CSVs | Network collectors (Open-Meteo, tide API); not needed to reproduce results |

No generator exists in the repository for the M1d-Q synthetic "reference worlds", the 1,200-cluster pilot, or the `SYNTHETIC_V24` action set [V by search].

---

## 6. Available experimental results and technical reports

### 6.1 Package integrity [V]

| Package | Manifest result |
|---|---|
| `journal1/evidence-review/p0`, `p0_v0.2`, `p1`, `p2`, `p3`, `p4`, `p5`, `p5r`, `p6`, `dsc07` | 21, 26, 17, 33, 38, 38, 35, 26, 42, 31 entries — **all OK** |
| `research_audits/A18_1_step2_20261121` | 27 OK, 1 self-reference mismatch (known) |
| `research_audits/A18_1_step3_20261121` | 25 OK |
| `research_audits/A18_1_step4_20261121` | 25 OK |
| `research_audits/A18_2_CFB_v0_1_20261121` | 26 OK |
| `research_audits/A18_2_R_reconciliation_20261122` | 30 OK |
| `research_audits/A18_4_pass3A_r2` | 22 OK |
| `Claude outputs/A18_4_pass3A` (via `Claude outputs/SHA256SUMS.txt`) | 17 OK |

Note: the A18.1/A18.2 manifests use repository-root-relative paths with bracketed annotations (`[UNCHANGED since Step 2]`), so plain `sha256sum -c` reports every line as failed. A small parser is needed; with one, all entries resolve.

### 6.2 Headline results as recorded [R]

| Quantity | PRIMARY | RESOLUTION | Source |
|---|---|---|---|
| Records / departure-window n | 43,848 / 9,135 | 28,501 / 5,935 | Step 4 `03`, `04` |
| Δ_L2 = P(S = CAUTION) in window | 531/9,135 = 5.81% | 266/5,935 = 4.48% | Step 4 `04`, `06` |
| `g_o` / `g_r` binding share of window CAUTION | 518 / 13 of 531 | 253 / 13 of 266 | Step 4 `05` |
| Sensitivity envelope (small vessel) | 5.67–9.56% | — | Step 4 `08` |
| A18.2 B2 incremental binding | 227/9,135 = 2.4849% | — | A18.2 `05` |
| DSC-07 audit of Step 2–4 reports | 269 MATCH · 27 QUALIFY · 8 CONTRADICTED · 1 UNSUPPORTED · 2 INDETERMINATE · 54 NOT_CHECKABLE; "no headline figure is contradicted" | | `dsc07/00_README.md` |

### 6.3 Results that exist only as console output [V]

- `scripts/canonical_figures.py` contains no write call; its figures go to stdout only.
- `scripts/sensitivity/threshold_sensitivity.py` writes to `/tmp/sens_out.txt` (line 150), which does not persist.
- The persistent record of those runs is the A18.1 Step 4 Path A logs (`pathA_condition_comparison.log`, `pathA_threshold_sensitivity.log`).

---

## 7. Git branch, commit and working tree status [V]

| Item | Value |
|---|---|
| Current branch | `j1/manuscript-v2-evidence-review` |
| HEAD | `68b7c8082b8bebadd296857ef8c343655d7f721a` — "J1 P6: contribution eligibility and RQ mapping package (J1_P6_EVIDENCE_v0.1)", 2026-11-23 01:03:38 UTC |
| Relation to `main` | 11 commits ahead of `main` (`bb0dfc9`, merge of PR #44, 2026-11-22); `main` has nothing that HEAD lacks |
| Upstream | **None configured.** HEAD is contained in no remote-tracking branch. The P0–P6, P5R and DSC-07 commits exist **only locally** |
| Last fetch | `.git/FETCH_HEAD` dated 2026-12-05; newest remote ref `origin/main` 2026-11-22 |
| Branches | 43 local; remote-tracking refs for `origin` |
| Stash / worktrees / tags | none / one worktree / no tags |
| Working tree | No tracked modifications. **11 untracked files**, all in `papers/sources/`: 5 shielding PDFs and 6 Markdown conversions (Online Shielding; Robust Shielding; Shielding under Partial Observability; Safe RL via Shielding; Aegis programmatic shields; Efficient Dynamic Shielding). These match RM1 sources LR06, LR08, LR09, LR11, LR12, LR13 [I: match by title] |

Commit sequence on the branch: `cdb096f` P0 v0.1 → `a681090` P0 re-check → `9e8b73b` P0 v0.2 → `883ce92` P1 → `2b916ae` P2 → `f05edd1` DSC-07 → `8d1f19d` P3 → `ecc9d7e` P4 → `a72a624` P5 → `56e41df` P5R → `68b7c80` P6.

---

## 8. Agent instructions and research coordination files [V]

| File | Audience | State |
|---|---|---|
| `CLAUDE.md` | Claude | Last modified 2026-09-23. Architecture-era framing; RQ1–RQ5 table; four-layer gap; threshold, `g_t` and ⊥ rules. Not updated for P0–P6 or RM1 |
| `.claude/commands/*.md` | Claude | Paper extraction/review commands (April 2026) |
| `.claude/prompts/*.md` | Claude | Extraction prompts (May 2026) |
| `.claude/skills/humanizer` | Claude | Writing skill |
| `.claude/settings.local.json` | Claude | Local permissions (not reviewed in content) |
| `.superpowers/sdd/` | Subagent-driven development | July and September 2026 task briefs/reports |
| `docs/analysis/SESSION-HANDOVER-2026-09-21.md` | Any agent | September state |
| `research/next-research-plan.md` | Joint | Uses `[GPT]`/`[Claude]`/`[Iskandar]` attribution tags |
| `journal1/evidence-review/*/00_README.md` | Joint | Each states executor, approval ID (D-xxx/N-xxx) and that ChatGPT review and researcher decision are pending |
| `PhD-ORGANIZATION-SYSTEM.md`, `PUBLICATION-THESIS-SYNC.md`, `docs/MASTER_LOG.md` | Researcher | Sync tracker last updated 2026-08-05 |
| Drive: `J1_00 — Review Ledger`, task specs `J1_P*_TASK_*`, RM1 roadmap and register | Joint | **Outside the repository**; the repository files refer to the ledger but do not contain it |
| Claude project docs (`research-status-handover.md`, `claude/research-status-handover.md`, `claude/qualitact-evidence-audit.md`, `claude/d4-*.md`) | Claude | Outside the repository |

There is **no repository-resident instruction file for ChatGPT** and **no repository-resident RM1 state file** [V].

---

## 9. Available computational environment and dependencies

| Item | Finding |
|---|---|
| Declared dependencies | `requirements-aai-2026.txt`: `pandas==2.3.3`, `numpy==2.2.6`, covering the four canonical analysis scripts and `canonical_gt.py`. The file states that Python minor version, OS and architecture of the original runs are unrecorded [V] |
| Other declared requirements | `research_audits/A18_4_pass3A_r2/requirements.txt` (acquisition tooling) [V] |
| Undeclared dependencies | `scripts/paper2md.py` needs `pymupdf`; `scripts/scopus2md.py` needs `pdfplumber`; `tests/` use stdlib `unittest`; `governance/` is stdlib-only [V by imports] |
| Cowork VM (this audit) | Linux aarch64, Python 3.10.12, pandas 2.3.3, numpy 2.2.6 present; `pytest`, `xarray`, `netCDF4` absent [V] |
| Your macOS environment | Not inspected |
| Network | Copernicus Marine refused at the egress proxy in both assistant environments (A18.4 logs) [R] |

---

## 10. Known unresolved issues and unfinished activities

### 10.1 Open decisions [R: `p6/10_OPEN_DECISIONS_AND_RELEASE_BARRIERS.csv`]

- **D-007/D-010** supervisor confirmation of RQ authority.
- **D-009** scope of A18.2 and CLM-10.
- **N-017** source-vs-designer split (CLM-08).
- **N-018** the 2.8 m medium-vessel UNSAFE boundary.
- **DR-01** whether Journal 1 becomes an empirical case-study/limitations paper.
- **DR-02** treatment of the four-layer gap argument after P6D-01..04.
- **DR-03** whether "graduated" wording remains.

### 10.2 Open discrepancies carried by P6 [R]

- P3D-01, 02, 07, 08, 09, 10, 11, 13, 15, 17.
- DSC07-01, 02, 17.
- DSC-P2-01..04 (fail-safe, range/freshness validation, startup refusal, exclusion enforcement not implemented).
- P4D-01..04.
- P5D-01..09 (domain-source wording).
- P6D-01..06.
- DSC-03/05/09/11/12.

### 10.3 Unfinished activities [V for repo state, R/D for status]

1. P0–P6 packages await ChatGPT independent review and researcher decision; **no Journal 1 claim is approved**.
2. A18.4 Pass 3A HOLD: no data retrieved; `RUN_THIS_ON_YOUR_MAC.md` awaits execution by you.
3. A18.3 reference design: no repository folder (EXP-20 / DSC-09).
4. Journal 1 manuscript v2 not started in the repository.
5. RM1 P1.3–P1.6 pending [D].
6. Untracked shielding sources in `papers/sources/` not committed or excluded.
7. AAI 2026: the two Claude project handovers disagree (one says accepted with presentation on 23 Dec; the other records a v11 seven-page overrun and PDF eXpress not run). No acceptance correspondence was located in `publications/active/aai-2026/`, which holds v4, v10 and v11 drafts and their verification reports. [I: status should be confirmed by you.]

---

## 11. Is the evidence sufficient to reproduce previous experiments?

| Experiment group | Inputs present and unchanged | Code present | Environment recorded | Prior independent re-execution | Assessment |
|---|---|---|---|---|---|
| Canonical replay and sensitivity (EXP-01..08, 11) | Yes, hash-verified | Yes | Partially (package pins; no Python minor/OS) | Yes (A18.1 Step 4 Path A + Path B; Path B reuses Step 3 code, DSC07-02) | **Re-executable; byte-level reproduction not yet demonstrated in a recorded environment.** Some outputs are stdout-only |
| Contract reconstruction, formal properties (EXP-09, 10) | n/a | Yes | n/a | Fixtures executed; proofs documented, not re-derived | Reproducible as tests; formal claims depend on reading |
| Layer 3 tests and fidelity (EXP-12, 13) | Yes | Yes | stdlib | 139/139 passed (P2) | **Reproducible** |
| A18.2 / A18.2-R (EXP-15, 16) | Yes | Yes (`15_run_experiment.py`, `recompute_diagnostics.py`) | Partially | Reconciled once | Re-executable; advisors are simulated |
| N1–N4 and causal replication (EXP-17) | Yes | Yes | Unrecorded | Not checked by P3 | Re-executable; unverified |
| Hysteresis, E5 (EXP-18, 19) | Yes | Yes | Dev machine only | Documentary | Excluded from RQs |
| A18.3, A18.4 (EXP-20, 21) | **No** | Acquisition code only | — | — | **Not reproducible** (nothing to reproduce) |
| **M1d-Q B0/B1/B2/B2-Q/G/B4/B5, 1,200-cluster pilot, Step 4.5-P tests, SGR** | **No** | **No** | **No** | — | **Not reproducible from this repository.** This is the central gap for P1.3 |

**Summary [I].** Evidence is sufficient to reproduce the AAI/Journal 1 descriptive replay line. It is **not** sufficient for the experimental line that RM1 P1.3 names as its primary target.

---

## 12. Discrepancies between documentation, code and results

Items marked *new* were not found in the existing discrepancy registers; others are cross-referenced.

| # | Discrepancy | Evidence | Status |
|---|---|---|---|
| X-01 | `CLAUDE.md` lists RQ1–RQ5 (RQ3 prototype, RQ4 three-condition comparison) while the lock freezes a different RQ1–RQ3 and states prototype implementation is "not reintroduced" as an RQ | `CLAUDE.md` RQ table; `final-research-chain-lock.md` §E [V] | Known (D-007/D-010) |
| X-02 | `CLAUDE.md` gap layer 2 states "Indykov AT11 → Safety = 0"; P6 found Indykov Table 3 has no Safety row | `CLAUDE.md` §Gap; P6D-01 [V/R] | Known, not propagated to `CLAUDE.md` |
| X-03 | `CLAUDE.md` names files that do not exist: `docs/citation-notes-map.md` (actual: `docs/canonical/…`), `docs/justification-formal-model.md`, `docs/justification-safety-state-design.md`, `docs/justification-low-resource-environments.md`, `docs/justification-environmental-state-governance.md` (only `docs/justification/safety-state-design.md` exists), `manuscript-v3.md` | Path check [V] | *New* |
| X-04 | `scripts/README.md` documents `kawasan_perairan_collector.py`, which does not exist, with superseded thresholds (22 kn, 1.5 m, categorical rain) | [V] | *New* |
| X-05 | `CLAUDE.md` says empirical-findings §0a is "generated by `scripts/canonical_figures.py`"; the script writes no file, so §0a is a manual transcription of stdout | [V] | *New* (wording) |
| X-06 | `CLAUDE.md`: "Safety Dominance … holds by implementation". Implementation holds only for a caller-supplied state; fail-safe resolution, freshness and startup refusal are unimplemented, and the replay drops missing rows | `governance/`; `dropna`; DSC-P2-01..04, DSC-12, P3D-17 [V/R] | Known; `CLAUDE.md` wording not qualified |
| X-07 | C3 ("Flehmig-style baseline") is code-identical to C1, so the "0.00% divergence" result (F-15) is a definitional identity, not an empirical finding | `condition_comparison.py` lines 93–104 [V] | Known (EXP-11, P3D-09) |
| X-08 | Δ_L2 equals P(CAUTION) by construction; any strict subset of FULL gives the same value, so the comparison cannot discriminate the chosen CAUTION vocabulary | estimand in P3 `03` [R]; policy maps [V] | Known (P3D-09) |
| X-09 | Governed advisory vocabulary is {Go, Delay, DepartureTime, Duration}, but the prototype emits only `Delay` or nothing | fidelity traces [V] | Known (research handover, EXP-12) |
| X-10 | `experiment-report-delta-l2.md` line 272 still says "−1.4 pp per 0.05 m"; recomputation gives −1.221/−1.252 | [V] line text; [R] recomputation | Known, awaiting your decision |
| X-11 | Appendix C line 611 calls the 2.8 m boundary "interpolated" without a rule | [V] | Known (N-018) |
| X-12 | The classifier is reimplemented in ≥ 10 scripts. Thresholds agree where checked, but there is no single executable source of truth other than `g_t` | [V] | *New* (engineering risk) |
| X-13 | Identifier collision: "B2" denotes a simulated advisor in A18.2 (repo) and a contextual-mask baseline in the M1d-Q/QualiTact protocol (Drive) | A18.2 `02_advisor_manifest.json` [V]; QualiTact Phase 5 §4 [D] | *New* |
| X-14 | The RM1 register (P1.3) directs retrieval of M1, M1d-Q, B2/B2-Q and SGR "reports, code and result files"; none of B2-Q, G, B4, B5, SGR, the pilot or Step 4.5-P exist in the repository; M1d-Q is a protocol name, not an experiment | §4 [V], [D] | *New* |
| X-15 | Two Claude project handover documents disagree on AAI status and on whether `research/` is tracked; `research/` is now tracked (43 files) | [V] git; project docs | *New* |
| X-16 | `PUBLICATION-THESIS-SYNC.md` (2026-08-05) describes J1 as a systematic review for Safety Science, inconsistent with the current Journal 1 evidence review | [V] | *New* (stale) |
| X-17 | The 11 newest commits (all Journal 1 evidence) have no remote copy | §7 [V] | *New* (risk) |
| X-18 | DSC-07 contradicted sentences in A18.1 reports (e.g. "two independent paths" for all 34 rows; 6 are single-path; "80 rows" vs 82) | `dsc07/06_DISCREPANCIES.csv` [R] | Known, wording proposals W-01..W-18 not applied |

---

## 13. Interpretation for RM1 [I]

This section is interpretation, offered for the ChatGPT/researcher review. It is not evidence.

1. **What the repository can already show as limitations.** The repository evidences several reproducible limitations, but almost all are **evaluation-design or implementation limitations of the current architecture**, not computational limitations of an admission mechanism in the RM1 sense (cost, conservatism or guarantee loss under risk constraints):
   - the non-discriminating estimand (X-08);
   - the C1 ≡ C3 identity (X-07);
   - advisory degeneracy (X-09);
   - unimplemented fail-safe resolution (X-06);
   - single-component dominance of activation (`g_o` 518/531).
2. **What RM1 needs is not in the repository.** Testing CP06/CP07 (AC-RAC conservatism and calibration overhead) or CP05 (commission–omission) needs three things that are all absent here:
   - an implemented comparator (RAC/AC-RAC/CDT/shield);
   - independent suitability labels (R2);
   - a matched synthetic or real evaluation population.
3. **The B2-Q pilot is the closest candidate limitation** (an evidence-quality mask losing coverage without risk gain). Its evidence chain currently exists only as a Drive summary. Until its code, data and paired counts are found, it should be treated as **E5 (unresolved)**, not E3.
4. **Do not use the 5.81% / 4.48% figures as RM1 evidence.** They measure state occupancy. They are not a mechanism property.

---

## 14. Recommendations

### 14.1 Establishing a shared research state

1. **Decide where the canonical RM1 state lives, and give it a repository mirror.**
   - The RM1 roadmap, register and Review Ledger are on Drive; the code and results are in Git. Neither side currently points to the other.
   - Proposal: a repo-resident `research/rm1/STATE.md` (or similar), plus a machine-readable ID registry.
   - The ID registry should map EXP-01..21, A18.x, M1d-Q baselines, RM1 CM/NC/LR/CP/D IDs and ledger D/N/F IDs to file paths and commit SHAs.
   - Each Drive document should link to the commit it describes.
2. **Resolve identifier collisions before P1.3.** Rename or qualify "B2" (A18.2 advisor vs M1d-Q contextual mask), and define "M1", "SGR" and "G" explicitly.
3. **Locate the M1d-Q experimental assets.**
   - Ask where the B2/B2-Q pilot, the Step 4.5-P tests (112 + 10) and any "SGR" material were executed: a ChatGPT sandbox, another folder on the Mac, or Drive attachments.
   - If they cannot be recovered, record that formally. P1.3 then becomes a re-implementation task, not a retrieval task.
4. **Protect the local-only commits.**
   - Push `j1/manuscript-v2-evidence-review` to `origin`, or record the decision not to.
   - At present the P0–P6/DSC-07 evidence has no off-machine Git copy.
   - This needs your approval (the ledger restricts pushes).
5. **Decide the status of the 11 untracked shielding files**: commit, `.gitignore`, or move outside the repo. Check licences for the PDFs before committing.
6. **Bring `CLAUDE.md` into line with the lock and RM1, with your approval.** Specifically:
   - mark the RQ1–RQ5 table as superseded;
   - qualify the Safety Dominance and Indykov statements;
   - fix the X-03 dead paths;
   - add an RM1 section pointing to the state file.
   - Add an equivalent instruction file for ChatGPT, or a shared `AGENTS.md`.
7. **Retire or annotate stale coordination files**: `scripts/README.md` (X-04), `PUBLICATION-THESIS-SYNC.md` (X-16), and the conflicting Claude project handovers (X-15).

### 14.2 Conducting the P1.3 experimental evidence audit

Proposed scope and order:

1. **Freeze the baseline.** Record the HEAD SHA, the hash of every input, and the environment (Python minor version, OS, architecture, `pip freeze`), captured by the running process into a persistent file.
2. **Inventory by evidence tier.** For each P1.3 target (M1, M1d-Q, B2, B2-Q, SGR) and each repo experiment relevant to admission behaviour, produce an evidence card. Cards should cover the following, with E1–E5 labels as in the RM1 register:
   - protocol version;
   - code path and SHA;
   - input data and hash;
   - output files;
   - numerator and denominator;
   - population and unit;
   - seed/determinism;
   - reference-label tier (R0/R1/R2);
   - independent verification status.
   Cover at least EXP-01, 06, 11, 12, 15, 17.
3. **Retrieve before re-running.** Where code exists (A18.2, N1–N4, causal replication, canonical replay), re-execute **once** in the frozen environment, writing outputs to a new audit folder. Compare outputs byte-for-byte with the saved artefacts. Where code does not exist (B2-Q pilot), mark the item UNRECOVERED rather than reconstructing figures from Drive prose.
4. **Bind every reported number to an artefact field**, following the repository's own rule: the binding must cover artefact, metric definition, population, numerator and denominator. Keyword checks are not enough.
5. **Pre-classify each candidate limitation against the P1.4 categories**: invalid thresholds, reference-label dependence, leakage, insufficient independent samples (~85–123 independent events, P4D-03), inappropriate statistical guarantee, implementation defect, or genuine computational limitation. Do this so that P1.4 starts from a typed list.
6. **Gate.** If no candidate survives as a computational limitation with a reproducible cause, say so. The RM1 register already allows the alternative of adopting an existing method and making an empirical contribution.

**Proposed first deliverable for P1.3:** an evidence-card table plus an UNRECOVERED list, produced read-only except for a new audit folder. It should be committed only on your approval.

---

## Appendix A — Commands used (all read-only)

```
git branch -a; git log --oneline -n 30; git status --porcelain=v1; git rev-parse HEAD
git rev-list --left-right --count main...HEAD; git branch -r --contains HEAD
git grep -lE '<term>' $(git for-each-ref --format='%(refname)' refs/heads refs/remotes)
sha256sum -c SHA256SUMS.txt          # per journal1/evidence-review package
python3 -I - <<EOF …custom manifest parser for research_audits/ manifests (stdout only)… EOF
grep / sed / ls / find over the working tree; csv counts over saved artefacts
Google Drive connector: search_files, read_file_content (read-only)
```

No command wrote to the repository; no experiment, test or analysis script was executed.
