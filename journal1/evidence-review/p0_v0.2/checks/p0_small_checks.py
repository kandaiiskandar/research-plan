"""J1-P0 small read-only checks. Reads canonical inputs, writes nothing except stdout.

Re-implements g_w, g_r, g_o and the join/drop rule independently of
scripts/canonical_figures.py; imports g_t from scripts/canonical_gt.py
(the canonical solar classifier; not re-implemented, by CLAUDE.md rule).
"""
import sys, json, hashlib
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "scripts"))
from canonical_gt import g_t  # noqa: E402

SAFE, CAUTION, UNSAFE = 0, 1, 2
DATA = ROOT / "data"
CFG = {"PRIMARY": "raw_marine_era5_sea.csv", "RESOLUTION": "raw_marine_mfwam.csv"}

def load(marine):
    w = pd.read_csv(DATA / "raw_weather_sea.csv", skiprows=3)
    m = pd.read_csv(DATA / marine, skiprows=3)
    d = w.merge(m, on="time", how="inner")
    joined = len(d)
    d = d.rename(columns={"wind_speed_10m (kn)": "wind", "precipitation (mm)": "precip",
                          "weather_code (wmo code)": "wmo", "wave_height (m)": "wave"})
    d = d.dropna(subset=["wave", "wind", "precip"]).reset_index(drop=True)
    d["time"] = pd.to_datetime(d["time"]); d["hour"] = d.time.dt.hour
    return d, joined

def comps(d, oc=1.0, ou=1.25):
    gw = np.where(d.wind > 27.0, UNSAFE, np.where(d.wind > 21.6, CAUTION, SAFE))
    storm = (d.precip > 20.0) | d.wmo.isin([95, 96, 99])
    gr = np.where(storm, UNSAFE, np.where(d.precip > 10.0, CAUTION, SAFE))
    go = np.where(d.wave > ou, UNSAFE, np.where(d.wave >= oc, CAUTION, SAFE))
    gt = np.asarray(g_t(d.time, d.hour))
    f = np.maximum.reduce([gw, gr, go, gt, np.zeros(len(d), int)])
    return f, dict(g_w=gw, g_r=gr, g_o=go, g_t=gt)

out = {}
for name, marine in CFG.items():
    d, joined = load(marine)
    f, g = comps(d)
    dep = ((d.hour >= 5) & (d.hour <= 9)).values
    day = g["g_t"] == SAFE
    fc = f[dep]
    cau = dep & (f == CAUTION)
    r = {"joined_rows": joined, "usable_rows": len(d), "dropped_after_join": joined - len(d),
         "dep_n": int(dep.sum()),
         "dep_SAFE": int((fc == SAFE).sum()), "dep_CAUTION": int((fc == CAUTION).sum()),
         "dep_UNSAFE": int((fc == UNSAFE).sum()),
         "delta_l2_pct": round(100 * (fc == CAUTION).mean(), 4)}
    # binding in departure-window CAUTION: component at CAUTION (= the max)
    for k in ("g_w", "g_r", "g_o", "g_t"):
        r[f"dep_caution_bind_{k}"] = int((g[k][cau] == CAUTION).sum())
    r["dep_caution_ties"] = int(((np.column_stack([g[k][cau] for k in g]) == CAUTION).sum(1) > 1).sum())
    # g_o share of ALL daylight CAUTION hours (the CLAUDE.md 98.71/97.66 scope)
    dc = day & (f == CAUTION)
    r["daylight_caution_n"] = int(dc.sum())
    r["daylight_caution_g_o_share_pct"] = round(100 * (g["g_o"][dc] == f[dc]).mean(), 2)
    # g_w activations over all hours and whether decisive
    act = g["g_w"] >= CAUTION
    r["g_w_activations_all_hours"] = int(act.sum())
    r["g_w_activation_is_sole_max"] = int((act & (np.column_stack([g[k] for k in ("g_r","g_o","g_t")]).max(1) < g["g_w"])).sum())
    # daylight-only denominator for departure window
    dd = dep & day
    r["dep_daylight_n"] = int(dd.sum()); r["dep_daylight_caution_pct"] = round(100 * (f[dd] == CAUTION).mean(), 4)
    # wave CAUTION onset slope over 0.80..1.25 (O_U fixed 1.25)
    ends = {}
    for oc in (0.80, 1.25):
        ff, _ = comps(d, oc=oc)
        ends[oc] = 100 * (ff[dep] == CAUTION).mean()
    r["O_C_slope_pp_per_0.05m"] = round((ends[1.25] - ends[0.80]) / 9, 3)
    r["O_C_endpoints_pct"] = {str(k): round(v, 4) for k, v in ends.items()}
    out[name] = r

out["inputs_sha256"] = {f: hashlib.sha256((DATA / f).read_bytes()).hexdigest()
                        for f in ["raw_weather_sea.csv", *CFG.values(), "solar/solar-events-daily.csv"]}
print(json.dumps(out, indent=1))
