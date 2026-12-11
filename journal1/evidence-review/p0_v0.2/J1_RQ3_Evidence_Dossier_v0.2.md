# J1 RQ3 Evidence Dossier v0.2 — Structural warrant of the multi-component classifier

Task J1-P0 · baseline `bb0dfc9` · prepared 2026-11-22 by Claude (local agent) · **agent-reported, not yet independently reviewed**
> **v0.2** (2026-11-22) amends v0.1 for the ChatGPT review J1_P0_REVIEW_CHATGPT_v0.1 (corrections C-01 to C-10) and the researcher decisions of 22 Nov. v0.1 is preserved unchanged in `../p0/` (commit cdb096f). Every change is listed in `10_CHANGELOG.md`. Verification tiers T1 to T4 are defined in `00_README.md`.

IDs refer to the package registers (INV, EXP, FND, DSC, LIM, CLM, SD).

## 1. Locked RQ (lock §E, line 50, used provisionally — see DSC-01)

> **RQ3 — Structural warrant of the multi-component classifier.** Which components of the environmental state actually determine the intermediate classification at the deployment site, and is the multi-component structure warranted by the evaluated record?

## 2. Scientific objective and estimand

**Estimand: component binding share.** Among departure-window hours with final `S = CAUTION`, the share in which each component `gᵢ` sits at CAUTION (the attribution definition in `threshold_sensitivity.py` lines 93–99). A *tie* is an hour where more than one component sits at CAUTION.

Two related quantities have different scopes and must not be confused:

- **Activation:** hours where `gᵢ` reaches CAUTION or above, whether or not it decides the final state (FND-20, FND-23).
- **Daylight-CAUTION share:** binding share over *all* daylight CAUTION hours, not only the departure window (FND-19). This is the 98.71% / 97.66% in CLAUDE.md.

## 3. Evidence required

Attribution counts in both configurations with ties; activation counts for components that never bind; the structural status of components that cannot bind; sensitivity of attribution to thresholds.

## 4. Datasets and implementation

Same inputs as RQ2 (INV-D01 to INV-D04). Component functions in `scripts/canonical_figures.py` `components()` (INV-S01). Attribution in `scripts/sensitivity/threshold_sensitivity.py` lines 93–99 (INV-S04). Computed table `research_audits/A18_1_step4_20261121/05_component_risk_decomposition.csv` (INV-X05).

## 5. Completed experiments

EXP-06 departure-window attribution · EXP-07 daylight-CAUTION share · EXP-08 `g_w` activation count · EXP-02 threshold sensitivity (FND-10, FND-11 show attribution consequences).

## 6. Reported findings

| Finding | PRIMARY | RESOLUTION | Verification |
|---|---|---|---|
| FND-18 `g_o` binds | 518 / 531 (97.6%) | 253 / 266 (95.1%) | T2b Step 4 Path B; T3 P0 CHK-05; T4 inspected |
| FND-18 `g_r` binds | 13 / 531 (2.4%) | 13 / 266 (4.9%) | same |
| FND-18 `g_w`, `g_t`, `g_m` bind | 0 | 0 | same |
| FND-18 ties | 0 | 0 | same |
| FND-19 `g_o` share of daylight CAUTION | 98.71% of 2,091 | 97.66% of 1,110 | P0 CHK-05 |
| FND-20 `g_w` activations (all hours) | 2 of 43,848, none decisive | 1 of 28,501, none decisive | P0 CHK-05 |
| FND-22 `g_t` at UNSAFE in window | 3,599 / 9,135 | 2,341 / 5,935 | Step 4 Path B |
| FND-23 `g_o` enters vs binds CAUTION | 877 vs 518 | 436 vs 253 | Step 4 Path B |

The RESOLUTION shares (95.1%, 4.9%) are computed in this package from the counts that lock §K gives; the lock states only the counts.

## 7. Negative findings

**The main result is negative.** Of five component classifiers, two decide every intermediate-state hour at this site. `g_w` reaches CAUTION twice in five years and never decides; `g_t` cannot emit CAUTION by construction; `g_m` has no data and is pinned SAFE.

## 8. Assumptions and limitations

LIM-02 (`g_m` pinned SAFE, so its share is zero by construction and all states are lower bounds) · LIM-05 (single site; the result says nothing about other sites) · LIM-06 (small vessel only) · LIM-01 (reanalysis). Transfer of the five-component specification to other sites or vessel classes was **not evaluated**. The specification is designed to accommodate other conditions; this record neither supports nor refutes transfer, and no general redundancy conclusion follows (C-05) · C-06: hashes establish byte integrity only, not provider authenticity, issued-forecast availability, timestamp meaning, ground truth or safety (LIM-01, LIM-10).

## 9. Unresolved contradictions

- DSC-03: the lock calls wind a "structural zero". Wind's zero is measured; only `g_m`'s is structural.
- DSC-11: "activates twice" is PRIMARY only; RESOLUTION has one activation.
- The lock's statement that "three functions ever bind" (F-7, all states) and the CAUTION-only table above are both correct at their own scope (lock §K). They must not be presented as correcting each other.

## 10. Candidate answer — **Candidate — Not Yet Approved**

At this site the intermediate classification is determined almost entirely by wave height: `g_o` is binding in 518 of 531 primary intermediate-state hours (97.6%) and rainfall in the other 13 (2.4%), with no ties; wind, time and marine warning determine none. The evaluated record does not warrant equal importance of all five components here. The record cannot test components that are unmeasured (`g_m`) or excluded from CAUTION by design (`g_t`), so it gives no evidence about their importance under other conditions. Keeping all five is a design rationale; transfer was not evaluated.

## 11. Candidate scientific claim — **Candidate — Not Yet Approved**

CLM-06, bounded: *"Of five component classifiers, the ocean-state function is the binding component in 97.6% of primary intermediate-state departure-window hours and the rainfall function in 2.4%; wind (2 activations, 0 bindings), time (no CAUTION by construction) and marine warning (structurally excluded) bind in none. The evaluated record does not warrant equal importance of all five components at this site; the specification was designed to support other conditions, but transfer was not evaluated."*

## 12. Evidence gaps and verification actions

| Gap | Action |
|---|---|
| Attribution under the threshold grid not tabulated in P0 | If Journal 1 V2 cites attribution stability, extract it from `threshold_sensitivity.py` output in a bounded task |
| Step 4 report prose | A18.1 report-vs-artefact audit (DSC-07) |
| Wording of the wind result | Researcher adopts the DSC-03 wording |
