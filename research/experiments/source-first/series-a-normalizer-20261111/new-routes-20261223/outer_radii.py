# For every (d, alpha) in alpha_u2.log with v_2(kappa) >= 0 (kappa = 2/alpha): the multiset of
# (number of solutions, zero radii of U other than the innermost one).  Prints the distinct multisets per d.
import re, ast, sys
cur = None; data = {}
for line in open(sys.argv[1]):
    m = re.match(r"alpha=(\S+) \(v_2\(alpha\)=(-?\d+)\) d=(\d+):", line)
    if m:
        vk = 1 - int(m.group(2)); cur = (int(m.group(3)), m.group(1)) if vk >= 0 else None
        if cur: data[cur] = []
        continue
    m = re.match(r"\s+(\d+) solutions: v\(U'\(0\)\) = (\S+), zeros of U \(v\(r\), mult\) = (.*)$", line)
    if m and cur: data[cur].append((int(m.group(1)), tuple(ast.literal_eval(m.group(3))[1:])))
for d in sorted({k[0] for k in data}):
    pats = {}
    for (dd, al), rows in data.items():
        if dd == d: pats.setdefault(tuple(sorted(rows)), []).append(al)
    for p, als in pats.items(): print('d=%d: outer radii %s for alpha in %s' % (d, list(p), als))
