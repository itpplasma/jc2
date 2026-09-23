# Smooth-corner (corner 2) handle surface Sigma_2 on every hM=2 one-singular-corner class.
# Class list: bb3 verify.py generator (1587 classes, window a_j<=40, cones<=13, g<=12).
# Route A: geometric, per class. On dN(K_2) write h = x mu + a2 lam (x = lk(h,K_2) = product
#   of the genuine orders OTHER than the order-a2 fibre, i.e. of cones and a1). The cap relation
#   beta_2 = mu = a2 m_2 - h gives m_2 = ((1+s x)/a2) mu + lam for the sign s=+-1 of the
#   orientation; n_2 = (1+s x)/a2. We record which signs are integral. Genus of K_2: unknot if
#   a2>1 (exceptional axis) or if <=1 genuine order; else T(p,q), g=(p-1)(q-1)/2.
# Route B: closed form V = D a1 (t - sum 1/A) + D - 1 for n_2+e_2-1 at bb1's sign n_2=(1-D a1)/a2.
import sys, json
sys.dont_write_bytecode = True
from fractions import Fraction as F
from math import prod
sys.path.insert(0, '/home/ert/proj/jc2/research/coord-20260922/bb3-r5ii-hm2-repair-review')
from verify import build_classes

cls = build_classes()
bad, nclass, pat = [], 0, {}
for c in cls:
    nclass += 1
    t, cones, a1, a2, L0, e2 = c['t'], c['cones'], c['a1'], c['a2'], c['L0'], c['e2']
    D = prod(cones) if cones else 1
    genuine = list(cones) + ([a1] if a1 > 1 else [])
    x = prod(genuine) if genuine else 1
    assert x == D * a1
    # route A
    signs = [s for s in (1, -1) if (1 + s * x) % a2 == 0]
    if a2 > 1 or len(genuine) <= 1:
        g = 0
    else:
        p, q = genuine; g = (p - 1) * (q - 1) // 2
    nA = (1 - x) // a2 if (1 - x) % a2 == 0 else None     # bb1/P2 sign
    VA = None if nA is None else nA + abs(1 - e2)
    # route B
    VB = D * a1 * (t - sum(F(1, A) for A in cones)) + D - 1
    key = (t, a1 > 1, a2 > 1)
    pat[key] = pat.get(key, 0) + 1
    ok = (nA is not None) and VA == VB and VA > 2 * g - 2
    # orientation-robust variant: every integral sign, and the mirror n -> -n
    robust = all(v > 2 * g - 2 for s in signs for v in
                 ((1 + s * x) // a2 + abs(1 - e2), -((1 + s * x) // a2) + abs(1 - e2)))
    if not ok:
        bad.append((c, nA, VA, str(VB), g))
    c['robust'] = robust
print('classes', nclass, 'patterns', pat)
print('failures (bb1 sign):', len(bad))
for b in bad[:5]: print(b)
print('orientation-robust (all integral signs and mirror) classes:', sum(c['robust'] for c in cls))
nr = [c for c in cls if not c['robust']]
print('non-robust examples', [(c['t'], c['cones'], c['a1'], c['a2'], c['g'], c['L0'], c['e1'], c['e2']) for c in nr[:6]])
m = [c for c in cls if (c['t'], c['a1'], c['a2'], c['g'], c['L0'], c['e1'], c['e2']) in
     ((0, 5, 4, 4, 9, 7, 2), (0, 7, 2, 4, 9, 5, 4))]
for c in m:
    x = c['a1']; print('mu20 class', c['a1'], c['a2'], c['e2'], 'integral n2 over signs:',
          [(s, (1 + s * x) // c['a2']) for s in (1, -1) if (1 + s * x) % c['a2'] == 0], 'robust', c['robust'])
