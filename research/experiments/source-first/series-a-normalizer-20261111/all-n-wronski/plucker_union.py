# Pluecker test on class +, class - and their union (common T). Consequences of (III) and of the identities hold on
# the union; a relation with a class-dependent T (what W predicts) holds on one class only. Generators selected as
# in plucker.py on the union.  usage: python3 plucker_union.py SET d
import sys
from wtools import *
args = sys.argv[1:]; sys.argv = sys.argv[:1] + ['P1']
src = open('plucker.py').read(); exec(src.split('name = sys.argv[1]')[0])
name, d = args[0], int(args[1])
fn, shift = SETS[name]
top = d + shift if shift is not None else (d + 1) // 2 + 1
U_ = classes(d)['+'] + classes(d)['-']
gen0 = fn(U_[0], top)
allg = [[x[1] for x in fn(o, top)] for o in U_]
keep = independent(allg)
fixed = [gen0[i][2] for i in keep]; parity = [gen0[i][3] for i in keep]
out = []
for key, sols in [('+', classes(d)['+']), ('-', classes(d)['-']), ('union', U_)]:
    gens = [[x[1] for x in fn(o, top)] for o in sols]
    gens = [[g[i] for i in keep] for g in gens]
    res = test_C(gens, fixed, parity, 2 * top - 2)
    n1, n0, q1, q0 = res[4]
    out.append('%s: null %d, identities %d, vv-ranks %d/%d, next %s (rows %d)' % (key, n1, n0, q1, q0, count_null(res[0])[1], res[2]))
print('%s d=%d (%d generators, %d unknowns): ' % (name, d, len(keep), res[3]) + ' | '.join(out))
