"""J1-P5 assumption, domain-evidence and validity-boundary package builder (new script, D-029).

Stdlib only; imports NO repository code; runs no classifier, experiment or network call; reads no raw data rows.
Reads (read-only): P4 03/08/09, P0 v0.2 04/06/08/05, P4 integrity baseline from p5/logs, git blobs, and the
literature-reading record embedded below (passages examined by the agent in staged copies of the four approved PDFs).
Writes deliverables 00-15 under journal1/evidence-review/p5/ (02, 16 and SHA256SUMS by p5_finalise.py).
Usage (repository root): python3 -I -B journal1/evidence-review/p5/checks/p5_build.py
"""
import csv, hashlib, json, os, re

P5 = os.path.join("journal1", "evidence-review", "p5")
P0 = "journal1/evidence-review/p0_v0.2"
P4 = "journal1/evidence-review/p4"
K_P4_03 = "c8ebc730e16f1c9d7d14c4db46f7270c60a98c9a2b64f98221515b0fcd8a2b8c"
K_P3 = "f334dd5445588bc712fa3c3019aa3a4ec71003e0dcdbcb18a308e95c3cf53d42"


def rc(p):
    return list(csv.DictReader(open(p, encoding="utf-8", newline="")))


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def wcsv(name, header, rows):
    with open(os.path.join(P5, name), "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(header)
        w.writerows(rows)


def wtxt(name, text):
    open(os.path.join(P5, name), "w", encoding="utf-8").write(text.strip() + "\n")


assert sha(f"{P4}/03_FND_MASTER_VERIFICATION.csv") == K_P4_03, "P4 03 hash differs from Q10"
assert sha("journal1/evidence-review/p3/outputs/p3_arithmetic_checks.csv") == K_P3, "P3 checks hash differs from Q10"
P4F = {r["fnd_id"]: r for r in rc(f"{P4}/03_FND_MASTER_VERIFICATION.csv")}
P4C = {r["claim_id"]: r for r in rc(f"{P4}/08_CLAIM_ELIGIBILITY_AND_DEPENDENCIES.csv")}
P4D = rc(f"{P4}/09_INHERITED_AND_NEW_DISCREPANCIES.csv")
SD = {r["item_id"]: r for r in rc(f"{P0}/08_Source_vs_Designer_Inventory.csv")}
CLM = {r["claim_id"]: r for r in rc(f"{P0}/06_Claims_Register.csv")}
HASH = {r["path"]: r for r in csv.DictReader(open(os.path.join(P5, "logs", "integrity_before.tsv"), encoding="utf-8"), delimiter="\t")}
BLOB = {}
for line in open(os.path.join(P5, "logs", "git_blobs.tsv"), encoding="utf-8"):
    meta, path = line.rstrip("\n").split("\t", 1)
    BLOB[path] = meta.split()[1]
assert len(P4F) == 38 and len(P4C) == 13 and len(P4D) == 29 and len(SD) == 34


def v4(fnds):
    return ";".join(f"{f}:{P4F[f]['verdict']}" for f in fnds.split(";") if f in P4F)


# ------------------------------------------------------------------ literature record (agent-examined passages)
PDFS = {
 "JEONG": ("Jeong & Im (2023)", "papers/sources/Proposal of Restrictions on the Departure of Korea Small Fishing Vessel according to Wave Height.pdf",
           "J. Mar. Sci. Eng. 2023, 11, 1302 (peer-reviewed journal)", "Korean coastal waters; Korean small fishing vessels under 24 m LOA; 66 capsizing incidents 1999-2022 from accident reports; UK Wolfson Unit capsize experiments adapted with a 0.88 beam-to-length factor",
           "pp. 1-2 (abstract; 82% / Table 1; 89% of 480 accidents <10 tons), p. 9-10 (38% at <3 m, 58% at <=3 m; incidents at 1 m), p. 13 (Hs_KIMO Eq. 6-7), p. 14 (Table 11, e.g. 14 m -> 1.43 m), p. 15 (Table 12: LOA 10 m -> 1.0 m; 24 m -> 2.0 m)"),
 "YAAKOB": ("Yaakob et al. (2015)", "papers/sources/STABILITY, SEAKEEPING AND SAFETY ASSESSMENT OF SMALL FISHING BOATS OPERATING IN SOUTHERN COAST OF PENINSULAR MALAYSIA.pdf",
            "Journal of Sustainability Science and Management 10(1), June 2015, 50-65", "two traditional Johor boats (Boat A Mersing 6.54 m LOA; Boat B Pontian 5.03 m LOA); Maxsurf/Seakeeper simulation, JONSWAP spectrum, 9 kn, NORDFORSK 1987 criteria; IMO static stability",
            "p. 1 (abstract; Zone A definition), p. 2 (Table 1 typical Malaysian boats incl. GRT and zones, citing Yunus 2007), p. 4 (Table 2 boat particulars), p. 6-7 (Table 3 NORDFORSK limits; Table 4 WMO sea-state code; Table 5; Boat A/B results text), p. 8 (Tables 6-8 Boat A SS2-SS4)"),
 "GAO": ("Gao (2024)", "papers/sources/Mapping the Decision-Making Factors of Small-Scale Fishers- A Case Study of Penang.pdf",
         "Unpublished M.Sc. thesis, University of Pisa / IMRD, June 2024 (certification page states unpublished)", "Penang (Peninsular Malaysia) small-scale fishers; 5 expert interviews and semi-structured interviews with 25 fishers; qualitative thematic mapping with importance levels",
         "pp. 1-2 (title, certification), p. 7 (abstract: 25 fishers), p. 20 (seven decisions identified), pp. 26-29 (operational decisions and importance levels), p. 31 (4.2.4 safety concern and weather), pp. 62-64 (appendix decision/factor tables)"),
 "RAHIM": ("Rahim et al. (2024)", "papers/sources/Survival Decisions and Adaptation Strategies of Smallscale Fishers in the Face of Extreme Weather Impacts in Coastal Areas.pdf",
           "Journal of Marine and Island Cultures 13(3), online 30 Dec 2024, doi 10.21463/jmic.2024.13.3.05", "Makassar City coastal region (Sulawesi Strait), Indonesia; survey of 79 small-scale fishers; logistic regression (MLE) and SWOT",
           "p. 1 (abstract, publication data), pp. 2-4 (study area, method), p. 6 (income per trip, short near-shore operations, trips 2-3 vs 5-6 per week), p. 7 (Table 2), pp. 9-10 (SWOT: brief operations near land; trip frequency and duration; 10 GT vessels and severe weather)"),
}
LIT = [
 # id, pdf, frozen claim (locator), what the examined passage supports (paraphrase), page, short excerpt (<=12 words), status
 ("L-01", "JEONG", "appendix-c 607: 1.0 m SAFE/CAUTION onset is Jeong & Im's restriction for vessels <=10 m LOA (Table 12)",
  "Table 12 pairs LOA 10 m with 1.0 m and 24 m with 2.0 m; the text says vessels with length less than 10 m should be subject to departure restrictions or cautions at significant wave height of 1 m or above. Length-based, Korean vessels.", "15",
  "\"fishing vessels with a length less than 10 m\"", "SUPPORTED_AS_DOCUMENTED (LOA criterion; not a GRT criterion; 'restrictions or cautions')"),
 ("L-02", "JEONG", "appendix-c 60: Hs_KIMO = sqrt(1 + 0.4 x (0.88 x LOA)) - 1, 1.13 m at 10 m to 2.07 m at 24 m",
  "Equation 6 and Table 11 present Hs_KIMO for Korean small vessels; Hs_KIMO is described as the minimum wave height at which a vessel meeting only minimum IMO intact stability may be at risk.", "13-14",
  "\"minimum height of where a vessel may be at risk\"", "SUPPORTED_AS_DOCUMENTED (capsize-risk height for minimum-stability Korean geometry)"),
 ("L-03", "JEONG", "appendix-c 60, 615: 82% of 2017-2022 capsizing accidents on days without weather warnings",
  "Table 1 totals 375 of 458 (82%) capsizing accidents 2017-2022 on days without a wind-wave advisory (source: Korea Maritime Safety Tribunal).", "2", "\"A staggering 82% of all capsizing accidents\"", "SUPPORTED_AS_DOCUMENTED (Korea; context only)"),
 ("L-04", "JEONG", "appendix-c 60, 615: 38% of capsizing incidents at Hs <= 3 m",
  "25 of 66 incidents occurred at wave heights less than 3 m (38%); including 3 m, 38 of 66 (58%).", "10", "\"38 incidents out of 66 occurred under wave heights of 3 m or less\"",
  "CONFLICTING (frozen text pairs 38% with '<= 3 m'; paper: 38% at < 3 m, 58% at <= 3 m) -> P5D-02"),
 ("L-05", "JEONG", "appendix-c 29: 89% of Korean fishing vessel accidents involve vessels under 10 tons",
  "Of 480 vessel accidents in the five years since 2018, 428 (89%) were on ships under 10 tons total tonnage.", "2", "\"a total tonnage of less than 10 tons\"",
  "SUPPORTED_AS_DOCUMENTED (Korea; all vessel accidents in Figure 1, tonnage basis)"),
 ("L-06", "JEONG", "appendix-c 615: incidents at Hs as low as 1.0 m", "The capsizing analysis notes incidents in environments with wave heights of 1 m.", "9", "", "SUPPORTED_AS_DOCUMENTED"),
 ("L-07", "YAAKOB", "appendix-c 21-27: vessel classes small <10 / medium 10-25 / big >25 GRT, LOA 5.5-10 / 7.5-15 / 11-25 m, zones <10 / <30 / >30 nm (Yunus 2007 via Yaakob Table 1)",
  "Table 1 (typical size and characteristics of Malaysian fishing boats) gives these GRT, length and operating-zone ranges; the text attributes the three-category classification to M. A. Yunus (2007).", "1-2", "",
  "SUPPORTED_AS_DOCUMENTED (Yunus 2007 itself NOT_LOCATED; nominal ranges, overlapping LOA)"),
 ("L-08", "YAAKOB", "appendix-c 58, 568, 609: Boat A (6.54 m) passes Sea State 3 and fails Sea State 4; 1.25 m is the top of the SS3 band and the operational ceiling",
  "Boat A (Mersing, 6.54 m LOA) passes NORDFORSK limits in the SS2 and SS3 runs (Tables 6-7, SS3 run at 0.875 m) and fails in the SS4 run at 1.875 m (Table 8); the paper concludes Boat A should operate only up to sea state 3. The WMO code table gives SS3 as 0.5-1.25 m (mean 0.875).",
  "7-8", "\"Boat A should only operate in sea states up to sea state condition 3\"",
  "PARTIAL: 1.25 m is the WMO band ceiling, not a tested value; tested pass 0.875 m, tested fail 1.875 m -> P5D-01"),
 ("L-09", "YAAKOB", "appendix-c 609: SS4 failure values RMS vertical acceleration at FP 0.332 g vs 0.275 g; bridge 0.195 g vs 0.150 g",
  "Table 8 lists these values with status Fail.", "8", "", "SUPPORTED_AS_DOCUMENTED"),
 ("L-10", "YAAKOB", "appendix-c 58: 5.03 m vessel within limits only to SS2 and fails SS3; both boats pass IMO static stability",
  "Boat B (Pontian, 5.03 m) passes only SS2 and fails SS3 and SS4; both boats fulfil static stability requirements; one boat should be restricted to sea state 2.", "1, 7, 15", "", "SUPPORTED_AS_DOCUMENTED"),
 ("L-11", "YAAKOB", "(not claimed in frozen docs) GRT of the tested boats",
  "Table 2 gives LOA, breadth, depth, speed and engine for the two boats but no GRT; Boat B's 5.03 m is below the 5.5 m lower end of the Table 1 small-boat length range.", "2, 4", "", "GAP -> P5D-08"),
 ("L-12", "YAAKOB", "(task P5-01 'Zone A') zone definitions",
  "The introduction defines Zone A as under 5 nautical miles for 0-19.9 GRT vessels, whereas Table 1 gives the small-boat operating zone as under 10 nm.", "1-2", "", "TENSION -> P5D-07"),
 ("L-13", "GAO", "architecture-illustration 195: Gao maps decisions through 25 semi-structured interviews with Penang fishers",
  "The thesis reports semi-structured interviews with 25 fishers in Penang plus five expert interviews.", "7, 19, 22", "", "SUPPORTED_AS_DOCUMENTED (unpublished M.Sc. thesis) -> P5D-05"),
 ("L-14", "GAO", "architecture-illustration 195-197: favourable conditions -> whether/when/how long/where; marginal -> whether to go and whether to delay; adverse -> halt; four types map to Gao's decision types",
  "The examined passages identify seven decisions: when to fish, where to fish, when to terminate a trip, how to fish, how to sell, joining the fishers' association and joining protests. A favourable/marginal/adverse collapse structure was not found in the examined passages.", "20, 26-29, 62-64",
  "\"when to terminate a trip\"", "NOT_FOUND in examined passages (collapse structure); mapping is a designer interpretation -> P5D-03"),
 ("L-15", "GAO", "architecture-illustration 203: under marginal conditions fishers still make go/no-go decisions",
  "Section 4.2.4 reports that adverse weather can halt trips altogether, force a change of location or end excursions prematurely; weather ranks highly for 'when to fish' and 'when to terminate a trip'.", "31, 64",
  "\"prematurely end their excursions\"", "PARTIAL: go/no-go supported; also documents trip shortening (duration adjustment) -> P5D-03"),
 ("L-16", "RAHIM", "architecture-illustration 203 / lock 81: under extreme weather fishers decide whether to go and whether to shift near shore, but do not attempt to optimise departure timing or trip duration",
  "Under extreme weather fishers fish near land or the coast with short fishing operations, trips fall to 2-3 per week from 5-6, and the SWOT lists minimal trip frequency and duration. The paper does not state that fishers avoid optimising timing or duration.",
  "6, 9", "\"fishing near the land or coast with short fishing operations\"", "CONFLICTING/OPEN: participation and near-shore shift supported; 'no duration optimisation' not stated; shorter operations documented -> P5D-04"),
 ("L-17", "RAHIM", "architecture-illustration 568: income IDR 656,000 -> 213,000 per trip and trip frequency halves",
  "Table 2 gives net income per trip IDR 656,264 (fishing season) and 213,372 (extreme weather); trips fall from 5-6 to 2-3 per week.", "6-7", "", "SUPPORTED_AS_DOCUMENTED ('halves' approximates 5-6 -> 2-3)"),
 ("L-18", "RAHIM", "(context) economic need and hazard",
  "The paper states that fishing in extreme weather is hazardous but household economic needs compel it; a SWOT threat notes 10 GT vessels cannot withstand severe weather.", "6, 10", "", "CONTEXT (Makassar, Indonesia; not Sabah)"),
]
OTHER = [
 ("C-01", "MET Malaysia Category 1/2 (wind 40/50 km/h; wave 3.5 m)", "appendix-c 448-465, 609; web links lines 452-455", "ORIGINAL_NOT_REVIEWED", "no local original; URLs not visited (Q2)"),
 ("C-02", "MET Malaysia Ribut Petir (> 20 mm/hr persisting beyond one hour)", "docs/canonical/finding-met-lower-boundary-gap.md lines 23, 37, 72", "ORIGINAL_NOT_REVIEWED", "quoted in frozen docs only (L6)"),
 ("C-03", "JPS/DID Infobanjir Light (1-10 mm)", "finding-met-lower-boundary-gap.md lines 53, 60, 70", "ORIGINAL_NOT_REVIEWED", "quoted in frozen docs only (L6)"),
 ("C-04", "COLREGs Rule 20(b)", "appendix-c C.2 g_t; CLAUDE.md", "ORIGINAL_NOT_REVIEWED", "navigation-lights boundary only"),
 ("C-05", "Yunus (2007)", "appendix-c 21; Yaakob p. 1-2, ref. list p. 15", "NOT_LOCATED", "reproduced in Yaakob Table 1 only"),
 ("C-06", "Dominguez-Pery et al. (2023)", "appendix-c 62", "CITATION_PRESENT_ONLY", "not opened (not authorised)"),
 ("C-07", "Ryu & Han (2025); Schrills et al. (2025)", "architecture-illustration 205", "CITATION_PRESENT_ONLY", "not opened"),
 ("C-08", "Yamin et al. (2025)", "appendix-c 29", "CITATION_PRESENT_ONLY", "not opened"),
 ("C-09", "NORDFORSK 1987 / IMO intact stability", "via Yaakob pp. 5-6", "SECONDARY_SUMMARY_ONLY", "as reported by Yaakob"),
 ("C-10", "UK Wolfson Unit capsize experiments", "via Jeong p. 13", "SECONDARY_SUMMARY_ONLY", "as reported by Jeong"),
]

# ------------------------------------------------------------------ assumption matrix
# (id, family, rq, fnd, clm, assumption, role, enters_at, examined, status, documented, relevance_to_target, implemented, sensitivity, inference, bounded_interpretation, restriction, decision, later_evidence, priority, locator)
A = [
 ("A5-001", "P5-01", "RQ2;RQ3", "FND-01;FND-02", "CLM-01", "The target population is small-scale (<10 GRT) fishers departing from Kota Kinabalu, represented by one site's hourly reanalysis cells", "domain normative", "dataset, estimand", "documentary report", "RESEARCHER_DEFINED",
  "YES (lock E, appendix-c C.1)", "NO Sabah fisher, vessel or departure data", "YES (site cells, SD-32)", "NOT TESTED (single site)", "site characterisation only", "hours at one site's grid cells", "no generalisation across Sabah", "", "Sabah vessel registry; departure records", "MEDIUM", "lock E; SD-32"),
 ("A5-002", "P5-01", "RQ1;RQ2", "FND-13;FND-31", "CLM-04;CLM-08", "Vessel class is defined by GRT (<10, 10-25, >25) following Yunus (2007) as reproduced in Yaakob Table 1", "definitional", "algorithm (TH[vessel])", "original PDF excerpt (Yaakob p. 1-2)", "DOCUMENTED_SOURCE",
  "YES (Yaakob Table 1; Yunus NOT_LOCATED)", "Peninsular Malaysia classification; Sabah fleet fit unverified", "YES", "YES (vessel rows SENS-016/017/056/057)", "class labels only", "classes are nominal ranges", "CLM-08 withheld (N-017)", "N-017", "Sabah GRT/LOA registry", "HIGH", "appendix-c 21-27; L-07"),
 ("A5-003", "P5-01", "RQ1;RQ2", "FND-31", "CLM-01;CLM-08", "The 1.0 m small-vessel CAUTION onset, stated by Jeong & Im for LOA under 10 m, applies to the <10 GRT class", "transferability", "algorithm g_o(small) onset", "original PDF excerpt (Jeong p. 15)", "TRANSFER_EXTRAPOLATED",
  "YES (Jeong Table 12: LOA criterion, 'restrictions or cautions')", "Korean hulls; length-based; no LOA-to-GRT mapping demonstrated", "YES (o >= 1.0)", "YES (O_C sweep; dominant driver)", "NOT JUSTIFIED as local calibration", "a literature length criterion applied to a tonnage class", "headline must carry the transfer caveat", "N-017", "fisheries/marine-safety expert review; local hull data", "CRITICAL", "appendix-c 607; SD-08; L-01"),
 ("A5-004", "P5-01", "RQ2", "FND-08;FND-09", "CLM-02", "Hs_KIMO (Korean capsize-risk height for minimum-stability vessels) corroborates thresholds for Malaysian/Sabah hulls", "transferability", "threshold provenance", "original PDF excerpt (Jeong p. 13-14)", "TRANSFER_EXTRAPOLATED",
  "YES (Eq. 6, Table 11)", "calibrated to Korean beam/length (0.88 factor); appendix-c 615 itself says not a direct numerical transfer", "NO (formula not in code)", "NOT TESTED", "corroboration of ranges only", "", "", "", "Malaysian hull geometry", "MEDIUM", "appendix-c 60, 615; L-02"),
 ("A5-005", "P5-01", "RQ1;RQ2", "FND-01;FND-06", "CLM-01;CLM-02", "The 1.25 m small-vessel UNSAFE onset is the operational ceiling demonstrated by Yaakob's Boat A", "transferability", "algorithm g_o(small) UNSAFE", "original PDF excerpt (Yaakob Tables 4, 7, 8)", "TRANSFER_EXTRAPOLATED",
  "PARTIAL: 1.25 m is the WMO SS3 band ceiling; the boat was tested at 0.875 m (pass) and 1.875 m (fail)", "one 6.54 m Johor hull, simulation at 9 kn", "YES (o > 1.25)", "YES (O_U 1.9 alternative in sourced envelope)", "NOT JUSTIFIED as demonstrated-safe at 1.25 m", "placement inside an untested interval (0.875-1.875 m)", "state as designer placement (SD-09)", "N-017", "seakeeping tests at intermediate Hs", "CRITICAL", "appendix-c 58, 568, 609; L-08; P5D-01"),
 ("A5-006", "P5-01", "RQ1", "FND-31", "CLM-08", "The hulls Yaakob tested belong to the <10 GRT class", "transferability", "threshold provenance", "original PDF excerpt (Yaakob Table 2)", "UNVERIFIED",
  "NO (no GRT reported; Boat B 5.03 m below the 5.5 m small-boat range)", "", "n/a", "NOT TESTED", "", "", "", "N-017", "tonnage of tested boats", "LOW", "L-11; P5D-08"),
 ("A5-007", "P5-01", "RQ2", "FND-13;FND-32", "CLM-04", "Medium 1.4 m onset (Hs_KIMO 10-15 m) and 2.8 m UNSAFE (interpolated) are defensible", "definitional", "algorithm g_o(medium)", "documentary report (appendix-c 611)", "RESEARCHER_DEFINED",
  "1.4 m DOCUMENTED (formula); 2.8 m NO source", "", "YES", "YES (SENS-016/056)", "medium figure low authority", "", "medium row reported as provisional", "N-018", "derivation rule or source", "MEDIUM", "appendix-c 611; SD-10/11"),
 ("A5-008", "P5-01", "RQ2", "FND-13", "CLM-04", "Big 1.5 m onset (Hs_KIMO 14-16 m) and 3.5 m UNSAFE (MET Cat 1 wave) apply", "definitional", "algorithm g_o(big)", "original PDF excerpt (Jeong Table 11: 14 m -> 1.43 m); MET not reviewed", "DOCUMENTED_SOURCE",
  "1.43 m at 14 m seen; 16 m value by formula only; 3.5 m ORIGINAL_NOT_REVIEWED", "", "YES", "YES (SENS-017/057)", "", "", "", "", "", "LOW", "appendix-c 607; SD-12/13; L-02"),
 ("A5-009", "P5-01", "RQ2", "FND-01;FND-06", "CLM-01", "Reanalysis significant wave height at a grid cell represents the sea state a departing vessel meets", "transferability", "dataset", "documentary report", "TRANSFER_EXTRAPOLATED",
  "sources define Hs at sea; grid-cell Hs is modelled, offshore", "nearshore conditions may differ", "YES (wave column)", "PARTIAL (two products differ: FND-12)", "", "", "", "", "nearshore observations", "HIGH", "SD-32; P1 07"),
 ("A5-010", "P5-01", "all", "", "CLM-12", "Threshold appropriateness for Sabah fishers has been confirmed by experts", "domain normative", "claim", "not inspected (no record exists)", "UNVERIFIED",
  "NO expert elicitation recorded", "", "n/a", "n/a", "NOT JUSTIFIED", "", "never claim expert confirmation", "", "structured expert elicitation", "CRITICAL", "lock P"),
 ("A5-011", "P5-02", "RQ2;RQ3", "FND-11;FND-20", "CLM-02;CLM-06", "Wind CAUTION > 21.6 kn = MET Cat 1 onset (40 km/h)", "definitional", "algorithm g_w", "documentary report + code as text (P4 T02)", "DOCUMENTED_SOURCE",
  "YES (appendix-c 463); original ORIGINAL_NOT_REVIEWED", "MET marine criterion, not vessel-specific", "YES (strict >)", "YES (W_C 18-25 no effect)", "", "", "", "", "", "LOW", "appendix-c 463; SD-01"),
 ("A5-012", "P5-02", "RQ2", "FND-11", "CLM-02", "Wind UNSAFE > 27.0 kn = MET Cat 2 onset (50 km/h)", "definitional", "algorithm g_w", "documentary report", "DOCUMENTED_SOURCE", "YES (appendix-c 465); ORIGINAL_NOT_REVIEWED", "", "YES", "NOT TESTED (no W_U sweep)", "", "", "", "", "", "LOW", "appendix-c 465; SD-02"),
 ("A5-013", "P5-02", "RQ2", "FND-11", "CLM-02", "The classifier reads sustained 10 m wind, not gusts", "definitional", "algorithm g_w", "documentary report", "RESEARCHER_DEFINED", "YES (SD-03; CLAUDE.md Q1)", "", "YES", "NOT TESTED", "", "", "", "", "", "LOW", "SD-03"),
 ("A5-014", "P5-02", "RQ2", "FND-10", "CLM-02;CLM-08", "Rain CAUTION > 10.0 mm/hr = JPS/DID Infobanjir Light upper limit", "definitional", "algorithm g_r", "documentary report (finding-met-lower-boundary-gap.md 53, 60, 70)", "DOCUMENTED_SOURCE",
  "quoted as 'Light 1-10 mm'; ORIGINAL_NOT_REVIEWED (L6)", "an intensity class used as a hazard onset", "YES (strict >)", "YES (R_C 5.0-19.9: < 0.8 pp)", "low leverage on headline", "", "record SD-04 class only; N-017", "N-017", "", "MEDIUM", "SD-04"),
 ("A5-015", "P5-02", "RQ2", "FND-10", "CLM-02", "Rain UNSAFE > 20.0 mm/hr = MET Ribut Petir trigger", "definitional", "algorithm g_r", "documentary report (finding-met-lower-boundary-gap.md 23, 37, 72)", "CONFLICTING",
  "quoted trigger is '> 20 mm/hr persisting beyond one hour'; ORIGINAL_NOT_REVIEWED", "single hourly value used without persistence condition", "YES (strict > on one hourly value)", "NOT TESTED", "", "", "", "N-017", "", "LOW", "SD-05; P5D-06"),
 ("A5-016", "P5-02", "RQ2", "", "CLM-02", "Hourly precipitation accumulation (mm per hourly record) equals an intensity in mm/hr", "data access", "algorithm g_r input", "P2 02 contract matrix", "RESEARCHER_DEFINED", "YES (P2 02 input column)", "", "YES", "NOT TESTED", "", "", "", "", "", "LOW", "P2 02"),
 ("A5-017", "P5-02", "RQ2", "", "CLM-02", "Provider weather codes 95/96/99 force UNSAFE; an absent code is non-escalating", "implementation", "algorithm g_r (kappa)", "documentary report + P2 06 FS-04", "RESEARCHER_DEFINED", "YES (SD-06 IMPLEMENTATION_DEFINED; appendix-c C.2.0.4a)", "", "YES", "NOT TESTED", "", "", "", "", "", "LOW", "SD-06"),
 ("A5-018", "P5-02", "RQ1", "FND-30", "CLM-07", "Wave onset inclusive, wind/rain onsets strict, UNSAFE strict", "definitional", "algorithm", "code as text (P4 T02-T04)", "RESEARCHER_DEFINED", "YES (SD-15)", "", "YES", "NOT TESTED", "", "", "", "", "", "LOW", "SD-15; FND-30"),
 ("A5-019", "P5-02", "all", "FND-01", "CLM-01;CLM-12", "Warning and hydrodynamic thresholds approximate local realised harm", "empirical", "claim", "documentary report", "UNVERIFIED", "NO (no incident calibration)", "", "n/a", "n/a", "NOT JUSTIFIED", "", "no safety or risk reading of occupancy", "", "incident data", "CRITICAL", "lock P; finding-met-hydrodynamic-gap.md"),
 ("A5-020", "P5-02", "RQ1", "FND-29", "CLM-08", "MET criteria state where categories end, not where caution begins; the designer fills the gap below", "definitional", "threshold provenance", "documentary report", "DOCUMENTED_SOURCE", "YES (finding-met-lower-boundary-gap.md; CLAUDE.md)", "", "n/a", "n/a", "", "", "record only", "N-017", "", "LOW", "finding-met-lower-boundary-gap.md 47-72"),
 ("A5-021", "P5-03", "RQ1;RQ3", "FND-21", "CLM-06;CLM-07", "The marine-warning component is structurally unavailable (D = {m}) and pinned SAFE", "data access", "algorithm g_m", "code as text (P4 T05)", "RESEARCHER_DEFINED", "YES (SD-21)", "", "YES (constant SAFE)", "n/a", "lower bound only", "", "never state warnings were absent", "", "MET warning archive", "HIGH", "SD-21; FND-21"),
 ("A5-022", "P5-03", "RQ2", "FND-21", "CLM-01", "With g_m pinned SAFE, the classified state is a weak directional lower bound on the state with true warnings (max aggregation, other components fixed)", "statistical", "estimand", "formal text", "DIRECTLY_VERIFIED_WITHIN_RECORD",
  "YES (max-severity is monotone)", "", "YES", "n/a", "directional only; not a measured undercount", "", "no correction factor", "", "", "MEDIUM", "appendix-c C.2; P4 S-06"),
 ("A5-023", "P5-03", "RQ1;RQ2", "FND-38;FND-26", "CLM-07", "Missing wind/rain/wave rows are resolved to UNSAFE (fail-safe)", "implementation", "dataset, algorithm", "code as text (P4 T01); P2 06 FS-01..03", "NOT_IMPLEMENTED", "YES (formal C.1b.1)", "", "NO (rows dropped)", "n/a", "", "", "DSC-P2-01 carried", "", "", "HIGH", "SD-22/23; DSC-P2-01"),
 ("A5-024", "P5-03", "RQ1", "FND-26", "CLM-07", "Invalid and stale observations resolve to bottom (range and freshness)", "implementation", "algorithm", "P2 06 FS-05/06", "NOT_IMPLEMENTED", "YES (C.2.0.3/C.2.0.4); age_i unspecified (SD-24)", "", "NO", "n/a", "", "", "DSC-P2-02", "", "", "HIGH", "SD-24; DSC-P2-02"),
 ("A5-025", "P5-03", "RQ1", "FND-26", "CLM-07", "An unconfigured vessel causes a startup refusal", "implementation", "algorithm", "P2 06 FS-10", "NOT_IMPLEMENTED", "YES (C.2.0.6)", "", "NO (KeyError)", "n/a", "", "", "DSC-P2-03", "", "", "MEDIUM", "DSC-P2-03"),
 ("A5-026", "P5-03", "RQ2", "", "CLM-01", "Official warnings capture small-vessel risk", "empirical", "claim", "original PDF excerpt (Jeong p. 2, Korea)", "UNVERIFIED",
  "Korean context: 82% of 2017-2022 capsizings on no-warning days", "Korea, not Sabah", "n/a", "n/a", "motivates vessel-specific thresholds; no local evidence", "", "", "", "Sabah incident and warning records", "MEDIUM", "L-03"),
 ("A5-027", "P5-04", "RQ2", "FND-14;FND-33", "CLM-05", "Sunrise/sunset come from the frozen solar artefact (UTC+8, 5.98 N 116.01 E)", "data access", "algorithm g_t", "documentary report + P1 lineage", "DIRECTLY_VERIFIED_WITHIN_RECORD", "YES (CLAUDE.md; P1-09: 1,827 rows, no gaps)", "", "YES", "n/a", "", "", "", "", "", "LOW", "P1 03 P1-09"),
 ("A5-028", "P5-04", "RQ2", "FND-33", "CLM-05", "Judging each hourly bucket at its start instant is adequate", "implementation", "algorithm g_t", "code as text (P4 T07, T08)", "RESEARCHER_DEFINED", "YES (SD-19)", "06:00 bucket counts UNSAFE whenever sunrise is after 06:00 (55 / 33 daylight slots)", "YES", "NOT TESTED", "direction: more UNSAFE at 06:00", "", "", "", "", "LOW", "SD-19; FND-33"),
 ("A5-029", "P5-04", "RQ2", "FND-14;FND-22", "CLM-05", "Night => UNSAFE is a conservative governance policy, not a physical determination", "domain normative", "algorithm g_t", "documentary report", "RESEARCHER_DEFINED", "YES (SD-17; COLREGs 20(b) ORIGINAL_NOT_REVIEWED)", "", "YES", "YES (daylight-only denominator)", "headline is conditional on it", "", "always disclose", "", "", "HIGH", "SD-16/17"),
 ("A5-030", "P5-04", "RQ2", "FND-01", "CLM-01", "05:00-09:00 is the departure window", "domain normative", "estimand", "documentary report", "RESEARCHER_DEFINED", "YES (SD-30)", "no observed departure times (no AIS)", "YES", "NOT TESTED", "", "", "", "", "AIS or survey departure times", "MEDIUM", "SD-30"),
 ("A5-031", "P5-04", "RQ2", "FND-14", "CLM-05", "The daylight-only denominators are an independent classified cohort", "statistical", "estimand", "saved P2 counts", "NOT_APPLICABLE", "saved P2 slot counts (5,536 = 0+55+3x1,827; 3,594 = 0+33+3x1,187)", "", "n/a", "n/a", "arithmetic over saved slots", "", "", "", "", "LOW", "FND-14"),
 ("A5-032", "P5-05", "RQ2;RQ3", "FND-35", "CLM-01", "Inputs represent information available at decision time", "data access", "dataset", "Step 2 D-08", "UNVERIFIED", "NO (reanalysis, not issued forecasts)", "", "n/a", "n/a", "hindsight replay only", "", "every replay number carries this", "", "issued-forecast archive", "CRITICAL", "FND-35; Q6"),
 ("A5-033", "P5-05", "all", "FND-36", "CLM-01", "Provider identity and acquisition chain are authentic", "data access", "dataset", "Step 2 D-07; P1", "UNVERIFIED", "documented only (D-018)", "", "n/a", "n/a", "byte integrity only", "", "", "", "A18.4 acquisition (HOLD)", "HIGH", "FND-36"),
 ("A5-034", "P5-05", "RQ2", "FND-12", "CLM-03", "Wind and wave cells are co-located (7.20 km PRIMARY vs 2.73 km RESOLUTION)", "data access", "dataset", "saved P1 rows P1-07-39/40", "DIRECTLY_VERIFIED_WITHIN_RECORD", "YES (metadata distances)", "co-location differs between configurations", "YES", "PARTIAL (FND-12 contrast)", "confound, not attribution", "", "", "", "", "MEDIUM", "P1 03 P1-07-39/40"),
 ("A5-035", "P5-05", "RQ2", "FND-02;FND-37;FND-38", "CLM-01", "Complete-case analysis (11 RES rows dropped, 5 in window) does not bias the denominator", "statistical", "estimand", "saved P1 rows", "DIRECTLY_VERIFIED_WITHIN_RECORD", "YES (5,935 vs 5,940 counterfactual 4.4781%)", "", "YES (drop rule)", "YES (D-016 illustration)", "negligible here", "", "never mix 5,935 and 5,940", "", "", "LOW", "FND-37/38"),
 ("A5-036", "P5-05", "RQ2", "FND-02", "CLM-01", "PRIMARY (2020-2024) and RESOLUTION (Oct 2021-2024) periods are comparable", "statistical", "estimand", "saved P1 rows", "DIRECTLY_VERIFIED_WITHIN_RECORD", "YES (period bounds)", "different lengths and seasons covered", "n/a", "YES (common period)", "", "", "", "", "", "LOW", "P1 03"),
 ("A5-037", "P5-06", "RQ2", "FND-12", "CLM-03", "The common-period contrast isolates a resolution or wave-model effect", "statistical", "estimand", "saved Step 4 rows; P3/P4", "CONFLICTING",
  "383 IMPORTED_FROZEN_RESULT; terms order-dependent", "wave product, grid, period and co-location vary together", "n/a", "YES (sequential)", "NOT JUSTIFIED as causal", "configuration sensitivity only", "no 'resolution effect'", "", "", "HIGH", "FND-12; DSC07-17"),
 ("A5-038", "P5-07", "RQ1;RQ2", "FND-04", "CLM-09", "The four types {Go, Delay, DepartureTime, Duration} correspond to fishers' decision types documented by Gao (2024)", "domain normative", "A_AI definition", "original PDF excerpt (Gao p. 20, 26-29, 62-64)", "RESEARCHER_DEFINED",
  "PARTIAL: Gao lists when to fish, where to fish, when to terminate a trip, how to fish, how to sell, joining FA and protests", "Penang; unpublished thesis", "YES (FULL set)", "n/a", "designer mapping, partly grounded", "", "", "", "expert validation of the vocabulary", "HIGH", "SD-28; L-14"),
 ("A5-039", "P5-07", "RQ1;RQ2", "FND-04", "CLM-09", "Under marginal conditions fishers' decisions collapse to whether to go and whether to delay (Gao)", "behavioural", "A_AI(CAUTION) rationale", "original PDF excerpt (Gao p. 20, 31)", "CONFLICTING",
  "collapse structure NOT_FOUND in examined passages; adverse weather can also end trips prematurely", "Penang", "n/a", "n/a", "NOT JUSTIFIED from examined passages", "", "", "", "expert elicitation question EQ-01", "HIGH", "architecture-illustration 195-203; L-14, L-15; P5D-03"),
 ("A5-040", "P5-07", "RQ1;RQ2", "FND-04", "CLM-09", "Under extreme weather fishers do not optimise departure timing or trip duration (Rahim)", "behavioural", "A_AI(CAUTION) rationale", "original PDF excerpt (Rahim p. 6, 9)", "CONFLICTING",
  "not stated; shorter near-shore operations and fewer trips are documented", "Makassar, Indonesia", "n/a", "n/a", "NOT JUSTIFIED as stated", "", "", "", "expert elicitation question EQ-02", "HIGH", "architecture-illustration 203; lock 81; L-16; P5D-04"),
 ("A5-041", "P5-07", "RQ1", "FND-04", "CLM-09", "Fishers adjust (shorten) trips under adverse weather", "behavioural", "A_AI(CAUTION) content", "original PDF excerpts (Gao p. 31; Rahim p. 6, 9)", "DOCUMENTED_SOURCE",
  "YES in examined passages (Gao: excursions ended prematurely; Rahim: short near-shore operations)", "Penang and Makassar context; not Sabah", "n/a", "n/a", "removing Duration at CAUTION may conflict with documented adaptation", "", "record as OPEN tension, not a decision", "", "Sabah fisher evidence; EQ-02", "HIGH", "L-15; L-16"),
 ("A5-042", "P5-07", "RQ1", "FND-34", "CLM-09;CLM-11", "'Go' under CAUTION is read as a conditional possibility (with a caution qualifier), not as clearance", "behavioural", "advisory content", "documentary report (architecture-illustration 207-209)", "RESEARCHER_DEFINED", "YES (design text)", "no user evidence", "NO (no qualifier in prototype output; only Delay generated)", "n/a", "", "", "", "", "EQ-03 usability study", "HIGH", "architecture-illustration 207"),
 ("A5-043", "P5-07", "RQ1", "FND-34", "CLM-11", "'Delay' can be advised meaningfully without a forecast of improvement", "implementation", "advisory content", "saved Batch 5 artefacts", "NOT_IMPLEMENTED", "Delay generated without forecast input; R-SAFE-001 deferred", "", "PARTIAL (synthetic)", "n/a", "", "", "", "", "forecast input", "MEDIUM", "FND-34"),
 ("A5-044", "P5-07", "RQ1", "", "CLM-09", "Precision advice is less reliable under elevated conditions and anchors users (Ryu & Han 2025; Schrills et al. 2025)", "behavioural", "A_AI(CAUTION) rationale", "not inspected", "UNVERIFIED", "CITATION_PRESENT_ONLY", "", "n/a", "n/a", "", "", "", "", "", "MEDIUM", "architecture-illustration 205"),
 ("A5-045", "P5-07", "RQ1", "", "CLM-07", "Human authority is unconditional in every state; restricting AI scope does not transfer authority", "domain normative", "architecture", "documentary report", "DOCUMENTED_SOURCE", "YES (architecture-illustration 149; appendix-c C.8.2)", "", "n/a (no deployed UI)", "n/a", "", "", "", "", "", "LOW", "architecture-illustration 149"),
 ("A5-046", "P5-07", "RQ1", "", "CLM-12", "Economic pressure to fish is distinct from meteorological safety", "domain normative", "interpretation", "original PDF excerpt (Rahim p. 6)", "DOCUMENTED_SOURCE", "YES (Rahim: hazardous but economically compelled)", "Makassar", "n/a", "n/a", "never read economic need as safety", "", "", "", "", "MEDIUM", "L-18"),
 ("A5-047", "P5-07", "RQ2", "FND-04", "CLM-09", "Delta_L2 can evaluate whether {Go, Delay} is appropriate", "statistical", "estimand", "P3 A04; P4 S-03", "CONFLICTING", "NO: identical for 15 of 16 subsets (P3D-09)", "", "n/a", "n/a", "NOT JUSTIFIED", "", "P3D-09 leads RQ2", "", "a proposal-level or human study", "CRITICAL", "P3D-09"),
 ("A5-048", "P5-08", "RQ1", "FND-31", "CLM-08", "Jeong & Im is a Korean study (66 capsizings 1999-2022, under 24 m LOA, Korean 15 t / 3 m regime)", "transferability", "threshold provenance", "original PDF excerpt", "DOCUMENTED_SOURCE", "YES", "context only", "n/a", "n/a", "", "", "", "", "", "LOW", "L-01..L-06"),
 ("A5-049", "P5-08", "RQ1", "FND-31", "CLM-08", "Yaakob et al. is two simulated Johor hulls under NORDFORSK criteria", "transferability", "threshold provenance", "original PDF excerpt", "DOCUMENTED_SOURCE", "YES (sample of two; simulation)", "Peninsular Malaysia", "n/a", "n/a", "", "", "", "", "", "LOW", "L-07..L-12"),
 ("A5-050", "P5-08", "RQ1", "", "CLM-09", "Gao (2024) is peer-reviewed evidence", "domain normative", "citation", "original PDF excerpt (Gao p. 2)", "CONFLICTING", "unpublished M.Sc. thesis (certification page)", "Penang", "n/a", "n/a", "weight as qualitative thesis evidence", "", "", "", "", "LOW", "L-13; P5D-05"),
 ("A5-051", "P5-08", "RQ1", "", "CLM-09", "Rahim et al. (2024) is Sabah-relevant evidence", "transferability", "citation", "original PDF excerpt (Rahim p. 2-4)", "TRANSFER_EXTRAPOLATED", "Makassar City (Indonesia), 79 respondents", "not Sabah", "n/a", "n/a", "context only", "", "", "", "", "MEDIUM", "L-16..L-18"),
 ("A5-052", "P5-08", "all", "", "", "MET, JPS/DID and COLREGs originals were reviewed", "data access", "citation", "not inspected", "UNVERIFIED", "ORIGINAL_NOT_REVIEWED (Q2); Yunus NOT_LOCATED", "", "n/a", "n/a", "", "", "", "", "official documents", "MEDIUM", "C-01..C-05"),
 ("A5-053", "P5-09", "RQ2;RQ3", "FND-17", "CLM-01", "Hourly records are independent observations", "statistical", "estimand", "Step 4 B-08", "CONFLICTING", "NO (serial correlation)", "", "n/a", "n/a", "no CI, p-value or n of independent events", "", "", "", "event-level analysis (future)", "HIGH", "FND-17"),
 ("A5-054", "P5-09", "RQ2", "FND-17", "CLM-01", "201 days / 85-123 independent events is an effective sample size", "statistical", "estimand", "search of saved artefacts (P4 IMP-06)", "UNVERIFIED", "NOT_VERIFIED / UNCOMPUTED", "", "n/a", "n/a", "", "", "", "", "", "LOW", "P4D-03"),
 ("A5-055", "P5-09", "RQ2", "FND-06", "CLM-02", "The deterministic sensitivity envelope expresses uncertainty", "statistical", "estimand", "saved Step 4 rows", "CONFLICTING", "NO (range over configurations, not a CI)", "", "n/a", "YES", "", "", "", "", "", "MEDIUM", "FND-06"),
 ("A5-056", "P5-10", "RQ1;RQ2", "FND-25", "CLM-07", "C3 represents Flehmig et al.'s method", "definitional", "baseline", "code as text", "CONFLICTING", "NO (simplified mask port only)", "", "YES (C3 = C1)", "n/a", "structural identity", "", "", "", "", "MEDIUM", "FND-25; SD-34"),
 ("A5-057", "P5-10", "separate", "FND-15", "CLM-10", "The simulated B2 advisor approximates real proposal behaviour", "behavioural", "estimand (I_CF)", "saved A18.2 outputs", "UNVERIFIED", "simulated heuristic", "", "n/a", "n/a", "", "", "withheld", "D-009", "", "MEDIUM", "FND-15"),
 ("A5-058", "P5-11", "RQ1", "FND-28", "CLM-07", "Safety Dominance holds end to end", "implementation", "architecture", "P2 06/08; P4 S-11/S-14", "NOT_IMPLEMENTED", "holds only for a caller-supplied S; no L2->L3 interface", "", "PARTIAL", "n/a", "", "", "P3D-10 leads RQ1", "", "integrated pipeline tests", "CRITICAL", "P3D-10; DSC-P2-04"),
 ("A5-059", "P5-11", "RQ1", "FND-28;FND-34", "CLM-07;CLM-11", "139 Layer 3 tests and 292 synthetic episodes establish operational safety", "implementation", "claim", "P2 08; Batch 5", "CONFLICTING", "NO (engine/rule tests; synthetic; Delay only; no coverage)", "", "PARTIAL", "n/a", "engineering evidence only", "", "", "", "", "HIGH", "FND-28/34"),
 ("A5-060", "P5-11", "all", "", "CLM-12", "Human outcomes (trust, compliance, overrides, incidents) are observed", "behavioural", "claim", "not inspected (none exist)", "UNVERIFIED", "NO data", "", "n/a", "n/a", "proposed safety only", "", "", "", "field study", "CRITICAL", "lock P"),
 ("A5-061", "P5-12", "RQ3", "FND-11;FND-20;FND-21;FND-22", "CLM-06", "Wind's non-binding is data-specific while g_t and g_m zeros are structural", "statistical", "interpretation", "P4 06 register", "DIRECTLY_VERIFIED_WITHIN_RECORD", "YES (P4 NR-01..NR-05)", "", "YES", "YES (W_C sweep)", "", "", "never call wind 'structural zero' (P4D-02)", "", "", "MEDIUM", "P4D-02"),
 ("A5-062", "P5-12", "RQ3", "FND-18", "CLM-06", "Wave dominance at this site implies other components are unnecessary elsewhere", "transferability", "interpretation", "P4 03", "CONFLICTING", "NO (site- and record-specific)", "", "n/a", "NOT TESTED (no other sites)", "", "", "", "", "multi-site replay", "MEDIUM", "FND-18"),
 ("A5-063", "P5-12", "none", "", "", "Excluded experiments (EXP-17, -18, -20, -21) are RQ evidence", "statistical", "scope", "P3 03", "NOT_APPLICABLE", "excluded (P3 D-026)", "", "n/a", "n/a", "", "", "", "", "", "LOW", "P3 03"),
]
EQ = [("EQ-01", "Under conditions classified CAUTION at Kota Kinabalu, which decisions do small-scale fishers still make (go, delay, timing, duration, location)?", "A5-039"),
      ("EQ-02", "Is shortening a trip a protective adaptation that Duration advice should support at CAUTION, or should it be withheld?", "A5-040; A5-041"),
      ("EQ-03", "How do fishers interpret a 'Go' advisory under CAUTION, and does a qualifier change behaviour?", "A5-042"),
      ("EQ-04", "Are 1.0 m / 1.25 m significant-wave thresholds appropriate for Sabah <10 GRT hulls?", "A5-003; A5-005"),
      ("EQ-05", "What medium-vessel UNSAFE boundary is defensible?", "A5-007")]

hdr = ["id", "family", "rq", "findings", "claims", "assumption", "role", "enters_at", "examined", "p5_status", "D1_documented", "D2_relevance_to_target", "D3_implemented", "D4_sensitivity_tested",
       "D5_inference_justified", "bounded_interpretation", "downstream_restriction", "unresolved_decision", "evidence_needed_later", "priority", "locator", "p4_verdicts_verbatim"]
wcsv("03_ASSUMPTION_EVIDENCE_LIMITATION_MATRIX.csv", hdr, [list(a) + [v4(a[3])] for a in A])
st, pr = {}, {}
for a in A:
    st[a[9]] = st.get(a[9], 0) + 1
    pr[a[19]] = pr.get(a[19], 0) + 1

# ------------------------------------------------------------------ 04 thresholds and vessel transfer
T = [
 ("g_w CAUTION", "w > 21.6 kn (strict)", "MET Malaysia Cat 1 onset 40 km/h", "appendix-c 463", "ORIGINAL_NOT_REVIEWED", "SD-01", "n/a", "PROVISIONAL (documented)"),
 ("g_w UNSAFE", "w > 27.0 kn (strict)", "MET Malaysia Cat 2 onset 50 km/h", "appendix-c 465", "ORIGINAL_NOT_REVIEWED", "SD-02", "n/a", "PROVISIONAL (documented)"),
 ("g_r CAUTION", "r > 10.0 mm/hr (strict)", "JPS/DID Infobanjir Light upper limit", "finding-met-lower-boundary-gap.md 53, 70", "ORIGINAL_NOT_REVIEWED (quoted 'Light 1-10 mm')", "SD-04", "n/a", "PROVISIONAL; intensity class as hazard onset"),
 ("g_r UNSAFE", "r > 20.0 mm/hr (strict) or kappa = 1", "MET Ribut Petir trigger", "finding-met-lower-boundary-gap.md 23, 37", "ORIGINAL_NOT_REVIEWED (quoted with 'persisting beyond one hour')", "SD-05; SD-06", "n/a", "PROVISIONAL; persistence condition not applied (P5D-06)"),
 ("g_o small CAUTION", "o >= 1.0 m (inclusive)", "Jeong & Im Table 12 (LOA < 10 m: restrictions or cautions at Hs >= 1 m)", "appendix-c 607", "ORIGINAL_EXCERPT_REVIEWED (Jeong p. 15)", "SD-08", "LOA criterion applied to <10 GRT; Korean hulls", "PROVISIONAL (transfer)"),
 ("g_o small UNSAFE", "o > 1.25 m (strict)", "Yaakob Boat A, WMO SS3 band ceiling", "appendix-c 568, 609", "ORIGINAL_EXCERPT_REVIEWED (Yaakob pp. 7-8)", "SD-09", "one 6.54 m Johor hull, no GRT; tested 0.875 pass / 1.875 fail", "PROVISIONAL (designer placement; P5D-01)"),
 ("g_o medium CAUTION", "o >= 1.4 m", "Hs_KIMO 10-15 m LOA (1.13-1.48 m)", "appendix-c 611", "ORIGINAL_EXCERPT_REVIEWED (Jeong Eq. 6, Table 11)", "SD-10", "Korean geometry", "PROVISIONAL"),
 ("g_o medium UNSAFE", "o > 2.8 m", "interpolation (no source)", "appendix-c 611", "NOT_LOCATED", "SD-11", "n/a", "UNGROUNDED (N-018)"),
 ("g_o big CAUTION", "o >= 1.5 m", "Hs_KIMO 14-16 m (1.43-1.58 m)", "appendix-c 607", "ORIGINAL_EXCERPT_REVIEWED (14 m -> 1.43 m seen; 16 m by formula)", "SD-12", "Korean geometry", "PROVISIONAL"),
 ("g_o big UNSAFE", "o > 3.5 m", "MET Cat 1 maximum wave height", "appendix-c 607", "ORIGINAL_NOT_REVIEWED", "SD-13", "n/a", "PROVISIONAL"),
 ("v classes", "small < 10, medium 10-25, big > 25 GRT", "Yunus (2007) via Yaakob Table 1", "appendix-c 21-27", "ORIGINAL_EXCERPT_REVIEWED (Yaakob p. 2); Yunus NOT_LOCATED", "SD-14", "nominal LOA 5.5-10 / 7.5-15 / 11-25 m overlapping; tested hulls lack GRT", "PROVISIONAL"),
 ("g_t", "SAFE iff sunrise <= t < sunset (hour start)", "COLREGs Rule 20(b) boundary (lights)", "appendix-c C.2; CLAUDE.md", "ORIGINAL_NOT_REVIEWED", "SD-16; SD-17; SD-19", "policy, not physical", "RESEARCHER_DEFINED policy"),
]
wcsv("04_THRESHOLDS_AND_VESSEL_TRANSFER.csv", ["parameter", "value_and_operator", "attributed_source", "frozen_locator", "original_read_status", "sd_inventory_row (N-017 decides)", "transfer_limits", "p5_status"], T)

# ------------------------------------------------------------------ 05-08
D5 = [
 ("Decision-time information", "reanalysis, no issued forecasts", "UNVERIFIED by construction (Q6)", "FND-35; A5-032"),
 ("Provider identity", "documented, not authenticated", "UNVERIFIED (D-018)", "FND-36; A5-033"),
 ("Marine warnings", "no archive; g_m pinned SAFE", "structural exclusion; lower bound", "FND-21; A5-021/022"),
 ("Missing w/r/o", "11 RES rows dropped (5 in window)", "NOT_IMPLEMENTED fail-safe; complete-case 5,935", "FND-37/38; A5-023/035"),
 ("Daylight", "hour judged at start; 05:00 never daylight; 06:00 55/33", "RESEARCHER_DEFINED policy", "FND-14/33; A5-027..031"),
 ("Grid co-location", "7.20 km PRIMARY vs 2.73 km RESOLUTION", "confound for configuration contrast", "P1-07-39/40; A5-034"),
 ("Periods", "2020-2024 vs 2021-10-01T11:00-2024", "different coverage", "A5-036"),
 ("Precipitation", "hourly accumulation used as mm/hr; no persistence condition", "RESEARCHER_DEFINED / CONFLICTING", "A5-015/016"),
 ("Wave", "grid-cell significant wave height", "TRANSFER_EXTRAPOLATED to departing vessel", "A5-009"),
]
wcsv("05_DATA_PROVENANCE_TEMPORAL_LIMITS.csv", ["item", "record_state", "p5_status", "links"], D5)
D6 = [
 ("C0", "FULL everywhere", "no governance", "identity baseline", "", ""),
 ("C1", "FULL / FULL / EMPTY", "participation-only", "identity baseline", "", ""),
 ("C2", "FULL / {Go, Delay} / EMPTY", "proposed graduated scope", "RESEARCHER_DEFINED (SD-29); rationale partly CONFLICTING with examined Gao/Rahim passages (P5D-03, P5D-04)", "Delta_L2 cannot test it (P3D-09)", "EQ-01, EQ-02"),
 ("C3", "= C1", "simplified Flehmig-style port", "not a replication", "", ""),
 ("Go", "available in SAFE and CAUTION", "read as conditional possibility under CAUTION", "RESEARCHER_DEFINED; qualifier not implemented in prototype", "no user evidence", "EQ-03"),
 ("Delay", "available in SAFE and CAUTION", "no forecast of improvement", "NOT_IMPLEMENTED (forecast input)", "prototype generates Delay only", ""),
 ("DepartureTime", "SAFE only", "precision guidance", "rationale cites Ryu & Han, Schrills (CITATION_PRESENT_ONLY)", "unreachable in prototype", ""),
 ("Duration", "SAFE only", "precision guidance", "examined Gao p. 31 and Rahim p. 6, 9 document trip shortening under adverse weather -> OPEN tension", "unreachable in prototype", "EQ-02"),
 ("Human authority", "unconditional", "AI restriction does not transfer authority", "DOCUMENTED_SOURCE (design)", "", ""),
]
wcsv("06_POLICY_ADVISORY_CONTENT_VALIDITY.csv", ["element", "mask_or_rule", "meaning", "evidence_or_gap", "evaluation_limit", "expert_question"], D6 + [(e[0], "", e[1], "expert-elicitation question (no expert consulted)", "", e[2]) for e in EQ])
D7 = [
 ("Delta_L2 identity", "= P(S = CAUTION) for any strict subset of FULL (15 of 16)", "IDENTITY", "P3D-09; A5-047"),
 ("C1 = C3", "zero divergence by definition", "IDENTITY", "FND-25; A5-056"),
 ("Configuration contrast", "+1.9713 / -0.6404 pp, order-dependent, confounded", "NOT CAUSAL", "FND-12; A5-037"),
 ("Serial dependence", "hourly records not independent", "NO CI / test", "FND-17; A5-053"),
 ("Event counts", "201 days / 85-123 events", "NOT_VERIFIED", "P4D-03; A5-054"),
 ("Deterministic envelope", "configuration range, not uncertainty", "SCOPE", "A5-055"),
 ("Observed outcomes", "no recommendations, incidents, trips or human responses", "ABSENT", "FND-16; A5-060"),
 ("Simulated binding", "B2 227/9,135", "WITHHELD (D-009)", "FND-15; A5-057"),
]
wcsv("07_CAUSAL_ESTIMAND_AND_STATISTICAL_LIMITS.csv", ["item", "statement", "status", "links"], D7)
D8 = [
 ("Ideal totality C.1", "SPECIFIED; executed over complete-case valid rows", "T-FORMAL + T-P2", "A5-022"),
 ("Operational totality / fail-safe C.1b", "SPECIFIED; NOT_IMPLEMENTED for w/r/o", "T-FORMAL + T-P2", "A5-023; DSC-P2-01"),
 ("Range / freshness", "SPECIFIED; NOT_IMPLEMENTED; age_i unspecified", "T-P2", "A5-024; DSC-P2-02"),
 ("Startup refusal", "SPECIFIED; NOT_IMPLEMENTED", "T-P2", "A5-025; DSC-P2-03"),
 ("Nesting C.2", "true by definition", "IDENTITY_BY_CONSTRUCTION", "FND-27"),
 ("Safety Dominance C.3", "caller-supplied S only; not connected", "T-FORMAL + T-P2 + SYNTHETIC", "A5-058; P3D-10; DSC-P2-04"),
 ("Layer 3 tests", "139/139 engine/rule; no coverage", "T-P2", "A5-059"),
 ("Batch 5", "292 synthetic episodes; Delay only", "SYNTHETIC_OR_SIMULATED", "FND-34; A5-043"),
 ("Reasons annotations", "SPECIFIED; NOT_IMPLEMENTED", "T-DOC", "appendix-c C.2.0.8"),
 ("Go caution qualifier", "designed; not in prototype output", "T-DOC", "A5-042"),
]
wcsv("08_IMPLEMENTATION_VS_FORMAL_VALIDITY.csv", ["property", "status", "evidence_tier", "links"], D8)

# ------------------------------------------------------------------ 09 literature
rows = []
for k, (cite, path, venue, pop, pages) in PDFS.items():
    h = HASH[path]
    rows.append(["SOURCE", k, cite, path, h["sha256"], h["bytes"], BLOB.get(path, ""), venue, pop, pages, "ORIGINAL_EXCERPT_REVIEWED", "", "", ""])
for l in LIT:
    rows.append(["PASSAGE", l[0], PDFS[l[1]][0], PDFS[l[1]][1], "", "", "", "", "", l[4], "ORIGINAL_EXCERPT_REVIEWED", l[2], l[3] + (f" Excerpt: {l[5]}" if l[5] else ""), l[6]])
for c in OTHER:
    rows.append(["OTHER_CITATION", c[0], c[1], c[2], "", "", "", "", "", "", c[3], "", c[4], ""])
wcsv("09_LITERATURE_CITATION_STATUS.csv", ["row_type", "id", "citation", "path_or_locator", "sha256", "bytes", "git_blob", "venue", "population_and_context", "pages_examined", "read_status",
     "frozen_claim", "what_examined_passage_supports", "p5_assessment"], rows)

# ------------------------------------------------------------------ 10 discrepancies
P0md = open(f"{P0}/05_Discrepancies_and_Limitations.md", encoding="utf-8").read().splitlines()
p0rows = {}
for ln in P0md:
    m = re.match(r"^\| (DSC-(?:03|04|05|09|11|12)) \| (\w+) \| ([^|]+)\|", ln)
    if m and m.group(1) not in p0rows:
        cells = [c.strip() for c in ln.strip("|").split("|")]
        p0rows[m.group(1)] = (m.group(2), m.group(3).strip(), cells[-1])
rows = [["INHERITED_P4_09", d["id"], d["severity"], d["status"], d["summary"][:180], d["origin"]] for d in P4D]
rows += [["LINKED_LEDGER", "F-053", "Low", "Open: carry forward (D-026)", "CLM rows not standalone proof; CLM-09 literature rationale unassessed", "separate; not counted in 29"],
         ["LINKED_LEDGER", "F-058", "Low", "Open: carry forward (D-028)", "07 matrix index only; FND-32 corpus-limited; negative register not all empirical", "separate; not counted in 29"]]
for k in ("DSC-03", "DSC-04", "DSC-05", "DSC-09", "DSC-11", "DSC-12"):
    s, t, stat = p0rows.get(k, ("?", "NOT_FOUND", "?"))
    rows.append(["LINKED_P0_V0.2", k, s, stat, t, "separate; not counted in 29"])
NEWD = [
 ("P5D-01", "Medium", "appendix-c 58 ('operational limit Hs ~ 1.25 m') and 609 ('1.25 m is the highest value the evidence supports as safe') vs Yaakob Tables 4, 7, 8: Boat A was run at 0.875 m (pass) and 1.875 m (fail); 1.25 m is the WMO SS3 band ceiling, not a tested value. appendix-c 568/609 also state the true limit lies between 0.875 and 1.875 m", "A5-005; SD-09"),
 ("P5D-02", "Low", "appendix-c 60 and 615 pair 38% with 'Hs <= 3 m'; Jeong p. 10 gives 38% (25/66) below 3 m and 58% (38/66) at 3 m or less", "L-04"),
 ("P5D-03", "Medium", "architecture-illustration 195-197, 203 attribute to Gao a favourable/marginal/adverse decision collapse; the examined Gao passages list seven decisions including 'when to terminate a trip' and report adverse weather may end excursions prematurely; the collapse structure was not found in the examined passages", "A5-038; A5-039; L-14; L-15"),
 ("P5D-04", "Medium", "architecture-illustration 203 and lock 81 state that Rahim's fishers do not attempt to optimise departure timing or trip duration; the examined Rahim passages document short near-shore operations and fewer trips but do not state this; tension with excluding Duration at CAUTION (OPEN, not decided)", "A5-040; A5-041; L-16"),
 ("P5D-05", "Low", "Gao (2024) is an unpublished M.Sc. thesis (certification page); frozen documents cite it without noting its status", "A5-050; L-13"),
 ("P5D-06", "Low", "The quoted Ribut Petir trigger is '> 20 mm/hr persisting beyond one hour'; g_r applies > 20.0 to a single hourly value with no persistence condition; SD-05 records the value as SOURCED_OFFICIAL without this operationalisation (record only; N-017)", "A5-015"),
 ("P5D-07", "Info", "Yaakob p. 1 defines Zone A as < 5 nm for 0-19.9 GRT, while Table 1 gives < 10 nm for small boats (< 10 GRT); the task's 'KK Zone A' should not be read as Yaakob's Zone A", "L-12"),
 ("P5D-08", "Info", "Yaakob Table 2 reports no GRT for the tested boats; Boat B (5.03 m) is below the Table 1 small-boat length range (5.5-10.0 m)", "A5-006; L-11"),
 ("P5D-09", "Info", "Jeong Table 12 text applies to LOA 'less than 10 m' as 'restrictions or cautions'; appendix-c 607 says '<= 10 m' and calls it a restriction", "A5-003; L-01"),
]
rows += [["NEW_P5", d[0], d[1], "OPEN", d[2], d[3]] for d in NEWD]
wcsv("10_INHERITED_AND_NEW_DISCREPANCIES.csv", ["origin", "id", "severity", "status_verbatim", "summary", "handling_or_links"], rows)

# ------------------------------------------------------------------ 11 RQ/claim matrix
CA = {
 "CLM-01": ("A5-001;A5-003;A5-005;A5-009;A5-019;A5-022;A5-030;A5-032;A5-033;A5-047;A5-053", "A5-032/A5-003 (hindsight data; transferred thresholds)", "occupancy of eligible window hours under stated thresholds", "safety, risk, effectiveness, Sabah-wide rate"),
 "CLM-02": ("A5-003;A5-005;A5-011;A5-014;A5-015;A5-055", "A5-005 (1.25 m placement)", "deterministic configuration range", "confidence interval; universal slope"),
 "CLM-03": ("A5-034;A5-036;A5-037", "A5-037 (confounded contrast)", "descriptive configuration sensitivity", "causal resolution effect"),
 "CLM-04": ("A5-002;A5-007;A5-008", "A5-007 (2.8 m ungrounded)", "vessel-class scope limit", "medium-vessel rate as sourced"),
 "CLM-05": ("A5-027;A5-028;A5-029;A5-031", "A5-029 (policy)", "conditional on night policy", "night is unsafe"),
 "CLM-06": ("A5-021;A5-061;A5-062", "A5-062 (site-specific)", "site binding profile", "components unnecessary elsewhere"),
 "CLM-07": ("A5-023;A5-024;A5-025;A5-058;A5-059", "A5-058 (no end-to-end)", "formal properties; isolated Layer 3 tests", "implemented operational safety"),
 "CLM-08": ("A5-002;A5-003;A5-005;A5-014;A5-020", "N-017", "withheld", "source/designer counts"),
 "CLM-09": ("A5-038;A5-039;A5-040;A5-041;A5-047", "A5-039/A5-040 (CONFLICTING rationale)", "formal mask invariance only", "{Go, Delay} validated or safer"),
 "CLM-10": ("A5-057", "D-009", "withheld", "real advice exclusion"),
 "CLM-11": ("A5-043;A5-059", "A5-059 (synthetic)", "prototype limitation", "real episodes"),
 "CLM-12": ("A5-010;A5-019;A5-060", "no data", "not supported", "any outcome claim"),
 "CLM-13": ("A5-063", "excluded", "not supported", "hysteresis mitigation"),
}
rows = []
for k in sorted(CLM):
    a, wl, perm, proh = CA[k]
    rows.append([k, CLM[k]["rq"], P4C[k]["claim_verdict"], P4C[k]["linked_findings"], a, wl, perm, proh, P4C[k]["leading_discrepancy"], "FALSE"])
wcsv("11_RQ_TO_ASSUMPTION_AND_CLAIM_MATRIX.csv", ["claim_id", "rq", "p4_claim_verdict_verbatim", "linked_findings", "required_assumptions", "weakest_link", "permitted_statement_scope",
     "prohibited_extrapolation", "leading_discrepancy", "scientific_approval"], rows)

# ------------------------------------------------------------------ 01 manifest
man = []
srcs = [(f"{P4}/03_FND_MASTER_VERIFICATION.csv", "P4 verdicts (Q10)", "full"), (f"{P4}/08_CLAIM_ELIGIBILITY_AND_DEPENDENCIES.csv", "P4 claims", "full"),
        (f"{P4}/09_INHERITED_AND_NEW_DISCREPANCIES.csv", "inherited 29", "full"), ("journal1/evidence-review/p3/outputs/p3_arithmetic_checks.csv", "P3 checks (Q10, hash only)", "hash"),
        (f"{P0}/08_Source_vs_Designer_Inventory.csv", "SD inventory (record only; N-017)", "full"), (f"{P0}/06_Claims_Register.csv", "claims", "full"),
        (f"{P0}/05_Discrepancies_and_Limitations.md", "P0 DSC rows", "targeted DSC-03/04/05/09/11/12"),
        ("docs/canonical/appendix-c-formalisation.md", "controlling doc", "targeted lines 19-31, 56-62, 448-465, 564-615"),
        ("docs/canonical/architecture-illustration.md", "controlling doc", "targeted lines 149, 193-212, 566-569"),
        ("docs/analysis/final-research-chain-lock.md", "controlling doc", "targeted lines 44-52, 79-81"),
        ("docs/canonical/finding-met-lower-boundary-gap.md", "controlling doc", "targeted lines 23-72"),
        ("docs/canonical/citation-notes-map.md", "controlling doc", "targeted lines 39, 68, 123-124"),
        ("journal1/evidence-review/p1/03_COMPUTED_RESULTS.csv", "P1 (Q10)", "targeted P1-07, P1-09")]
for p, role, scope in srcs:
    h = HASH.get(p, {})
    man.append([p, role, scope, h.get("sha256", "NOT_IN_SCOPE"), h.get("bytes", ""), BLOB.get(p, ""), "frozen"])
for k, (cite, path, *_r) in PDFS.items():
    h = HASH[path]
    man.append([path, f"approved original PDF ({cite})", "targeted pages: " + PDFS[k][4], h["sha256"], h["bytes"], BLOB.get(path, ""), "ORIGINAL_EXCERPT_REVIEWED"])
for c in OTHER:
    man.append([c[2], c[1], "citation only", "", "", "", c[3]])
wcsv("01_SOURCE_AND_CITATION_MANIFEST.csv", ["path_or_locator", "role", "read_extent", "sha256_before", "bytes", "git_blob", "status"], man)

# ------------------------------------------------------------------ markdown
summary = dict(assumptions=len(A), status=st, priority=pr, literature_passages=len(LIT), other_citations=len(OTHER), expert_questions=len(EQ), new_p5d=len(NEWD),
               inherited=len(P4D), linked=2 + 6, claims=13)
json.dump(summary, open(os.path.join(P5, "outputs", "p5_summary.json"), "w"), indent=1, sort_keys=True)
wtxt("00_README.md", f"""
# J1_P5_EVIDENCE_v0.1: assumptions, domain evidence and validity boundaries

**Status:** agent-reported. Executed under D-029 (N-051) against J1_P5_TASK_v0.2 with Q1-Q13 and L1-L6, using Option B (targeted reading of four original PDFs). Awaiting ChatGPT review (N-053) and the researcher's decision.

**This is a documentary assumption and validity-boundary audit only.**
- It approves no scientific claim.
- It establishes no domain validity, threshold appropriateness, Sabah applicability or safety.
- P4 finding and claim verdicts are copied verbatim beside each P5 status. None is upgraded.
- N-017 remains open, and CLM-08 stays withheld. P5 records the SD-inventory classifications without adjudicating them.

## Sources read
- **Four approved PDFs, targeted pages only** (see 09). Each was staged as a copy outside the repository, and every copy's SHA-256 matched its original.
  - Jeong & Im (2023)
  - Yaakob et al. (2015)
  - Gao (2024), an unpublished M.Sc. thesis
  - Rahim et al. (2024)
- **Not read:** no other PDF, `notes/` or Markdown conversion.
- **Originals not reviewed:** MET Malaysia, JPS/DID and COLREGs (`ORIGINAL_NOT_REVIEWED`). Yunus (2007) is `NOT_LOCATED`.
- **Frozen controlling documents:** read at the line ranges listed in 01.

## Status vocabulary
DOCUMENTED_SOURCE, DIRECTLY_VERIFIED_WITHIN_RECORD (record-level consistency only; never an upgrade of a P4 verdict), RESEARCHER_DEFINED, TRANSFER_EXTRAPOLATED, CONFLICTING, NOT_IMPLEMENTED, UNVERIFIED, NOT_APPLICABLE.

Five separate validity dimensions are recorded in 03:
- D1: documented
- D2: relevant to the target context
- D3: implemented
- D4: sensitivity-tested
- D5: inference justified

## Counts
- **Assumptions:** {len(A)} rows (A5-001..A5-0{len(A)}).
  - By status: {', '.join(f'{k} {v}' for k, v in sorted(st.items()))}.
  - By priority: {', '.join(f'{k} {v}' for k, v in sorted(pr.items()))}.
- **Literature:** {len(LIT)} examined passages and {len(OTHER)} other citations (09).
- **Expert-validation questions:** {len(EQ)}.
- **Discrepancies:**
  - 29 inherited, statuses verbatim;
  - F-053 and F-058 plus P0 DSC-03/04/05/09/11/12, mapped separately;
  - {len(NEWD)} new P5D.

## Files
| File | Contents |
|---|---|
| 01 | Source and citation manifest |
| 02 | Execution log |
| 03 | Assumption-evidence-limitation matrix |
| 04 | Thresholds and vessel transfer |
| 05 | Data provenance and temporal limits |
| 06 | Policy and advisory content validity |
| 07 | Causal, estimand and statistical limits |
| 08 | Implementation vs formal validity |
| 09 | Literature citation status |
| 10 | Discrepancies |
| 11 | RQ-to-assumption and claim matrix |
| 12 | Validity threats |
| 13 | Synthesis |
| 14 | Reproducibility and limitations |
| 15 | Claims JSON |
| 16 | Integrity comparison |

`checks/`, `logs/` and `outputs/` hold the supporting material.

No paper content is redistributed. Only filenames, hashes, page references, paraphrase and short attributed excerpts appear.
""")
wtxt("12_VALIDITY_THREATS_AND_NEGATIVE_EVIDENCE.md", """
# 12 Validity threats

Each item is labelled by kind: UNMEASURED (no data exists), NOT_IMPLEMENTED (specified but not built), STRUCTURAL (forced by definition) or DATA-SPECIFIC NULL (measured, no effect in this record).

## Construct validity
- **Mask divergence measures CAUTION occupancy, not advice quality.** Delta_L2 = P(CAUTION) for any strict subset of FULL (P3D-09; STRUCTURAL). It therefore cannot test the C2 vocabulary.
- **The rationale for {Go, Delay} conflicts with the examined passages** (P5D-03, P5D-04). Gao and Rahim both document shortening or ending trips under adverse weather. Whether Duration advice should be withheld at CAUTION is an OPEN expert question (EQ-02), not a finding.
- **Thresholds are warning and hydrodynamic criteria, not calibrated local harm** (UNMEASURED).
  - The small-vessel onset (1.0 m) is a Korean LOA criterion transferred to a GRT class.
  - The UNSAFE onset (1.25 m) is a designer placement at a WMO band ceiling between tested points 0.875 m and 1.875 m for one Johor hull (P5D-01).

## Internal validity
- **Missing-input behaviour is not as specified.** w/r/o rows are dropped rather than resolved to UNSAFE, and range, freshness and startup refusal are absent (NOT_IMPLEMENTED; DSC-P2-01..03).
- **g_m is pinned SAFE**, so severity is a lower bound (STRUCTURAL). This is not a measured undercount.
- **Rain UNSAFE omits the persistence condition** of the quoted Ribut Petir trigger (P5D-06).

## External validity
- **Data:** one site, two reanalysis configurations, and no Sabah fisher, vessel or departure data.
- **Literature contexts are Korea, Johor, Penang and Makassar.** None is Sabah evidence. Gao is an unpublished thesis (P5D-05).
- **Vessel classes:** larger vessels approach vacuity, and the medium 2.8 m boundary is ungrounded (N-018).

## Statistical validity
- Hourly records are serially correlated, so no confidence interval or test is valid.
- The event counts (201 days, 85-123 events) are NOT_VERIFIED.
- The deterministic envelope is not uncertainty.
- The configuration contrast is confounded (co-location 7.20 vs 2.73 km).

## Negative and null evidence
- **Data-specific null:** wind does not bind. It entered CAUTION once and was masked.
- **Structural zeros:** g_t (codomain) and g_m (exclusion).
- **Not experiments:** excluded experiments are not RQ evidence, and several negative-register rows describe absent implementation, not tested nulls (F-058).
""")
wtxt("13_RQ1_RQ2_RQ3_ASSUMPTION_SYNTHESIS.md", """
# 13 RQ1-RQ3 assumption synthesis

This synthesis is bounded and approves nothing.

## RQ1 (led by P3D-10)
The formal separation of G(S) and A_AI(S) holds for ideal inputs, and the masks hold by definition. Operational assumptions are NOT_IMPLEMENTED:
- missing-input resolution;
- range and freshness checks;
- startup refusal;
- the classifier-to-Layer-3 interface.

Further limits:
- Layer 3 is tested only in isolation, with synthetic, Delay-only output.
- The source-vs-designer split is recorded but not adjudicated (N-017; CLM-08 withheld).
- The four-type vocabulary is a designer mapping, only partly grounded in Gao's decision list. The documented rationale for removing DepartureTime and Duration at CAUTION conflicts with examined passages (P5D-03, P5D-04).

## RQ2 (led by P3D-09)
The occupancy figures (5.81% / 4.48%) need the following assumptions:
- the transferred wave thresholds (A5-003, A5-005, CRITICAL);
- reanalysis standing in for decision-time information (A5-032, CRITICAL, unverifiable);
- the researcher-defined window and night policy;
- complete-case denominators;
- the g_m lower bound.

The measure cannot evaluate {Go, Delay}. The configuration contrast is descriptive and confounded.

## RQ3
The binding profile (wave about 96-98%, rain the remainder) depends on the same thresholds. g_t and g_m zeros are structural; wind is a data-specific null. Nothing here licenses claims that components are unnecessary elsewhere.

## Weakest links overall
- A5-003 and A5-005: wave-threshold transfer and placement.
- A5-032: no issued forecasts.
- A5-039 to A5-041: CAUTION vocabulary rationale.
- A5-058: no end-to-end safety.
- A5-010 and A5-060: no expert confirmation and no outcomes.
""")
wtxt("14_REPRODUCIBILITY_AND_LIMITATIONS.md", f"""
# 14 Reproducibility and limitations

## Commands (repository root, Python 3.10.12, stdlib, `python3 -I -B`)
1. `checks/p5_hash_tree.py logs/integrity_before.tsv`. Scope: the P4 protected scope plus the 39 P4 files and the four approved PDFs.
2. `GIT_OPTIONAL_LOCKS=0 git ls-files -s > logs/git_blobs.tsv`
3. `checks/p5_build.py`. This asserts the Q10 hashes (P4 03 `{K_P4_03}`; P3 checks `{K_P3}`), then writes 00-15.
4. `checks/p5_hash_tree.py logs/integrity_after.tsv`, then `checks/p5_finalise.py`.
5. After the commit: `checks/p5_hash_tree.py /tmp/p5_post_commit.tsv`.

## Literature reading (L3)
- Copies of the four PDFs were staged to the agent workspace (container `/mnt/user-data/uploads/...`, outside the repository). Copy SHA-256 equalled the original (`logs/pdf_copy_verification.tsv`).
- To locate cited passages, `pdftotext -layout` was run on the copies, writing to container `/tmp/p5_pdf/` (outside the repository). Only the pages listed in 09 were examined.
- No converted file was written into the repository.
- The extraction is a reading aid. Page numbers refer to PDF page order.

## Limitations
- **Partial reading.** Only the passages cited by frozen documents were read. A claim marked NOT_FOUND means not found in the examined passages, not absent from the paper.
- **Originals not reviewed:** MET, JPS/DID and COLREGs. Yunus (2007) was not located. Other citations are citation-only.
- **No expert was consulted.** EQ-01..EQ-05 are questions only.
- **No new arithmetic** beyond reading saved rows. P3/P4 values are reused by hash.
- **Record-level checks are not independent reproduction.**
""")
claims = []
for k in sorted(CLM):
    a, wl, perm, proh = CA[k]
    claims.append(dict(claim_id=k, p4_verdict=P4C[k]["claim_verdict"], required_assumptions=a.split(";"), weakest_link=wl, permitted=perm, prohibited=proh, scientific_approval=False))
json.dump(dict(package="J1_P5_EVIDENCE_v0.1", authority="D-029 (N-051); J1_P5_TASK_v0.2 + Q1-Q13 + L1-L6; Option B", approvals_granted=False, claims=claims,
               assumptions={a[0]: dict(status=a[9], priority=a[19]) for a in A}), open(os.path.join(P5, "15_CLAIMS.json"), "w", encoding="utf-8"), indent=1)
with open(os.path.join(P5, "logs", "pdf_copy_verification.tsv"), "w", encoding="utf-8") as fh:
    fh.write("original_path\toriginal_sha256\tbytes\tstaged_copy_sha256\tmatch\n")
    COPY = json.load(open(os.path.join(P5, "logs", "staged_copy_sha.json"), encoding="utf-8"))
    for k, (cite, path, *_r) in PDFS.items():
        h = HASH[path]
        c = COPY[os.path.basename(path)]
        fh.write(f"{path}\t{h['sha256']}\t{h['bytes']}\t{c}\t{c == h['sha256']}\n")
print("built", summary)
