"""J1-P2 P2-06 / P2-06(d): canonical g_t slot audit and frozen-CAUTION conformance recheck.

Authorised by D-021 (N-024, 2026-11-22). Conformance recheck only, not a new experiment.
Calls ONLY canonical_gt.g_t / is_daylight and canonical_figures.load / components / CONFIGS,
in process, never their __main__ entry points. No classifier logic is reimplemented here:
final S is `f` as returned by canonical_figures.components(); "S without g_t" is the max of
the component outputs that components() itself returns (a read of its own outputs, used only
to attribute whether g_t changed S). Sunrise values are read from the frozen solar artefact
with stdlib csv for counting the equality boundary; they are not used to classify.

Run from the repository root:  python3 -I -B journal1/evidence-review/p2/checks/p2_gt_slot_audit.py
Writes only under journal1/evidence-review/p2/outputs/.
"""
import csv, hashlib, json, os, sys, importlib.util, platform
from datetime import date

REPO = os.getcwd()
OUT = os.path.join(REPO, "journal1", "evidence-review", "p2", "outputs")
assert os.path.isfile(os.path.join(REPO, "scripts", "canonical_figures.py")), "run from repo root"
assert sys.dont_write_bytecode, "must be run with python3 -B"

# Cache provenance: is the pre-existing canonical_gt .pyc valid for the current source?
src = os.path.join(REPO, "scripts", "canonical_gt.py")
pyc = importlib.util.cache_from_source(src)
cache_info = {"pyc_path": os.path.relpath(pyc, REPO), "pyc_exists": os.path.exists(pyc)}
if cache_info["pyc_exists"]:
    with open(pyc, "rb") as fh:
        hdr = fh.read(16)
    flags = int.from_bytes(hdr[4:8], "little")
    st = os.stat(src)
    cache_info.update({
        "magic_matches_interpreter": hdr[:4] == importlib.util.MAGIC_NUMBER,
        "flags": flags,
        "pyc_src_mtime": int.from_bytes(hdr[8:12], "little"),
        "pyc_src_size": int.from_bytes(hdr[12:16], "little"),
        "src_mtime": int(st.st_mtime), "src_size": st.st_size,
    })
    cache_info["valid_for_source"] = bool(cache_info["magic_matches_interpreter"] and flags == 0
        and cache_info["pyc_src_mtime"] == (cache_info["src_mtime"] & 0xFFFFFFFF)
        and cache_info["pyc_src_size"] == (st.st_size & 0xFFFFFFFF))

sys.path.insert(0, os.path.join(REPO, "scripts"))
import canonical_figures as cf          # module level: constants + canonical_gt import only
import canonical_gt as cg
import numpy as np, pandas as pd

SAFE, CAUTION, UNSAFE = cf.SAFE, cf.CAUTION, cf.UNSAFE
NAME = {SAFE: "SAFE", CAUTION: "CAUTION", UNSAFE: "UNSAFE"}
FROZEN = {"PRIMARY": (531, 9135), "RESOLUTION": (266, 5935)}
FROZEN_BINDING = {"PRIMARY": {"g_o": 518, "g_r": 13}, "RESOLUTION": {"g_o": 253, "g_r": 13}}

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()

# stored six-decimal sunrise/sunset strings, read verbatim
solar = {}
with open(cg.SOLAR_ARTEFACT, newline="", encoding="utf-8") as fh:
    for row in csv.DictReader(fh):
        y, m, dd = (int(x) for x in row["date"].split("-"))
        solar[date(y, m, dd)] = (row["sunrise_hours"], row["sunset_hours"])

res = {"python": sys.version.split()[0], "platform": platform.platform(),
       "pandas": pd.__version__, "numpy": np.__version__,
       "dont_write_bytecode": sys.dont_write_bytecode, "flags_isolated": sys.flags.isolated,
       "flags_ignore_environment": sys.flags.ignore_environment,
       "canonical_gt_file": os.path.relpath(cg.__file__, REPO),
       "canonical_figures_file": os.path.relpath(cf.__file__, REPO),
       "canonical_gt_cache": cache_info,
       "solar_sha256": sha(cg.SOLAR_ARTEFACT), "solar_spec": cg.SOLAR_SPEC_VERSION,
       "solar_impl": cg.SOLAR_IMPL_VERSION, "configs": {}}
rows = []

for cfg in ("PRIMARY", "RESOLUTION"):
    conf = cf.CONFIGS[cfg]
    d = cf.load(conf)
    f, g = cf.components(d, "small")
    hour = d["hour"].to_numpy()
    win = (hour >= 5) & (hour <= 9)
    gt = g["g_t"]
    # independent call of the public canonical functions on the same rows, as a consistency check
    gt2 = cg.g_t(d["time"], d["hour"])
    dl = cg.is_daylight(d["time"], d["hour"])
    other = np.max(np.column_stack([g["g_w"], g["g_r"], g["g_m"], g["g_o"]]), axis=1)
    r = {"marine_file": conf["marine"], "weather_file": conf["weather"],
         "marine_sha256": sha(os.path.join(REPO, "data", conf["marine"])),
         "weather_sha256": sha(os.path.join(REPO, "data", conf["weather"])),
         "rows_after_load": int(len(d)), "first": str(d["time"].min()), "last": str(d["time"].max()),
         "g_t_component_equals_public_g_t": bool(np.array_equal(gt, gt2)),
         "is_daylight_equals_g_t_SAFE": bool(np.array_equal(dl, gt2 == SAFE)),
         "g_t_codomain": sorted(NAME[int(x)] for x in np.unique(gt)),
         "f_equals_max_of_components": bool(np.array_equal(f, np.maximum(other, gt)))}
    nwin = int(win.sum()); ncau = int((f[win] == CAUTION).sum())
    fz_n, fz_den = FROZEN[cfg]
    r["window_rows"] = nwin
    r["window_days"] = int(d.loc[win, "time"].dt.date.nunique())
    r["window_caution"] = ncau
    r["window_caution_pct"] = round(100 * ncau / nwin, 4)
    r["frozen"] = {"caution": fz_n, "denominator": fz_den}
    r["conformance"] = "MATCH" if (ncau, nwin) == (fz_n, fz_den) else "MISMATCH"
    r["window_state_counts"] = {NAME[s]: int((f[win] == s).sum()) for s in (SAFE, CAUTION, UNSAFE)}
    # binding attribution inside window CAUTION (side check against frozen 518/13 and 253/13)
    cw = win & (f == CAUTION)
    bind = {k: int((g[k][cw] == CAUTION).sum()) for k in ("g_w", "g_r", "g_m", "g_o", "g_t")}
    ties = int((np.sum(np.column_stack([g[k][cw] == CAUTION for k in ("g_w", "g_r", "g_m", "g_o")]), axis=1) > 1).sum())
    r["window_caution_binding"] = bind; r["window_caution_ties"] = ties
    r["binding_conformance"] = "MATCH" if all(bind[k] == v for k, v in FROZEN_BINDING[cfg].items()) and ties == 0 and bind["g_w"] == 0 else "MISMATCH"
    # per-hour slot audit
    r["slots"] = {}
    dates = d["time"].dt.date.to_numpy()
    for h in (5, 6, 7, 8, 9):
        m = hour == h
        sdays = dates[m]
        sr = np.array([float(solar[x][0]) for x in sdays])
        ss = np.array([float(solar[x][1]) for x in sdays])
        slot = {"rows": int(m.sum()),
                "g_t_SAFE": int((gt[m] == SAFE).sum()), "g_t_UNSAFE": int((gt[m] == UNSAFE).sum()),
                "final_S": {NAME[s]: int((f[m] == s).sum()) for s in (SAFE, CAUTION, UNSAFE)},
                "S_without_g_t": {NAME[s]: int((other[m] == s).sum()) for s in (SAFE, CAUTION, UNSAFE)},
                "g_t_raises_S": int(((gt[m] == UNSAFE) & (other[m] < UNSAFE)).sum()),
                "g_t_raises_SAFE_to_UNSAFE": int(((gt[m] == UNSAFE) & (other[m] == SAFE)).sum()),
                "g_t_raises_CAUTION_to_UNSAFE": int(((gt[m] == UNSAFE) & (other[m] == CAUTION)).sum()),
                "sunrise_le_h": int((sr <= h).sum()), "sunrise_gt_h": int((sr > h).sum()),
                "sunrise_eq_h": int((sr == h).sum()),
                "sunrise_eq_h_string": int(sum(1 for x in sdays if solar[x][0] == "%d.000000" % h)),
                "h_lt_sunset_all": bool((h < ss).all()),
                "rule_check_SAFE_iff_sunrise_le_h_and_h_lt_sunset": bool(np.array_equal(gt[m] == SAFE, (sr <= h) & (h < ss))),
                "sunrise_min": float(sr.min()), "sunrise_max": float(sr.max())}
        if h == 6:
            safe_days = sorted(str(x) for x, s in zip(sdays, gt[m]) if s == SAFE)
            slot["g_t_SAFE_dates"] = safe_days
            near = sorted((abs(float(solar[x][0]) - 6.0), str(x), solar[x][0]) for x in sdays)[:5]
            slot["closest_sunrise_to_06"] = [{"date": b, "sunrise_hours": c} for _, b, c in near]
        r["slots"][h] = slot
        rows.append([cfg, "%02d:00" % h, slot["rows"], slot["g_t_SAFE"], slot["g_t_UNSAFE"],
                     slot["sunrise_le_h"], slot["sunrise_gt_h"], slot["sunrise_eq_h"],
                     slot["final_S"]["SAFE"], slot["final_S"]["CAUTION"], slot["final_S"]["UNSAFE"],
                     slot["S_without_g_t"]["SAFE"], slot["S_without_g_t"]["CAUTION"], slot["S_without_g_t"]["UNSAFE"],
                     slot["g_t_raises_SAFE_to_UNSAFE"], slot["g_t_raises_CAUTION_to_UNSAFE"],
                     slot["rule_check_SAFE_iff_sunrise_le_h_and_h_lt_sunset"]])
    res["configs"][cfg] = r

os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, "p2_gt_slot_audit.json"), "w", encoding="utf-8") as fh:
    json.dump(res, fh, indent=2, sort_keys=False)
with open(os.path.join(OUT, "p2_gt_slot_rows.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["config", "slot", "rows", "g_t_SAFE", "g_t_UNSAFE", "sunrise_le_slot", "sunrise_gt_slot",
                "sunrise_eq_slot", "final_SAFE", "final_CAUTION", "final_UNSAFE", "nogt_SAFE", "nogt_CAUTION",
                "nogt_UNSAFE", "g_t_raises_SAFE_to_UNSAFE", "g_t_raises_CAUTION_to_UNSAFE", "rule_check"])
    w.writerows(rows)
for cfg, r in res["configs"].items():
    print(cfg, r["window_caution"], "/", r["window_rows"], r["conformance"], "binding", r["window_caution_binding"], r["binding_conformance"])
