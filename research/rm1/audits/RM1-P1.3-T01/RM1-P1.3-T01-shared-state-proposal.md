# RM1-P1.3-T01 — Shared Research State Proposal (Task F)

Status: **PROPOSAL ONLY — nothing has been created in the repository.** Implementation needs your approval.

## 1. Proposed structure

```
research/rm1/
├── STATE.md                    # single current-state page (human-readable)
├── ID-REGISTRY.csv             # every identifier, namespaced, with its meaning and owner
├── EXPERIMENT-REGISTRY.csv     # every experiment/run: status, artefacts, hashes, evidence tier
├── DECISION-LOG.md             # append-only decisions (D-RM1-nnn) and who made them
├── EVIDENCE-TRACEABILITY.md    # claim → artefact field → numerator/denominator → status
└── evidence/                   # (optional, approval needed) recovered external bundles, hash-pinned
    └── m1dq/<bundle>.zip + SHA256SUMS.txt
```

**Rules**
- Each file has one owner role.
- Every row carries `source` (repo path + commit, or Drive file ID + modified time) and `recorded_by` (`Iskandar` / `GPT` / `Claude`).
- Historical files elsewhere in the repository are never edited; they are referenced.

## 2. File specifications

### STATE.md
Keep it to one page and update it at the end of every task.

Sections:
1. Milestone and gate status (RM1–RM5).
2. Active task and owner.
3. Authoritative documents, in order: lock → RM1 register → this folder.
4. Open blockers.
5. Last verified commit SHA and Drive revision IDs.
6. "Do not cite" list (unrecovered or superseded figures).

### ID-REGISTRY.csv
Columns: `qualified_id, namespace, local_id, meaning, defined_in (path/Drive ID), first_used, status (active/superseded/historical), collides_with, note`.

### EXPERIMENT-REGISTRY.csv
Columns follow `RM1-P1.3-T01-experiment-inventory.csv`:
- `qualified_id`, `artefact_kind` (PROTOCOL / EXPERIMENT_REPORT / REPORTED_RESULT / REPRODUCIBLE_IMPLEMENTATION);
- `recovery_status`, `code_path`, `data_path`, `results_path`, `sha256`;
- `evidence_tier` (E1–E5 from the RM1 register);
- `reproduced_by`, `reproduction_date`, `rm1_relevance`.

### DECISION-LOG.md
Append-only. Each entry holds:
- `D-RM1-nnn`, date, decider;
- decision, alternatives considered, evidence IDs;
- what it supersedes.

Entries cross-reference the existing ledger IDs (D-xxx / N-xxx in `J1_00 — Review Ledger`) instead of renumbering them.

### EVIDENCE-TRACEABILITY.md
One row per reportable number:
- claim, value;
- artefact and field;
- numerator, denominator, population;
- status (`VERIFIED_FROM_ARTEFACT` / `VERIFIED_RECOMPUTED` / `REPORTED_ONLY` / `CONTRADICTION`).

Seeded from `RM1-P1.3-T01-evidence-traceability.csv`. This implements the repository's own rule: bind every claim to an artefact field, never to prose.

## 3. Namespaces

| Namespace | Scope | Example |
|---|---|---|
| `AAI::` | AAI 2026 conference replay conditions | `AAI::C0`, `AAI::C1`, `AAI::C2`, `AAI::C3` |
| `J1::` | Journal 1 evidence review (P0–P6) | `J1::EXP-15`, `J1::CLM-08`, `J1::FND-18` |
| `A18::` | Repository verification chain | `A18::A18.2/B2_FROZEN_VARYING` |
| `M1B::`, `M1C::` | Earlier synthetic benchmarks (Drive) | `M1C::phase-E` |
| `M1DQ-E::` | M1d-Q versioned benchmark line v0.1–v2.0 (Drive bundles) | `M1DQ-E::v1.6/literal_sgr` |
| `M1DQ-P4::` | M1d-Q v2.4 Phase 4 baselines (Drive docs; code unrecovered) | `M1DQ-P4::B2`, `M1DQ-P4::B2Q` |
| `M1DQ-A18.3::` | A18.3 fisheries action contract and comparator list | `M1DQ-A18.3::B5` |
| `QT::` | QualiTact assessment Phases 1–6 | `QT::P5-02` |
| `RM1::` | Current roadmap identifiers | `RM1::CM12`, `RM1::LR14`, `RM1::CP07`, `RM1::D2` |

## 4. Identifier collisions found

| Local ID | Meanings found | Proposed qualified IDs |
|---|---|---|
| **B2** | (a) A18.2 simulated advisor `B2-FROZEN-VARYING` (proposal generator, not a mask) — repository; (b) Phase 4 ordinary contextual mask `B2_CONTEXT_REPLACE` — Drive; (c) A18.3 "ordinary contextual action mask" (mandatory challenger) | `A18::B2_FROZEN_VARYING` (advisor); `M1DQ-P4::B2` (mask); `M1DQ-A18.3::B2` (planned mask, unimplemented) |
| **B4** | (a) Phase 4 Stage B heuristic scalar rejector ("NOT SGR"); (b) Phase 4.4-R/4.5-T cluster-betting selective arm `B2Q_SELECTIVE_ADAPTED`; (c) A18.3 "selective rejection (source-faithful SGR adaptation)"; (d) QualiTact "calibrated selective rejector" | `M1DQ-P4::B4-heuristic`, `M1DQ-P4::B4-betting`, `M1DQ-A18.3::B4`, `QT::B4` |
| **B5** | (a) QualiTact / Phase 4: evidence *acquisition* capability; (b) A18.3: *uncertainty-aware contextual mask* | `M1DQ-P4::B5-acquisition`, `M1DQ-A18.3::B5-uncertainty-mask` |
| **B3** | (a) A18.3: graduated candidate-action mask; (b) not used in Phase 4 (G instead) | `M1DQ-A18.3::B3` = `M1DQ-P4::G` (same idea, different catalogue) |
| **G** | (a) Phase 4 graduated SAFE/CAUTION/UNSAFE map, representation-equivalent to B2Q; (b) `G(S)` participation function in the formal model; (c) N1–N4 case tables `G-A/G-B/G-L` | `M1DQ-P4::G`, `FORMAL::G(S)`, `J1::NONDEG/G-A` |
| **B0, B1** | A18.2 (unrestricted / constant-type advisors) vs Phase 4 (unrestricted advisor / static metadata rule) | `A18::B0`, `A18::B1-CONST-*`, `M1DQ-P4::B0`, `M1DQ-P4::B1` |
| **C1–C3, CL-** | AAI replay conditions `C0–C3`; this task introduces limitation IDs `CL-01…17` (no clash with RM1 `CP`/`CM`, but easily confused with `C1`) | keep `AAI::C*`; use `RM1-T01::CL-*` |
| **M1, M1d-Q** | `M1` = row label in `research/novelty-branch/g4-minimum-evaluation-design.md` ("formalise τ_t") vs Drive milestone family `M1b` / `M1c` / `M1d-Q` | `G4::M1` vs `M1B`, `M1C`, `M1DQ` namespaces |
| **SGR** | Method name (Geifman & El-Yaniv 2017) used by several distinct implementations (v1.4 adapted, v1.5 best-visited, v1.6 literal, A10 original) | `M1DQ-E::v1.4/sgr_adapted`, `M1DQ-E::v1.5/sgr_best_visited`, `M1DQ-E::v1.6/sgr_literal`, `M1DQ-A::A10/sgr_original` |
| **RQ1–RQ3** | Lock RQ1–RQ3 vs CLAUDE.md RQ1–RQ5 vs QualiTact Phase 5 "working RQ1–RQ3" (selective admission) | `LOCK::RQ1..3`, `CLAUDE::RQ1..5` (historical), `QT::RQ1..3` |
| **Action catalogues** | `AAI2026` {Go, Delay, DepartureTime, Duration}; `SYNTHETIC_V24` A1–A5 + ABSTAIN; `FISHERIES_DRAFT_V0.3_UNAPPROVED` PD_* | always prefix with the catalogue version; joins by name are prohibited (A18.3 Pass 5) |

## 5. Ownership proposal

| File | Writer | Reviewer |
|---|---|---|
| `STATE.md` | Claude (after each task) | Iskandar |
| `ID-REGISTRY.csv`, `EXPERIMENT-REGISTRY.csv` | Claude | GPT |
| `DECISION-LOG.md` | Iskandar (or GPT on instruction) | — |
| `EVIDENCE-TRACEABILITY.md` | Claude (generated from artefacts, never hand-typed) | GPT |

## 6. Approvals needed to implement

1. Create `research/rm1/` and commit the five files (one commit, new files only).
2. Whether recovered Drive bundles may be copied into `research/rm1/evidence/` (22 ZIPs, about 0.8 MB total).
3. A rule that Drive documents link to the commit they describe, so Drive and Git stay synchronised.
