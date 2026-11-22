"""DSC-07 fact library (J1_DSC07_TASK_v0.2, D-023).
Reads ONLY saved artefacts and text files. It never imports or executes any A18.1 Python file,
the classifier or g_t, and it never opens a raw data file: current data hashes come from
logs/integrity_before.tsv. Python files are parsed as text (ast.parse; no execution).
Standard library only. Imported by dsc07_build.py, which is run with python3 -I -B from the repo root."""
import ast, csv, json, math, os, re, subprocess
from datetime import datetime

S2 = "research_audits/A18_1_step2_20261121/"
S3 = "research_audits/A18_1_step3_20261121/"
S4 = "research_audits/A18_1_step4_20261121/"
D7 = "journal1/evidence-review/dsc07/"
CAN4 = ("scripts/condition_comparison.py", "scripts/historical_replay.py", "scripts/canonical_gt.py", "scripts/sensitivity/threshold_sensitivity.py")

def rows(p): return list(csv.DictReader(open(p, newline="", encoding="utf-8")))
def text(p): return open(p, encoding="utf-8").read()
def line(p, n): return text(p).split("\n")[n - 1]
def hav(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * 6371.0088 * math.asin(math.sqrt(h))

def git(*a):
    env = dict(os.environ, GIT_OPTIONAL_LOCKS="0")
    return subprocess.run(["git", *a], capture_output=True, text=True, env=env).stdout.strip()

def masks_from_source(path):
    """Parse FULL/RESTRICTED/EMPTY and the A_AI dict literal from source text without executing it."""
    tree = ast.parse(text(path)); sets = {}; aai = None
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            name = node.targets[0].id; v = node.value
            if name in ("FULL", "RESTRICTED", "EMPTY") and isinstance(v, ast.Call):
                sets[name] = sorted(ast.literal_eval(v.args[0])) if v.args else []
            if name == "A_AI" and isinstance(v, ast.Dict):
                aai = {}
                for k, val in zip(v.keys, v.values):
                    aai[ast.literal_eval(k)] = [kk.id for kk in val.keys], [vv.id for vv in val.values]
    out = {}
    for cond, (states, names) in aai.items():
        out[cond] = dict(zip(states, [sets[n] for n in names]))
    return sets, out

def build():
    F = {}
    cur = {r["path"]: r["sha256"] for r in csv.DictReader(open(D7 + "logs/integrity_before.tsv", encoding="utf-8"), delimiter="\t")}
    F["cur"] = cur
    F["data_manifest_like"] = sorted(p for p in cur if p.startswith("data/") and re.search(r"manifest|request|checksum|provider", p, re.I))
    F["req"] = text("requirements-aai-2026.txt")
    # ---------------- Step 2
    inv = {r["source_path_or_uri"]: r for r in rows(S2 + "02_source_data_inventory.csv")}; F["s2.inv"] = inv
    F["s2.tmp"] = {r["source_path_or_uri"]: r for r in rows(S2 + "04_temporal_integrity.csv")}
    F["s2.spa"] = {r["source_path_or_uri"]: r for r in rows(S2 + "05_spatial_integrity.csv")}
    F["s2.rec"] = {r["item_id"]: r for r in rows(S2 + "06_missingness_join_reconciliation.csv")}
    F["s2.reg"] = {r["item_id"]: r for r in rows(S2 + "09_discrepancy_and_blocker_register.csv")}
    sch = rows(S2 + "03_schema_units_quality.csv"); F["s2.schema"] = sch
    bycol = {r["source_path_or_uri"]: r for r in sch}
    F["s2.schema.tide_date_nonnull"] = bycol["data/raw_tide_marea.csv::date"]["non_null"]
    F["s2.schema.mfwam_period_nulls"] = bycol["data/raw_marine_mfwam.csv::wave_period (s)"]["null_or_nan"]
    F["s2.schema.allnull"] = sum(1 for r in sch if r["dtype_observed"] == "empty/non-numeric" and r["null_or_nan"] not in ("", "0"))
    F["s2.status"] = json.loads(text(S2 + "audit_status.json")); F["s2.status.targets_n"] = len(F["s2.status"]["manuscript_targets"])
    F["s2.py.text"] = text(S2 + "audit_step2.py")
    def manifest(p):
        out = []
        for l in text(p).split("\n"):
            m = re.match(r"^([0-9a-f]{64})\s+\*?(\S+)", l.strip())
            if m:
                h, path = m.groups(); c = cur.get(path)
                if c is None and os.path.isfile(path) and not path.startswith("data/"):
                    import hashlib; c = hashlib.sha256(open(path, "rb").read()).hexdigest()
                out.append({"path": path, "listed": h, "current": c, "status": "MATCH" if h == c else ("NOT_FOUND" if c is None else "MISMATCH"), "line": l.strip()})
        return out
    F["man2"], F["man3"], F["man4"] = manifest(S2 + "08_manifest_sha256.txt"), manifest(S3 + "12_SHA256SUMS.txt"), manifest(S4 + "13_SHA256SUMS.txt")
    req = (5.98, 116.01); co = lambda p: (float(inv[p]["meta_latitude"]), float(inv[p]["meta_longitude"]))
    F["coords"] = {"wind": co("data/raw_weather_sea.csv"), "era5": co("data/raw_marine_era5_sea.csv"), "mfwam": co("data/raw_marine_mfwam.csv"), "land": co("data/raw_weather.csv")}
    c = F["coords"]
    for k in ("wind", "era5", "mfwam", "land"): F["d.req." + k] = round(hav(req, c[k]), 2)
    F["d.wind.era5"], F["d.wind.mfwam"], F["d.era5.mfwam"] = round(hav(c["wind"], c["era5"]), 2), round(hav(c["wind"], c["mfwam"]), 2), round(hav(c["era5"], c["mfwam"]), 2)
    F["d.raw"] = {k: hav(req, c[k]) for k in c}
    F["s2.spa.disp"] = {k: float(v["displacement_km"]) for k, v in F["s2.spa"].items() if v["displacement_km"]}
    # ---------------- Step 3
    fx = rows(S3 + "06_boundary_test_cases.csv"); F["s3.fx"] = fx; F["s3.fx.byid"] = {r["item_id"]: r for r in fx}; F["s3.fx.ids"] = [r["item_id"] for r in fx]
    kinds, passk, origk = {}, {}, {}
    for r in fx:
        k = r["test_kind"]; kinds[k] = kinds.get(k, 0) + 1
        passk[k] = passk.get(k, 0) + (r["result"] == "PASS"); origk[k] = origk.get(k, 0) + (r["original_result"] != "")
    F["s3.fx.kinds"], F["s3.fx.passkind"], F["s3.fx.origkind"] = kinds, passk, origk
    F["s3.fx.n"] = len(fx); F["s3.fx.pass"] = sum(r["result"] == "PASS" for r in fx)
    F["s3.fx.orig"] = sum(r["original_result"] != "" for r in fx); F["s3.fx.synthetic"] = sum(r["synthetic"].startswith("YES") for r in fx)
    F["s3.fx.wmo_codes"] = set(re.findall(r'"wmo": (\d+)', " ".join(r["inputs"] for r in fx if r["test_kind"] == "boundary/g_r-wmo")))
    scalar = [r for r in fx if r["test_kind"].startswith("boundary/") and r["test_kind"] not in ("boundary/window", "boundary/joint")]
    F["s3.fx.scalar_without_orig"] = sum(r["original_result"] == "" for r in scalar)
    F["s3.nopct"] = not any("pct" in h.lower() or "percent" in h.lower() for h in list(fx[0].keys()) + list(rows(S3 + "07_original_vs_reconstruction_parity.csv")[0].keys()))
    par = rows(S3 + "07_original_vs_reconstruction_parity.csv")
    F["s3.par.n"] = len(par); F["s3.par.match"] = sum(r["result"] == "MATCH" for r in par)
    F["s3.par.states"] = {s: sum(r["original_state"] == s for r in par) for s in ("SAFE", "CAUTION", "UNSAFE")}
    t0 = datetime(2020, 1, 1)
    A = [r for r in par if ((datetime.fromisoformat(r["timestamp"]) - t0).total_seconds() / 3600) % 1000 == 0]; B = [r for r in par if r not in A]
    F["s3.par.A"], F["s3.par.A.caution"], F["s3.par.B"] = len(A), sum(r["original_state"] == "CAUTION" for r in A), len(B)
    F["s3.par.B.states"] = {s: sum(r["original_state"] == s for r in B) for s in ("SAFE", "CAUTION", "UNSAFE")}
    F["s3.par.B.lastts"] = max(r["timestamp"] for r in B)
    F["s3.par.code"] = sorted(set(r["original_code"] for r in par)); F["s3.par.sources"] = sorted(set(r["source_path_or_uri"] for r in par))
    F["s3.par.maxwind"] = max(float(r["wind_kn"]) for r in par); F["s3.par.maxprecip"] = max(float(r["precip_mm"]) for r in par)
    F["s3.par.wmo"] = sorted(set(r["wmo_code"] for r in par), key=int)
    F["s3.rules"] = rows(S3 + "02_rule_source_traceability.csv"); F["s3.rules.n"] = len(F["s3.rules"]); F["s3.rules.ids"] = [r["item_id"] for r in F["s3.rules"]]
    asm = rows(S3 + "05_rule_assumptions_and_discrepancies.csv"); F["s3.asm"] = {r["item_id"]: r for r in asm}; F["s3.asm.ids"] = [r["item_id"] for r in asm]
    F["solar.2020-01-01.sunrise"] = "6.424059" if "6.424" in json.dumps(F["s3.asm"]["A-10"]) else None
    F["s3.summary"] = json.loads(text(S3 + "_test_summary.json")); F["s3.status"] = json.loads(text(S3 + "audit_status.json"))
    F["s3.tracked"] = len([l for l in git("ls-files", S3).split("\n") if l])
    # Table C sum as printed in R3 (lines 87-101)
    r3 = text(S3 + "10_A18_1_STEP3_REPORT.md").split("\n")
    F["s3.tableC.sum"] = sum(int(l.split("|")[2].strip()) for l in r3[86:101] if l.startswith("|"))
    # thresholds agree across three scripts (text)
    cc, hr, cf = text(CAN4[0]), text(CAN4[1]), text("scripts/canonical_figures.py")
    F["thr.agree"] = all("W_CAUTION, W_UNSAFE = 21.6, 27.0" in t and "R_CAUTION, R_UNSAFE = 10.0, 20.0" in t for t in (cc, hr, cf)) and \
        "LO, HI = 1.0, 1.25" in cc and '"small": (1.0, 1.25)' in cf and re.search(r'"small":\s*\(1\.0,\s*1\.25\)', hr) is not None
    sets, m = masks_from_source(CAN4[0])
    S = (0, 1, 2)
    F["mask.full"], F["mask.restricted"] = sets["FULL"], sets["RESTRICTED"]
    F["mask"] = {k: [len(m[k][s]) for s in ("SAFE", "CAUTION", "UNSAFE")] for k in m} if all(isinstance(x, str) for x in m["C0"]) else None
    F["mask.C1eqC3"] = m["C1"] == m["C3"]
    F["mask.C1C2.only_caution"] = m["C1"]["SAFE"] == m["C2"]["SAFE"] and m["C1"]["UNSAFE"] == m["C2"]["UNSAFE"] and m["C1"]["CAUTION"] != m["C2"]["CAUTION"]
    F["mask.C2subC1"] = all(set(m["C2"][s]) <= set(m["C1"][s]) for s in m["C2"])
    F["mask.within_full"] = all(set(m[k][s]) <= set(sets["FULL"]) for k in m for s in m[k])
    # ---------------- Step 4
    F["s4.pop"] = {r["config"]: r for r in rows(S4 + "03_population_reconciliation.csv")}
    F["s4.occ"] = {r["item_id"]: r for r in rows(S4 + "04_state_occupancy.csv")}
    F["s4.dec"] = {r["item_id"]: r for r in rows(S4 + "05_component_risk_decomposition.csv")}
    F["s4.pol"] = {r["item_id"]: r for r in rows(S4 + "06_policy_pairwise_divergence.csv")}
    recr = rows(S4 + "07_manuscript_numerical_reconciliation.csv"); F["s4.rec"] = {r["item_id"]: r for r in recr}; F["s4.rec.n"] = len(recr)
    F["s4.rec.concl"] = {}
    for r in recr: F["s4.rec.concl"][r["conclusion"]] = F["s4.rec.concl"].get(r["conclusion"], 0) + 1
    F["s4.rec.paths"] = {r["item_id"]: r["source_path_or_uri"] for r in recr}
    sens = rows(S4 + "08_sensitivity_and_secondary_results.csv"); F["s4.sens"] = {r["item_id"]: r for r in sens}; F["s4.sens.n"] = len(sens)
    cfg = [r for r in sens if r["n_CAUTION"] != ""]; F["s4.sens.cfgrows"] = len(cfg); F["s4.sens.summaryrows"] = len(sens) - len(cfg)
    F["s4.sens.unique"] = len(set((r["config"], r["W_C"], r["W_U"], r["R_C"], r["R_U"], r["O_C"], r["O_U"], r["denominator"]) for r in cfg))
    F["s4.sens.operators"] = sorted(set(r["operators"] for r in cfg))
    def env(lo, hi, waves):
        v = [float(F["s4.sens"]["SENS-%03d" % i]["delta_l2_pct"]) for i in range(lo, hi + 1) if (F["s4.sens"]["SENS-%03d" % i]["O_C"], F["s4.sens"]["SENS-%03d" % i]["O_U"]) in waves]
        return (min(v), max(v), len(v))
    F["env.P"] = env(19, 38, {("1.0", "1.25"), ("1.0", "1.9")}); F["env.R"] = env(59, 78, {("1.0", "1.25"), ("1.0", "1.9")})
    allw = {("1.0", "1.25"), ("1.0", "1.9"), ("1.4", "2.8"), ("1.5", "3.5")}
    F["grid.P"] = env(19, 38, allw); F["grid.R"] = env(59, 78, allw)
    ts = text("scripts/sensitivity/threshold_sensitivity.py")
    F["ts.variants.match"] = ("[5.0, 7.5, 10.0, 15.0, 19.9]" in ts and "[18.0, 20.0, 21.6, 22.0, 25.0]" in ts and
        "waves = [(1.0,1.25),(1.0,1.9),(1.4,2.8),(1.5,3.5)]" in ts and
        [F["s4.sens"]["SENS-%03d" % i]["R_C"] for i in range(2, 7)] == ["5.0", "7.5", "10.0", "15.0", "19.9"] and
        [(F["s4.sens"]["SENS-%03d" % i]["O_C"], F["s4.sens"]["SENS-%03d" % i]["O_U"]) for i in range(12, 18)] == [("0.75", "1.25"), ("1.0", "1.25"), ("1.25", "1.5"), ("1.0", "1.9"), ("1.4", "2.8"), ("1.5", "3.5")])
    p4 = rows(S4 + "09_original_vs_independent_parity.csv"); F["s4.par.n"] = len(p4)
    F["s4.par.match"] = sum(r["result"].startswith("MATCH") for r in p4)
    F["s4.par.pathA_2dp"] = sum(1 for r in p4 if re.fullmatch(r"\d+\.\d{2}", r["path_a_original"].replace(",", "")))
    F["s4.par.quantities"] = [r["quantity"] for r in p4]
    F["s4.reg"] = {r["item_id"]: r for r in rows(S4 + "10_discrepancy_blocker_register.csv")}
    F["s4.man"] = {r["item_id"]: r for r in rows(S4 + "02_source_and_run_manifest.csv")}
    F["s4.status.generated"] = json.loads(text(S4 + "audit_status.json")).get("generated", "")
    F["s4.logA"], F["s4.logS"] = text(S4 + "pathA_condition_comparison.log"), text(S4 + "pathA_threshold_sensitivity.log")
    ir = text(S4 + "independent_reproduce.py"); F["s4.ir.text"] = ir
    F["s4.ir.imports"] = sorted(set(x.strip() for l in re.findall(r"^(?:import|from)\s+(.+)$", ir, re.M) for x in l.split(" import ")[0].split(",")))
    F["git.6c8d783.ancestor"] = subprocess.run(["git", "merge-base", "--is-ancestor", "6c8d7835388fbb83678ec0712f41e8ff0f0e61eb", "HEAD"], env=dict(os.environ, GIT_OPTIONAL_LOCKS="0")).returncode == 0
    # ---------------- accepted P1 / P2 outputs
    F["p1"] = json.loads(text("journal1/evidence-review/p1/10_outputs/p1_results.json"))
    F["p2"] = json.loads(text("journal1/evidence-review/p2/outputs/p2_gt_slot_audit.json"))
    sl = lambda c, h: F["p2"]["configs"][c]["slots"][str(h)]
    F["p2.daylight_den.P"] = sum(sl("PRIMARY", h)["g_t_SAFE"] for h in range(5, 10))
    F["p2.daylight_den.R"] = sum(sl("RESOLUTION", h)["g_t_SAFE"] for h in range(5, 10))
    F["p2.gt_unsafe_win.P"] = sum(sl("PRIMARY", h)["g_t_UNSAFE"] for h in range(5, 10))
    F["p2.gt_unsafe_win.R"] = sum(sl("RESOLUTION", h)["g_t_UNSAFE"] for h in range(5, 10))
    F["p2.caution_05_06"] = {c: sl(c, 5)["final_S"]["CAUTION"] + sl(c, 6)["final_S"]["CAUTION"] for c in ("PRIMARY", "RESOLUTION")}
    F["p2.state.P"] = F["p2"]["configs"]["PRIMARY"]["window_state_counts"]; F["p2.state.R"] = F["p2"]["configs"]["RESOLUTION"]["window_state_counts"]
    F["p2.bind.P"] = F["p2"]["configs"]["PRIMARY"]["window_caution_binding"]; F["p2.bind.R"] = F["p2"]["configs"]["RESOLUTION"]["window_caution_binding"]
    F["txt"] = {k: text(k) for k in CAN4 + ("scripts/canonical_figures.py", "scripts/collect_raw_v2.py", "scripts/openmeteo_raw_download.py",
        "publications/active/aai-2026/drafts/aai-2026-independent-review-v8.md", S3 + "09_test_reconstruction.py", S3 + "08_reconstruction_reference.py")}
    F["line"] = line
    return F
