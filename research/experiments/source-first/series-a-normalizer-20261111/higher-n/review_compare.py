# Audit of the note's code (task 1e): compare the note's conditions and msolve chart inputs with the reviewer's.
# usage: python3 review_compare.py dir_with_note_chart_files p n [n ...]     output -> review_compare.log
# The chart files are those written by the note's decide_charts.py (run into a scratch directory).
# Their variables b_(m+j), lam carry the exponent multipliers j, 1; undoing them must give the reviewer's chart.
import sys, os
from sage.all import QQ, GF, PolynomialRing
from review_gen import conditions
from review_singular import chart_polys
from common import conditions_beta          # the note's generator (comparison only)

d = sys.argv[1]; p = int(sys.argv[2]); ns = [int(a) for a in sys.argv[3:]]
F = GF(p)
for n in range(1, 7):
    Rn, wn, un, gn = conditions_beta(n, QQ, homog=True)
    R, g = conditions(n, QQ)
    phi = Rn.hom([R(str(x)) for x in Rn.gens()], R)
    print('n=%d over QQ: note conditions u_k(b,lam) == reviewer conditions: %s' % (n, [phi(f) for f in gn] == g))
for P in (1073741827, 2147483629):
    Rn, wn, un, gn = conditions_beta(7, GF(P), homog=True)
    R, g = conditions(7, GF(P))
    phi = Rn.hom([R(str(x)) for x in Rn.gens()], R)
    print('n=7 over GF(%d): note conditions == reviewer conditions: %s' % (P, [phi(f) for f in gn] == g))
for n in ns:
    R, g = conditions(n, F)
    for m in range(1, n + 1):
        names, mine = chart_polys(n, m, F, g)
        lines = open(os.path.join(d, 'chart_n%d_m%d_p%d.ms' % (n, m, p))).read().split('\n')
        assert lines[0] == ','.join(names) and int(lines[1]) == p
        Rm = mine[0].parent()
        mult = list(range(1, n - m + 1)) + [1]
        theirs = [Rm(s.strip().rstrip(',')) for s in lines[2:] if s.strip()]
        up = Rm.hom([x**e for x, e in zip(Rm.gens(), mult)], Rm)
        print('n=%d m=%d: note chart file = reviewer chart with x -> x^%s: %s' % (n, m, mult, [up(f) for f in mine] == theirs))
