# 05 — Discrepancies and Limitations (v0.2)

Task J1-P0 · baseline `bb0dfc9` · agent-reported, not yet independently reviewed.
Severity scale: **High** can change a headline or an RQ; **Medium** changes how a result may be reported; **Low** is documentation only.
No discrepancy below was "fixed" in any source file. Each is recorded with both sides.

## A. Open discrepancies

| ID | Severity | Conflict | Side A | Side B | Smallest check done in P0 | Affects | Proposed action | Status |
|---|---|---|---|---|---|---|---|---|
| DSC-01 | High | Which RQ set is authoritative | Lock §E RQ1–RQ3 (`final-research-chain-lock.md` lines 44–56) | CLAUDE.md lines 45–51 (RQ1–RQ4, RQ5 struck); `research-design.md` lines 27–34 (RQ-J1–J4, RQ-J2 active) | Read every RQ definition; confirmed `rq-finalisation.md` §B maps each old RQ to the locked set. No supervisor sign-off found; rehearsal comments propose demoting RQ1 | Every RQ number in every deliverable | Supervisor confirmation (RQC-01, RQC-02); researcher decision on CLAUDE.md and `research-design.md` (RQC-03, RQC-04). Full matrix in `01_RQ_Authority_Matrix.md` | Open (ledger D-007) |
| DSC-02 | Medium | Wave-onset slope per 0.05 m | Lock §J and `rq-finalisation.md` §E: "≈ −1.4 pp per 0.05 m over 0.80–1.25 m" | `aai-2026-phase7-evidence-resolution.md` lines 236–239 and AAI manuscript: −1.221 (PRIMARY) / −1.252 (RESOLUTION) from the canonical endpoints | Recomputed both. Endpoints (0.75, 1.25)→(1.25, 1.5) give −1.221 / −1.252. O_C 0.80→1.25 with O_U fixed at 1.25 gives −1.422 / −1.378 (CHK-05). `threshold_sensitivity.py` runs no 0.80 m point | CLM-02 wording only; the envelope and headline are unaffected | Researcher picks one sweep definition and states it with the number. Neither value is an arithmetic error | **Decided (D-008, 22 Nov): both calculations preserved with their sweep definitions; no universal slope; headline is the range** |
| DSC-03 | Low | Wording "structural zero" for wind | Lock §J: "Wind — Structural zero" (meaning Δ_L2 unchanged across W_C 18–25 kn) | CLAUDE.md: `g_w` activates 2 times, binds 0; "structural" is the word used for `g_m`'s exclusion | Recounted: 2 activations PRIMARY, 1 RESOLUTION, 0 decisive (CHK-05) | Reader may confuse a measured zero with a structural exclusion | Use "no measurable effect on Δ_L2; 2 activations, 0 bindings (PRIMARY)" | Open (ledger F-002) |
| DSC-04 | Medium | Counts of sourced and researcher-defined elements (RQ1 second clause) | `rq-finalisation.md` §C and lock §Q: "four boundaries trace to named authorities" followed by six named sources; "three load-bearing choices" | Lock §F "Researcher-defined" row lists six items (A_AI(CAUTION), cardinality, night ⇒ UNSAFE, 05:00–09:00 window, D = {m}, dual-configuration reporting) | Read both passages | CLM-08; the candidate answer to RQ1's second clause | Researcher reconciles the enumeration (which items are "load-bearing", how boundaries are counted) before it is quoted | **Addressed in v0.2: itemised in 08_Source_vs_Designer_Inventory.csv (34 elements, no predetermined count); CLM-08 withheld pending review** |
| DSC-05 | Medium | Medium-vessel 2.8 m UNSAFE boundary | Appendix C line 611: "interpolated between the small and big rows" | 7 Oct handover audit: no rule recorded; six candidate rules give 2.39–3.05 m; 2.8 = 2.0 × 1.4 | Read line 611 | FND-13 medium row (1.96%); not the small-vessel headline | Researcher supplies the derivation or reclassifies it as researcher-defined | Open (carried) |
| DSC-06 | Low | Two audit-manifest hashes do not match the committed files | `A18_1_step2_20261121/08_manifest_sha256.txt` line 38 lists `audit_status.json` at `8ff88169…`; `A18_4_pass3A_r2/SHA256SUMS.txt` line 12 lists `README.md` at `cb44d523…` | The committed files hash differently. Each was committed in the same commit as its manifest (8cea7c1; 28ae7b8), so the file changed after hashing and before commit | Parsed all six manifests from the repo root (CHK-04): 154 of 156 hash lines match | Byte integrity of those two files is not established by their own manifests; no figure in this package depends on either file | Record only. Do not regenerate frozen manifests. Researcher may ask for a new versioned manifest | Open |
| DSC-07 | High | A18.1 Steps 2–4 reports not yet audited against their artefacts | 22 Nov handover carried item 1: highest priority before 23 Dec | A18.2's report carried six never-computed figures | P0 used the **computed CSVs** of Steps 2–4 and recomputed the headline figures from raw data, but did **not** audit the reports' prose | Any claim that cites a Step 2–4 *report* rather than its CSVs | Run the retrospective report-vs-artefact audit as a bounded task (ledger N-006) | Open |
| DSC-08 | Low | Manuscript and canonical sources still carry superseded framing | Lock §S and §U list required corrections (CLAUDE.md line 13 and 59 architecture novelty, Chapter 2 draft, empirical-findings §0a line 45, journal-1 V1 line 1136) | CLAUDE.md lines 9–15 now carry the revised framing; others not checked in P0 | Read CLAUDE.md lines 9–15 | Journal 1 V2 drafting | Check the §S list in the Pass 2 or Pass 6 task. V1 manuscript stays untouched | Open |
| DSC-09 | Medium | A18.3 reference design not in the repository | Task J1-P0 §5 asks for A18.3 artefacts | No tracked A18.3 file; referenced only in A18.4 report lines 126 and 161 and A18.2-R `10_…RECONCILED.csv` L-14 | `git ls-files` and `git grep` | Experiment inventory completeness (EXP-20) | Researcher supplies the A18.3 files or their Drive location; until then they are UNKNOWN_OR_UNSUPPORTED | Open |
| DSC-10 | Low | Duplicate A18.4 artefacts | `research_audits/A18_4_pass3A_r2/` | `Claude outputs/A18_4_pass3A/` (a second copy of the execution report, audit scripts, logs and raw files) | Listed both | Which copy is authoritative | Treat `research_audits/A18_4_pass3A_r2` as authoritative (it carries the r2 suffix and the manifest); researcher confirms | Open |
| DSC-11 | Low | `g_w` activation count stated without configuration | Lock §K and CLAUDE.md: "activates twice in 43,848 hours" | P0: 2 in PRIMARY; 1 in RESOLUTION (28,501 hours) | CHK-05 | Wording only; both are true at their own scope | State the configuration with the count | Open |
| DSC-12 | Medium | Replay drop rule versus the fail-safe contract | Appendix C Corollary C.1b.1: an absent required input resolves to ⊥ → UNSAFE | `canonical_figures.py:127` drops null-input rows after the join, so they leave the denominator | Read the loader (v0.2) | 11 RESOLUTION hours; denominators, not the classifier | Report as a replay design choice beside every RESOLUTION figure (FND-38, SD-23) | Open (new in v0.2) |

## B. Ledger findings resolved or narrowed by this task

| Ledger ID | Was | Now | Evidence |
|---|---|---|---|
| F-001 | Two `g_o` shares could be confused | **Resolved.** 97.6% = 518/531 departure-window CAUTION hours; 98.71% / 97.66% = share of all daylight CAUTION hours (2,091 / 1,110). Both correct; denominators differ | FND-18, FND-19; CHK-05 |
| F-006 | Three figures untraced | **Resolved.** 9.59% / 7.40% = SENS-018 / SENS-058 and CHK-05; ties = 0 in `05_component_risk_decomposition.csv` and CHK-05; C3 as Flehmig-style is defined in `condition_comparison.py` lines 15 and 97–101 | FND-14, FND-18, FND-25 |
| F-009 | 11 RESOLUTION rows unaccounted for | **Resolved.** 11 null wave heights, one contiguous block 2021-10-01 00:00–10:00, dropped after the inner join | FND-37; `03_population_reconciliation.csv` POP-02; CHK-05 |
| F-002 | "Structural zero" wording | Narrowed to DSC-03; the wording comes from the lock itself | DSC-03 |
| F-003 | RQ conflict | Narrowed to DSC-01; the mapping already exists, sign-off does not | DSC-01 |

## C. Limitations that bound every claim

| ID | Limitation | Source |
|---|---|---|
| LIM-01 | Hindsight replay: decision-time availability unknown for 100% of records; reanalysis is not an archived issued forecast | Step 2 D-08 (FND-35) |
| LIM-02 | No marine-warning archive; `g_m` pinned SAFE (D = {m}); every state is a lower bound on severity; missing warnings are never "no warnings" | FND-21 |
| LIM-03 | No AI proposal generator in the replay; Δ_L2 is set divergence of masks, not observed advice exclusion | FND-16 |
| LIM-04 | Δ_L2 is invariant to the content of A_AI(CAUTION); {Go, Delay} is researcher-defined with a domain rationale, not validated | FND-04, lock §G |
| LIM-05 | Single deployment site (Kota Kinabalu sea cell); no generalisation across Sabah | lock §P |
| LIM-06 | Small vessels (< 10 GRT) only; wave bands come from LOA-based sources applied to a GRT class | FND-13, FND-31 |
| LIM-07 | night ⇒ UNSAFE is policy; the canonical denominator includes those hours | FND-14 |
| LIM-08 | Strong temporal autocorrelation; about 85–123 independent weather events in five years (17 Nov handover, not recomputed here); no IID interval or significance test | FND-17 |
| LIM-09 | No incident, accident or fisher-outcome data; no fisher study conducted | lock §B, §P |
| LIM-10 | Provider identity of raw files documented, not independently verified; A18.4 retrieval on HOLD | FND-36 |
| LIM-11 | PRIMARY vs RESOLUTION differs in wave product, record length and wind-wave co-location, not resolution alone | FND-12 |
| LIM-12 | Prototype advisory output degenerate (Delay or nothing); two admissible types need forecast inputs | FND-34 |
| LIM-13 | Wave-threshold sensitivity: the headline moves by several points across defensible onsets | FND-06, FND-08 |

## D. Missing evidence

- A18.3 reference design (DSC-09).
- Report-vs-artefact audit of A18.1 Steps 2–4 (DSC-07).
- Execution record for `tests/test_governance_engine.py` (139 test functions); none was read and the tests were not run in P0 (EXP-13).
- Artefact source for the hysteresis figures 3,661 / 26 / 10.36% (EXP-18); quoted from CLAUDE.md only.
- Derivation of the 2.8 m medium boundary (DSC-05).
- Supervisor sign-off of the RQ set (DSC-01).

## E. v0.2 corrections from the ChatGPT review (J1_P0_REVIEW_CHATGPT_v0.1)

| Correction | Where addressed in v0.2 | Status |
|---|---|---|
| C-01 verification tiers | `00_README.md` tier table; `verification_tier` column in 04; dossier tables | Addressed |
| C-02 RQ1 designer-choice enumeration | `08_Source_vs_Designer_Inventory.csv`; RQ1 dossier §6, §10–12; CLM-08 WITHHELD | Addressed; inventory awaits review |
| C-03 wave-onset slope | FND-09, CLM-02, RQ2 dossier §9–12; DSC-02 | Addressed per D-008 |
| C-04 PRIMARY vs RESOLUTION decomposition | FND-12, CLM-03, EXP-03, RQ2 dossier §6, §10 | Addressed |
| C-05 RQ3 transferability | FND-18, CLM-06, RQ3 dossier §8, §10, §11 | Addressed |
| C-06 provenance limits | CLM-01 to CLM-06 scope limits; FND-35, FND-36; dossier §8 | Addressed |
| C-07 scope gaps (A18.2, A18.3, A18.4) | CLM-10 blocking item (D-009); DSC-09 unchanged | Unresolved by design: researcher decisions |
| C-08 integrity and Git | `09_Drive_Byte_Verification.csv`; v0.1 committed as cdb096f | Addressed |
| C-09 A18.1 report-to-artefact audit | DSC-07 unchanged | **Open, high priority** |
| C-10 RQ authority | RQ1 dossier §9; DSC-01 unchanged | Open: supervisor approval not evidenced |

## F. Drive copies of v0.1 (C-08)

All 22 Drive files of `J1_P0_EVIDENCE_v0.1` (21 manifest entries plus `SHA256SUMS.txt` itself) were downloaded and hashed: **22 of 22 are byte-identical** to the committed v0.1 files. The native Google Sheet `06_Claims_Register` is a **convenience copy**: it is outside the manifest, its bytes are not comparable, and its CSV export is cell-identical to the canonical `06_Claims_Register.csv` (14 rows by 9 columns, 0 differences). The canonical file is the CSV. Details in `09_Drive_Byte_Verification.csv`.
