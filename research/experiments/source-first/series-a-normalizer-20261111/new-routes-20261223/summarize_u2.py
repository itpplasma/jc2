# Summary of alpha_u2.log: per (d, alpha) the 2-adic valuation of kappa = 2/alpha, the number of
# solutions, whether every solution has a unique zero of U of smallest 2-adic absolute value (U2),
# and the set of valuations v(r) of the innermost zeros.
import re, ast, sys
from fractions import Fraction as Fr
rows = []; cur = None
for line in open(sys.argv[1]):
    m = re.match(r"alpha=(\S+) \(v_2\(alpha\)=(-?\d+)\) d=(\d+): (\d+) solutions", line)
    if m:
        cur = dict(alpha=m.group(1), vk=1 - int(m.group(2)), d=int(m.group(3)), n=int(m.group(4)), u2=True, inner=set()); rows.append(cur); continue
    m = re.match(r"\s+(\d+) solutions: v\(U'\(0\)\) = (\S+), zeros of U \(v\(r\), mult\) = (.*)$", line)
    if m and cur:
        zs = ast.literal_eval(m.group(3))
        if zs:
            v0, mult = zs[0]; cur['inner'].add(v0)
            if mult != 1: cur['u2'] = False
print('| d | alpha | v_2(kappa) | solutions | (U2) | v_2 of innermost zero |')
print('|---|---|---|---|---|---|')
for r in sorted(rows, key=lambda r: (r['d'], -r['vk'], r['alpha'])):
    print('| %d | %s | %d | %d | %s | %s |' % (r['d'], r['alpha'], r['vk'], r['n'], 'yes' if r['u2'] else 'NO', ', '.join(sorted(r['inner'], key=lambda s: Fr(s)))))
