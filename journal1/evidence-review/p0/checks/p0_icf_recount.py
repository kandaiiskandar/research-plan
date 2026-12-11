"""J1-P0 CHK-06: recount incremental C1->C2 exclusion per advisor from the frozen A18.2 ledger. Read-only."""
import csv, collections, sys
src = sys.argv[1] if len(sys.argv) > 1 else "research_audits/A18_2_CFB_v0_1_20261121/05_exclusion_and_incremental_binding.csv"
rows = list(csv.DictReader(open(src)))
for a in sorted({r["advisor"] for r in rows}):
    by = collections.defaultdict(dict)
    for r in rows:
        if r["advisor"] == a:
            by[r["case_id"]][r["policy"]] = r["admitted"] == "True"
    inc = sum(1 for p in by.values() if p.get("C1") and not p.get("C2"))
    print(f"{a},cases={len(by)},C1_admitted_C2_excluded={inc},pct={100*inc/len(by):.4f}")
