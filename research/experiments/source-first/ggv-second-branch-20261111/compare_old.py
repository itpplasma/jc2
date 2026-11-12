# The conditions of ../series-a-normalizer-20261111/kindS_weighted.py (which impose q''(0) = 0, following the third
# condition of (3.9) as printed in GGV 2013) are exactly the present conditions restricted to the slice c2 = 0.
import sys, os
sys.dont_write_bytecode = True
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here); sys.path.insert(1, os.path.join(here, '..', 'series-a-normalizer-20261111'))
from kindS_conditions import conditions
import kindS_weighted as old
for n in (1, 2, 3, 4):
    S, names, wts, a, conds = conditions(n, c2free=False)
    S2, w2, n2, c_old = old.conditions(n)
    S3, names3, wts3, a3, conds3 = conditions(n)
    g3 = S3.gens_dict()
    same = all(S(str(f)) == S(str(g)) for f, g in zip(conds, c_old))
    restr = all(S(str(f.subs({g3['c2']: 0}))) == S(str(g)) for f, g in zip(conds3, c_old))
    print('n=%d: old conditions = new conditions with c2 = 0: %s; = restriction of the c2-free conditions: %s' % (n, same, restr))
