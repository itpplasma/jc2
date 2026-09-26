# Reviewer recheck of the screen arithmetic with BAD sets from oracle_fox.py
# (fox_all_m6.log for m<=6, fox_a2_m7_9.log for A_2 m=7..9). Parses screen.log.
import re, ast
BAD = {(2,3): {3,6,9}, (3,4): {3,4,6}, (2,5): {5}, (3,5): {3,5,6}}
KNOWN = {(2,3): 9, (3,4): 6, (2,5): 6, (3,5): 6}
kill = surv = unk = 0; mism = []
for line in open("../screen.log"):
    m = re.match(r"\(r,s\)=\((\d),(\d)\) mu=(\d+) h=(\d):.*?survive \d+: (.*) \|\| KILLED: (.*)", line)
    if not m: continue
    r, s, mu = int(m[1]), int(m[2]), int(m[3])
    for seg, tag in ((m[5], "S"), (m[6], "K")):
        for item in [x for x in seg.split("; ") if x.strip()]:
            parts = ast.literal_eval(item.split(" E=")[0]); E = mu - 1 - sum(map(sum, parts))
            assert E == int(item.split(" E=")[1].split()[0])
            v = "S"
            for P in parts:
                if 2*sum(P) > mu:
                    if sum(c in BAD[(r,s)] for c in P) > E: v = "K"
                    if any(c > KNOWN[(r,s)] for c in P): unk += 1
            kill += v == "K"; surv += v == "S"
            if v != tag: mism.append((r, s, mu, parts, tag, v))
print("killed", kill, "survive", surv, "still-unknown", unk, "mismatches vs author", mism)
