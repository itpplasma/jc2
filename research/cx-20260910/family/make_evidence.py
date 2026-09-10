#!/usr/bin/env python3
"""Write evidence.json: SHA256 and size of every artefact of the family lane."""
import hashlib, json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = ["report.md",
         "family_identify.py", "family_identify_out.txt",
         "family_escape.py", "family_escape_out.txt", "family_chi_table.json",
         "family_boundary.py", "family_boundary_out.txt",
         "family_disc_sections.py", "family_disc_sections_out.txt",
         "make_evidence.py"]


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as fh:
        for c in iter(lambda: fh.read(1 << 16), b''):
            h.update(c)
    return h.hexdigest()


def blob(p):
    try:
        return subprocess.run(["git", "hash-object", p], cwd=HERE,
                              capture_output=True, text=True,
                              check=True).stdout.strip()
    except Exception:
        return None


out = {"lane": "research/cx-20260910/family",
       "date": "2026-09-10",
       "sympy": __import__("sympy").__version__,
       "python": sys.version.split()[0],
       "files": {}}
for f in FILES:
    p = os.path.join(HERE, f)
    if not os.path.exists(p):
        out["files"][f] = {"present": False}
        continue
    out["files"][f] = {"present": True, "bytes": os.path.getsize(p),
                       "sha256": sha(p), "git_blob": blob(p)}

# check counts, scraped from the recorded outputs
counts = {}
for f, tag in [("family_identify_out.txt", "identify"),
               ("family_escape_out.txt", "escape"),
               ("family_boundary_out.txt", "boundary"),
               ("family_disc_sections_out.txt", "disc_sections")]:
    p = os.path.join(HERE, f)
    if os.path.exists(p):
        counts[tag] = sum(1 for L in open(p) if L.startswith("PASS"))
out["pass_counts"] = counts
out["pass_total"] = sum(counts.values())
with open(os.path.join(HERE, "evidence.json"), "w") as fh:
    json.dump(out, fh, indent=1, sort_keys=True)
print(json.dumps(out, indent=1, sort_keys=True))
