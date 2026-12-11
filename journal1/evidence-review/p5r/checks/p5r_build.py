"""J1-P5R reconciliation overlay builder (new script, D-031). Stdlib only; imports NO repository code.

Supersedes Pass 5 rows A5-035, A5-036 and A5-043 by reference (never editing P5) and writes the execution-disclosure
addendum. Reads saved evidence only: P5 03/02/SHA256SUMS, P1 03/08, P2 slot audit, Batch 5 summary files, P3 checks and P4 03.
No PDF, notes/, raw observation rows, network or repository code.
Usage (repository root): python3 -I -B journal1/evidence-review/p5r/checks/p5r_build.py
"""
import csv, hashlib, json, os

R = os.path.join("journal1", "evidence-review", "p5r")
P5 = "journal1/evidence-review/p5"
P1 = "journal1/evidence-review/p1"
B5 = "data/journal1-layer3-prototype/batch5-fidelity-evaluation"
K_P3 = "f334dd5445588bc712fa3c3019aa3a4ec71003e0dcdbcb18a308e95c3cf53d42"
K_P4_03 = "c8ebc730e16f1c9d7d14c4db46f7270c60a98c9a2b64f98221515b0fcd8a2b8c"
read = []


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def rc(p, scope="full"):
    read.append((p, scope))
    return list(csv.DictReader(open(p, encoding="utf-8", newline="")))


checks = []


def chk(cid, desc, got, exp, src):
    checks.append(dict(check_id=cid, description=desc, computed=json.dumps(got), expected=json.dumps(exp), source=src, outcome="MATCH" if got == exp else "MISMATCH"))


# C1 / C5: P5 package byte-identical; target rows present
sums = {}
for ln in open(f"{P5}/SHA256SUMS.txt", encoding="utf-8"):
    h, rel = ln.rstrip("\n").split("  ", 1)
    sums[rel] = h
read.append((f"{P5}/SHA256SUMS.txt", "full"))
bad = [rel for rel, h in sums.items() if sha(os.path.join(P5, rel)) != h]
chk("C5", "every P5 file matches P5 SHA256SUMS", bad, [], f"{P5}/SHA256SUMS.txt")
chk("C1-sha", "P5 03 sha256 equals SHA256SUMS", sha(f"{P5}/03_ASSUMPTION_EVIDENCE_LIMITATION_MATRIX.csv"), sums["03_ASSUMPTION_EVIDENCE_LIMITATION_MATRIX.csv"], f"{P5}/SHA256SUMS.txt")
chk("C1-p3", "P3 checks hash (Q10)", sha("journal1/evidence-review/p3/outputs/p3_arithmetic_checks.csv"), K_P3, "P5 14")
chk("C1-p4", "P4 03 hash (Q10)", sha("journal1/evidence-review/p4/03_FND_MASTER_VERIFICATION.csv"), K_P4_03, "P5 14")
A = {r["id"]: r for r in rc(f"{P5}/03_ASSUMPTION_EVIDENCE_LIMITATION_MATRIX.csv")}
orig_counts = {}
for r in A.values():
    orig_counts[r["p5_status"]] = orig_counts.get(r["p5_status"], 0) + 1
chk("C1-rows", "A5-035/036/043 original statuses", [A["A5-035"]["p5_status"], A["A5-036"]["p5_status"], A["A5-043"]["p5_status"]],
    ["DIRECTLY_VERIFIED_WITHIN_RECORD", "DIRECTLY_VERIFIED_WITHIN_RECORD", "NOT_IMPLEMENTED"], f"{P5}/03")
chk("C1-n", "P5 03 row count", len(A), 63, f"{P5}/03")

# C2: record facts
p1 = {r["result_id"]: r for r in rc(f"{P1}/03_COMPUTED_RESULTS.csv")}
miss = rc(f"{P1}/08_MISSINGNESS_AND_DSC12.csv")
d03 = [r for r in miss if r["source_or_item"] == "D03" and r["field_or_quantity"].startswith("wave_height")][0]
chk("C2-035-missing", "RES null-wave rows / in window / group", [int(p1["P1-05-RES-missing-wave"]["value"]), int(p1["P1-05-RES-missing-in-window"]["value"]), d03["group_start"], d03["group_end"]],
    [11, 5, "2021-10-01T00:00", "2021-10-01T10:00"], f"{P1}/03 P1-05-*; {P1}/08 D03")
chk("C2-035-den", "complete-case / retained denominators and illustration", [int(p1["P1-05-RES-cc-denominator"]["value"]), int(p1["P1-05-RES-retained-denominator"]["value"]),
    float(p1["P1-05-RES-illustration"]["value"]), round(100 * 266 / 5935, 4), round(100 * 266 / 5935 - 100 * 266 / 5940, 4)], [5935, 5940, 4.4781, 4.4819, 0.0038], f"{P1}/03 P1-05-*")
chk("C2-035-prim", "PRIMARY dropped rows", int(p1["P1-04-PRIMARY-dropped"]["value"]), 0, f"{P1}/03 P1-04-PRIMARY-dropped")
cov = [p1["P1-03-D01-first"]["value"], p1["P1-03-D01-last"]["value"], int(p1["P1-04-PRIMARY-usable"]["value"]), int(p1["P1-06-PRIMARY-window"]["value"]),
       p1["P1-11-RESOLUTION-first_ts"]["value"], p1["P1-11-RESOLUTION-last_ts"]["value"], int(p1["P1-04-RESOLUTION-usable"]["value"]), int(p1["P1-06-RESOLUTION-window"]["value"])]
chk("C2-036-cov", "coverage (first, last, usable, window) PRIMARY then RESOLUTION", cov,
    ["2020-01-01T00:00", "2024-12-31T23:00", 43848, 9135, "2021-10-01T11:00", "2024-12-31T23:00", 28501, 5935], f"{P1}/03 P1-03/04/06/11")
slot = json.load(open("journal1/evidence-review/p2/outputs/p2_gt_slot_audit.json", encoding="utf-8"))
read.append(("journal1/evidence-review/p2/outputs/p2_gt_slot_audit.json", "configs.*.window_days"))
chk("C2-036-days", "window days PRIMARY / RESOLUTION", [slot["configs"]["PRIMARY"]["window_days"], slot["configs"]["RESOLUTION"]["window_days"]], [1827, 1187], "p2 slot audit")
ras = rc(f"{B5}/rule-activation-summary.csv")
fr = json.load(open(f"{B5}/fidelity-results.json", encoding="utf-8"))
read.append((f"{B5}/fidelity-results.json", "F2"))
chk("C2-043", "Batch 5 episodes / with advisory / records / types / deferred",
    [fr["F2"]["episodes_evaluated"], fr["F2"]["episodes_with_advisory"], sum(int(r["advisories_generated"]) for r in ras),
     sorted({r["conclusion_type"] for r in ras if int(r["advisories_generated"]) > 0}), [r["rule_id"] for r in ras if r["implementation_status"] != "IMPLEMENTED"]],
    [292, 244, 454, ["Delay"], ["R-SAFE-001"]], f"{B5}/rule-activation-summary.csv; fidelity-results.json")

# overlay rows
hdr = list(A["A5-035"].keys())


def base(orig, **kw):
    r = {k: A[orig][k] for k in hdr}
    r.update(kw)
    return r


NEW = [
 base("A5-035", id="A5-035a", assumption="RESOLUTION has 11 joined rows with null wave height in one block (2021-10-01T00:00-10:00), five in the 05:00-09:00 window; the complete-case window denominator is 5,935; PRIMARY drops none",
      p5_status="DIRECTLY_VERIFIED_WITHIN_RECORD", D1_documented="YES (P1 03 P1-05-*; P1 08 D03)", D2_relevance_to_target="record fact only", D3_implemented="YES (drop rule)", D4_sensitivity_tested="n/a",
      D5_inference_justified="record facts only", bounded_interpretation="counted missingness; says nothing about selection bias",
      downstream_restriction="never mix 5,935 and 5,940", locator="P1 03 P1-05-*, P1-04-PRIMARY-dropped; P1 08 D03; P4 N06/N07", examined="saved P1 rows"),
 base("A5-035", id="A5-035b", assumption="Complete-case selection does not bias the RESOLUTION estimate", p5_status="UNVERIFIED",
      D1_documented="NO (missingness mechanism not established)", D2_relevance_to_target="RESOLUTION only", D3_implemented="n/a", D4_sensitivity_tested="NO (only a hypothetical-denominator illustration)",
      D5_inference_justified="NOT JUSTIFIED", bounded_interpretation="S1: 266/5,940 = 4.4781% vs 266/5,935 = 4.4819% (difference 0.0038 pp) is a hypothetical denominator illustration that assumes no additional CAUTION among the five excluded hours; it does not establish absence of selection bias",
      downstream_restriction="do not describe complete-case selection as unbiased; withdraw 'negligible here'", locator="P1 03 P1-05-RES-illustration; D-016", examined="saved P1 rows"),
 base("A5-036", id="A5-036a", assumption="PRIMARY covers 2020-01-01T00:00-2024-12-31T23:00 (43,848 usable rows; window 9,135 over 1,827 days); RESOLUTION usable coverage is 2021-10-01T11:00-2024-12-31T23:00 (28,501 rows; window 5,935 over 1,187 days)",
      p5_status="DIRECTLY_VERIFIED_WITHIN_RECORD", D1_documented="YES (P1 03; P2 slot audit)", D2_relevance_to_target="record fact only", D3_implemented="YES", D4_sensitivity_tested="n/a",
      D5_inference_justified="coverage facts only", bounded_interpretation="the periods are unequal in length and seasonal composition", downstream_restriction="", locator="P1 03 P1-03-D01-*, P1-04-*, P1-06-*, P1-11-RESOLUTION-*; P2 slot audit window_days", examined="saved P1/P2 rows"),
 base("A5-036", id="A5-036b", assumption="The PRIMARY and RESOLUTION periods are statistically comparable", p5_status="UNVERIFIED",
      D1_documented="NO (no comparability test)", D2_relevance_to_target="", D3_implemented="n/a", D4_sensitivity_tested="PARTIAL (common-period contrast is order-dependent and confounded; 383/5,935 IMPORTED_FROZEN_RESULT)",
      D5_inference_justified="NOT JUSTIFIED", bounded_interpretation="coverage length, seasons, wave product, grid and co-location (7.20 vs 2.73 km) differ together", downstream_restriction="no cross-period equivalence claim",
      locator="FND-12; P1-07-39/40; DSC07-17", examined="saved P1 rows; P4 03"),
 base("A5-043", id="A5-043a", assumption="In 292 enumerated synthetic Batch 5 episodes the prototype generated advisories in 244, all Delay (454 records); R-SAFE-001 (Go) is deferred",
      p5_status="DIRECTLY_VERIFIED_WITHIN_RECORD", D1_documented="YES (saved Batch 5 outputs)", D2_relevance_to_target="synthetic prototype only", D3_implemented="YES (synthetic run preserved)", D4_sensitivity_tested="n/a",
      D5_inference_justified="S2: preserved synthetic results only; not operational correctness, advice quality or independently reproduced execution",
      bounded_interpretation="Delay is generated in synthetic episodes; the forecast input remains NOT_IMPLEMENTED (P4 S-15)", downstream_restriction="", locator="batch5 rule-activation-summary.csv; fidelity-results.json F2; P3 A14; P4 FND-34", examined="saved Batch 5 artefacts"),
 base("A5-043", id="A5-043b", assumption="Delay advice without a forecast of improvement is useful or appropriate for fishers", p5_status="UNVERIFIED",
      D1_documented="NO", D2_relevance_to_target="no user, expert or outcome evidence", D3_implemented="n/a", D4_sensitivity_tested="n/a", D5_inference_justified="NOT JUSTIFIED",
      bounded_interpretation="usefulness unvalidated", downstream_restriction="", locator="FND-34; P4 S-15", examined="saved Batch 5 artefacts"),
]
for n in NEW:
    n["unresolved_decision"] = n.get("unresolved_decision", "")
rows = []
for n in NEW:
    o = n["id"][:-1]
    rows.append([n["id"], o, json.dumps(A[o], ensure_ascii=False), sums["03_ASSUMPTION_EVIDENCE_LIMITATION_MATRIX.csv"]] + [n[k] for k in hdr if k != "id"])
os.makedirs(R, exist_ok=True)
with open(os.path.join(R, "03_ASSUMPTION_CORRECTIONS.csv"), "w", encoding="utf-8", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["new_id", "supersedes", "original_row_verbatim_json", "original_p5_03_sha256"] + [k for k in hdr if k != "id"])
    w.writerows(rows)
# C3 verbatim
chk("C3", "original rows copied verbatim", all(json.loads(r[2]) == A[r[1]] for r in rows), True, "03_ASSUMPTION_CORRECTIONS.csv")
# C4 counts
ov = {k: v for k, v in A.items() if k not in ("A5-035", "A5-036", "A5-043")}
for n in NEW:
    ov[n["id"]] = n
oc = {}
for r in ov.values():
    oc[r["p5_status"]] = oc.get(r["p5_status"], 0) + 1
delta = {k: oc.get(k, 0) - orig_counts.get(k, 0) for k in sorted(set(oc) | set(orig_counts))}
chk("C4", "overlay rows and key status counts", [len(ov), oc.get("DIRECTLY_VERIFIED_WITHIN_RECORD"), oc.get("UNVERIFIED"), oc.get("NOT_IMPLEMENTED")], [66, 7, 14, 4], "P5 03 + overlay")
json.dump(dict(p5_original_rows=len(A), p5_original_counts=orig_counts, overlay_rows=len(ov), overlay_counts=oc, delta=delta,
               superseded=["A5-035", "A5-036", "A5-043"], added=[n["id"] for n in NEW], note="P5 03 itself is unchanged; the overlay supersedes rows by reference"),
          open(os.path.join(R, "06_STATUS_COUNT_OVERLAY.json"), "w"), indent=1, sort_keys=True)

# C6 container files (recorded by the agent in the container before any action; E1)
cf = list(csv.DictReader(open(os.path.join(R, "logs", "container_files.tsv"), encoding="utf-8"), delimiter="\t"))
chk("C6", "container files recorded (8 extraction + copy-hash file + 4 staged PDFs), all retained", [len(cf), sorted({r["final_status"] for r in cf})], [13, ["RETAINED_UNCHANGED (E1)"]], "logs/container_files.tsv")
pdf_rows = [r for r in cf if r["path"].endswith(".pdf")]
p5h = {r["path"]: r for r in csv.DictReader(open(f"{P5}/logs/integrity_before.tsv", encoding="utf-8"), delimiter="\t")}
chk("C6-pdf", "staged PDF copies equal the originals", sorted(r["sha256"] for r in pdf_rows), sorted(v["sha256"] for k, v in p5h.items() if k.startswith("papers/sources/")), "P5 integrity baseline")

# 05 register
reg = [
 ("R5-01", "Medium", "A5-035", "CORRECTED_BY_OVERLAY", "split into A5-035a (DIRECTLY_VERIFIED_WITHIN_RECORD) and A5-035b (UNVERIFIED); S1 wording"),
 ("R5-02", "Low/Medium", "A5-036", "CORRECTED_BY_OVERLAY", "split into A5-036a (DIRECTLY_VERIFIED_WITHIN_RECORD) and A5-036b (UNVERIFIED)"),
 ("R5-03", "Low", "A5-043", "CORRECTED_BY_OVERLAY", "split into A5-043a (DIRECTLY_VERIFIED_WITHIN_RECORD, S2 scope) and A5-043b (UNVERIFIED); forecast input remains NOT_IMPLEMENTED as a note"),
 ("R5-04", "Info", "P5 02 execution log", "DOCUMENTED", "04_EXECUTION_DISCLOSURE_ADDENDUM.md; original record preserved verbatim; E1 container files retained"),
 ("INHERITED", "", "P5 10 (29 inherited + 8 linked + P5D-01..09)", "UNCHANGED", f"by reference: {P5}/10_INHERITED_AND_NEW_DISCREPANCIES.csv sha {sums['10_INHERITED_AND_NEW_DISCREPANCIES.csv']}"),
 ("P4", "", "P4 03/08 verdicts", "UNCHANGED", f"P4 03 sha {K_P4_03}"),
]
with open(os.path.join(R, "05_RECONCILIATION_REGISTER.csv"), "w", encoding="utf-8", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["review_item", "severity", "target", "disposition", "detail"])
    w.writerows(reg)

# 04 disclosure
p5log = open(f"{P5}/02_EXECUTION_LOG.md", encoding="utf-8").read().splitlines()
read.append((f"{P5}/02_EXECUTION_LOG.md", "full (disclosure lines quoted)"))
quoted = [ln for ln in p5log if "python3 -" in ln and "Disclosure" in ln]
chk("C-disc", "P5 02 contains the original disclosure line", len(quoted) >= 1, True, f"{P5}/02_EXECUTION_LOG.md")
tmp = open(os.path.join(R, "logs", "device_tmp_files.txt"), encoding="utf-8").read().strip()
tbl = "\n".join(f"| `{r['path']}` | {r['bytes']} | `{r['sha256']}` | {r['mtime_utc']} | {r['final_status']} |" for r in cf)
open(os.path.join(R, "04_EXECUTION_DISCLOSURE_ADDENDUM.md"), "w", encoding="utf-8").write(f"""# 04 Execution disclosure addendum (R5-04)

## (a) Original empty-invocation record, preserved verbatim
The P5 execution log (`{P5}/02_EXECUTION_LOG.md`, unchanged, sha `{sums['02_EXECUTION_LOG.md']}`) contains:

> {quoted[0].strip() if quoted else 'NOT FOUND'}

Nothing is reworded or removed. In summary, the call received no input, executed no code, imported nothing, and was not run with `-I -B`. P5 cache inventories before and after were identical (P5 16).

## (b) External PDF text-extraction files and staged copies (E1: retained and documented)
Each file was hashed in the agent container before this run, which takes no other action on them. None is inside the repository or on the device, and none was uploaded to Drive.

The eight extraction files were produced by `pdftotext -layout` from the staged copies, plus page-numbered `.tsv` reading helpers. `/tmp/p5_staged_sha.txt` holds the copy hashes. The four PDFs are the staged copies, and their SHA-256 values equal the originals (check C6-pdf).

| Path | Bytes | SHA-256 | mtime (UTC) | Final status |
|---|---|---|---|---|
{tbl}

## (c) Device temporary files (untouched)
```
{tmp}
```
This run adds only `/tmp/p5r_post_commit.tsv`. The hand-off records its final status.
""")

# 01 manifest
HASH = {r["path"]: r for r in csv.DictReader(open(os.path.join(R, "logs", "integrity_before.tsv"), encoding="utf-8"), delimiter="\t")}
BLOB = {}
for line in open(os.path.join(R, "logs", "git_blobs.tsv"), encoding="utf-8"):
    meta, path = line.rstrip("\n").split("\t", 1)
    BLOB[path] = meta.split()[1]
seen = set()
with open(os.path.join(R, "01_SOURCE_MANIFEST.csv"), "w", encoding="utf-8", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["path", "read_scope", "sha256_before", "bytes", "git_blob"])
    for p, s in read + [("journal1/evidence-review/p3/outputs/p3_arithmetic_checks.csv", "hash only"), ("journal1/evidence-review/p4/03_FND_MASTER_VERIFICATION.csv", "hash only")]:
        if p in seen:
            continue
        seen.add(p)
        h = HASH.get(p, {})
        w.writerow([p, s, h.get("sha256", "NOT_IN_SCOPE"), h.get("bytes", ""), BLOB.get(p, "")])
with open(os.path.join(R, "outputs", "p5r_checks.csv"), "w", encoding="utf-8", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(checks[0]))
    w.writeheader()
    w.writerows(checks)
nb = [c["check_id"] for c in checks if c["outcome"] != "MATCH"]
open(os.path.join(R, "00_README.md"), "w", encoding="utf-8").write(f"""# J1_P5_RECONCILIATION_v0.1: bounded overlay corrections to Pass 5

**Status:** agent-reported. Executed under D-031 (N-056) against J1_P5_RECONCILIATION_TASK_v0.1, with safeguards S1-S3 and container option E1. Awaiting ChatGPT review (N-058) and the researcher's final Pass 5 decision.

**This is an overlay.**
- `J1_P5_EVIDENCE_v0.1` and commit `a72a6244e497ec37fbd13959823cdb2ab776de47` are unchanged (check C5: every P5 file matches P5 SHA256SUMS).
- Rows A5-035, A5-036 and A5-043 of P5 03 are superseded by reference. Their original text is quoted verbatim in 03.
- No other P5 row, P4 verdict, discrepancy or approval status changed.
- No scientific claim is approved. N-017, N-018, D-009 and D-007/D-010 remain open.

## Corrections
| Original | New rows |
|---|---|
| A5-035 | **A5-035a** missing-record facts: DIRECTLY_VERIFIED_WITHIN_RECORD. **A5-035b** absence of selection bias: UNVERIFIED (S1 wording) |
| A5-036 | **A5-036a** date coverage: DIRECTLY_VERIFIED_WITHIN_RECORD. **A5-036b** statistical comparability: UNVERIFIED |
| A5-043 | **A5-043a** synthetic Delay generation: DIRECTLY_VERIFIED_WITHIN_RECORD, preserved synthetic results only (S2). **A5-043b** usefulness without a forecast of improvement: UNVERIFIED |

R5-04 disclosure is in 04.

## Counts (06)
- **Rows:** {len(A)} → {len(ov)}.
- **Status delta:** {', '.join(f'{k} {v:+d}' for k, v in delta.items() if v)}.

## Checks
{len(checks)} checks; {len(checks) - len(nb)} MATCH{'; MISMATCH: ' + ', '.join(nb) if nb else ''}. See `outputs/p5r_checks.csv`.

## Files
| File | Contents |
|---|---|
| 01 | Sources |
| 02 | Execution log |
| 03 | Corrections |
| 04 | Disclosure addendum |
| 05 | Reconciliation register |
| 06 | Count overlay |
| 16 | Integrity comparison |

`checks/`, `logs/` and `outputs/` hold the supporting material.
""")
print(len(checks), "checks;", len(checks) - len(nb), "MATCH;", "MISMATCH", nb, "| rows", len(A), "->", len(ov), "| delta", {k: v for k, v in delta.items() if v})
