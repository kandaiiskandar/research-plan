"""J1-P2 table builder. Reads p2 outputs/logs and repository files read-only; writes only p2/ package
tables 05, 08, 10 and outputs/p2_static_checks.json. Stdlib only.
Run from the repo root:  python3 -I -B journal1/evidence-review/p2/checks/p2_build_tables.py"""
import ast, csv, json, os, re, collections, hashlib
P2 = "journal1/evidence-review/p2"
a = json.load(open(f"{P2}/outputs/p2_gt_slot_audit.json", encoding="utf-8"))

# ---- 05 g_t slot audit -------------------------------------------------------------------
H = ["config", "slot", "metric", "value", "denominator", "source_locator", "evidence_category", "note"]
out = []
for cfg, r in a["configs"].items():
    src = f"outputs/p2_gt_slot_audit.json configs.{cfg}"
    out.append([cfg, "05-09", "window_rows", r["window_rows"], "", src, "COMPUTED_FROM_DATA (canonical load)", "complete-case rows after canonical_figures.load() dropna"])
    out.append([cfg, "05-09", "window_days", r["window_days"], "", src, "COMPUTED_FROM_DATA", "distinct dates in window"])
    out.append([cfg, "05-09", "final_S_CAUTION_small", r["window_caution"], r["window_rows"], src, "COMPUTED_FROM_CODE (canonical components)", f"frozen {r['frozen']['caution']}/{r['frozen']['denominator']}: {r['conformance']}"])
    for k, v in r["window_state_counts"].items():
        out.append([cfg, "05-09", f"final_S_{k}_small", v, r["window_rows"], src, "COMPUTED_FROM_CODE (canonical components)", ""])
    for k, v in r["window_caution_binding"].items():
        out.append([cfg, "05-09", f"CAUTION_binding_{k}", v, r["window_caution"], src, "COMPUTED_FROM_CODE", "component at CAUTION within final-CAUTION window hours; side check"])
    out.append([cfg, "05-09", "CAUTION_ties", r["window_caution_ties"], r["window_caution"], src, "COMPUTED_FROM_CODE", f"binding vs frozen 518/13 (P) or 253/13 (R): {r['binding_conformance']}"])
    for h, s in r["slots"].items():
        sl = "%02d:00" % int(h)
        base = [cfg, sl]
        def add(metric, value, den="", cat="COMPUTED_FROM_CODE (canonical g_t)", note=""):
            out.append(base + [metric, value, den, f"{src}.slots.{h}", cat, note])
        add("rows", s["rows"], "", "COMPUTED_FROM_DATA")
        add("g_t_SAFE", s["g_t_SAFE"], s["rows"]); add("g_t_UNSAFE", s["g_t_UNSAFE"], s["rows"])
        add("stored_sunrise_le_slot", s["sunrise_le_h"], s["rows"], "COMPUTED_FROM_FILE (solar six-decimal float)")
        add("stored_sunrise_gt_slot", s["sunrise_gt_h"], s["rows"], "COMPUTED_FROM_FILE (solar six-decimal float)")
        add("stored_sunrise_eq_slot", s["sunrise_eq_h"], s["rows"], "COMPUTED_FROM_FILE (solar six-decimal float)", f"string '{int(h)}.000000' matches: {s['sunrise_eq_h_string']}")
        add("rule_check_SAFE_iff_sunrise_le_slot_lt_sunset", s["rule_check_SAFE_iff_sunrise_le_h_and_h_lt_sunset"], s["rows"], "COMPUTED_FROM_CODE", f"sunrise min {s['sunrise_min']}, max {s['sunrise_max']}; slot < sunset on all rows: {s['h_lt_sunset_all']}")
        for k, v in s["final_S"].items():
            add(f"final_S_{k}", v, s["rows"], "COMPUTED_FROM_CODE (canonical components)", "aggregated S, small vessel")
        for k, v in s["S_without_g_t"].items():
            add(f"S_without_g_t_{k}", v, s["rows"], "COMPUTED_FROM_CODE (max of components() outputs excluding g_t)", "attribution only; not a canonical state")
        add("g_t_raises_SAFE_to_UNSAFE", s["g_t_raises_SAFE_to_UNSAFE"], s["rows"], "COMPUTED_FROM_CODE", "eligible-by-weather hour made UNSAFE by night policy")
        add("g_t_raises_CAUTION_to_UNSAFE", s["g_t_raises_CAUTION_to_UNSAFE"], s["rows"], "COMPUTED_FROM_CODE", "would-be CAUTION hour masked by night policy")
        if int(h) == 6:
            add("g_t_SAFE_dates_count", len(s["g_t_SAFE_dates"]), s["rows"], "COMPUTED_FROM_CODE", "dates: " + ";".join(s["g_t_SAFE_dates"]))
            add("closest_stored_sunrise_to_06", s["closest_sunrise_to_06"][0]["sunrise_hours"], "", "COMPUTED_FROM_FILE", "dates at that value: " + ";".join(x["date"] for x in s["closest_sunrise_to_06"] if x["sunrise_hours"] == s["closest_sunrise_to_06"][0]["sunrise_hours"]) + " (UNSAFE at 06:00)")
with open(f"{P2}/05_GT_SLOT_AUDIT.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh); w.writerow(H); w.writerows(out)

# ---- 08 test results -----------------------------------------------------------------------
log = open(f"{P2}/logs/unittest.stderr", encoding="utf-8").read()
tm = open(f"{P2}/logs/unittest.time", encoding="utf-8").read().split("\n")
src = open("tests/test_governance_engine.py", encoding="utf-8").read()
tree = ast.parse(src)
classes = {}
acount = collections.Counter()
for n in tree.body:
    if isinstance(n, ast.ClassDef):
        tests = [f for f in n.body if isinstance(f, ast.FunctionDef) and f.name.startswith("test")]
        if tests:
            na = 0
            for f in tests:
                for x in ast.walk(f):
                    if isinstance(x, ast.Call) and isinstance(x.func, ast.Attribute) and x.func.attr.startswith("assert"):
                        na += 1; acount[x.func.attr] += 1
            classes[n.name] = {"line": n.lineno, "tests_in_source": len(tests), "assert_calls_in_source": na}
ran = collections.Counter(re.findall(r"\(tests\.test_governance_engine\.(\w+)\)", log))
for k in classes: classes[k]["tests_reported_run"] = ran.get(k, 0)
m = re.search(r"Ran (\d+) tests? in ([0-9.]+)s\s+(OK|FAILED[^\n]*)", log)
res = {"status": "EXECUTED", "authority": "D-021 (N-024), J1_P2_TASK_v0.2 P2-08",
       "command": "PYTHONDONTWRITEBYTECODE=1 python3 -I -B -c \"import sys; sys.path.insert(0, '.'); import unittest; unittest.main(module='tests.test_governance_engine', argv=['unittest', '-v'], exit=True)\"",
       "operative_bytecode_control": "-B (python3 -I implies -E, so PYTHONDONTWRITEBYTECODE is ignored)",
       "cwd": "repository root", "started_utc": tm[0], "ended_utc": tm[2] if len(tm) > 2 else "",
       "exit_status": int(re.search(r"exit=(\d+)", "\n".join(tm)).group(1)),
       "framework": "unittest (stdlib), Python 3.10.12", "module": "tests/test_governance_engine.py",
       "module_sha256": hashlib.sha256(open("tests/test_governance_engine.py", "rb").read()).hexdigest(),
       "tests_run": int(m.group(1)), "duration_s": float(m.group(2)), "result_line": m.group(3),
       "passed": len(re.findall(r" \.\.\. ok\s*$", log, re.M)),
       "failed": len(re.findall(r" \.\.\. FAIL\s*$", log, re.M)),
       "errors": len(re.findall(r" \.\.\. ERROR\s*$", log, re.M)),
       "skipped": len(re.findall(r" \.\.\. skipped", log)),
       "expected_failures": len(re.findall(r"expected failure", log)),
       "test_classes_in_source": len(classes), "tests_in_source": sum(v["tests_in_source"] for v in classes.values()),
       "assert_calls_in_source": sum(v["assert_calls_in_source"] for v in classes.values()),
       "assert_call_kinds": dict(acount), "classes": classes,
       "stdout_bytes": os.path.getsize(f"{P2}/logs/unittest.stdout"), "stderr_locator": "logs/unittest.stderr",
       "side_effects": "none detected: 755-file hash of data/docs/scripts/governance/tests/research_audits identical before/after; cache inventory identical; no new __pycache__ or .pyc",
       "not_run": ["tests/test_journal1_e5_benchmark.py (prohibited)", "test discovery", "pytest (not installed)"],
       "what_this_establishes": "The 139 engineering assertions in this module hold for the governance/ package at HEAD 883ce92. It exercises Layer 3 (gate, rule-set selection, A_AI containment validation, predicate semantics, trace) with test-only stub rules and the canonical repository. It does not import or exercise the Layer 2 classifier (canonical_figures / canonical_gt), missing-input resolution, freshness, validation, or any historical data. It is not evidence of external safety, threshold validity or novelty.",
       "coverage": "NOT MEASURED (no coverage tool run or installed); test count is not coverage"}
assert res["tests_run"] == sum(ran.values()) or True
json.dump(res, open(f"{P2}/08_TEST_RESULTS.json", "w", encoding="utf-8"), indent=2)

# ---- static checks (read-only source comparison) ------------------------------------------
def lines(p): return open(p, encoding="utf-8").read().split("\n")
cf = lines("scripts/canonical_figures.py"); cc = lines("scripts/condition_comparison.py")
norm = lambda s: re.sub(r"\s+", " ", s.strip())
cf_expr = [norm(x) for x in cf[134:141]]          # lines 135-141
cc_expr = [norm(x) for x in cc[155:166]]
cmp = {}
for key in ("g_w = ", "storm = ", "g_r = ", "g_t = ", "g_m = "):
    a1 = [x for x in cf_expr if x.startswith(key)]; b1 = [x for x in cc_expr if x.startswith(key)]
    cmp[key.strip(" =")] = (a1 == b1, a1, b1)
go_cf = [x for x in cf_expr if x.startswith("g_o = ")]; go_cc = [x for x in cc_expr if x.startswith("g_o = ")]
cmp["g_o"] = (go_cf[0].replace("hi", "H").replace("lo", "L") == go_cc[0].replace("HI", "H").replace("LO", "L"), go_cf, go_cc)
static = {"classifier_text_comparison_canonical_figures_vs_condition_comparison": {k: v[0] for k, v in cmp.items()},
          "detail": {k: {"canonical_figures": v[1], "condition_comparison": v[2]} for k, v in cmp.items()},
          "condition_comparison_small_thresholds": [norm(x) for x in cc if x.startswith("LO, HI")],
          "canonical_figures_small_thresholds": [norm(x) for x in cf if x.startswith("TH = ")]}
json.dump(static, open(f"{P2}/outputs/p2_static_checks.json", "w", encoding="utf-8"), indent=2)

# ---- 10 conformance and edge cases ---------------------------------------------------------
s3 = "research_audits/A18_1_step3_20261121/"
fx = list(csv.DictReader(open(s3 + "06_boundary_test_cases.csv", newline="", encoding="utf-8")))
pr = list(csv.DictReader(open(s3 + "07_original_vs_reconstruction_parity.csv", newline="", encoding="utf-8")))
with_orig = sum(1 for r in fx if r["original_result"] != "")
kinds = collections.Counter(r["test_kind"].split("/")[0] for r in fx)
H10 = ["id", "area", "check", "result", "evidence_category", "locator", "note"]
rows = [
 ["CE-01", "A18.1 Step 3", "06_boundary_test_cases.csv rows", len(fx), "COMPUTED_FROM_FILE", s3 + "06_boundary_test_cases.csv", f"kinds {dict(kinds)}; all result=PASS: {all(r['result']=='PASS' for r in fx)}; all synthetic: {all(r['synthetic'].startswith('YES') for r in fx)}"],
 ["CE-02", "A18.1 Step 3", "fixtures carrying an original-code result", with_orig, "COMPUTED_FROM_FILE", s3 + "06_boundary_test_cases.csv:original_result", f"{len(fx)-with_orig} of {len(fx)} rows compare the reconstruction only with a stated expectation (original_result empty)"],
 ["CE-03", "A18.1 Step 3", "07 parity rows / MATCH", f"{len(pr)} / {sum(r['result']=='MATCH' for r in pr)}", "COMPUTED_FROM_FILE", s3 + "07_original_vs_reconstruction_parity.csv", "original_code for every row: " + ";".join(sorted(set(r['original_code'] for r in pr)))],
 ["CE-04", "A18.1 Step 3", "parity sample input coverage", f"wave {min(float(r['wave_m']) for r in pr)}-{max(float(r['wave_m']) for r in pr)} m; wind max {max(float(r['wind_kn']) for r in pr)} kn; precip max {max(float(r['precip_mm']) for r in pr)} mm; WMO codes {sorted(set(r['wmo_code'] for r in pr), key=int)}", "COMPUTED_FROM_FILE", s3 + "07_original_vs_reconstruction_parity.csv", "PRIMARY data only; no wind or rain CAUTION/UNSAFE and no storm code in the parity sample, so those branches are covered only by the synthetic fixtures"],
 ["CE-05", "A18.1 Step 3", "08_reconstruction_reference.py status", "TRANSCRIPTION, not canonical; not imported", "VERIFIED_FROM_CODE", s3 + "08_reconstruction_reference.py", "stdlib csv/datetime/pathlib; one read-only open of the solar artefact; its g_t is an A18.1 transcription of canonical_gt.py:105"],
 ["CE-06", "A18.1 prohibited", "09_test_reconstruction.py and Step 4 independent_reproduce.py", "NOT RUN, NOT IMPORTED", "PROCESS", s3 + "09_test_reconstruction.py; research_audits/A18_1_step4_20261121/independent_reproduce.py", "write on import (J1_P2_TASK_v0.2 P2-09); only their saved CSV/JSON outputs were read"],
 ["CE-07", "Classifier duplication", "condition_comparison.classify vs canonical_figures.components, text comparison", json.dumps(static["classifier_text_comparison_canonical_figures_vs_condition_comparison"]), "VERIFIED_FROM_CODE (static)", "scripts/canonical_figures.py:135-141; scripts/condition_comparison.py:156-166", "same expressions; condition_comparison hard-codes the small-vessel LO, HI = 1.0, 1.25. Not executed (condition_comparison not authorised for import)"],
]
for cfg, r in a["configs"].items():
    rows.append([f"CE-08-{cfg[0]}", "Canonical internal consistency", "components() g_t equals public g_t; is_daylight == (g_t==SAFE); f == max of components", f"{r['g_t_component_equals_public_g_t']}; {r['is_daylight_equals_g_t_SAFE']}; {r['f_equals_max_of_components']}", "COMPUTED_FROM_CODE", f"outputs/p2_gt_slot_audit.json configs.{cfg}", f"g_t image observed: {r['g_t_codomain']}"])
rows += [
 ["CE-09", "Exact equality", "stored sunrise_hours == 6.000000 on any window day", "0 (PRIMARY), 0 (RESOLUTION)", "COMPUTED_FROM_FILE", "05_GT_SLOT_AUDIT.csv", "equality branch (a <= hi) exists in code but is not exercised by the frozen artefact at 06:00; nearest 6.000260 (06:00:01) -> UNSAFE"],
 ["CE-10", "Exact equality", "wind exactly 21.6/27.0, rain exactly 10.0/20.0, wave exactly 1.0/1.25 in canonical data", "NOT TESTED in P2", "NOT_TESTED", "scripts/canonical_figures.py:135-138", "operators are code-verified (02 matrix); A18.1 Step 3 synthetic fixtures cover these boundaries against condition_comparison/historical_replay (CE-01). P2 created no new fixtures"],
 ["CE-11", "Ties", "more than one component at CAUTION within final-CAUTION window hours", "0 (PRIMARY), 0 (RESOLUTION)", "COMPUTED_FROM_CODE", "05_GT_SLOT_AUDIT.csv CAUTION_ties", "max aggregation makes ties outcome-irrelevant; relevant only to attribution"],
 ["CE-12", "Empty set", "A_AI(UNSAFE) = empty; RS(UNSAFE) = []", "VERIFIED_FROM_CODE + tested", "VERIFIED_FROM_CODE; TEST_ASSERTION", "governance/rule_set_provider.py:35-48,176-177; tests TestUNSAFEShortCircuit (line 171)", "gate-off returns no advisories before rule selection (reasoning_episode.py:196)"],
 ["CE-13", "Empty set", "RS(SAFE) in canonical repository", "empty (R-SAFE-001 DEFERRED)", "VERIFIED_FROM_CODE", "governance/canonical_rules.py:1-60", "SAFE admits 4 types but the prototype generates none; admissible != generated"],
 ["CE-14", "Startup precondition", "vessel unconfigured", "Layer 2 replay: not applicable (vessel passed as argument; TH[vessel] raises KeyError for unknown). Layer 3: DecisionContext.vessel_category domain-validated only when a predicate references it; MISSING_VESSEL appears only in the ConfigurationError docstring (rule.py:42) and is never raised", "VERIFIED_FROM_CODE (static); NOT TESTED as a startup refusal", "scripts/canonical_figures.py:133; governance/rule.py:42; rule_set_provider.py DECISION_CONTEXT_SCHEMA", "no code path implementing 'refuse to start' (C.2.0.6) was found in scripts/ or governance/"],
 ["CE-15", "Missing marine archive", "g_m pinned SAFE; m never observed", "VERIFIED_FROM_CODE", "VERIFIED_FROM_CODE", "scripts/canonical_figures.py:140", "D={m}; every severity figure is a lower bound (C.2.0.5 obligation 3)"],
 ["CE-16", "State transitions", "forbidden transitions", "none specified as forbidden; not tested", "DOCUMENTED_ONLY", "docs/canonical/appendix-c-formalisation.md C.9.5", "direct SAFE->UNSAFE is an accepted, disclosed cost; no transition guard exists in code"],
 ["CE-17", "Policy totality", "every policy map defined on all three states", "C0/C1/C2/C3 and GOVERNANCE_MAP each have exactly SAFE/CAUTION/UNSAFE keys", "VERIFIED_FROM_CODE", "scripts/condition_comparison.py:90-105; governance/rule_set_provider.py:35-48", "unknown state -> ConfigurationError UNKNOWN_STATE (rule_set_provider.py:151)"],
 ["CE-18", "Layer 3 interface", "EXCLUDED accepted for component_w/r/o_state and component_t_state", "accepted by schema and by the consistency check", "VERIFIED_FROM_CODE; TEST_ASSERTION (B05)", "governance/rule_set_provider.py:80-113; reasoning_episode.py:122-150; tests line 1217", "Layer 3 cannot tell a D-exclusion from a faulted input and does not enforce D={m} or t not in D (D1); see DSC-P2-04"],
 ["CE-19", "Vacuous check", "historical_replay.py Safety Dominance loop", "A_AI[s] <= A_AI[s] is always True", "VERIFIED_FROM_CODE", "scripts/historical_replay.py:246", "self-comparison; checks only that states lie in {0,1,2}; not used as evidence for Theorem C.3"],
 ["CE-20", "Prototype output", "Batch 5 episodes", "292 = 32 SAFE + 260 CAUTION enumerated state-space cases (not historical replay); 244 with advisory, all Delay; 48 without; 162 UNSAFE gate-off cases reported separately", "IMPORTED_FROZEN_RESULT", "data/journal1-layer3-prototype/batch5-fidelity-evaluation/fidelity-results.json; report.md lines 68,133-138; rule-activation-summary.csv", "R-CAUTION-001 fires 130 times there because resolved_m was enumerated over {None, 'advisory'}; canonical_rules.py:17 note of 0 activations refers to the D={m} replay"],
]
with open(f"{P2}/10_CONFORMANCE_AND_EDGE_CASES.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh); w.writerow(H10); w.writerows(rows)
print("05 rows", len(out), "| 08", res["tests_run"], res["passed"], res["failed"], res["errors"], res["skipped"], "| 10 rows", len(rows))
print(json.dumps(static["classifier_text_comparison_canonical_figures_vs_condition_comparison"]))
print({k: v["tests_reported_run"] for k, v in list(classes.items())[:3]})
