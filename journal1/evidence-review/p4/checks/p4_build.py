"""J1-P4 package builder (new script, D-027). Stdlib only; imports no repository code.
Reads outputs/p4_facts.json, outputs/p4_new_checks.csv, logs/integrity_before.tsv, logs/git_blobs.tsv, and (read-only)
P0 v0.2 registers, P3 09/12/arithmetic checks, P2 11 and DSC-07 06. Writes deliverables 00-14 under journal1/evidence-review/p4/.
Usage (repository root): python3 -I -B journal1/evidence-review/p4/checks/p4_build.py
"""
import csv, json, os

P4 = os.path.join("journal1", "evidence-review", "p4")
P0 = "journal1/evidence-review/p0_v0.2"
P3 = "journal1/evidence-review/p3"
S4 = "research_audits/A18_1_step4_20261121"


def rc(p):
    return list(csv.DictReader(open(p, encoding="utf-8", newline="")))


F = json.load(open(os.path.join(P4, "outputs", "p4_facts.json"), encoding="utf-8"))
NEWC = {r["check_id"]: r for r in rc(os.path.join(P4, "outputs", "p4_new_checks.csv"))}
FND = {r["finding_id"]: r for r in rc(f"{P0}/04_Findings_Register.csv")}
CLM = {r["claim_id"]: r for r in rc(f"{P0}/06_Claims_Register.csv")}
P3CH = {r["check_id"]: r for r in rc(f"{P3}/outputs/p3_arithmetic_checks.csv")}
P3EC = {r["id"]: r for r in rc(f"{P3}/09_EVIDENCE_CHAIN_FOR_CLAIMS.csv")}
P3D = rc(f"{P3}/12_DISCREPANCIES.csv")
P2D = {r["id"]: r for r in rc("journal1/evidence-review/p2/11_DISCREPANCIES.csv")}
D7 = {r["discrepancy_id"]: r for r in rc("journal1/evidence-review/dsc07/06_DISCREPANCIES.csv")}
HASH = {r["path"]: r for r in csv.DictReader(open(os.path.join(P4, "logs", "integrity_before.tsv"), encoding="utf-8"), delimiter="\t")}
BLOB = {}
for line in open(os.path.join(P4, "logs", "git_blobs.tsv"), encoding="utf-8"):
    meta, path = line.rstrip("\n").split("\t", 1)
    BLOB[path] = meta.split()[1]
assert len(FND) == 38 and len(CLM) == 13 and len(P3D) == 17 and len(P3CH) == 93


def p3ids(*prefixes):
    return ";".join(k for k in P3CH if any(k.startswith(p) for p in prefixes))


def hs(p):
    return HASH.get(p, {}).get("sha256", "NOT_IN_SCOPE")


def wcsv(name, header, rows):
    with open(os.path.join(P4, name), "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(header)
        w.writerows(rows)


def wtxt(name, text):
    open(os.path.join(P4, name), "w", encoding="utf-8").write(text.strip() + "\n")


VER, QUA, IDO, NEG, IMP, NV, WH, NS, UND = ("VERIFIED_WITHIN_SAVED_SCOPE", "QUALIFY", "IDENTITY_ONLY", "NEGATIVE_SUPPORTED", "IMPORTED_ONLY",
                                         "NOT_VERIFIED", "WITHHOLD", "NOT_SUPPORTED", "UNDETERMINABLE")
VERDICTS = [VER, QUA, IDO, NEG, IMP, NV, WH, NS, UND]
O4, O5, O6, O8 = f"{S4}/04_state_occupancy.csv", f"{S4}/05_component_risk_decomposition.csv", f"{S4}/06_policy_pairwise_divergence.csv", f"{S4}/08_sensitivity_and_secondary_results.csv"
CF, GT, AC, LK = "scripts/canonical_figures.py", "scripts/canonical_gt.py", "docs/canonical/appendix-c-formalisation.md", "docs/analysis/final-research-chain-lock.md"
P0J = f"{P0}/checks/p0_small_checks_output.json"
B5 = "data/journal1-layer3-prototype/batch5-fidelity-evaluation/rule-activation-summary.csv"

# fnd: (result_type, verdict, tier, secondary, bounded statement, strongest source path, row/locator, contrary/limiting, dependence, p3 check prefixes, p4 checks, discrepancies)
R = {
 "FND-01": ("POSITIVE_DESCRIPTIVE", VER, "T-S4 + T-P2 + T-P1 (denominator) + P3-ARITH", "",
   "Within complete-case 05:00-09:00 hours for small vessels (PRIMARY, 2020-2024), final S = CAUTION in 531 of 9,135 eligible hours (5.8128%). By construction this equals the C1-vs-C2 mask divergence (P3D-09); it is not an observed recommendation, interception or outcome.",
   O4, "OCC-PRIMARY-departure_window; 06 POL-PRIMARY-C1C2", "P3D-09 (vocabulary invariance); FND-35/36; FND-17", "numerator: original code (Path A), Step 3 transcription (Path B), P2 canonical conformance; denominator: P1 independent", ("A01-PRIMARY", "A03-PRIMARY-C1C2"), "", "P3D-08; P3D-09; DSC07-02"),
 "FND-02": ("POSITIVE_DESCRIPTIVE", VER, "T-S4 + T-P2 + T-P1 (denominator) + P3-ARITH", "",
   "Within complete-case window hours (RESOLUTION, 2021-10-01T11:00 to 2024-12-31), final S = CAUTION in 266 of 5,935 hours (4.4819%). Eleven null-wave rows (five in the window) were dropped, not resolved to UNSAFE; the 266/5,940 = 4.4781% figure is a counterfactual illustration only.",
   O4, "OCC-RESOLUTION-departure_window", "FND-38; DSC-P2-01", "as FND-01", ("A01-RESOLUTION", "A03-RESOLUTION-C1C2", "A13"), "", "P3D-08; DSC-P2-01"),
 "FND-03": ("POSITIVE_DESCRIPTIVE", VER, "T-S4 + T-P2 + P3-ARITH + NEW_P4_ARITH", "",
   "Window state counts SAFE/CAUTION/UNSAFE are 4,687 / 531 / 3,917 (51.3082 / 5.8128 / 42.8790%) PRIMARY and 3,231 / 266 / 2,438 (54.4398 / 4.4819 / 41.0783%) RESOLUTION. Most window UNSAFE hours carry g_t = UNSAFE (3,599 / 2,341).",
   O4, "OCC-*-departure_window", "", "as FND-01", ("A01-",), "N01-PRIMARY;N01-RESOLUTION", "P3D-08"),
 "FND-04": ("STRUCTURAL_IDENTITY", IDO, "IDENTITY_BY_CONSTRUCTION + P3-ARITH", "DEGENERACY/IDENTITY",
   "Delta_L2 = n_CAUTION / N is an identity of the mask table. It holds for every strict subset of FULL at CAUTION (15 of 16 subsets, including EMPTY), so it cannot evaluate, justify or distinguish {Go, Delay}.",
   "scripts/condition_comparison.py", "lines 81-105 (text); 06 POL-*-C1C2", "P3D-09", "mask text + saved counts", ("A02-", "A03-", "A04-"), "", "P3D-09"),
 "FND-05": ("STRUCTURAL_IDENTITY", IDO, "IDENTITY_BY_CONSTRUCTION + NEW_P4_ARITH", "DEGENERACY/IDENTITY",
   "C0-vs-C1 divergence equals UNSAFE occupancy (42.8790% / 41.0783%) and C0-vs-C2 equals CAUTION + UNSAFE occupancy (48.6918% / 45.5602%). These are mask identities, not measured comparative effects.",
   O6, "POL-*-C0C1, POL-*-C0C2", "P3D-09", "mask text + saved counts", ("A03-",), "N02-PRIMARY-C0C1;N02-PRIMARY-C0C2;N02-RESOLUTION-C0C1;N02-RESOLUTION-C0C2", "P3D-09"),
 "FND-06": ("POSITIVE_DESCRIPTIVE", VER, "T-S4 + P3-ARITH", "",
   "Across the 10 sourced small-vessel cells (R_C in {5.0, 7.5, 10.0, 15.0, 19.9} mm/hr x wave pairs (1.0, 1.25) and (1.0, 1.9) m), window CAUTION share ranges 5.6705-9.5567% (518-873 / 9,135) and 4.2628-6.6386% (253-394 / 5,935). This is a deterministic range from saved rows of one Path A invocation, not a confidence interval.",
   O8, "SENS-019..038; SENS-059..078", "D-008; FND-17", "original script output (Path A) + Path B", ("A08-", "A09-"), "", "P3D-03"),
 "FND-07": ("POSITIVE_DESCRIPTIVE", QUA, "T-S4 + NEW_P4_ARITH", "low authority",
   "The full 20-cell grid spans 1.1056-9.5567% (101-873) and 0.1516-6.6386% (9-394), but it mixes vessel bands including the ungrounded medium 2.8 m boundary. It is not a sourced small-vessel robustness range.",
   O8, "SENS-019..038; 059..078 (all cells); summaries SENS-040/080", "N-018; FND-32", "original script output", ("A09-",), "N04-PRIMARY;N04-RESOLUTION", "N-018"),
 "FND-08": ("POSITIVE_DESCRIPTIVE", VER, "T-S4 + P3-ARITH", "",
   "At wave pair (0.75, 1.25) m the window CAUTION share is 14.7455% / 14.1870%; at (1.25, 1.5) m it is 2.5397% / 1.6681%. The second pair also moves the UNSAFE onset.",
   O8, "SENS-012/014; SENS-052/054", "", "original script output", ("A17-PRIMARY-wavepairs", "A17-RESOLUTION-wavepairs"), "", "P3D-07"),
 "FND-09": ("POSITIVE_DESCRIPTIVE", QUA, "(i) T-S4 + P3-ARITH; (ii) IMPORTED_P0_AGENT_CHECK", "two definitions (D-008)",
   "Two sweep-specific gradients, neither universal: (i) paired-endpoint secant -1.221 / -1.252 pp per 0.05 m of O_C (Step 4 SENS-012/014/052/054; both boundaries move); (ii) fixed-upper sweep O_C 0.80-1.25 with O_U = 1.25, -1.422 / -1.378 pp (P0 agent check endpoints only; at O_C = O_U the CAUTION band is degenerate).",
   O8, "SENS-012/014/052/054; p0_small_checks_output.json O_C_endpoints_pct", "D-008", "(i) original script; (ii) P0 agent check", ("A10-",), "", "P3D-07"),
 "FND-10": ("NEGATIVE_DATA_SPECIFIC", NEG, "T-S4 + P3-ARITH", "DATA-SPECIFIC ZERO (near-null)",
   "Moving R_C from 5.0 to 19.9 mm/hr changes window CAUTION share by 0.4817 pp (562 vs 518) and 0.7751 pp (299 vs 253) in this record.",
   O8, "SENS-002..006; SENS-042..046", "", "original script output", ("A17-PRIMARY-rain", "A17-RESOLUTION-rain"), "", ""),
 "FND-11": ("NEGATIVE_DATA_SPECIFIC", NEG, "T-S4 + P3-ARITH", "DATA-SPECIFIC ZERO",
   "Moving W_C from 18 to 25 kn leaves window CAUTION at 531 / 266 in this record. This is a data-specific null on this state occupancy, not evidence that wind is irrelevant to vessel risk. The lock (line 113) calls it a 'structural zero', which conflates it with g_m's exclusion (DSC-03).",
   O8, "SENS-007..011; SENS-047..051", "FND-20 (g_w enters window CAUTION once)", "original script output", ("A17-PRIMARY-wind", "A17-RESOLUTION-wind"), "T32", "DSC-03; P4D-02"),
 "FND-12": ("POSITIVE_DESCRIPTIVE", QUA, "IMPORTED_FROZEN_RESULT (383) + P3-ARITH", "IMPORTED part",
   "Over the common 5,935 hours, PRIMARY wave product 383 (6.4532%; IMPORTED_FROZEN_RESULT from Path B; Path A printed 6.45%) vs RESOLUTION 266 (4.4819%): +1.9713 pp, then full-record PRIMARY -0.6404 pp; net 1.3309 pp. These are sequential, order-dependent and confounded contrasts (wave product, grid, record length, co-location 7.20 vs 2.73 km); not a causal or resolution-only effect.",
   O8, "SENS-081/082; Step 2 D-12", "DSC07-17", "Path B (Step 3 transcription) for 383", ("A12-",), "R05", "DSC07-17; P3D-08"),
 "FND-13": ("NEGATIVE_DATA_SPECIFIC", QUA, "T-S4 + P3-ARITH", "medium boundary ungrounded",
   "Medium (10-25 GRT) 179 / 9,135 (1.9595%) and big 115 / 9,135 (1.2589%) PRIMARY; 39 (0.6571%) and 22 (0.3707%) RESOLUTION. The intermediate state approaches vacuity for larger vessels. The medium figure depends on a 2.8 m UNSAFE boundary with no recorded derivation (N-018).",
   O8, "SENS-016/017/056/057", "FND-32", "original script output", ("A11-",), "", "N-018"),
 "FND-14": ("LIMITATION", VER, "T-S4 + T-P2 + P3-ARITH", "",
   "Restricting the denominator to window hours with g_t = SAFE (5,536 = 0 + 55 + 3 x 1,827; 3,594 = 0 + 33 + 3 x 1,187, from P2 per-slot counts) gives 9.5918% / 7.4012%. The headline is conditional on the researcher-defined night => UNSAFE policy.",
   O8, "SENS-018/058; p2/outputs/p2_gt_slot_audit.json slots", "FND-33", "P2 conformance slot counts", ("A07-",), "", ""),
 "FND-15": ("SIMULATED", WH, "SYNTHETIC_OR_SIMULATED + P3-ARITH + NEW_P4_ARITH", "WITHHELD (D-009)",
   "A frozen simulated heuristic (B2) yields 227 / 9,135 (2.4849%) proposals admitted by C1 and excluded by C2. The level is heuristic-specific and the estimand differs from Delta_L2. Withheld pending D-009.",
   "research_audits/A18_2_CFB_v0_1_20261121/05_exclusion_and_incremental_binding.csv", "policy=C2, excluded, valid, CAUTION, advisor B2", "D-009", "saved experiment output", ("A16-",), "N05", "D-009"),
 "FND-16": ("LIMITATION", NEG, "T-S4 (register) + IDENTITY_BY_CONSTRUCTION", "UNMEASURED EFFECT",
   "The replay contains no proposal generator, so no recommendation was withheld from anyone; C0-C3 results are output masks over a fixed candidate space.",
   f"{S4}/10_discrepancy_blocker_register.csv", "B-05", "", "register + mask text", ("A02-",), "R01", "DSC07-18"),
 "FND-17": ("LIMITATION", QUA, "T-S4 (register) + T-DOC", "NOT_VERIFIED sub-element (event counts)",
   "Window hours are serially correlated (Step 4 B-08), so no interval or significance test is valid on hourly N. The '201 days' and '85-123 independent events' counts appear only in P0/P3 documents and in no saved computation (NOT_VERIFIED).",
   f"{S4}/10_discrepancy_blocker_register.csv", "B-08", "", "register text", (), "R02", "P3D-11; P4D-03"),
 "FND-18": ("POSITIVE_DESCRIPTIVE", VER, "T-S4 + T-P2 + P3-ARITH + NEW_P4_ARITH", "negative for g_w, g_t, g_m",
   "In window CAUTION hours g_o binds 518 / 531 (97.55%) and g_r 13 / 531 (2.45%) PRIMARY; 253 / 266 (95.11%) and 13 / 266 (4.89%) RESOLUTION; no ties; g_w, g_t and g_m bind none. Site- and record-specific.",
   O5, "DEC-*", "", "original code + P2 conformance", ("A05-",), "N03-PRIMARY;N03-RESOLUTION", "P3D-08; P3D-13"),
 "FND-19": ("POSITIVE_DESCRIPTIVE", IMP, "IMPORTED_P0_AGENT_CHECK", "numerator not saved",
   "P0 agent check only: g_o equals the final state in 98.71% / 97.66% of all-daylight CAUTION hours (2,091 / 1,110, equal to Step 4 all-hours CAUTION). The numerator was not saved, and P1, P2, DSC-07 and P3 did not verify it.",
   P0J, "PRIMARY/RESOLUTION.daylight_caution_*", "different denominator from FND-18", "P0 agent run importing canonical_gt", ("A06-",), "", "P3D-01"),
 "FND-20": ("NEGATIVE_DATA_SPECIFIC", QUA, "T-S4 + T-P2 (window); IMPORTED_P0_AGENT_CHECK (all hours)", "DATA-SPECIFIC ZERO (binding)",
   "Window: g_w enters CAUTION in 1 PRIMARY hour (already UNSAFE through another component) and 0 RESOLUTION hours, and binds none. All hours: 2 / 1 activations and 0 sole-maximum, from the P0 agent check only; the RESOLUTION count is not in any controlling document (DSC-11).",
   O5, "DEC-*-g_w; p0_small_checks_output.json g_w_*", "", "window: original code; all hours: P0 agent", ("A05-PRIMARY-g_w", "A05-RESOLUTION-g_w"), "", "P3D-02; DSC-11; P4D-01"),
 "FND-21": ("NEGATIVE_STRUCTURAL", NEG, "T-P2 (code text) + text locator", "STRUCTURAL ZERO",
   "g_m is a constant SAFE (canonical_figures.py:140) because no marine-warning archive exists (D = {m}); every classified state is a lower bound on severity. This is not observed absence of warnings.",
   CF, "line 140", "", "code text", (), "T05", ""),
 "FND-22": ("NEGATIVE_STRUCTURAL", VER, "T-S4 + T-P2 + P3-ARITH + text locator", "STRUCTURAL ZERO (CAUTION)",
   "g_t has image {SAFE, UNSAFE} (canonical_gt.py:97, 105) and is UNSAFE in 3,599 / 2,341 window hours. Night => UNSAFE is a researcher-defined policy, not a maritime safety fact.",
   O5, "DEC-*-g_t", "", "original code + P2 slots", ("A17-PRIMARY-gt-unsafe", "A17-RESOLUTION-gt-unsafe"), "T08;T09", ""),
 "FND-23": ("POSITIVE_DESCRIPTIVE", VER, "T-S4 + P3-ARITH", "",
   "Activation differs from binding. PRIMARY: g_o enters CAUTION in 877 window hours and binds 518 (359 masked by UNSAFE); g_r enters 15 and binds 13 (2 masked). RESOLUTION, not registered in P0: g_o 436 / 253 (183 masked); g_r 14 / 13 (1 masked).",
   O5, "DEC-*-g_o, DEC-*-g_r", "", "original code", ("A05-",), "", "P4D-04"),
 "FND-24": ("FORMAL_CONFORMANCE", QUA, "T-DSC07 (Step 3 audit artefact)", "",
   "Step 3 saved summary: 62 fixtures (35 compared with original code, 27 expectation-only) and 164 limited PRIMARY parity rows, with 0 failures and 0 mismatches. This is not an exhaustive conformance proof.",
   "research_audits/A18_1_step3_20261121/_test_summary.json", "fixtures_total / parity_samples; DSC07-01", "DSC07-01; DSC-P2-06", "Step 3 run (not re-run)", (), "R10", "DSC07-01"),
 "FND-25": ("STRUCTURAL_IDENTITY", IDO, "IDENTITY_BY_CONSTRUCTION + P3-ARITH", "DEGENERACY/IDENTITY",
   "C1 and C3 masks are identical (condition_comparison.py lines 93 and 99), so their 0 / 9,135 and 0 / 5,935 divergence is a structural identity. C3 is a simplified port, not a replication of Flehmig et al., and not a baseline result.",
   "scripts/condition_comparison.py", "lines 93, 99 (text); 06 POL-*-C1C3", "P3D-09", "mask text", ("A02-mask-C3", "A03-PRIMARY-C1C3", "A03-RESOLUTION-C1C3"), "", "P3D-09"),
 "FND-26": ("FORMAL_PROPERTY", QUA, "T-FORMAL + T-P2 + text locator", "NOT IMPLEMENTED part",
   "Appendix C states ideal totality (Theorem C.1, line 677), operational totality (C.1b, line 709) and the fail-safe corollary (C.1b.1, line 733). The implementation takes max-severity over complete-case rows (canonical_figures.py:141) and drops rows with missing wave, wind or precipitation (line 127) instead of resolving them to UNSAFE. Operational totality and the w/r/o fail-safe are NOT IMPLEMENTED (DSC-P2-01).",
   AC, "lines 677, 709, 733; canonical_figures.py:127, 141", "DSC-P2-01..03", "formal text + code text", (), "T01;T06;T11;T12;T13", "DSC-P2-01; DSC-P2-02; DSC-P2-03; P3D-10"),
 "FND-27": ("FORMAL_PROPERTY", IDO, "T-FORMAL + IDENTITY_BY_CONSTRUCTION", "",
   "A_AI(UNSAFE) is a strict subset of A_AI(CAUTION), which is a strict subset of A_AI(SAFE) (Theorem C.2 and Corollary C.2, lines 844 and 876). This holds by definition of the masks (FULL / {Go, Delay} / EMPTY).",
   AC, "lines 844, 876", "", "formal text + mask text", ("A02-sets",), "T14;T15", ""),
 "FND-28": ("FORMAL_PROPERTY", QUA, "T-FORMAL + T-P2 (tests) + SYNTHETIC_OR_SIMULATED", "",
   "Theorem C.3 (line 908) holds for a caller-supplied S under assumptions A1-A4. The Layer 3 tests (139/139, engine/rule only) and Batch 5 (0 violations over 292 synthetic episodes) are consistent with it. The classifier is not integrated with Layer 3 (DSC-P2-04), and historical_replay.py:246 compares A_AI[s] with itself, which is vacuous.",
   AC, "line 908; historical_replay.py:246", "DSC-P2-04; DSC-P2-09", "formal text + saved test record", ("A15-tests", "A14-"), "T10;T16;R07", "DSC-P2-04; P3D-10; P3D-17"),
 "FND-29": ("SOURCE_OR_DESIGNER", WH, "SOURCE_OR_DESIGNER_CHOICE + T-DOC", "WITHHELD (N-017)",
   "The specification separates sourced boundaries from researcher-defined choices, but the lock's counts are inconsistent: line 203 says 'Four boundaries sourced' while naming more, and states 'three load-bearing choices'. Withheld with CLM-08 pending N-017.",
   LK, "line 203 (section Q)", "DSC-04", "documentary", (), "T24;T25", "N-017"),
 "FND-30": ("FORMAL_CONFORMANCE", VER, "T-P2 (code text) + text locator", "",
   "Wave uses an inclusive onset (wave >= lo, canonical_figures.py:138); wind and rain use strict onsets (> W_CAUTION, > R_CAUTION, lines 135 and 137); UNSAFE is strict for all three.",
   CF, "lines 135-138", "", "code text", (), "T02;T03;T04", ""),
 "FND-31": ("LIMITATION", VER, "SOURCE_OR_DESIGNER_CHOICE + text locator", "linked to withheld CLM-08",
   "The 1.0 m small-vessel onset is sourced from vessels of 10 m LOA or less (appendix-c line 607) and applied to the <10 GRT tonnage class (Step 3 A-03). These are not certified marine safety thresholds.",
   AC, "line 607; Step 3 A-03", "", "documentary", (), "T17;T18;R06", "N-017"),
 "FND-32": ("NEGATIVE_MISSING_SOURCE", NEG, "T-DOC + text locator", "MISSING SOURCE",
   "Appendix-c line 611 labels the medium-vessel boundary as interpolated, and no interpolation rule is recorded there (search limited to that location). The 2.8 m UNSAFE boundary remains ungrounded (N-018).",
   AC, "line 611", "", "documentary", (), "T19;T20", "N-018"),
 "FND-33": ("LIMITATION", VER, "T-P2 + text locator", "",
   "g_t compares the integer hour (canonical_gt.py:92-94) with fractional sunrise and sunset (line 105), so each hourly bucket is judged at its start instant. 05:00 is never daylight; at 06:00 only 55 / 1,827 (PRIMARY) and 33 / 1,187 (RESOLUTION) hours are daylight.",
   GT, "lines 92-94, 105; p2 slot audit", "", "code text + P2 slots", ("A07-PRIMARY-slot6", "A07-RESOLUTION-slot6"), "T07;T08;R08", ""),
 "FND-34": ("SIMULATED", QUA, "SYNTHETIC_OR_SIMULATED + P3-ARITH", "DEGENERACY (synthetic)",
   "Batch 5 is 292 enumerated synthetic episodes: 244 produce advisories, all Delay (454 records), and 48 produce none. R-SAFE-001 (Go) is DEFERRED, and DepartureTime and Duration are unreachable from current inputs. These are not real episodes.",
   B5, "all rows; fidelity-results.json F1/F2", "DSC-P2-07", "saved prototype output", ("A14-",), "R11", "DSC-P2-07"),
 "FND-35": ("LIMITATION", VER, "T-S4 (Step 2 register) + T-P1", "MISSING SOURCE (issued forecasts)",
   "Decision-time availability is unknown for every record: all inputs are retrospective reanalysis, not issued forecasts (Step 2 D-08).",
   "research_audits/A18_1_step2_20261121/09_discrepancy_and_blocker_register.csv", "D-08", "", "register text", (), "R04", ""),
 "FND-36": ("LIMITATION", VER, "T-S4 (Step 2 register) + T-P1", "MISSING SOURCE (provider authentication)",
   "Provider identity of each raw file is documented but not independently verified; local hashes prove byte integrity only (Step 2 D-07; D-018).",
   "research_audits/A18_1_step2_20261121/09_discrepancy_and_blocker_register.csv", "D-07", "", "register text", (), "R03", ""),
 "FND-37": ("POSITIVE_DESCRIPTIVE", VER, "T-P1 + T-S4 + NEW_P4_ARITH", "",
   "RESOLUTION loses exactly 11 joined rows (28,512 to 28,501) to null wave height, in one contiguous block from 2021-10-01T00:00 to 10:00. Step 4 POP-02 and the independent P1 recount agree.",
   f"{S4}/03_population_reconciliation.csv", "POP-02; p1/08 D03 wave_height", "", "P1 independent", ("A01-RESOLUTION-allhours-N",), "N06;N07;R09", ""),
 "FND-38": ("LIMITATION", VER, "T-P1 + T-P2 + text locator", "NOT IMPLEMENTED (fail-safe)",
   "The canonical replay drops rows with null wave, wind or precipitation after the join (canonical_figures.py:127) instead of resolving them to UNSAFE. This removes 11 RESOLUTION hours (5 in the window) and none from PRIMARY. It is a replay design choice; the deployed contract would give UNSAFE (D-016).",
   CF, "line 127; p1/08", "DSC-P2-01", "code text + P1", ("A13-",), "T01;N06", "DSC-P2-01"),
}
assert set(R) == set(FND)
rows = []
for k in sorted(FND):
    f, r = FND[k], R[k]
    ec = P3EC.get(k, {})
    rows.append([k, f["rq"], f["polarity"], f["statement"], r[4], r[0], r[1], r[2], r[3], r[5], r[6], hs(r[5]), BLOB.get(r[5], ""), r[7], r[8],
                 p3ids(*r[9]) if r[9] else "", r[10], ec.get("p3_status", ""), f["claim_ids"], r[11], "FALSE"])
wcsv("03_FND_MASTER_VERIFICATION.csv", ["fnd_id", "rq", "polarity_p0", "statement_p0_verbatim", "bounded_statement_p4", "result_type", "verdict", "evidence_tier",
     "secondary_labels", "strongest_saved_source", "row_or_locator", "source_sha256", "git_blob", "contrary_or_limiting_evidence", "execution_dependence",
     "p3_check_ids_reused", "p4_check_ids", "p3_status", "linked_claims", "linked_discrepancies", "scientific_approval"], rows)
vcount = {}
for r in R.values():
    vcount[r[1]] = vcount.get(r[1], 0) + 1

# ------------------------------------------------------------------ 04 numeric checks
rows = [["HEADER", "P3 arithmetic checks reused", "", "", "", f"{P3}/outputs/p3_arithmetic_checks.csv sha256 {F['p3_arith_sha']} (K3)", "93 P3 checks, all MATCH, not repeated", "REUSED_P3"]]
for k in sorted(R):
    for cid in (p3ids(*R[k][9]).split(";") if R[k][9] else []):
        if cid:
            c = P3CH[cid]
            rows.append([k, cid, c["quantity"], c["computed"], c["reference"], c["reference_locator"], c["formula"], f"REUSED_P3 ({c['evidence_tier']}; {c['outcome']})"])
for c in F["new_arith"]:
    rows.append([c["finding"], c["check_id"], c["quantity"], json.dumps(c["computed"]), json.dumps(c["reference"]), c["locator"], c["formula"], f"NEW_P4_ARITH ({c['outcome']})"])
imported = [("FND-12", "IMP-01", "PRIMARY common-period CAUTION 383/5,935 = 6.4532%", "IMPORTED_FROZEN_RESULT (Path B only; Path A 6.45%)"),
            ("FND-19", "IMP-02", "g_o share of all-daylight CAUTION 98.71% / 97.66% over 2,091 / 1,110", "IMPORTED_P0_AGENT_CHECK; numerator not saved"),
            ("FND-20", "IMP-03", "all-hours g_w activations 2 / 1, sole max 0", "IMPORTED_P0_AGENT_CHECK"),
            ("FND-09", "IMP-04", "fixed-upper slope endpoints 12.9392 -> 0.1423 / 12.6201 -> 0.219", "IMPORTED_P0_AGENT_CHECK"),
            ("FND-03", "IMP-05", "all-hours state split 18,401/2,091/23,356 and 12,540/1,110/14,851", "IMPORTED (Step 4 only; N by P1)"),
            ("FND-17", "IMP-06", "201 days / 85-123 independent events", "NOT_VERIFIED (documents only; no saved computation)")]
for f_, i, q, s in imported:
    rows.append([f_, i, q, "", "", "see 01", "", s])
wcsv("04_NUMERIC_FINDINGS_CHECKS.csv", ["finding", "check_id", "quantity", "computed", "reference", "locator", "formula", "status"], rows)

# ------------------------------------------------------------------ 05 formal and structural
TL = {t["check_id"]: t for t in F["text_locators"]}
rows = [
 ["S-01", "Masks", "C0 FULL/FULL/FULL; C1 FULL/FULL/EMPTY; C2 FULL/{Go,Delay}/EMPTY; C3 = C1", "condition_comparison.py:81-105 (text)", "P3 A02-*", "IDENTITY_BY_CONSTRUCTION", "IDENTITY_ONLY", "frozen masks; no generator"],
 ["S-02", "Delta_L2 identity", "C1 vs C2 = n_CAUTION/N (531/9,135; 266/5,935)", f"{O6} POL-*-C1C2", "P3 A03-*-C1C2", "IDENTITY_BY_CONSTRUCTION", "IDENTITY_ONLY", "P3D-09"],
 ["S-03", "Proper-subset counterexample", "15 of 16 subsets X of FULL (all X != FULL, incl. EMPTY = CAUTION shutdown) give the same C1-vs-X divergence", "P3 A04 enumeration", "P3 A04-*", "IDENTITY_BY_CONSTRUCTION", "IDENTITY_ONLY",
  "estimand cannot justify {Go, Delay}, cannot distinguish graded restriction from shutdown, shows no interception, establishes no novelty (P3D-09)"],
 ["S-04", "C1 = C3", "0/9,135; 0/5,935", f"{O6} POL-*-C1C3", "P3 A02-mask-C3; A03-*-C1C3", "IDENTITY_BY_CONSTRUCTION", "IDENTITY_ONLY", "simplified port"],
 ["S-05", "C0-C1, C0-C2", "UNSAFE share; CAUTION+UNSAFE share", f"{O6}", "P3 A03; P4 N02-*", "IDENTITY_BY_CONSTRUCTION", "IDENTITY_ONLY", ""],
 ["S-06", "Theorem C.1 ideal totality", "SPECIFIED; IMPLEMENTED IN HISTORY over complete-case valid rows (max-severity)", f"{AC}:{TL['T11']['found_at']}; {CF}:{TL['T06']['found_at']}", "T11, T06", "T-FORMAL + T-P2", "QUALIFY", "valid values only"],
 ["S-07", "Theorem C.1b operational totality / Corollary C.1b.1 fail-safe", "SPECIFIED; NOT IMPLEMENTED for w/r/o (rows dropped)", f"{AC}:{TL['T12']['found_at']},{TL['T13']['found_at']}; {CF}:{TL['T01']['found_at']}", "T12, T13, T01", "T-FORMAL + T-P2", "QUALIFY", "DSC-P2-01 (High)"],
 ["S-08", "g_t(bottom) = UNSAFE", "IMPLEMENTED IN HISTORY (default UNSAFE)", f"{GT}:{TL['T09']['found_at']}", "T09", "T-P2", "VERIFIED_WITHIN_SAVED_SCOPE", "time only"],
 ["S-09", "Range validation, freshness, startup refusal", "SPECIFIED; NOT IMPLEMENTED", "P2 06 FS-05, FS-06, FS-10", "", "T-P2", "NOT_SUPPORTED (as implemented)", "DSC-P2-02, DSC-P2-03"],
 ["S-10", "Theorem C.2 / Corollary C.2 nesting", "SPECIFIED; true by mask definition", f"{AC}:{TL['T14']['found_at']},{TL['T15']['found_at']}", "T14, T15; P3 A02-sets", "T-FORMAL + IDENTITY_BY_CONSTRUCTION", "IDENTITY_ONLY", ""],
 ["S-11", "Theorem C.3 Safety Dominance", "SPECIFIED; PROTOTYPE-TESTED for caller-supplied S; NOT CONNECTED to classifier", f"{AC}:{TL['T16']['found_at']}; p2/08 139/139; batch5 F1/F2 0", "T16; P3 A15, A14", "T-FORMAL + T-P2 + SYNTHETIC_OR_SIMULATED", "QUALIFY", "DSC-P2-04"],
 ["S-12", "historical_replay.py dominance check", "compares A_AI[s] with itself", f"scripts/historical_replay.py:{TL['T10']['found_at']}", "T10; Step 3 A-07", "T-P2 (code text)", "NOT_SUPPORTED (vacuous)", "never cite"],
 ["S-13", "Reasons / provenance annotations", "SPECIFIED; NOT IMPLEMENTED", "appendix-c C.2.0.8; CLAUDE.md", "", "T-DOC", "NOT_SUPPORTED (as implemented)", ""],
 ["S-14", "L2 -> L3 interface", "NOT CONNECTED", "P2 06 FS-11", "", "T-P2", "NOT_SUPPORTED (as implemented)", "DSC-P2-04; P3D-10"],
 ["S-15", "Full advisory vocabulary reachable", "PROTOTYPE: only Delay generated; DepartureTime/Duration unreachable", f"{B5}", "P3 A14-*", "SYNTHETIC_OR_SIMULATED", "NEGATIVE_SUPPORTED", "FND-34"],
]
wcsv("05_FORMAL_AND_STRUCTURAL_FINDINGS.csv", ["id", "property", "status_or_value", "locator", "checks", "evidence_tier", "verdict", "scope_note"], rows)

# ------------------------------------------------------------------ 06 negative and null register
NEGS = [
 ("NR-01", "g_w does not bind window CAUTION (enters once PRIMARY, masked; 0 RES)", "DATA-SPECIFIC ZERO", "FND-20", f"{O5} DEC-*-g_w", "RQ3 result", "not 'wind irrelevant'"),
 ("NR-02", "W_C 18-25 kn leaves window CAUTION unchanged", "DATA-SPECIFIC ZERO", "FND-11", f"{O8} SENS-007..011/047..051", "RQ2 result", "this record only"),
 ("NR-03", "R_C 5.0-19.9 mm/hr moves share < 0.8 pp", "DATA-SPECIFIC ZERO", "FND-10", f"{O8} SENS-002..006/042..046", "RQ2 result", "near-null"),
 ("NR-04", "g_t never CAUTION", "STRUCTURAL ZERO", "FND-22", f"{GT}:97,105", "RQ3 structure", "codomain"),
 ("NR-05", "g_m pinned SAFE (D = {m})", "STRUCTURAL ZERO", "FND-21", f"{CF}:140", "RQ3 structure; lower bound", "not observed absence of warnings"),
 ("NR-06", "C1 = C3 zero divergence", "DEGENERACY/IDENTITY", "FND-25", f"{O6} POL-*-C1C3", "RQ1/RQ2 identity", "not a baseline win"),
 ("NR-07", "Delta_L2 invariant to CAUTION vocabulary (15/16 subsets)", "DEGENERACY/IDENTITY", "FND-04; CLM-09", "P3 A04", "leads RQ2 (P3D-09)", "no justification of {Go, Delay}"),
 ("NR-08", "C0-C1 / C0-C2 equal occupancies", "DEGENERACY/IDENTITY", "FND-05", f"{O6}", "identity", ""),
 ("NR-09", "No proposal generator in replay", "UNMEASURED EFFECT", "FND-16", f"{S4}/10 B-05", "RQ2 limitation", "no interception observed"),
 ("NR-10", "Missing-input fail-safe for w/r/o not implemented", "UNMEASURED EFFECT (NOT_IMPLEMENTED)", "FND-26; FND-38", f"{CF}:127; P2 06 FS-01..03", "leads RQ1 (P3D-10)", "DSC-P2-01"),
 ("NR-11", "Range/freshness/startup refusal/L2-L3 interface absent", "UNMEASURED EFFECT (NOT_IMPLEMENTED)", "FND-26; FND-28", "P2 06 FS-05/06/10/11", "RQ1 limitation", "DSC-P2-02..04"),
 ("NR-12", "Layer 3 output degenerate (Delay only; Go deferred)", "DEGENERACY/IDENTITY (synthetic)", "FND-34", f"{B5}", "RQ1 limitation", "synthetic episodes"),
 ("NR-13", "historical_replay.py:246 dominance check vacuous", "DEGENERACY/IDENTITY", "FND-28", "scripts/historical_replay.py:246", "do not cite", ""),
 ("NR-14", "Medium 2.8 m UNSAFE boundary has no derivation", "MISSING SOURCE", "FND-32; FND-13; FND-07", f"{AC}:611", "scope limit", "N-018"),
 ("NR-15", "Larger vessels approach vacuity (1.96% / 1.26%; 0.66% / 0.37%)", "DATA-SPECIFIC ZERO (near-null)", "FND-13", f"{O8} SENS-016/017/056/057", "RQ2 scope", ""),
 ("NR-16", "Site and vessel transfer not evaluated", "UNMEASURED EFFECT", "FND-18; CLM-06", "lock section K", "RQ3 limit", "neither supports nor refutes transfer"),
 ("NR-17", "No marine-warning archive", "MISSING SOURCE", "FND-21", "Step 4 D-05/A-08", "lower bound", ""),
 ("NR-18", "No issued-forecast archive; decision-time availability unknown", "MISSING SOURCE", "FND-35", "Step 2 D-08", "all RQ2/RQ3 numbers", ""),
 ("NR-19", "Provider identity unverified", "MISSING SOURCE", "FND-36", "Step 2 D-07; D-018", "all numbers", ""),
 ("NR-20", "No incidents, AIS trips, fisher behaviour, expert-confirmed thresholds or safety labels", "UNMEASURED EFFECT", "CLM-12", "lock section P", "excluded claims", ""),
 ("NR-21", "Serial correlation; no CI or test on hourly N", "UNMEASURED EFFECT", "FND-17", f"{S4}/10 B-08", "all RQ2 numbers", ""),
 ("NR-22", "201 days / 85-123 events not recomputed", "MISSING SOURCE", "FND-17", "P0/P3 documents only", "context only", "P3D-11"),
 ("NR-23", "Attribution stability over the grid not computed", "UNMEASURED EFFECT", "FND-18", "none", "no claim", ""),
 ("NR-24", "Non-degeneracy gate N2 (unstratified), N3, N4 FALSE", "FAILED PREREGISTERED GATE", "EXP-17 (excluded)", "research/non-degeneracy/n1-n4-results.json", "EXCLUDED EXPERIMENT DOCUMENTARY NEGATIVE (M10)", "no RQ verdict"),
 ("NR-25", "Causal replication withdraws its own leakage magnitude", "FAILED TEST (documentary)", "EXP-17 (excluded)", "causal-replication-results.md lines 4, 23", "EXCLUDED EXPERIMENT DOCUMENTARY NEGATIVE (M10)", "no RQ verdict"),
 ("NR-26", "A18.3 reference design absent", "MISSING SOURCE", "EXP-20", "no folder", "excluded", "DSC-09"),
 ("NR-27", "A18.4 acquisition HOLD, 0 bytes", "MISSING SOURCE", "EXP-21", "A18.4 report status table", "excluded", ""),
 ("NR-28", "CLM-08 source-vs-designer inventory", "WITHHELD", "FND-29; FND-31", "P0 08", "withheld", "N-017"),
 ("NR-29", "CLM-10 simulated proposal binding", "WITHHELD", "FND-15", "A18.2 05", "withheld", "D-009"),
 ("NR-30", "RES null-wave rows dropped not UNSAFE", "UNMEASURED EFFECT (NOT_IMPLEMENTED)", "FND-38; FND-02", "p1/08 D03; canonical_figures.py:127", "denominator 5,935 complete-case", "D-016 counterfactual 5,940 separate"),
 ("NR-31", "All-daylight g_o share numerator unsaved", "MISSING SOURCE", "FND-19", P0J, "imported only", "P3D-01"),
]
wcsv("06_NEGATIVE_AND_NULL_RESULTS.csv", ["id", "result", "category", "findings", "evidence", "inclusion_decision", "note"], NEGS)

# ------------------------------------------------------------------ 07 threshold and component matrix
rows = []
for c, N, k in (("PRIMARY", 9135, 0), ("RESOLUTION", 5935, 40)):
    rows += [
     [c, "small", "canonical (21.6/27, 10/20, 1.0/1.25)", "CAUTION", 531 if k == 0 else 266, N, "5.8128" if k == 0 else "4.4819", "OBSERVED", f"SENS-{1+k:03d}"],
     [c, "small", "R_C sweep 5.0-19.9", "CAUTION spread pp", "", N, "0.4817" if k == 0 else "0.7751", "OBSERVED (near-null)", f"SENS-{2+k:03d}..{6+k:03d}"],
     [c, "small", "W_C sweep 18-25", "CAUTION", 531 if k == 0 else 266, N, "unchanged", "OBSERVED (null)", f"SENS-{7+k:03d}..{11+k:03d}"],
     [c, "small", "wave (0.75,1.25)", "CAUTION", 1347 if k == 0 else 842, N, "14.7455" if k == 0 else "14.1870", "OBSERVED", f"SENS-{12+k:03d}"],
     [c, "small", "wave (1.25,1.5)", "CAUTION", 232 if k == 0 else 99, N, "2.5397" if k == 0 else "1.6681", "OBSERVED", f"SENS-{14+k:03d}"],
     [c, "small", "sourced envelope (10 cells)", "CAUTION", "518-873" if k == 0 else "253-394", N, "5.6705-9.5567" if k == 0 else "4.2628-6.6386", "OBSERVED", f"SENS-{19+k:03d}..{38+k:03d}"],
     [c, "mixed", "full grid (20 cells)", "CAUTION", "101-873" if k == 0 else "9-394", N, "1.1056-9.5567" if k == 0 else "0.1516-6.6386", "OBSERVED (low authority)", f"SENS-{19+k:03d}..{38+k:03d}"],
     [c, "medium", "(1.4, 2.8)", "CAUTION", 179 if k == 0 else 39, N, "1.9595" if k == 0 else "0.6571", "OBSERVED (ungrounded 2.8 m)", f"SENS-{16+k:03d}"],
     [c, "big", "(1.5, 3.5)", "CAUTION", 115 if k == 0 else 22, N, "1.2589" if k == 0 else "0.3707", "OBSERVED", f"SENS-{17+k:03d}"],
     [c, "small", "daylight-only denominator", "CAUTION", 531 if k == 0 else 266, 5536 if k == 0 else 3594, "9.5918" if k == 0 else "7.4012", "OBSERVED (policy-conditional)", f"SENS-{18+k:03d}"],
    ]
    cf = F["new_arith"]
    for g, st in (("g_o", "OBSERVED"), ("g_r", "OBSERVED"), ("g_w", "OBSERVED ZERO (data-specific)"), ("g_t", "STRUCTURAL ZERO (codomain)"), ("g_m", "STRUCTURAL ZERO (exclusion)")):
        rows.append([c, "small", f"binding {g}", "binds final CAUTION", "", 531 if k == 0 else 266, "", st, f"{O5} DEC-{c}-{g}"])
rows.append(["PRIMARY", "small", "common period (5,935 h)", "CAUTION", 383, 5935, "6.4532", "IMPORTED_FROZEN_RESULT", "SENS-081"])
rows.append(["RESOLUTION", "small", "common period (5,935 h)", "CAUTION", 266, 5935, "4.4819", "OBSERVED", "SENS-082"])
wcsv("07_THRESHOLD_COMPONENT_MATRIX.csv", ["config", "vessel", "configuration", "quantity", "numerator", "denominator", "percent_or_value", "observed_or_structural", "saved_row"], rows)

# ------------------------------------------------------------------ 08 claims
CV = {
 "CLM-01": (QUA, "numbers VERIFIED_WITHIN_SAVED_SCOPE; claim must lead with P3D-09 (Delta_L2 = P(CAUTION) by construction) and carry FND-17/35/36", "P3D-09"),
 "CLM-02": (QUA, "range verified; slopes only with sweep definition; wind null is data-specific", "P3D-07"),
 "CLM-03": (QUA, "383 IMPORTED_FROZEN_RESULT; descriptive, order-dependent, confounded", "DSC07-17"),
 "CLM-04": (QUA, "medium figure depends on ungrounded 2.8 m (N-018)", "N-018"),
 "CLM-05": (VER, "daylight denominators traced to P2 slot counts; policy-conditional", ""),
 "CLM-06": (QUA, "window shares 97.55/2.45; '2 activations, 0 bindings' is all-hours P0-imported; window g_w enters once", "P3D-01; P3D-02; P3D-13"),
 "CLM-07": (QUA, "PARTIALLY SUPPORTED: formal totality/containment yes; operational totality, w/r/o fail-safe and L2-L3 interface not implemented; RQ1 status open", "P3D-10; DSC-P2-01..04"),
 "CLM-08": (WH, "withheld pending N-017", "N-017"),
 "CLM-09": (IDO, "supports only the formal mask-invariance statement; Gao 2024 / Rahim et al. 2024 present as cited rationale (lock line 81; architecture-illustration line 203) but not assessed (K4, F-053)", "P3D-09; F-053"),
 "CLM-10": (WH, "D-009 undecided; simulated", "D-009"),
 "CLM-11": (QUA, "state that the 292 episodes are enumerated synthetic cases", "DSC-P2-07"),
 "CLM-12": (NS, "excluded by lock section P", ""),
 "CLM-13": (NS, "claim withdrawn; EXP-18 trace documentary only", ""),
}
rows = []
for k in sorted(CLM):
    c = CLM[k]
    fl = [x.strip() for x in c["supporting_findings"].replace("SD-01 to SD-34", "").split(",") if x.strip().startswith("FND")]
    fv = ";".join(f"{x}:{R[x][1]}" for x in fl if x in R)
    srcs = ";".join(sorted({R[x][5] for x in fl if x in R}))
    v, lim, lead = CV[k]
    rows.append([k, c["rq"], c["candidate_claim"], ";".join(fl), fv, srcs, v, lim, lead, P3EC.get(k, {}).get("p3_status", ""), c["status"], "FALSE"])
wcsv("08_CLAIM_ELIGIBILITY_AND_DEPENDENCIES.csv", ["claim_id", "rq", "candidate_claim_p0", "linked_findings", "finding_verdicts", "primary_artifacts_via_findings", "claim_verdict",
     "limitations", "leading_discrepancy", "p3_status", "p0_status", "scientific_approval"], rows)
cvc = {}
for v in CV.values():
    cvc[v[0]] = cvc.get(v[0], 0) + 1

# ------------------------------------------------------------------ 09 discrepancies
rows = []
for d in P3D:
    rows.append(["INHERITED_P3", d["p3_id"], d["severity"], d["status"], d["finding"][:200], "verbatim status; not superseded"])
for i in ("DSC07-01", "DSC07-02", "DSC07-17"):
    rows.append(["INHERITED_DSC07", i, D7[i]["severity"], D7[i]["status"], D7[i]["finding"][:200], "verbatim status; not superseded"])
for i in ("DSC-P2-01", "DSC-P2-02", "DSC-P2-03", "DSC-P2-04"):
    rows.append(["INHERITED_P2", i, P2D[i]["severity"], "OPEN per D-022 (P2 11 has no status column)", P2D[i]["discrepancy"][:200], "verbatim; not superseded"])
rows.append(["INHERITED_LEDGER", "F-053", "Low", "Open: carry forward (D-026)", "CLM rows not standalone proof; CLM-09 literature rationale not assessed", "verbatim"])
P4D = [
 ("P4D-01", "Info", "OPEN", "P3 03 EXP-08 row lists no p3_check_ids, although P3 A05-*-g_w-* (tagged EXP-06) verify its window figures", "points to P3D-02; does not supersede it"),
 ("P4D-02", "Low", "OPEN", "Lock line 113 calls the wind result a 'Structural zero', but the W_C null is data-specific (g_w enters window CAUTION once in PRIMARY); the term collides with g_m's structural exclusion", "points to P0 DSC-03 and FND-11"),
 ("P4D-03", "Info", "OPEN", "'201 days' and '85-123 independent events' occur in P0/P3 documents only; a search of the saved Step 2-4, P1, P2, DSC-07 and P3 artefacts finds them only in P3 09/10/12 (restatements)", "refines P3D-11; does not supersede it"),
 ("P4D-04", "Low", "OPEN", "P0 FND-23 registers PRIMARY activation/binding only; RESOLUTION values (g_o 436/253/183, g_r 14/13/1) are saved in Step 4 05 but not registered", "completeness gap; recorded in 03 and 07"),
]
for d in P4D:
    rows.append(["NEW_P4", d[0], d[1], d[2], d[3], d[4]])
wcsv("09_INHERITED_AND_NEW_DISCREPANCIES.csv", ["origin", "id", "severity", "status", "summary", "handling"], rows)

# ------------------------------------------------------------------ 01 manifest
seen, mrows = set(), []
for p, scope in F["read_log"] + [(f"{P0}/04_Findings_Register.csv", "full"), (f"{P0}/06_Claims_Register.csv", "full"), (f"{P3}/09_EVIDENCE_CHAIN_FOR_CLAIMS.csv", "full"),
                                 (f"{P3}/12_DISCREPANCIES.csv", "full"), ("journal1/evidence-review/p2/11_DISCREPANCIES.csv", "full"), ("journal1/evidence-review/dsc07/06_DISCREPANCIES.csv", "full"),
                                 (P0J, "cited (values via P3 facts; not re-read)"), (B5, "cited (via P3 A14)"), ("scripts/condition_comparison.py", "cited (via P3 A02 text parse)"),
                                 ("journal1/evidence-review/p2/06_FAILSAFE_AND_REPLAY_MATRIX.csv", "cited (via P3 05)"), ("journal1/evidence-review/p2/08_TEST_RESULTS.json", "cited (via P3 A15)")]:
    if p in seen:
        continue
    seen.add(p)
    tier = "IMPORTED_P0_AGENT_CHECK" if p == P0J else ("P3 package (frozen)" if p.startswith(P3) else ("frozen code (TEXT ONLY)" if p.endswith(".py") else "saved artefact / document"))
    mrows.append([p, scope, hs(p), HASH.get(p, {}).get("bytes", ""), BLOB.get(p, "untracked_or_n/a"), tier, "PRESENT" if p in HASH else "NOT_IN_SCOPE"])
wcsv("01_SOURCE_MANIFEST.csv", ["path", "read_scope", "sha256_before", "bytes", "git_blob", "tier", "availability"], mrows)

# ------------------------------------------------------------------ markdown
nn = len(F["new_arith"])
tlf = sum(1 for t in F["text_locators"] if t["outcome"] == "FOUND")
summary = dict(fnd_verdicts=vcount, claim_verdicts=cvc, negative_rows=len(NEGS), p3_reused=93, new_arith=nn, text_locators=len(F["text_locators"]), text_found=tlf,
               register_rows=len(F["register_rows"]), inherited_discrepancies=17 + 3 + 4 + 1, new_p4d=len(P4D))
json.dump(summary, open(os.path.join(P4, "outputs", "p4_summary.json"), "w"), indent=1, sort_keys=True)

wtxt("00_README.md", f"""
# J1_P4_EVIDENCE_v0.1: established findings and negative-results verification

**Status:** agent-reported. Executed under D-027 (N-045) against J1_P4_TASK_v0.2 with amendments M1-M12 and binding corrections K1-K6. Awaiting ChatGPT review (N-047) and the researcher's decision.

**No scientific claim is approved.** A verdict is a statement about traceability to saved evidence, not approval of a manuscript claim. No formal identity, mask divergence, synthetic result or engineering test is evidence of operational safety improvement.

## Controlling decisions (carried verbatim)
- **D-018:** P1 dataset lineage only; provider/original observation provenance not independently authenticated.
- **D-022:** P2 frozen code conformance, formal-implementation gaps and engineering tests; DSC-P2-01..04 OPEN; scientific claims unapproved.
- **D-024:** DSC-07 reports versus saved artifacts accepted, qualified findings; original run provenance unapproved; DSC07-01/02/17 and 18 wording proposals preserved, not applied retroactively.
- **D-026:** P3 frozen experimental inventory and RQ1-RQ3 evidence eligibility accepted within limits; 17 P3 discrepancies carried forward; scientific claims, end-to-end safety and novelty unapproved.
- **Standing:** N-032, N-039 and N-043. F-053 is carried.
- **Outstanding:** D-007/D-010, N-017/CLM-08, N-018, D-009, DSC-09, DSC-11.

## Verdicts (M3 / K1)
| Verdict | Meaning |
|---|---|
| VERIFIED_WITHIN_SAVED_SCOPE | Traceable against preserved results. Not independently reproduced classifier output |
| QUALIFY | Supported only with corrected wording or scope |
| IDENTITY_ONLY | By-definition rule equality. Not empirical improvement |
| NEGATIVE_SUPPORTED | Bounded observed or formal negative. Not universal absence |
| IMPORTED_ONLY | Saved computation or report not independently verified |
| NOT_VERIFIED | Claimed primary computation or authority unavailable for permitted verification |
| WITHHOLD | Unresolved decision or validation gap blocks use |
| NOT_SUPPORTED | Evidence does not establish the claim |
| UNDETERMINABLE | Conflicting or insufficient source basis |

## Evidence tiers (M4 / K2)
P3-ARITH, T-P1, T-P2, T-DSC07, IDENTITY_BY_CONSTRUCTION, T-S4, IMPORTED_FROZEN_RESULT, IMPORTED_P0_AGENT_CHECK / P0_SCOPING_EVIDENCE, SYNTHETIC_OR_SIMULATED, SOURCE_OR_DESIGNER_CHOICE, T-FORMAL, T-DOC, WITHHOLD_OR_UNSUPPORTED.

P4 additionally uses:
- **NEW_P4_ARITH:** arithmetic for values P3 did not check.
- **text locator:** confirms that a cited statement exists at the cited line of frozen text.

The verdict and the tier are kept in separate columns.

## Method
- **P3 checks reused.** The 93 checks are reused by ID, not repeated. The source hash `{F['p3_arith_sha']}` was confirmed equal to K3.
- **New checks:**
  - {nn} NEW_P4_ARITH checks, all MATCH;
  - {len(F['text_locators'])} text-locator checks, {tlf} FOUND;
  - {len(F['register_rows'])} saved register-row lookups, all FOUND.
- **New scripts.** Stdlib only, run with `python3 -I -B`, importing no repository code: `checks/p4_hash_tree.py`, `checks/p4_facts.py`, `checks/p4_build.py` and `checks/p4_finalise.py`.
- **Nothing else was run.** No pre-existing Python was run or imported, no raw rows were read, no classifier was run, and there was no web or literature review.
- **Gao/Rahim context** was read only in the two M8 files (K4).

## Results
- **Findings (38):** {', '.join(f'{k} {v}' for k, v in sorted(vcount.items()))}.
- **Claims (13):** {', '.join(f'{k} {v}' for k, v in sorted(cvc.items()))}.
- **Negative/null register:** {len(NEGS)} rows.
- **Discrepancies:** 25 inherited (17 P3D, 3 DSC07, 4 DSC-P2, F-053), statuses kept verbatim; {len(P4D)} new P4D.
- **Leading discrepancies:** P3D-09 leads the RQ2 interpretation and P3D-10 leads RQ1.

## Files
| File | Contents |
|---|---|
| 01 | Sources |
| 02 | Execution log |
| 03 | FND master verification |
| 04 | Numeric checks |
| 05 | Formal and structural findings |
| 06 | Negative and null results |
| 07 | Threshold and component matrix |
| 08 | Claims |
| 09 | Discrepancies |
| 10 | Synthesis |
| 11 | Wording proposals |
| 12 | Limitations |
| 13 | Reproducibility |
| 14 | Claims JSON |
| 15 | Integrity comparison |

`checks/`, `logs/` and `outputs/` hold the supporting material.
""")

wtxt("10_RQ1_RQ2_RQ3_FINDINGS_SYNTHESIS.md", """
# 10 RQ1-RQ3 findings synthesis

No novelty or performance inference is made here, and no claim is approved.

## RQ1: operational specification (led by P3D-10)
**There is no end-to-end demonstration of the safety contract.**

| Element | Status |
|---|---|
| Operational totality over observations (C.1b) | Specified only |
| w/r/o fail-safe (C.1b.1) | Specified only. The replay drops incomplete rows (canonical_figures.py:127) |
| Range and freshness validation | Not implemented |
| Startup refusal | Not implemented |
| Reasons annotations | Not implemented |
| Classifier-to-Layer-3 interface | Not connected |
| Ideal totality (C.1) and strict nesting (C.2) | Hold by construction (IDENTITY_ONLY / T-FORMAL) |
| The C0-C3 masks | Executed in the historical classification |
| Safety Dominance (C.3) | Holds only for a caller-supplied S. Consistent with 139/139 Layer 3 engine/rule tests and 0 violations over 292 synthetic Batch 5 episodes, in which only Delay is ever generated |

- The replay's own dominance check is vacuous (historical_replay.py:246).
- CLM-07 is PARTIALLY SUPPORTED (QUALIFY). CLM-08 is WITHHELD (N-017).
- The RQ1 status itself is unresolved (D-007, D-010).

## RQ2: empirical characterisation and robustness (led by P3D-09)
**Delta_L2 = P(S = CAUTION) by construction, and the same value results for any strict subset of FULL at CAUTION (15 of 16 subsets, including shutdown).**

The estimand therefore:
- cannot justify {Go, Delay};
- cannot distinguish graded restriction from CAUTION shutdown;
- shows no recommendation interception (there is no generator);
- implies no safety benefit or novelty.

What it does establish, descriptively and within the saved scope (VERIFIED_WITHIN_SAVED_SCOPE):

| Quantity | PRIMARY | RESOLUTION |
|---|---|---|
| Intermediate-state occupancy of complete-case window hours, small vessels | 531/9,135 = 5.8128% | 266/5,935 = 4.4819% |
| Sourced-threshold envelope | 5.6705-9.5567% | 4.2628-6.6386% |
| Daylight-only denominator (conditional on night => UNSAFE) | 9.5918% | 7.4012% |

- The wave CAUTION onset dominates.
- The rainfall boundary moves the share by under 0.8 pp, and the wind boundary has no effect in this record. Both are data-specific nulls.
- The common-period contrast (383/5,935 IMPORTED_FROZEN_RESULT) is descriptive and confounded.
- The numerators depend on the original code: Path A, the Step 3 transcription and P2 conformance (P3D-08). Only the denominators are independently recounted.
- Hours are autocorrelated, so no interval or test is valid.

## RQ3: structural warrant
- In window CAUTION hours g_o binds 97.55% / 95.11% and g_r the remainder (2.45% / 4.89%); there are no ties.
- g_w binds none. It enters window CAUTION once in PRIMARY, masked by UNSAFE.
- g_t and g_m are structural zeros (codomain and exclusion).
- The all-daylight shares 98.71% / 97.66% and the all-hours g_w activations 2 / 1 are IMPORTED_ONLY (P0 agent check).
- The record does not warrant equal importance of the five components at this site. It cannot show that the multi-component structure is useless, nor that the result transfers to other sites or vessels.

## Contribution test
The locked primary contribution, "empirical characterisation", is supported as description of occupancy, sensitivity and binding. Any interpretation crosses into novelty or safety benefit if it:
- treats Delta_L2 as the effect of the graded restriction;
- treats C1 = C3 as a baseline win;
- treats Layer 3 tests or Batch 5 as operational safety evidence.

Novelty and priority are reserved for P6 and the researcher.
""")

wtxt("11_REVISED_WORDING_PROPOSALS.md", """
# 11 Bounded wording proposals (future use only)

These are for future manuscript discussion. They do not edit any prior record, report or manuscript, and none is approved.

- **WP-01 (FND-01/02, CLM-01).** "In complete-case 05:00-09:00 hours for vessels under 10 GRT, the classified state was CAUTION in 5.81% (PRIMARY, 2020-2024) and 4.48% (RESOLUTION, Oct 2021-2024) of hourly records. Because the compared masks differ only at CAUTION, this share equals the intermediate-state occupancy by construction and says nothing about the value of the restricted vocabulary."
- **WP-02 (FND-04, CLM-09).** "The divergence measure is identical for every strict subset of the full vocabulary at CAUTION, including no advice; it therefore cannot justify {Go, Delay}."
- **WP-03 (FND-25).** "C3 has the same mask as C1, so their zero divergence is an identity of the simplified port, not an empirical comparison."
- **WP-04 (FND-11, FND-20).** "In this record, changing the wind CAUTION onset between 18 and 25 kn did not change window CAUTION occupancy. Wind entered CAUTION in one PRIMARY window hour, which was already UNSAFE, and bound none."
- **WP-05 (FND-18).** "Of window CAUTION hours, the wave component was decisive in 518 of 531 (97.55%) and rainfall in 13 (2.45%); RESOLUTION 253/266 (95.11%) and 13/266 (4.89%)."
- **WP-06 (FND-19).** "An exploratory agent check reported a 98.71% wave share over all daylight CAUTION hours; this figure was not independently verified."
- **WP-07 (FND-12).** "Over the common period the PRIMARY wave product gave 6.45% (a frozen result) against 4.48%. This sequential, order-dependent contrast confounds wave product, grid and record length and is not a resolution effect."
- **WP-08 (FND-26/28, CLM-07).** "Totality, nesting and Safety Dominance are properties of the specification. The historical replay drops incomplete rows rather than applying the fail-safe, and the prototype engine is tested in isolation for a supplied state; no end-to-end safety behaviour is demonstrated."
- **WP-09 (FND-34, CLM-11).** "In 292 enumerated synthetic episodes the prototype produced only Delay advice (454 records in 244 episodes)."
- **WP-10 (FND-13).** "For medium and big vessels the intermediate state is rare (1.96% and 1.26% PRIMARY); the medium figure depends on an unsourced 2.8 m boundary."
""")

wtxt("12_LIMITATIONS.md", """
# 12 Limitations

1. **Result provenance.** Window state numerators depend on the original code: Step 4 Path A, the Path B Step 3 transcription and the P2 canonical-code conformance recheck. Only the denominators were counted independently (P1). P3's 93 checks and P4's new arithmetic are arithmetic over saved results, not independent experimental reproduction (D-026 condition 9).
2. **Imported quantities:**
   - 383/5,935;
   - the all-hours state splits;
   - the P0-only all-daylight shares and all-hours g_w counts;
   - the fixed-upper slope endpoints;
   - the EXP-18 transitions;
   - the 201 days / 85-123 events (NOT_VERIFIED).
3. **Non-deployment.** There is no integrated pipeline, the operational fail-safe is not implemented, and the prototype output is synthetic.
4. **Not IID.** Hourly records are serially correlated. There is no confidence interval, test or effective-sample estimate.
5. **No ground truth.** There are no safety labels, incident data, AIS trips, fisher behaviour, issued-forecast archive or expert-confirmed thresholds.
6. **Threshold authority.**
   - The wave bands are LOA-sourced and applied to a GRT class.
   - The 10.0 mm/hr boundary is non-MET.
   - The 2.8 m boundary is ungrounded.
   - The night policy is researcher-defined.
   - The source-vs-designer inventory is withheld (N-017).
7. **Literature validation gap.** Gao 2024 and Rahim et al. 2024 were confirmed present as cited rationale only, in two documents (K4). They were not assessed.
8. **Partial reading.** Frozen code and documents were read only at the cited line ranges (01). Appendix C was read at theorem statements, not as full proofs.
9. **Supervisor RQ authority is unresolved** (D-007, D-010).
""")

wtxt("13_REPRODUCIBILITY.md", f"""
# 13 Reproducibility

Run from the repository root at HEAD 8d1f19d09fd46c0f87383c79fc58e89b08ceca3e with Python 3.10.12. Use stdlib only.

```
python3 -I -B journal1/evidence-review/p4/checks/p4_hash_tree.py journal1/evidence-review/p4/logs/integrity_before.tsv
GIT_OPTIONAL_LOCKS=0 git ls-files -s > journal1/evidence-review/p4/logs/git_blobs.tsv
python3 -I -B journal1/evidence-review/p4/checks/p4_facts.py
python3 -I -B journal1/evidence-review/p4/checks/p4_build.py
python3 -I -B journal1/evidence-review/p4/checks/p4_hash_tree.py journal1/evidence-review/p4/logs/integrity_after.tsv
python3 -I -B journal1/evidence-review/p4/checks/p4_finalise.py
python3 -I -B journal1/evidence-review/p4/checks/p4_hash_tree.py /tmp/p4_post_commit.tsv   # K6: the one permitted /tmp file, after the commit
```

- **Formulas:** every check carries its formula in `outputs/p4_new_checks.csv`. Reused P3 checks keep their formulas in the P3 file (sha `{F['p3_arith_sha']}`).
- **Text locators** record the file sha256, the line range and the exact pattern.
- **No existing repository code was run.**
""")

claims = []
for k in sorted(CLM):
    v, lim, lead = CV[k]
    fl = [x.strip() for x in CLM[k]["supporting_findings"].replace("SD-01 to SD-34", "").split(",") if x.strip().startswith("FND")]
    claims.append(dict(claim_id=k, rq=CLM[k]["rq"], verdict=v, findings=fl, proof_chain=[dict(fnd=x, verdict=R[x][1], tier=R[x][2], source=R[x][5], locator=R[x][6]) for x in fl if x in R],
                       limitation=lim, leading_discrepancy=lead, scientific_approval=False,
                       prohibited_extrapolations=["operational safety improvement", "recommendation effectiveness or interception", "validation of {Go, Delay}", "causal resolution effect",
                                                  "mechanism or architecture novelty", "transfer to other sites or vessels", "statistical significance on hourly N"]))
json.dump(dict(package="J1_P4_EVIDENCE_v0.1", authority="D-027 (N-045); J1_P4_TASK_v0.2 + M1-M12 + K1-K6", approvals_granted=False,
               findings={k: dict(verdict=R[k][1], tier=R[k][2]) for k in sorted(R)}, claims=claims), open(os.path.join(P4, "14_CLAIMS.json"), "w", encoding="utf-8"), indent=1)
print("built", summary)
