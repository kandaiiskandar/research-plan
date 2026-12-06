# RM1 Research State

**Last updated:** 2026-12-06 by Claude (RM1-P1.3-T02) · **Verified base commit:** `68b7c8082b8bebadd296857ef8c343655d7f721a` (branch `j1/manuscript-v2-evidence-review`) · **Status of this folder:** initialised, not committed.

This page is the single current-state summary for RM1. It records status. It approves nothing.

---

## 1. Milestone and phase

| Item | Status |
|---|---|
| Current milestone | **RM1 — Computational Limitation Established: NOT ACHIEVED** |
| Current phase | Phase 1 |
| P1.1 mechanism inventory | provisional (RM1 register v1.0) |
| P1.2 rejected novelty claims | provisional (RM1 register v1.0) |
| **P1.3 evidence recovery** | **provisionally accepted** (RM1-T00, RM1-P1.3-T01). This is not scientific approval of the historical experiments |
| **P1.4 validity audit** | **pending** |
| P1.5 requirements and resource budgets | pending |
| P1.6 problem register finalisation | pending |
| LQ02-D | core technical literature investigation completed (as reported by the researcher/ChatGPT; source documents for LR14–LR22 are not in this repository) |
| Priority candidate baseline | **LTT** (`RM1::LR14`) — not implemented anywhere accessible |
| Preliminary investigation priorities | **D2** and **D4**. ⚠ `RM1::D4` is **not defined** in register v1.0 (D1–D3 only); see `UNRESOLVED-REGISTER.csv` AI-01 |
| Independent reproduction | **pending** — no experiment has been independently re-executed under RM1 |
| Independent suitability references (R2) | **unavailable** (A18.3 Pass 5: zero R1 cases, zero R2 labels) |
| Target-device computational measurements | **unavailable** (only container CPU timing in M1DQ-E v1.9 and development-machine latency in J1::EXP-19) |

## 2. Authoritative sources

### 2a. Historical approved research specification — unchanged, not superseded by RM1

| Document | Holds |
|---|---|
| `docs/analysis/final-research-chain-lock.md` (2026-09-21) | `LOCK::RQ1`–`RQ3`, frozen gaps, governance contract `A_AI(CAUTION) = {Go, Delay}` (researcher-defined) |
| `docs/canonical/appendix-c-formalisation.md` | formal variables and thresholds |
| `journal1/evidence-review/p0`–`p6` | Journal 1 evidence passes (agent-reported; no claim approved) |

RM1 does **not** alter these research questions, thresholds or claims. Any change needs a researcher decision recorded in `DECISION-LOG.md`.

### 2b. Provisional RM1 research direction — working documents (Google Drive, not modified by Claude)

| Document | Link |
|---|---|
| PhD Research Roadmap — Mechanism-Level Limitation Investigation and Candidate Method Development | https://docs.google.com/document/d/1x2rOfX5a3WqoHjTdwE3fc5R-Ae4fJOtbzaP-T6PeCiQ/edit |
| RM1 Phase 1 — Research Evidence and Computational Problem Register v1.0 | https://docs.google.com/document/d/1C6hnHQrj1v4cUVilPPjifZRhmw98rklMTsn5C9rjBAQ/edit |
| Journal 1 Review Ledger (decision IDs D-xxx / N-xxx) | https://docs.google.com/spreadsheets/d/137uwLKhYSkHudfZmTyAyzJ5toq1MkyKA75xQ5zLcoDI/edit |

The working question in the register ("Can an admission procedure improve useful and protective advisory availability or computational efficiency under justified risk constraints…") is **a question, not a verified gap**. It is not a thesis RQ.

## 3. Evidence held in this folder

| Path | Contents |
|---|---|
| `evidence/m1dq/` | 22 recovered ZIP bundles (20 × M1DQ-E v0.1–v2.0, 2 × M1C), byte-identical to the Drive originals. Provenance: `BUNDLE-INVENTORY.csv`; hashes: `SHA256SUMS.txt`. **None independently reproduced.** |
| `audits/RM1-T00/` | repository orientation report |
| `audits/RM1-P1.3-T01/` | six evidence-recovery deliverables |
| `audits/RM1-P1.3-T02/` | this preservation report |
| `ID-REGISTRY.csv` | 230 qualified identifiers |
| `EXPERIMENT-REGISTRY.csv` | 63 experiments with six separate status fields |
| `EVIDENCE-TRACEABILITY.md` | 27 claims bound to artefact fields |
| `UNRESOLVED-REGISTER.csv` | 43 entries: missing artefacts, unaudited documents, ambiguous identifiers and contradictions, kept as separate categories |
| `DECISION-LOG.md` | RM1 decisions |

## 4. What the evidence currently shows (summary, not a claim)

- **No genuine reproducible mechanism limitation has been established.**
  - 17 candidate findings are classified (`RM1-T01::CL-01…17`).
  - Most are structural identities, implementation defects, missing references or insufficient calibration samples.
- **No accessible experiment defines protective opportunities or omissions, and none has an independent suitability reference.**
- The strongest recovered negative result is fully explained by its design: the empty certified set in M1DQ-E v1.9. With zero violations, n = 80 and α = 0.05/40, the bound is 8.0162 % > 5 %.

## 5. Open blockers

1. Phase 4, A10 and v2.1 code and data unrecovered (`UNRESOLVED-REGISTER.csv` U-01…U-13). Their figures are **REPORTED_ONLY**.
2. `RM1::D4` undefined (AI-01).
3. No LTT, CRC or AC-RAC/CDT implementation exists. Comparing against them needs a new experimental specification.
4. SGR iteration-count contradiction (CX-01) must be checked against the primary source before any SGR result is used.
5. Supervisor confirmation of RQ authority (ledger D-007/D-010) remains open.

## 6. Do-not-cite list

Do not cite these as experimental evidence until their artefacts are recovered:
- B2Q-vs-B2 coverage figures (69.44 / 79.45 % and 69.937 / 80.312 %);
- Step 4.4-R / 4.5-P / 4.5-T test counts and calibration outcomes;
- A10 SGR demo results;
- v2.1 pilot table;
- "85–123 independent events".

## 7. Next actions (awaiting researcher approval)

1. Approve and commit this folder (see the T02 report for the proposed scope).
2. P1.4 validity audit, starting with independent reproduction of M1DQ-E v1.9/v2.0, v1.6 and v1.3 in a pinned environment.
3. Define D4 and confirm the D2/D4 investigation scope.
