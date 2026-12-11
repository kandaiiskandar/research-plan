# J1 RQ2 Evidence Dossier v0.2 — Empirical characterisation and robustness

Task J1-P0 · baseline `bb0dfc9` · prepared 2026-11-22 by Claude (local agent) · **agent-reported, not yet independently reviewed**
> **v0.2** (2026-11-22) amends v0.1 for the ChatGPT review J1_P0_REVIEW_CHATGPT_v0.1 (corrections C-01 to C-10) and the researcher decisions of 22 Nov. v0.1 is preserved unchanged in `../p0/` (commit cdb096f). Every change is listed in `10_CHANGELOG.md`. Verification tiers T1 to T4 are defined in `00_README.md`.

IDs refer to the package registers (INV, EXP, FND, DSC, LIM, CLM, SD).

## 1. Locked RQ (lock §E, line 48, used provisionally — see DSC-01)

> **RQ2 — Empirical characterisation and robustness.** Over a multi-year historical environmental record for the deployment site, how frequently does the intermediate safety state produce a stricter admissible recommendation set than a participation-only gate, and how sensitive is that frequency to defensible environmental-threshold and data configurations?

## 2. Scientific objective and estimand

**Estimand: Δ_L2**, the share of departure-window hours (05:00–09:00 inclusive) in which C2's admissible set differs from C1's. Because C1 and C2 differ only in the CAUTION cell, **Δ_L2 = P(S = CAUTION)** exactly (FND-04). It is an **activation rate of the intermediate restriction**. It is not a measure of safety, accuracy, effectiveness or advice quality, and it is the same number for any strict subset of the full set at CAUTION.

**Not this estimand:** the simulated incremental exclusion **I_CF** from A18.2 (FND-15). I_CF counts valid proposals from a simulated advisor that C1 admits and C2 excludes. I_CF = P(CAUTION) × P(timing or duration | CAUTION), so it depends on the advisor; Δ_L2 does not.

## 3. Evidence required

Canonical replay under two data configurations, with denominators; threshold sensitivity over defensible sourced values; a common-period comparison separating data product from record length; independent reproduction.

## 4. Datasets and implementation

| Config | Weather | Waves | Period | Usable hours | Window hours |
|---|---|---|---|---|---|
| PRIMARY | `data/raw_weather_sea.csv` (INV-D01) | `data/raw_marine_era5_sea.csv` ERA5-Ocean ≈ 50 km (INV-D02) | 2020-01-01 to 2024-12-31 | 43,848 | 9,135 |
| RESOLUTION | same | `data/raw_marine_mfwam.csv` MFWAM ≈ 8 km (INV-D03) | 2021-10-01T11:00 to 2024-12-31 | 28,501 (28,512 − 11 null waves, FND-37) | 5,935 |

Join rule: inner join on `time`, then drop rows with null wave, wind or precipitation (`canonical_figures.py` `load()`). Scripts: INV-S01, INV-S02, INV-S04.

## 5. Completed experiments and baselines

EXP-01 canonical replay (baselines C0 ungated, **C1 participation-only gate**, C3 Flehmig-style ≡ C1) · EXP-02 threshold grid (78 executions over 56 configurations) · EXP-03 common period · EXP-04 daylight-only denominator · EXP-05 vessel-class bands. Separate and simulated: EXP-15 A18.2 (I_CF), EXP-16 A18.2-R reconciliation.

## 6. Reported findings

| Finding | Value | Numerator / denominator | Verification |
|---|---|---|---|
| FND-01 Δ_L2 PRIMARY | 5.8128% | 531 / 9,135 | T1 original script; T2b Step 4 Path B; T3 P0 CHK-05; T4 inspected |
| FND-02 Δ_L2 RESOLUTION | 4.4819% | 266 / 5,935 | T1; T2b; T3; T4 inspected |
| FND-03 states (PRIMARY) | 51.31 / 5.81 / 42.88% | 4,687 / 531 / 3,917 of 9,135 | T1; T2b; T3; T4 inspected |
| FND-06 sourced small-vessel envelope | 5.67–9.56% / 4.26–6.64% | 10 grid cells each | Step 4 |
| FND-08 wave onset dominance | 14.75% at O_C 0.75 m; 2.54% at (1.25, 1.5) m | 1,347 and 232 of 9,135 | Step 4 |
| FND-10 rainfall boundary | ≤ 0.48 pp (PRIMARY), 0.78 pp (RESOLUTION) | R_C 5.0–19.9 mm/hr | Step 4 |
| FND-11 wind boundary | no change | W_C 18–25 kn | Step 4 |
| FND-12 common period (descriptive sequential contrast) | 6.4532% vs 4.4819% on the same 5,935 hours (+1.97 pp); full-record PRIMARY minus common-period PRIMARY −0.64 pp; net 1.33 pp | 383 and 266 of 5,935 | T2 Step 4 |
| FND-15 *simulated* I_CF (B2) | 2.4849% | 227 / 9,135 | P0 CHK-06 recount |

## 7. Negative findings

- FND-10, FND-11: the rainfall boundary barely matters and the wind boundary not at all.
- FND-13: for medium and big vessels the state is reached in 1.96% and 1.26% of PRIMARY window hours, approaching vacuity.
- FND-16: no AI proposal generator exists in the replay, so nothing was actually withheld from anyone.

## 8. Assumptions and limitations

LIM-01 (hindsight reanalysis, decision-time availability unknown) · LIM-02 (`g_m` excluded, lower bounds) · LIM-03 (mask divergence, not observed exclusion) · LIM-04 (invariant to A_AI(CAUTION) content) · LIM-05 (single site) · LIM-06 (small vessel only) · LIM-07 (night policy; daylight-only gives 9.59% / 7.40%, FND-14) · LIM-08 (autocorrelation; no IID interval) · LIM-10 (provider identity documented only) · LIM-11 (configurations differ in more than resolution) · LIM-13 (wave-threshold sensitivity) · C-06: hashes establish byte integrity only, not provider authenticity, issued-forecast availability, timestamp meaning, ground truth or safety (LIM-01, LIM-10).

## 9. Unresolved contradictions

- **DSC-02, decided (D-008, 22 Nov):** both calculations are preserved with their definitions, and neither is a universal slope. (i) Secant between the endpoint configurations (O_C, O_U) = (0.75, 1.25) m and (1.25, 1.5) m, which moves both boundaries: −1.221 pp per 0.05 m of O_C (PRIMARY, n = 9,135) and −1.252 (RESOLUTION, n = 5,935). (ii) O_C swept from 0.80 to 1.25 m with O_U fixed at 1.25 m: −1.422 and −1.378 pp per 0.05 m (P0 CHK-05). The lock's −1.4 corresponds to (ii) and the AAI paper's −1.2 to (i). The Journal 1 finding is the verified sensitivity range, not a slope.
- DSC-07: the A18.1 Step 4 report prose has not been audited against its own CSVs. This dossier uses the CSVs and P0's recount, not the report text.
- DSC-01: RQ authority.

## 10. Candidate answer — **Candidate — Not Yet Approved**

For vessels under 10 GRT at the study site, the intermediate state produced a stricter admissible set than the participation-only gate in 5.81% of departure-window hours under the primary configuration and 4.48% under the alternative wave-data configuration. The frequency is sensitive but still informative. **Across externally sourced small-vessel thresholds it ranges from 5.67% to 9.56% (primary) and 4.26% to 6.64% (alternative).** This verified range is the result to report; no single per-step slope summarises it. Within the range the wave CAUTION onset dominates; the rainfall boundary moves the rate by under half a point (primary) and the wind boundary not measurably. The 1.33-point gap between configurations is not explained by grid resolution alone. A sequential, order-dependent contrast over the common 5,935 hours gives +1.97 points with the change of wave product and −0.64 points with the shorter record, but wave product, model grid and wind-wave co-location change together, so neither term is a causal attribution or an isolated wave-model effect.

## 11. Candidate scientific claims — **Candidate — Not Yet Approved**

CLM-01 (activation rate, with every scope limit) · CLM-02 (sensitivity range; any slope quoted only with its sweep definition, D-008) · CLM-03 (descriptive decomposition, requalified per C-04) · CLM-04 (vessel scope) · CLM-05 (time policy) · CLM-09 (invariance to A_AI(CAUTION) content). CLM-10 (simulated I_CF) is a separate estimand; whether Journal 1 V2 reports it at all is a researcher decision (D-009, C-07).

**Never:** accident reduction, safety improvement, fisher decision quality, classification accuracy, optimal thresholds, generalisation across Sabah or vessel classes (CLM-12).

## 12. Evidence gaps and verification actions

| Gap | Action |
|---|---|
| Slope definition | Closed by D-008: both calculations kept with their sweep definitions; the headline is the range |
| Step 4 report prose | A18.1 report-vs-artefact audit (DSC-07) |
| Independent-event count (85–123) | Recompute in a bounded task if Journal 1 V2 will cite it |
| Provider authenticity | Outside Journal 1 scope while A18.4 is on HOLD; stated as LIM-10 |
