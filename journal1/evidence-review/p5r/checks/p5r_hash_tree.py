"""J1-P5R integrity snapshot (new script; stdlib only; imports no repository code).
SHA-256, size and mtime of every regular file in the expanded D-031 (incl. P5 package and four approved PDFs) scope:
six frozen roots, research/, completed evidence-review packages (everything under
journal1/evidence-review except p5r/), the loose J1_P0_RECHECK_v0.1.md (included by that rule),
requirements-aai-2026.txt, CLAUDE.md, the whole publications/ tree (superset of cited files),
and the root .pytest_cache. Caches inside roots (__pycache__) are included by the walk.
Usage: python3 -I -B p5r_hash_tree.py OUT.tsv"""
import hashlib, os, sys
ROOTS = ["data", "docs", "scripts", "governance", "tests", "research_audits", "research",
         "journal1/evidence-review", "publications", ".pytest_cache"]
FILES = ["requirements-aai-2026.txt", "CLAUDE.md",
         "papers/sources/Proposal of Restrictions on the Departure of Korea Small Fishing Vessel according to Wave Height.pdf",
         "papers/sources/STABILITY, SEAKEEPING AND SAFETY ASSESSMENT OF SMALL FISHING BOATS OPERATING IN SOUTHERN COAST OF PENINSULAR MALAYSIA.pdf",
         "papers/sources/Mapping the Decision-Making Factors of Small-Scale Fishers- A Case Study of Penang.pdf",
         "papers/sources/Survival Decisions and Adaptation Strategies of Smallscale Fishers in the Face of Extreme Weather Impacts in Coastal Areas.pdf"]
EXCL = os.path.join("journal1", "evidence-review", "p5r")
def h(p):
    x = hashlib.sha256()
    with open(p, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 20), b""):
            x.update(b)
    return x.hexdigest()
rows = []
for r in ROOTS:
    for dp, dn, fn in os.walk(r):
        dn[:] = sorted(d for d in dn if os.path.join(dp, d) != EXCL)
        for f in sorted(fn):
            p = os.path.join(dp, f)
            if os.path.islink(p) or not os.path.isfile(p):
                continue
            st = os.stat(p)
            rows.append((p, h(p), st.st_size, int(st.st_mtime)))
for p in FILES:
    st = os.stat(p); rows.append((p, h(p), st.st_size, int(st.st_mtime)))
with open(sys.argv[1], "w", encoding="utf-8") as fh:
    fh.write("path\tsha256\tbytes\tmtime\n")
    for r in rows:
        fh.write("%s\t%s\t%d\t%d\n" % r)
from collections import Counter
c = Counter(p.split("/")[0] if not p.startswith("journal1") else "journal1/evidence-review" for p, *_ in rows)
print(len(rows), "files;", dict(sorted(c.items())))
