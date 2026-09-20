#!/usr/bin/env python3
"""Wide scan for packet P-INV-D-construction-3.

All quasi-homogeneous candidates S_F = {x^a = y^b}, gcd(a,b)=1, 2 <= a < b <= 61,
and all mu with 2 <= mu <= 6.  Aggregate report only: how many (rho up to
simultaneous conjugacy) pass the (E2) support filter, and how each is excluded.
Also tests the empirical inequality  rank H^ab >= #cycles(rho(m)).
"""
import importlib.util, os, sys, math, collections
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "P-INV-D-construction-3-enum.py")).read().split("if __name__")[0]
g = {"__file__": os.path.join(HERE, "P-INV-D-construction-3-enum.py")}
exec(src, g)
rs = g["rs"]; scan = g["scan"]

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 61
pairs = [(a, b) for a in range(2, NMAX) for b in range(a + 1, NMAX + 1) if math.gcd(a, b) == 1]
print("candidates: %d pairs (a,b), 2<=a<b<=%d, gcd=1; mu = 2..6" % (len(pairs), NMAX))

tot = n_tors = n_rank = n_both = n_survive = 0
cyc_fail = 0
rank_by_type = collections.Counter()
survivors = []
for (a, b) in pairs:
    ng, rel = rs.torus_group(a, b)
    mer = rs.meridian(a, b)
    for mu in range(2, 7):
        found = scan("", ng, rel, [mer], mu)
        for key, (f, tor, cts, ts, fixsum) in found.items():
            tot += 1
            m = rs.wperm(mer, list(key))
            ncyc = len(rs.cycle_type(m))
            if f < ncyc:
                cyc_fail += 1
                print("  !! rank %d < #cycles %d at (a,b)=(%d,%d) mu=%d rho=%s" % (f, ncyc, a, b, mu, list(key)))
            bad_t = bool(tor); bad_r = (f > fixsum)
            if bad_t and bad_r: n_both += 1
            elif bad_t: n_tors += 1
            elif bad_r: n_rank += 1
            else:
                n_survive += 1
                survivors.append((a, b, mu, key, f, tor, fixsum))
            rank_by_type[(cts[0], f, tuple(tor))] += 1

print()
print("transitive rho (up to simultaneous conjugacy) passing the (E2) support filter : %d" % tot)
print("  excluded by (N1) torsion only                : %d" % n_tors)
print("  excluded by (N2) rank > sum Fix only         : %d" % n_rank)
print("  excluded by both (N1) and (N2)               : %d" % n_both)
print("  NOT excluded (would need further work)       : %d" % n_survive)
for s in survivors[:20]:
    print("    survivor:", s)
print()
print("empirical inequality rank H^ab >= #cycles(rho(m)) : %d violations out of %d" % (cyc_fail, tot))
print()
print("multiplicity table (meridian cycle type, rank, torsion) -> count, top 25:")
for k, n in rank_by_type.most_common(25):
    print("  meridian type %-16s rank %-2d torsion %-14s : %d" % (k[0], k[1], list(k[2]), n))
