# 09 — Temporal and Spatial Metadata (P1-02, P1-06, P1-07, P1-09)

Task J1-P1 (J1_P1_TASK_v0.2) · executed 2026-11-22 · agent-reported, awaiting independent review.
All values are read from `10_outputs/p1_results.json` unless another source is named. "UNKNOWN" means no file in the repository establishes the item.

## Time

| Item | Weather D01 | ERA5 D02 | MFWAM D03 | Solar D04 | Evidence tier |
|---|---|---|---|---|---|
| Timestamp format | `YYYY-MM-DDTHH:MM`, naive, all rows | same | same | `date` (YYYY-MM-DD) plus local time strings | COMPUTED_FROM_DATA |
| Embedded zone | `Asia/Kuching`, `utc_offset_seconds = 28800`, `GMT+8` | same | same | `timezone = UTC+8`, `utc_offset_seconds = 28800` | DOCUMENTED_ONLY (provider or builder assertion) |
| Zone requested | `timezone = Asia/Kuching` in `collect_raw_v2.py` line 53 and request parameters | same | same | `TZ = 8` in `build_solar_artefacts.py` line 75 | DOCUMENTED_ONLY |
| Value interval | wind: instantaneous; precipitation: **preceding-hour sum** | instantaneous | instantaneous | not applicable | DOCUMENTED_ONLY (`docs/canonical/data-provenance.md` lines 30, 44). The provider's own statement is not in the repository |
| Span | 2020-01-01T00:00 to 2024-12-31T23:00 | same | 2021-10-01T00:00 to 2024-12-31T23:00 | 2020-01-01 to 2024-12-31 | COMPUTED_FROM_DATA |
| Cadence | 43,847 one-hour steps; no gaps or duplicates | same | 28,511 one-hour steps; no gaps or duplicates | 1,827 daily rows; no gaps or duplicates | COMPUTED_FROM_DATA |
| Timezone conversion in canonical code | none: `pd.to_datetime` on the naive strings gives `datetime64[ns]` with tz `None` (observed in `10b`) | | | | COMPUTED_FROM_DATA (pandas replica) |

**Departure window versus `g_t`.** The departure window is an **eligibility filter**: an hour is eligible when its naive local timestamp has 5 ≤ hour ≤ 9 (`canonical_figures.py` line 150). It gives 5 slots a day: 1,827 × 5 = 9,135 (PRIMARY) and 1,187 × 5 = 5,935 (RESOLUTION). `g_t` is a separate **state classifier** that compares the hour with the stored sunrise and sunset. Pass 1 does not call `g_t`. The timestamp is the start of the hourly bucket. Under the documented semantics, wind and waves are instants at that time, and precipitation is the total for the hour ending at it.

**Observation for Pass 2 (DSC-P1-05).** Stored sunrise ranges from 05:59:49 to 06:33:11 local, so the 05:00 slot falls before sunrise on every day. P1 does not derive the state consequence.

## Space

| Locator | Latitude, longitude | Where it comes from | What it is |
|---|---|---|---|
| Requested site | 5.98, 116.01 | `collect_raw_v2.py` lines 51–52 (`LATITUDE`, `LONGITUDE`), used in all three requests | Configured constant |
| Weather D01 | 5.940246, 116.025 | D01 header line 2 | Provider-returned grid centre (`cell_selection = sea`) |
| ERA5 waves D02 | 6.0, 116.0 | D02 header line 2 | Provider-returned grid centre |
| MFWAM waves D03 | 5.958336, 116.04167 | D03 header line 2 | Provider-returned grid centre |
| Solar D04 | 5.98, 116.01 (single value in every row) | D04 columns; `build_solar_artefacts.py` lines 28, 72–73 | The requested site, not a separate domain (DSC-P1-03) |

Haversine distances (mean Earth radius 6,371.0088 km), all geometric offsets:

| From | To | km |
|---|---|---|
| Requested site | Weather D01 | 4.721 |
| Requested site | ERA5 D02 | 2.484 |
| Requested site | MFWAM D03 | 4.251 |
| Weather D01 | ERA5 D02 | **7.197** (PRIMARY co-location) |
| Weather D01 | MFWAM D03 | **2.729** (RESOLUTION co-location) |
| ERA5 D02 | MFWAM D03 | 6.534 |

These reproduce the 7.20 km and 2.73 km offsets reported in A18.1 Step 2 (finding D-12). **They are not a measure of grid resolution and not a causal explanation** of the PRIMARY versus RESOLUTION difference: the configurations also differ in wave product and record length (P0 FND-12, C-04).

**Grid-resolution labels** ("ERA5-Ocean ~50 km", "MFWAM ~8 km") come from `canonical_figures.py` `CONFIGS` and the documentation. No raw file states a resolution, so they are DOCUMENTED_ONLY.

## Unknown

- How the provider chose each grid centre. A18.1 Step 2 *infers* nearest-grid-centre behaviour; no file states it.
- Acquisition date and time of D01–D03 (DSC-P1-08).
- Whether hourly values were produced identically across the 2020–2024 span (no product-version field in the files).
