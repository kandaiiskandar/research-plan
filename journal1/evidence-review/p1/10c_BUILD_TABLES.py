#!/usr/bin/env python3
"""J1-P1: build package tables 01, 03, 07 and 08 from the check outputs.

Reads 10_outputs/p1_results.json, p1_computed_rows.csv and p1_pandas_semantics.json,
plus file hashes computed here. Every number in the four tables comes from those
outputs or from hashing; none is typed by hand. Stdlib only; writes only into
journal1/evidence-review/p1/. Run from the repository root.
"""
import csv
import hashlib
import json
import subprocess
from pathlib import Path

ROOT = Path.cwd()
P1 = ROOT / "journal1/evidence-review/p1"
O = P1 / "10_outputs"
R = json.load(open(O / "p1_results.json", encoding="utf-8"))
PD = json.load(open(O / "p1_pandas_semantics.json", encoding="utf-8"))


def sha(p):
    return hashlib.sha256((ROOT / p).read_bytes()).hexdigest()


def last_commit(p):
    return subprocess.run(["git", "log", "-1", "--format=%h %ad", "--date=short", "--", p], cwd=ROOT, capture_output=True, text=True,
                          env={"GIT_OPTIONAL_LOCKS": "0", "PATH": "/usr/bin:/bin"}).stdout.strip()


def w(name, header, rows):
    with open(P1 / name, "w", newline="", encoding="utf-8") as f:
        x = csv.writer(f, lineterminator="\n"); x.writerow(header); x.writerows(rows)


# ---------------------------------------------------------------- 01 source manifest
H = ["source_id", "path", "source_class", "alleged_provider_or_origin", "provider_evidence_basis", "bytes", "sha256", "matches_P0", "last_commit", "schema_and_units",
     "time_range", "coordinates", "raw_rows", "usable_rows", "missingness", "read_status"]
rows = []
prov = {"D01": ("Open-Meteo Historical Weather API (archive-api); underlying ERA5 / ECMWF IFS per docs", "Request parameters in scripts/collect_raw_v2.py; provider description in docs/canonical/data-provenance.md"),
        "D02": ("Open-Meteo Marine API, models=era5_ocean", "Request parameters in scripts/collect_raw_v2.py"),
        "D03": ("Open-Meteo Marine API, models=meteofrance_wave (MFWAM)", "Request parameters in scripts/collect_raw_v2.py")}
for did in ("D01", "D02", "D03"):
    i, s, c = R["identity"][did], R["schema"][did], R["coverage"][did]
    miss = "; ".join(f"{k}: {v['missing']} ({'/'.join(v['missing_tokens'])})" for k, v in s["fields"].items() if v["missing"]) or "none"
    cfg = "RESOLUTION" if did == "D03" else "PRIMARY"
    usable = R["join"][cfg]["usable_rows"] if did != "D01" else "n/a (joined per configuration)"
    rows.append([did, i["path"], "CANONICAL_RAW_INPUT", prov[did][0], "DOCUMENTED_ONLY: " + prov[did][1], i["bytes"], i["sha256"], i["match"], last_commit(i["path"]),
                 "; ".join(f"{k} [{v}]" for k, v in s["units"].items() if k != "time") + f"; tz metadata {s['metadata']['timezone']} offset {s['metadata']['utc_offset_seconds']}",
                 f"{c['first']} to {c['last']}", f"{s['metadata']['latitude']}, {s['metadata']['longitude']} (file header)", c["data_rows"], usable, miss, "READ"])
i, so = R["identity"]["D04"], R["solar"]
rows.append(["D04", i["path"], "CANONICAL_DERIVED_ARTEFACT", "scripts/solar/build_solar_artefacts.py (NOAA-style formulation, solar-v1 / solar-spec-v1)", "Generated in repository; USNO reference captured per build script lines 83-85",
             i["bytes"], i["sha256"], i["match"], last_commit(i["path"]), "date; sunrise_hours; sunset_hours; local strings; zenith_deg; flags; impl and spec versions",
             f"{so['first']} to {so['last']}", f"{so['distinct']['latitude'][0]}, {so['distinct']['longitude'][0]} (artefact columns; equals requested site)", so["rows"], so["rows"],
             f"duplicate dates {so['duplicate_dates']}; missing days {len(so['missing_calendar_days'])}", "READ"])
for p, cls, note in [("scripts/canonical_figures.py", "CANONICAL_CODE_READ_ONLY", "load() lines 109-129; components() 132-142; window line 150"),
                     ("scripts/canonical_gt.py", "CANONICAL_CODE_READ_ONLY", "not imported, not run"),
                     ("scripts/condition_comparison.py", "CANONICAL_CODE_READ_ONLY", "not run (writes register with --write-register)"),
                     ("scripts/sensitivity/threshold_sensitivity.py", "CANONICAL_CODE_READ_ONLY", "not run (writes /tmp/sens_out.txt)"),
                     ("scripts/collect_raw_v2.py", "ACQUISITION_CODE_READ_ONLY", "not run (network); request parameters lines ~108-150; LATITUDE/LONGITUDE lines 51-52"),
                     ("scripts/openmeteo_raw_download.py", "ACQUISITION_CODE_READ_ONLY", "not run (network); superseded land-cell route"),
                     ("scripts/solar/build_solar_artefacts.py", "ARTEFACT_BUILDER_READ_ONLY", "not run (writes data/solar/)"),
                     ("docs/canonical/data-provenance.md", "PROJECT_DOCUMENTATION", "valid-time semantics lines 30 and 44"),
                     ("research_audits/A18_1_step2_20261121/05_spatial_integrity.csv", "FROZEN_AUDIT_ARTEFACT", "compared"),
                     ("research_audits/A18_1_step2_20261121/06_missingness_join_reconciliation.csv", "FROZEN_AUDIT_ARTEFACT", "compared"),
                     ("research_audits/A18_1_step4_20261121/03_population_reconciliation.csv", "FROZEN_AUDIT_ARTEFACT", "compared"),
                     ("research_audits/A18_1_step4_20261121/04_state_occupancy.csv", "FROZEN_AUDIT_ARTEFACT", "source of IMPORTED_FROZEN_RESULT numerators"),
                     ("research_audits/A18_1_step4_20261121/pathA_condition_comparison.log", "FROZEN_RUN_LOG", "read for flags"),
                     ("research_audits/A18_1_step4_20261121/pathA_threshold_sensitivity.log", "FROZEN_RUN_LOG", "read for flags"),
                     ("journal1/evidence-review/p0_v0.2/checks/p0_small_checks_output.json", "P0_ARTEFACT", "compared; corroborates imported numerators"),
                     ("data/raw_weather.csv", "EXCLUSION_CONTROL", "superseded land cell; must not be joined"),
                     ("data/raw_marine.csv", "EXCLUSION_CONTROL", "superseded"),
                     ("data/raw_rainfall.csv", "EXCLUSION_CONTROL", "superseded land cell"),
                     ("data/raw_tide_marea.csv", "EXCLUSION_CONTROL", "tide series; not used by canonical figures")]:
    rows.append(["", p, cls, "", note, (ROOT / p).stat().st_size, sha(p), "", last_commit(p), "", "", "", "", "", "", "READ" if "EXCLUSION" not in cls else "HASHED_NOT_JOINED"])
w("01_SOURCE_MANIFEST.csv", H, rows)

# ---------------------------------------------------------------- 03 computed results (copied from the check's own rows)
cr = list(csv.DictReader(open(O / "p1_computed_rows.csv", encoding="utf-8")))
for cfg, v in PD["configs"].items():
    cr.append(dict(result_id=f"P1-04-{cfg}-pandas-agree", check="P1-04", config=cfg, quantity="pandas semantics agree with stdlib (joined, usable, window, dropped timestamps)",
                   value=v["agree"] and v["dropped_timestamps_identical"], formula="10b_PANDAS_SEMANTICS_CHECK.py", numerator="", denominator="", scope="complete case",
                   source="10_outputs/p1_pandas_semantics.json", evidence_tier="COMPUTED_FROM_DATA (P1 pandas replica, not canonical import)", expected=True,
                   expected_source="stdlib result", comparison="MATCH" if (v["agree"] and v["dropped_timestamps_identical"]) else "DIFFERS"))
w("03_COMPUTED_RESULTS.csv", list(cr[0].keys()), [list(r.values()) for r in cr])

# ---------------------------------------------------------------- 07 data lineage
J, Wn, D12 = R["join"], R["window"], R["dsc12"]
lin = [
    ["L-01", "PRIMARY", f"D01 {R['identity']['D01']['sha256'][:16]} + D02 {R['identity']['D02']['sha256'][:16]}", "skip 3 preamble lines; inner join on exact timestamp",
     J["PRIMARY"]["inner_join_rows"], "drop rows missing wave, wind or precip", J["PRIMARY"]["usable_rows"], "hour 5..9", Wn["PRIMARY"]["rows"],
     "A18.1 Step 4 03_population_reconciliation POP PRIMARY; 04_state_occupancy OCC-PRIMARY-departure_window; P0 CHK-05", "FND-01, FND-03, FND-04, FND-05, FND-35, FND-36", "CLM-01, CLM-02, CLM-04, CLM-05, CLM-06", "RQ2, RQ3"],
    ["L-02", "RESOLUTION", f"D01 {R['identity']['D01']['sha256'][:16]} + D03 {R['identity']['D03']['sha256'][:16]}", "skip 3 preamble lines; inner join on exact timestamp (D03 span only)",
     J["RESOLUTION"]["inner_join_rows"], f"drop rows missing wave, wind or precip ({J['RESOLUTION']['dropped_rows']} rows, wave NaN)", J["RESOLUTION"]["usable_rows"], "hour 5..9", Wn["RESOLUTION"]["rows"],
     "A18.1 Step 4 03_population_reconciliation POP RESOLUTION; 04_state_occupancy OCC-RESOLUTION-departure_window; P0 CHK-05", "FND-02, FND-03, FND-35, FND-36, FND-37, FND-38", "CLM-01, CLM-02, CLM-03", "RQ2, RQ3"],
    ["L-03", "RESOLUTION (DSC-12)", "as L-02", "as L-02", J["RESOLUTION"]["inner_join_rows"], "missing-wave rows retained (contract-conditioned illustration)",
     J["RESOLUTION"]["usable_rows"] + D12["RESOLUTION"]["missing_wave_joined_rows"], "hour 5..9", D12["RESOLUTION"]["retained_missing_row_window_denominator"],
     "08_MISSINGNESS_AND_DSC12.csv; numerator IMPORTED_FROZEN_RESULT from 04_state_occupancy", "FND-38", "none (illustration only)", "RQ1 (contract semantics), RQ2"],
    ["L-04", "both", f"D04 {R['identity']['D04']['sha256'][:16]}", "read by canonical_gt.py (not used in P1 populations)", "", "", "", "", "",
     "Consumed by g_t in canonical scripts; Pass 2 scope", "FND-22, FND-33", "CLM-05", "RQ1, RQ2"],
]
w("07_DATA_LINEAGE.csv", ["lineage_id", "config", "raw_sources_and_sha256_prefix", "join_rule", "joined_rows", "drop_rule", "rows_after_drop", "window_rule", "window_rows",
                         "frozen_artefacts_compared", "findings", "claims", "rq"], lin)

# ---------------------------------------------------------------- 08 missingness and DSC-12
m = []
for did, s in R["schema"].items():
    for f, v in s["fields"].items():
        for g in v["missing_groups"] or [None]:
            if g is None and v["missing"] == 0:
                m.append([did, f, 0, "", "", "", "none", "", ""]); break
            if g:
                m.append([did, f, v["missing"], g["start"], g["end"], g["hours"], "/".join(v["missing_tokens"]),
                          "dropped from joined population (complete case)" if f == "wave_height (m)" else
                          ("rows already dropped because wave height is missing" if g["start"] in R["missingness"].get("RESOLUTION", {}).get("dropped_timestamps", []) and did == "D03"
                           else "field not read by the classifier; row kept"),
                          "UNSAFE under the specified fail-safe contract (wave is a required input)" if f == "wave_height (m)" else "no effect (field unused)"])
r = D12["RESOLUTION"]
m.append(["DSC-12", "RESOLUTION window", "", "", "", "", "", "", ""])
m.append(["DSC-12", "complete-case window denominator (P1 computed)", r["complete_case_window_denominator"], "", "", "", "", "frozen canonical population", ""])
m.append(["DSC-12", "missing-wave rows inside 05:00-09:00 (P1 computed)", r["in_window"], r["in_window_timestamps"][0], r["in_window_timestamps"][-1], r["in_window"], "NaN", "", ""])
m.append(["DSC-12", "window denominator with those rows retained (P1 computed)", r["retained_missing_row_window_denominator"], "", "", "", "", "contract-conditioned illustration only", ""])
m.append(["DSC-12", "CAUTION numerator", r["caution_numerator"]["value"], "", "", "", "IMPORTED_FROZEN_RESULT", r["caution_numerator"]["from"], r["caution_numerator"]["corroborated_by"]])
m.append(["DSC-12", "complete-case percent (imported numerator / P1 denominator)", r["complete_case_pct"], "", "", "", "", "equals frozen canonical figure", ""])
m.append(["DSC-12", "contract-conditioned illustration percent", r["contract_conditioned_illustration_pct"], "", "", "", "", r["illustration_label"], "Not an observed deployment outcome; not a replacement for the frozen figure (D-016)"])
w("08_MISSINGNESS_AND_DSC12.csv", ["source_or_item", "field_or_quantity", "count_or_value", "group_start", "group_end", "group_hours", "token_or_label", "treatment", "contract_note"], m)
print("tables written:", len(rows), len(cr), len(lin), len(m))
