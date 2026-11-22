"""J1-P0 CHK-07: compare the RQ1-RQ3 paragraphs across documents, word for word (whitespace and markdown normalised). Read-only."""
import re, sys
def rqs(path):
    t = open(path, encoding="utf-8").read()
    out = {}
    for k in ("RQ1", "RQ2", "RQ3"):
        m = re.search(r"\*\*" + k + r" — [^*]+\.\*\*\s*(?:\n>\s*)?(.+?)(?:\n\s*\n|\n> \*\*RQ|$)", t, re.S)
        out[k] = re.sub(r"[\s>*]+", " ", m.group(1)).strip() if m else None
    return out
ref = rqs(sys.argv[1])
for p in sys.argv[2:]:
    o = rqs(p)
    print(p, {k: ("MATCH" if o[k] == ref[k] else ("MISSING" if o[k] is None else "DIFFERS")) for k in ref})
