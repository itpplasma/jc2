#!/usr/bin/env python3
"""Check the empirical regularity  rank H^ab  vs  #cycles(rho(m))  on the §5 list."""
import importlib.util, os, collections
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "P-INV-D-construction-3-enum.py")).read().split("if __name__")[0]
g = {"__file__": os.path.join(HERE, "P-INV-D-construction-3-enum.py")}
exec(src, g)
rs = g["rs"]; scan = g["scan"]
cases = []
for (a, b) in [(2,3),(2,5),(2,7),(3,4),(3,5),(3,7),(3,8),(4,5),(4,7),(5,6),(5,7),(5,8),(6,7),(7,8)]:
    ng, rel = rs.torus_group(a, b)
    cases.append(("x^%d=y^%d" % (a, b), ng, rel, [rs.meridian(a, b)]))
ng, rel = rs.braid3();        cases.append(("cusp/B_3", ng, rel, [[(0,1)]]))
ng, rel = rs.free_group(1);   cases.append(("nodal cubic/Z", ng, rel, [[(0,1)]]))
ng, rel = rs.free_group(2);   cases.append(("two parallel lines/F_2", ng, rel, [[(0,1)],[(1,1)]]))
ng, rel = rs.abelian_free2(); cases.append(("two crossing lines/Z^2", ng, rel, [[(0,1)],[(1,1)]]))
eq = lt = gt = tot = 0
tab = collections.Counter()
for (nm, ng, rel, mer) in cases:
    for mu in range(1, 7):
        for key, (f, tor, cts, ts, fixsum) in scan("", ng, rel, mer, mu).items():
            ncyc = sum(len(rs.cycle_type(rs.wperm(w, list(key)))) for w in mer)
            tot += 1
            if f == ncyc: eq += 1
            elif f < ncyc: lt += 1; print("  rank < cycles:", nm, mu, list(key), f, ncyc)
            else: gt += 1; print("  rank > cycles:", nm, mu, list(key), f, ncyc)
            tab[(bool(tor))] += 1
print("total (G,rho) entries mu=1..6 : %d" % tot)
print("  rank H^ab == sum_i #cycles(rho(m_i))           : %d" % eq)
print("  rank <  : %d      rank >  : %d" % (lt, gt))
print("  with torsion: %d, torsion-free: %d" % (tab[True], tab[False]))
