#!/usr/bin/env python3
"""J1-P1 P1-04 supplement: observe pandas' parsing, merge and dropna semantics.

Task v0.2 P1-04 asks for any difference between the stdlib reconstruction and
pandas' actual merge, datetime and dropna behaviour. This script RE-STATES the
canonical load() semantics (canonical_figures.py:109-129) as its own pandas
calls. It does NOT import canonical_figures.py or any other canonical module,
and runs no canonical script. It performs no classification.

Writes only journal1/evidence-review/p1/10_outputs/p1_pandas_semantics.json.
Run from the repository root: python3 -I journal1/evidence-review/p1/10b_PANDAS_SEMANTICS_CHECK.py
"""
import json
from pathlib import Path

import pandas as pd

ROOT = Path.cwd()
OUT = ROOT / "journal1/evidence-review/p1/10_outputs"
stdlib = json.load(open(OUT / "p1_results.json", encoding="utf-8"))
res = {"pandas_version": pd.__version__, "configs": {}}
for cfg, wave in (("PRIMARY", "raw_marine_era5_sea.csv"), ("RESOLUTION", "raw_marine_mfwam.csv")):
    w = pd.read_csv(ROOT / "data/raw_weather_sea.csv", skiprows=3)
    m = pd.read_csv(ROOT / "data" / wave, skiprows=3)
    w["time"] = pd.to_datetime(w["time"]); m["time"] = pd.to_datetime(m["time"])
    d = w.merge(m, on="time", how="inner")
    joined = len(d)
    d2 = d.dropna(subset=["wave_height (m)", "wind_speed_10m (kn)", "precipitation (mm)"])
    win = d2[(d2["time"].dt.hour >= 5) & (d2["time"].dt.hour <= 9)]
    s = stdlib["join"][cfg]
    res["configs"][cfg] = {
        "time_dtype": str(w["time"].dtype), "time_tz": str(w["time"].dt.tz),
        "nan_token_parsed_as_missing": int(m["wave_height (m)"].isna().sum()),
        "joined_rows": [joined, s["inner_join_rows"]], "usable_rows": [len(d2), s["usable_rows"]],
        "window_rows": [len(win), stdlib["window"][cfg]["rows"]],
        "dropped_timestamps_identical": sorted(set(d["time"].dt.strftime("%Y-%m-%dT%H:%M")) - set(d2["time"].dt.strftime("%Y-%m-%dT%H:%M")))
                                        == stdlib["missingness"][cfg]["dropped_timestamps"],
        "agree": joined == s["inner_join_rows"] and len(d2) == s["usable_rows"] and len(win) == stdlib["window"][cfg]["rows"],
    }
(OUT / "p1_pandas_semantics.json").write_text(json.dumps(res, indent=2), encoding="utf-8")
print(json.dumps(res))
