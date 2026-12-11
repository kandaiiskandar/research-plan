"""DSC-07 integrity snapshot (copy of the P2 check, unchanged logic): SHA-256 of every regular file (tracked or ignored)
under the six frozen trees. Stdlib only; read-only except the output path.
Usage: python3 -I -B p2_hash_tree.py OUT.tsv"""
import hashlib, os, sys
ROOTS = ["data", "docs", "scripts", "governance", "tests", "research_audits"]
out = sys.argv[1]
rows = []
for r in ROOTS:
    for dp, dn, fn in os.walk(r):
        dn.sort()
        for f in sorted(fn):
            p = os.path.join(dp, f)
            if not os.path.isfile(p) or os.path.islink(p):
                continue
            h = hashlib.sha256()
            with open(p, "rb") as fh:
                for b in iter(lambda: fh.read(1 << 20), b""):
                    h.update(b)
            st = os.stat(p)
            rows.append((p, h.hexdigest(), st.st_size, int(st.st_mtime)))
with open(out, "w", encoding="utf-8") as fh:
    fh.write("path\tsha256\tbytes\tmtime\n")
    for r in rows:
        fh.write("%s\t%s\t%d\t%d\n" % r)
print(len(rows), "files")
