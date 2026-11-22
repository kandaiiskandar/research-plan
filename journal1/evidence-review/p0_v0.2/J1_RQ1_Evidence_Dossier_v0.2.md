# J1 RQ1 Evidence Dossier v0.2 — Operational specification

Task J1-P0 · baseline `bb0dfc9` · prepared 2026-11-22 by Claude (local agent) · **agent-reported, not yet independently reviewed**
> **v0.2** (2026-11-22) amends v0.1 for the ChatGPT review J1_P0_REVIEW_CHATGPT_v0.1 (corrections C-01 to C-10) and the researcher decisions of 22 Nov. v0.1 is preserved unchanged in `../p0/` (commit cdb096f). Every change is listed in `10_CHANGELOG.md`. Verification tiers T1 to T4 are defined in `00_README.md`.

IDs refer to `02_Research_Evidence_Inventory.csv` (INV), `08_Source_vs_Designer_Inventory.csv` (SD), `03_Experiment_to_RQ_Matrix.csv` (EXP), `04_Findings_Register.csv` (FND), `05_Discrepancies_and_Limitations.md` (DSC, LIM) and `06_Claims_Register.csv` (CLM).

## 1. Locked RQ (lock §E, line 46, used provisionally — see DSC-01)

> **RQ1 — Operational specification.** Can AI participation and admissible advisory scope be specified as two separate state-conditioned functions over a classified multi-component environmental state such that classification remains total and the containment property is preserved when some conceptually required components are structurally unavailable — and which elements of that specification must be decided by the designer rather than derived from published sources?

**RQ status caveat.** Rehearsal supervisory comments propose demoting RQ1 to methodology because it is "answered by construction and proof, not measurement" (`research/supervisor-comments-path-b.md` line 45). No decision has been made (RQC-02).

## 2. Scientific objective and intended property

Not an estimand. RQ1 asks for an existence result with a constraint, plus an enumeration:

- **Property A:** `G(S)` and `A_AI(S)` are separately specified functions of the classified state `S`.
- **Property B:** classification is total over the observation space with a declared exclusion set `D` (here `D = {m}`).
- **Property C:** admissible sets stay nested, `A_AI(UNSAFE) ⊊ A_AI(CAUTION) ⊊ A_AI(SAFE)`, under the same conditions.
- **Enumeration D:** which specification elements are sourced and which the designer had to decide.

## 3. Evidence required

A formal specification with proofs for A–C; an implementation that conforms to it, checked independently; a provenance record for every threshold and design choice.

## 4. Datasets and implementation

| Item | Locator | ID |
|---|---|---|
| Formal definitions and theorems | `docs/canonical/appendix-c-formalisation.md` (2c669f6) | INV-F01 |
| Five component functions, max-severity aggregation | `scripts/canonical_figures.py` `components()` lines 135–138 | INV-S01 |
| `G(S)` / `A_AI(S)` masks C0–C3 | `scripts/condition_comparison.py` lines 90–105 | INV-S02 |
| Canonical `g_t` | `scripts/canonical_gt.py` | INV-S03 |
| Layer 3 rule sets RS(S) | `governance/canonical_rules.py`, `governance/rule_set_provider.py` | INV-A01, INV-A03 |

Thresholds and operators, verified from code: `g_w` CAUTION > 21.6 kn, UNSAFE > 27.0 kn; `g_r` CAUTION > 10.0 mm/hr, UNSAFE > 20.0 mm/hr or WMO code ∈ {95, 96, 99}; `g_o` (small vessel) CAUTION ≥ 1.0 m, UNSAFE > 1.25 m; `g_t` SAFE for sunrise ≤ t < sunset, else UNSAFE; `g_m` pinned SAFE (FND-30, FND-21).

## 5. Completed experiments and checks

EXP-09 contract reconstruction (62/62 fixtures, 164/164 parity) · EXP-10 formal proofs · EXP-11 C1 ≡ C3 identity · EXP-12 prototype fidelity (292 episodes) · EXP-13 unit tests exist but **no execution record was read and they were not run**.

## 6. Reported findings

| Finding | Statement (short) | Category | Verification |
|---|---|---|---|
| FND-24 | Independent reconstruction matches the implementation | VERIFIED_FROM_CODE | Step 3, not re-run |
| FND-25 | C1 ≡ C3: 0/9,135 and 0/5,935 divergence | FORMAL_PROPERTY | Step 4 |
| FND-26 | Totality, Theorems C.1 and C.1b; fail-safe Corollary C.1b.1 | FORMAL_PROPERTY | Documented proofs |
| FND-27 | Nested admissible sets, Theorem C.2 | FORMAL_PROPERTY | Documented proof |
| FND-28 | Safety Dominance, Theorem C.3, under A1–A4 | FORMAL_PROPERTY | Documented proof |
| FND-29 | Sourced vs researcher-defined elements; for the enumeration see `08_Source_vs_Designer_Inventory.csv` (34 itemised elements, no count of load-bearing choices asserted) | RESEARCHER_DEFINED | v0.1 counts inconsistent (DSC-04); itemised in v0.2, awaiting review |
| FND-30 | Operator asymmetry (wave inclusive, wind and rain strict) | VERIFIED_FROM_CODE | P0 code read |
| FND-38 | The replay drops rows with a null input after the join instead of resolving them to ⊥ → UNSAFE (11 RESOLUTION hours) | VERIFIED_FROM_CODE | P0 v0.2 code read, `canonical_figures.py:127` (DSC-12, SD-23) |

## 7. Negative findings

- FND-34: the prototype's rule base yields only `Delay` (244 of 292 episodes) or nothing (48); `R-SAFE-001` (`Go`) is DEFERRED; no episode produces `Go`, `DepartureTime` or `Duration`.
- `historical_replay.py` line 246's "safety dominance" check compares each set with itself and is vacuous (Step 3 A-07); it must not be cited.

## 8. Assumptions and limitations

LIM-02 (`g_m` excluded, lower-bound states) · LIM-04 (`{Go, Delay}` researcher-defined) · LIM-06 (LOA-based bands on a GRT class, FND-31) · LIM-12 (two admissible types need forecasts) · FND-33 (`g_t` hourly bucket judged at start) · Totality is "a floor, not a virtue" (appendix-c line 292): it holds for any well-formed `D`, so it says nothing about informativeness · The replay excludes null-input rows instead of classifying them UNSAFE, which is what the fail-safe contract would do in deployment (FND-38, DSC-12) · C-06: hashes establish byte integrity only, not provider authenticity, issued-forecast availability, timestamp meaning, ground truth or safety (LIM-01, LIM-10).

## 9. Unresolved contradictions

DSC-01 (RQ status; locked RQ1–RQ3 provisional, older sets superseded for this chain, no supervisor approval evidenced, C-10) · DSC-04 (itemised in v0.2 with no predetermined count; awaiting review) · DSC-05 (2.8 m boundary has no recorded derivation) · DSC-12 (replay drop rule versus the fail-safe contract).

## 10. Candidate answer — **Candidate — Not Yet Approved**

Yes, by construction and proof. The specification defines `G(S)` and `A_AI(S)` separately (Appendix C C.3, C.4), and totality (C.1b) and nesting (C.2) hold together when `m` is excluded. An independent reconstruction agrees with the code on all 62 boundary fixtures and 164 parity rows. For the second clause, `08_Source_vs_Designer_Inventory.csv` itemises 34 specification elements by source class, and records for each whether it affects the formal contract, classification, evaluation or reporting. The picture is mixed rather than a clean split. Some boundaries carry an official or literature value (MET wind Categories 1 and 2, MET *Ribut Petir*, MET Category 1 maximum, JPS/DID *Light*, Jeong & Im's 1.0 m onset, Yaakob's 1.25 m ceiling, COLREGs Rule 20(b)). Several of those values are applied through a designer choice (an LOA-based source on a GRT class, the operational ceiling rather than the failure point, JPS/DID where MET is silent). Others are researcher-defined outright, for example `A_AI(CAUTION) = {Go, Delay}`, `night ⇒ UNSAFE`, three-state cardinality, the departure window, `D = {m}` and the 2.8 m medium boundary. No count of load-bearing choices is asserted.

## 11. Candidate scientific claim — **Candidate — Not Yet Approved**

CLM-07, bounded: *"AI participation and admissible advisory scope can be specified as two separately state-conditioned functions over a five-component environmental state such that classification remains total and admissible sets stay nested when the marine-warning component is structurally unavailable; an independent reconstruction of the governance contract agrees with the implementation."* It must be stated with the concession that the mechanisms are established in prior work. CLM-08 (provenance) is **withheld** until the inventory has been independently reviewed and DSC-05 is resolved (C-02). Other RQ1 formal results remain conditional on the stated contract and assumptions A1–A4. CLM-11 (degenerate prototype output) is a limitation.

## 12. Evidence gaps and verification actions

| Gap | Action |
|---|---|
| Unit tests never seen running | Run `tests/test_governance_engine.py` in a bounded, approved task and record the result (read-only) |
| Step 3 report prose not audited | Include in the A18.1 report-vs-artefact audit (DSC-07) |
| Enumeration | Itemised in `08_Source_vs_Designer_Inventory.csv` (v0.2); independent review needed before CLM-08 is released |
| 2.8 m derivation | Researcher resolves DSC-05 |
| RQ1 status | Supervisor decides RQC-01 and RQC-02 |
