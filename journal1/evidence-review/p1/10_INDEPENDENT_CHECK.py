#!/usr/bin/env python3
"""J1-P1 independent dataset check (Pass 1, task J1_P1_TASK_v0.2).

WHAT IT IS
  A standard-library reconstruction of the Journal 1 study populations from the
  four frozen raw files, plus read-only comparison against frozen artefacts.

INDEPENDENCE (task v0.2 section 4, P1-04, P1-12)
  * Imports only the Python standard library. It does NOT import or execute the
    canonical loader (scripts/canonical_figures.py), canonical_gt.py, any
    component classifier, policy mask or governance module, and it runs no
    canonical script.
  * It re-implements the canonical PARSING DECISIONS, read from the source of
    canonical_figures.py load() (lines 109-129), as written choices:
      - skip 3 preamble lines (metadata header, metadata values, blank line);
      - timestamps compared as naive ISO strings 'YYYY-MM-DDTHH:MM', with no
        timezone conversion;
      - 'NaN' (any case) and empty fields are missing;
      - inner join on the exact timestamp key;
      - drop joined rows missing wave, wind or precipitation ONLY.
  * It shares the raw files and those parsing decisions with the canonical code.
    That is what makes the counts comparable; it is not independent of the data.
  * It computes NO safety classification. The DSC-12 CAUTION numerator is read
    from a frozen artefact and labelled IMPORTED_FROZEN_RESULT.

SIDE EFFECTS
  Reads the repository. Writes only into journal1/evidence-review/p1/10_outputs/.
  No network. Run from the repository root:
      python3 -I journal1/evidence-review/p1/10_INDEPENDENT_CHECK.py
"""
import csv
import hashlib
import json
import math
import re
import sys
from collections import Counter
from datetime import date, datetime, timedelta
from pathlib import Path

ROOT = Path.cwd()
OUT = ROOT / "journal1/evidence-review/p1/10_outputs"
if not (ROOT / "data/raw_weather_sea.csv").is_file():
    sys.exit("run from the repository root")

INPUTS = {
    "D01": ("data/raw_weather_sea.csv", "96850d7547189ffa5ccc02a36cf69987bfae742e54b61597c2ca7d251e84c424"),
    "D02": ("data/raw_marine_era5_sea.csv", "6754e2c2ee5586ee864e590f1ccf363bbd8840b364763e01e8c9eb05e5d63888"),
    "D03": ("data/raw_marine_mfwam.csv", "e9f323e086a3e9dddd29129bda6dbbea7590bbdcc9a1500c0460ca18233bf60f"),
    "D04": ("data/solar/solar-events-daily.csv", "057c46a19d0e8ea7956cdc38ae3d7615cf43cf800e7bc33ab286dfdc20ce1894"),
}
CONFIGS = {"PRIMARY": ("D01", "D02"), "RESOLUTION": ("D01", "D03")}
WIND, PRECIP, WMO = "wind_speed_10m (kn)", "precipitation (mm)", "weather_code (wmo code)"
WAVE = "wave_height (m)"
TS_FMT = "%Y-%m-%dT%H:%M"
ROWS = []  # computed-results records


def missing(v):
    return v.strip().lower() in ("", "nan")


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 16), b""):
            h.update(b)
    return h.hexdigest()


def rec(rid, check, config, quantity, value, formula, numerator="", denominator="", scope="", source="", tier="COMPUTED_FROM_DATA (P1 stdlib)", expected="", expected_source=""):
    match = ""
    if expected != "":
        match = "MATCH" if str(value) == str(expected) else "DIFFERS"
    ROWS.append(dict(result_id=rid, check=check, config=config, quantity=quantity, value=value, formula=formula,
                     numerator=numerator, denominator=denominator, scope=scope, source=source, evidence_tier=tier,
                     expected=expected, expected_source=expected_source, comparison=match))


def read_openmeteo(path):
    lines = (ROOT / path).read_text(encoding="utf-8").splitlines()
    meta = dict(zip(lines[0].split(","), lines[1].split(",")))
    pre = {"line1_metadata_header": lines[0], "line2_metadata_values": lines[1], "line3": lines[2]}
    header = next(csv.reader([lines[3]]))
    rows = [r for r in csv.reader(lines[4:])]
    blank_tail = sum(1 for r in rows if not r)
    rows = [r for r in rows if r]
    return meta, pre, header, rows, blank_tail


def unit_of(col):
    m = re.search(r"\(([^)]*)\)\s*$", col)
    return m.group(1) if m else ""


def groups(ts_list):
    """Contiguous hourly groups of timestamps (sorted strings)."""
    out, start, prev = [], None, None
    for t in ts_list:
        d = datetime.strptime(t, TS_FMT)
        if start is None:
            start = prev = d
        elif d - prev == timedelta(hours=1):
            prev = d
        else:
            out.append((start, prev)); start = prev = d
    if start is not None:
        out.append((start, prev))
    return [{"start": a.strftime(TS_FMT), "end": b.strftime(TS_FMT), "hours": int((b - a).total_seconds() // 3600) + 1} for a, b in out]


def haversine_km(a, b):
    (la1, lo1), (la2, lo2) = a, b
    p1, p2 = math.radians(la1), math.radians(la2)
    dp, dl = p2 - p1, math.radians(lo2 - lo1)
    h = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 6371.0088 * 2 * math.asin(math.sqrt(h))


R = {"identity": {}, "schema": {}, "coverage": {}, "join": {}, "missingness": {}, "dsc12": {}, "window": {},
     "geography": {}, "solar": {}, "exclusion": {}, "comparison": {}}
DATA = {}

# ------------------------------------------------------------------ P1-01, P1-02, P1-03 for D01-D03
for did in ("D01", "D02", "D03"):
    path, exp = INPUTS[did]
    h = sha256(ROOT / path)
    R["identity"][did] = {"path": path, "bytes": (ROOT / path).stat().st_size, "sha256": h, "expected_sha256": exp, "match": h == exp}
    rec(f"P1-01-{did}", "P1-01", "", "SHA-256 equals P0 identity", h == exp, "sha256(file) == P0 hash", source=path, expected=True, expected_source="P0 Source Register")
    meta, pre, header, rows, blank_tail = read_openmeteo(path)
    R["identity"][did]["preamble"] = pre
    cols = {c: i for i, c in enumerate(header)}
    sch = {"columns": header, "units": {c: unit_of(c) for c in header}, "metadata": meta, "trailing_blank_lines": blank_tail, "fields": {}}
    for c, i in cols.items():
        if c == "time":
            continue
        vals = [r[i] if i < len(r) else "" for r in rows]
        miss = [r[0] for r, v in zip(rows, vals) if missing(v)]
        tokens = Counter(v for v in vals if missing(v))
        nums, bad = [], 0
        for v in vals:
            if missing(v):
                continue
            try:
                nums.append(float(v))
            except ValueError:
                bad += 1
        sch["fields"][c] = {"missing": len(miss), "missing_tokens": dict(tokens), "non_numeric": bad,
                            "min": min(nums) if nums else None, "max": max(nums) if nums else None, "missing_groups": groups(sorted(miss))}
    R["schema"][did] = sch
    ts = [r[0] for r in rows]
    parsed_ok = all(re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}", t) for t in ts)
    dts = [datetime.strptime(t, TS_FMT) for t in ts]
    steps = Counter(int((b - a).total_seconds()) for a, b in zip(dts, dts[1:]))
    dup = [t for t, n in Counter(ts).items() if n > 1]
    expected_hours = int((dts[-1] - dts[0]).total_seconds() // 3600) + 1
    cov = {"data_rows": len(rows), "first": ts[0], "last": ts[-1], "iso_format_all_rows": parsed_ok, "monotonic_increasing": all(b > a for a, b in zip(dts, dts[1:])),
           "duplicate_timestamps": len(dup), "step_seconds_counts": {str(k): v for k, v in steps.items()}, "expected_hourly_rows_first_to_last": expected_hours,
           "missing_hours_in_span": expected_hours - len(set(ts)), "distinct_days": len({t[:10] for t in ts})}
    R["coverage"][did] = cov
    for k in ("data_rows", "first", "last", "duplicate_timestamps", "missing_hours_in_span", "distinct_days"):
        rec(f"P1-03-{did}-{k}", "P1-03", "", k, cov[k], "count/inspect over data rows after the 3-line preamble and header", source=path)
    DATA[did] = (header, rows)

# ------------------------------------------------------------------ P1-04 join, P1-05 missingness, P1-06 window
win_counts = {}
for cfg, (wid, mid) in CONFIGS.items():
    wh, wrows = DATA[wid]; mh, mrows = DATA[mid]
    wi = {c: i for i, c in enumerate(wh)}; mi = {c: i for i, c in enumerate(mh)}
    wmap = {r[0]: r for r in wrows}; mmap = {r[0]: r for r in mrows}
    joined = [t for t in (r[0] for r in wrows) if t in mmap]  # weather order; both keys unique (checked in P1-03)
    weather_only = len(wmap) - len(joined); wave_only = len(mmap) - len(joined)
    drop = {"wave": [], "wind": [], "precip": []}
    usable = []
    for t in joined:
        w, m = wmap[t], mmap[t]
        flags = {"wave": missing(m[mi[WAVE]]), "wind": missing(w[wi[WIND]]), "precip": missing(w[wi[PRECIP]])}
        for k, v in flags.items():
            if v:
                drop[k].append(t)
        if not any(flags.values()):
            usable.append(t)
    dropped = sorted(set(drop["wave"]) | set(drop["wind"]) | set(drop["precip"]))
    other_missing_usable = {c: sum(1 for t in usable if missing(wmap[t][wi[c]])) for c in wh if c not in ("time", WIND, PRECIP)}
    other_missing_usable.update({c: sum(1 for t in usable if missing(mmap[t][mi[c]])) for c in mh if c not in ("time", WAVE)})
    win = [t for t in usable if 5 <= int(t[11:13]) <= 9]
    hour_dist = Counter(int(t[11:13]) for t in win)
    R["join"][cfg] = {"weather_rows": len(wrows), "wave_rows": len(mrows), "inner_join_rows": len(joined), "weather_only_rows": weather_only,
                      "wave_only_rows": wave_only, "join_cardinality": "1:1 (no duplicate keys on either side)",
                      "dropped_rows": len(dropped), "dropped_by_field": {k: len(v) for k, v in drop.items()}, "usable_rows": len(usable),
                      "usable_first": usable[0], "usable_last": usable[-1], "missing_in_other_fields_among_usable_rows": other_missing_usable}
    R["missingness"][cfg] = {"dropped_groups": groups(dropped), "dropped_timestamps": dropped}
    R["window"][cfg] = {"rule": "5 <= hour <= 9 on the naive local timestamp", "rows": len(win), "hour_distribution": {str(k): hour_dist[k] for k in sorted(hour_dist)},
                        "distinct_days": len({t[:10] for t in win})}
    win_counts[cfg] = len(win)
    rec(f"P1-04-{cfg}-joined", "P1-04", cfg, "inner-join rows", len(joined), "|keys(weather) intersect keys(wave)|", source=f"{INPUTS[wid][0]} + {INPUTS[mid][0]}")
    rec(f"P1-04-{cfg}-dropped", "P1-04", cfg, "joined rows dropped (missing wave, wind or precip)", len(dropped), "count of joined rows with any of the three missing")
    rec(f"P1-04-{cfg}-usable", "P1-04", cfg, "usable (complete-case) rows", len(usable), "joined - dropped")
    rec(f"P1-06-{cfg}-window", "P1-06", cfg, "departure-window rows (complete case)", len(win), "usable rows with 5 <= hour <= 9", scope="complete case")
    # DSC-12
    miss_wave_joined = [t for t in joined if missing(mmap[t][mi[WAVE]])]
    in_win = [t for t in miss_wave_joined if 5 <= int(t[11:13]) <= 9]
    weather_ok = all(not missing(wmap[t][wi[WIND]]) and not missing(wmap[t][wi[PRECIP]]) for t in miss_wave_joined)
    R["dsc12"][cfg] = {"missing_wave_joined_rows": len(miss_wave_joined), "groups": groups(miss_wave_joined), "in_window": len(in_win), "in_window_timestamps": in_win,
                       "wind_and_precip_valid_on_those_rows": weather_ok, "complete_case_window_denominator": len(win),
                       "retained_missing_row_window_denominator": len(win) + len(in_win)}

# DSC-12 numerator: imported, not recomputed
occ = {r["item_id"]: r for r in csv.DictReader(open(ROOT / "research_audits/A18_1_step4_20261121/04_state_occupancy.csv", encoding="utf-8"))}
p0 = json.load(open(ROOT / "journal1/evidence-review/p0_v0.2/checks/p0_small_checks_output.json", encoding="utf-8"))
imp = {"RESOLUTION": int(occ["OCC-RESOLUTION-departure_window"]["n_CAUTION"]), "PRIMARY": int(occ["OCC-PRIMARY-departure_window"]["n_CAUTION"])}
for cfg in CONFIGS:
    d = R["dsc12"][cfg]
    d["caution_numerator"] = {"value": imp[cfg], "source": "IMPORTED_FROZEN_RESULT", "from": f"research_audits/A18_1_step4_20261121/04_state_occupancy.csv OCC-{cfg}-departure_window n_CAUTION",
                              "corroborated_by": f"P0 CHK-05 dep_CAUTION = {p0[cfg]['dep_CAUTION']}", "artefact_denominator": int(occ[f'OCC-{cfg}-departure_window']['denominator'])}
    cc, rt = d["complete_case_window_denominator"], d["retained_missing_row_window_denominator"]
    d["complete_case_pct"] = round(100 * imp[cfg] / cc, 4)
    d["contract_conditioned_illustration_pct"] = round(100 * imp[cfg] / rt, 4)
    d["illustration_label"] = ("Arithmetic implication only: assumes the retained missing-wave window rows are UNSAFE under the specified fail-safe contract and every other "
                               "classification is unchanged. Not a canonical result, not a deployment observation, not recomputed classification.")
r12 = R["dsc12"]["RESOLUTION"]
rec("P1-05-RES-missing-wave", "P1-05", "RESOLUTION", "joined rows with missing wave height", r12["missing_wave_joined_rows"], "count", expected=11, expected_source="P0 FND-37 / Step 2")
rec("P1-05-RES-missing-in-window", "P1-05", "RESOLUTION", "missing-wave rows inside 05:00-09:00", r12["in_window"], "count of those with 5 <= hour <= 9", expected=5, expected_source="J1_P0_REVIEW_CHATGPT_v0.2 s.3")
rec("P1-05-RES-cc-denominator", "P1-05", "RESOLUTION", "complete-case window denominator", r12["complete_case_window_denominator"], "usable rows in window", expected=5935, expected_source="P0 FND-02")
rec("P1-05-RES-retained-denominator", "P1-05", "RESOLUTION", "window denominator with missing-wave rows retained", r12["retained_missing_row_window_denominator"], "complete-case window + missing-wave window rows", expected=5940, expected_source="D-016")
rec("P1-05-RES-caution-imported", "P1-05", "RESOLUTION", "CAUTION numerator", imp["RESOLUTION"], "read from frozen artefact", tier="IMPORTED_FROZEN_RESULT", source="research_audits/A18_1_step4_20261121/04_state_occupancy.csv", expected=266, expected_source="P0 CHK-05")
rec("P1-05-RES-illustration", "P1-05", "RESOLUTION", "contract-conditioned illustration (percent)", r12["contract_conditioned_illustration_pct"], "IMPORTED 266 / P1 retained denominator", numerator=imp["RESOLUTION"], denominator=r12["retained_missing_row_window_denominator"],
    scope="ILLUSTRATION ONLY: not a canonical figure, not a deployment outcome", tier="DERIVED: imported numerator / P1 denominator", expected=4.4781, expected_source="D-016")

# ------------------------------------------------------------------ P1-07 geography
src = (ROOT / "scripts/collect_raw_v2.py").read_text(encoding="utf-8")
req = (float(re.search(r"^LATITUDE\s*=\s*([\d.]+)", src, re.M).group(1)), float(re.search(r"^LONGITUDE\s*=\s*([\d.]+)", src, re.M).group(1)))
pts = {"requested_site (collect_raw_v2.py LATITUDE/LONGITUDE)": req}
for did in ("D01", "D02", "D03"):
    m = R["schema"][did]["metadata"]
    pts[f"{did} file header grid centre"] = (float(m["latitude"]), float(m["longitude"]))
sh = list(csv.DictReader(open(ROOT / INPUTS["D04"][0], encoding="utf-8")))
solar_ll = sorted({(r["latitude"], r["longitude"]) for r in sh})
pts["D04 solar artefact columns"] = (float(solar_ll[0][0]), float(solar_ll[0][1]))
names = list(pts)
R["geography"] = {"points": {k: list(v) for k, v in pts.items()}, "solar_distinct_coordinates": solar_ll,
                  "pairwise_km": {f"{a} | {b}": round(haversine_km(pts[a], pts[b]), 3) for i, a in enumerate(names) for b in names[i + 1:]},
                  "method": "haversine, mean Earth radius 6371.0088 km; geometric offsets only, not a model of resolution or exposure"}
for k, v in R["geography"]["pairwise_km"].items():
    rec(f"P1-07-{len(ROWS)}", "P1-07", "", f"distance km: {k}", v, "haversine", tier="COMPUTED_FROM_DATA (P1 stdlib, header and code constants)")

# ------------------------------------------------------------------ P1-09 solar artefact (data description only; g_t not used)
path, exp = INPUTS["D04"]
h = sha256(ROOT / path)
R["identity"]["D04"] = {"path": path, "bytes": (ROOT / path).stat().st_size, "sha256": h, "expected_sha256": exp, "match": h == exp}
rec("P1-01-D04", "P1-01", "", "SHA-256 equals P0 identity", h == exp, "sha256(file) == P0 hash", source=path, expected=True, expected_source="P0 Source Register")
dates = [r["date"] for r in sh]
d0, d1 = date.fromisoformat(dates[0]), date.fromisoformat(dates[-1])
cal = {(d0 + timedelta(days=i)).isoformat() for i in range((d1 - d0).days + 1)}
R["solar"] = {"rows": len(sh), "first": dates[0], "last": dates[-1], "duplicate_dates": len(dates) - len(set(dates)), "missing_calendar_days": sorted(cal - set(dates)),
              "distinct": {c: sorted({r[c] for r in sh}) for c in ("latitude", "longitude", "timezone", "utc_offset_seconds", "zenith_deg", "impl_version", "spec_version")},
              "sunrise_hours_range": [min(float(r["sunrise_hours"]) for r in sh), max(float(r["sunrise_hours"]) for r in sh)],
              "sunset_hours_range": [min(float(r["sunset_hours"]) for r in sh), max(float(r["sunset_hours"]) for r in sh)],
              "in_primary_Y": sum(r["in_primary"] == "Y" for r in sh), "in_resolution_Y": sum(r["in_resolution"] == "Y" for r in sh),
              "coverage_vs_data_days": {cfg: sorted({t[:10] for t in R["missingness"][cfg]["dropped_timestamps"]} | set()) for cfg in CONFIGS}}
for cfg, (wid, mid) in CONFIGS.items():
    days = {r[0][:10] for r in DATA[mid][1]} & {r[0][:10] for r in DATA[wid][1]}
    R["solar"][f"{cfg}_data_days_without_solar_row"] = len(days - set(dates))
del R["solar"]["coverage_vs_data_days"]
for k in ("rows", "duplicate_dates"):
    rec(f"P1-09-{k}", "P1-09", "", f"solar {k}", R["solar"][k], "count", source=path)
rec("P1-09-missing-days", "P1-09", "", "solar missing calendar days", len(R["solar"]["missing_calendar_days"]), "calendar days first..last minus dates present", source=path)

# ------------------------------------------------------------------ P1-10 exclusion controls (static source reading)
SUPERSEDED = ["raw_weather.csv", "raw_marine.csv", "raw_rainfall.csv", "raw_tide"]
scripts = ["scripts/canonical_figures.py", "scripts/sensitivity/threshold_sensitivity.py", "scripts/condition_comparison.py", "scripts/canonical_gt.py",
           "scripts/historical_replay.py", "scripts/diagnostic_binding.py", "scripts/hysteresis_analysis.py"]
for s in scripts:
    lines = (ROOT / s).read_text(encoding="utf-8").splitlines()
    hits = [(i + 1, l.strip()[:140]) for i, l in enumerate(lines) for n in SUPERSEDED if re.search(r"['\"/]" + re.escape(n), l)]
    R["exclusion"][s] = {"superseded_file_references": hits, "has_v1_historical_flag": any("v1-historical" in l or "v1_historical" in l for l in lines)}
logs = {}
for lg in ("research_audits/A18_1_step4_20261121/pathA_condition_comparison.log", "research_audits/A18_1_step4_20261121/pathA_threshold_sensitivity.log"):
    t = (ROOT / lg).read_text(encoding="utf-8", errors="ignore")
    logs[lg] = {"mentions_v1_historical": "v1-historical" in t or "v1_historical" in t, "mentions_superseded_file": [n for n in SUPERSEDED if n in t],
                "mentions_sea_files": [n for n in ("raw_weather_sea.csv", "raw_marine_era5_sea.csv", "raw_marine_mfwam.csv") if n in t]}
R["exclusion"]["frozen_run_logs"] = logs

# ------------------------------------------------------------------ P1-11 comparison with frozen artefacts
pop = {r["config"]: r for r in csv.DictReader(open(ROOT / "research_audits/A18_1_step4_20261121/03_population_reconciliation.csv", encoding="utf-8"))}
step2 = {r["config"]: r for r in csv.DictReader(open(ROOT / "research_audits/A18_1_step2_20261121/06_missingness_join_reconciliation.csv", encoding="utf-8"))}
cmp = {}
for cfg in CONFIGS:
    j, w = R["join"][cfg], R["window"][cfg]
    mine = {"weather_source_rows": j["weather_rows"], "wave_source_rows": j["wave_rows"], "inner_join_rows": j["inner_join_rows"], "rejected_null_wave": j["dropped_by_field"]["wave"],
            "rejected_null_wind": j["dropped_by_field"]["wind"], "rejected_null_precip": j["dropped_by_field"]["precip"], "usable_rows": j["usable_rows"],
            "departure_window_rows": w["rows"], "first_ts": j["usable_first"], "last_ts": j["usable_last"]}
    frozen = pop.get(cfg, {})
    cmp[cfg] = {"vs_A18_1_step4_03_population_reconciliation": {k: {"p1": v, "frozen": frozen.get(k), "match": str(v) == str(frozen.get(k, "")).replace("T", "T")} for k, v in mine.items()},
                "vs_P0_CHK05": {"joined_rows": [j["inner_join_rows"], p0[cfg]["joined_rows"]], "usable_rows": [j["usable_rows"], p0[cfg]["usable_rows"]], "dep_n": [w["rows"], p0[cfg]["dep_n"]]},
                "vs_A18_1_step2_06": {k: [R["dsc12"][cfg][a], step2.get(cfg, {}).get(k)] for k, a in (("missing_wave_total", "missing_wave_joined_rows"), ("missing_wave_in_window", "in_window"))}}
    for k, v in cmp[cfg]["vs_A18_1_step4_03_population_reconciliation"].items():
        rec(f"P1-11-{cfg}-{k}", "P1-11", cfg, f"{k} vs A18.1 Step 4 POP", v["p1"], "P1 stdlib value compared with frozen CSV value", expected=v["frozen"], expected_source="research_audits/A18_1_step4_20261121/03_population_reconciliation.csv")
R["comparison"] = cmp
for cfg, exp_w in (("PRIMARY", 9135), ("RESOLUTION", 5935)):
    rec(f"P1-06-{cfg}-expected", "P1-06", cfg, "window rows vs expectation", win_counts[cfg], "complete-case window rows", expected=exp_w, expected_source="task v0.2 P1-06")

# ------------------------------------------------------------------ write
OUT.mkdir(parents=True, exist_ok=True)
(OUT / "p1_results.json").write_text(json.dumps(R, indent=2, default=str), encoding="utf-8")
with open(OUT / "p1_computed_rows.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(ROWS[0]), lineterminator="\n"); w.writeheader(); w.writerows(ROWS)
print(json.dumps({"records": len(ROWS), "comparisons": Counter(r["comparison"] for r in ROWS if r["comparison"])}, default=str))
