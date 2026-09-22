# newton46.sage -- exhaustive leading-order (Newton polygon) analysis of the (4,6) conditions
#   K1 = const, K2 = const   (K_j = [Z^{-j}] Theta, formulas verified by k_formulas.sage)
# with deg q = 2w (lc 1), deg a_1 = a in [0,3w) (a_1 != 0, lc alpha), deg r = b < 4w (lc beta; or r = 0).
# Set w = 1 (everything scales).  For each zero-pattern of (c5,c3,c2,c1) and each rational (a,b) on a grid,
# the initial forms of K1, K2 w.r.t. the weights (2, a, b) must vanish at (q,a1,r) = (1,alpha,beta) whenever
# their weighted degree is positive.  Surviving (pattern,a,b) are listed with the solved leading coefficients
# and the initial form of K3 (whose non-vanishing gives deg K3 exactly).
from sage.all import *
from itertools import product
R = PolynomialRing(QQ, ['q', 'a1', 'r', 'c5', 'c3', 'c2', 'c1', 'al', 'be'])
q, a1, r, c5, c3, c2, c1, al, be = R.gens()
K1 = QQ(5)/16*q**3*c5 + QQ(5)/32*a1**2*c5 + QQ(5)/8*q*r*c5 + QQ(3)/8*q**2*c3 + QQ(3)/4*a1*r + QQ(3)/4*r*c3 + QQ(1)/2*a1*c2 + QQ(1)/2*q*c1
K2 = -QQ(5)/32*q**2*a1*c5 - QQ(3)/8*q*a1**2 + QQ(5)/16*a1*r*c5 - QQ(3)/8*q*a1*c3 + QQ(3)/8*r**2 + QQ(1)/2*r*c2 + QQ(1)/4*a1*c1
K3 = -QQ(5)/128*q**4*c5 - QQ(15)/64*q*a1**2*c5 - QQ(5)/32*q**2*r*c5 - QQ(1)/16*q**3*c3 - QQ(1)/16*a1**3 - QQ(3)/4*q*a1*r + QQ(5)/32*r**2*c5 - QQ(3)/32*a1**2*c3 - QQ(3)/8*q*r*c3 - QQ(1)/2*q*a1*c2 - QQ(1)/8*q**2*c1 + QQ(1)/4*r*c1
cs = [c5, c3, c2, c1]
def wdeg(mono, a, b):        # weighted degree of a monomial exponent tuple, r-weight b (None if r = 0)
    e = mono
    if e[2] > 0 and b is None:
        return None
    return 2 * e[0] + a * e[1] + (b * e[2] if e[2] > 0 else 0)
def initial_form(K, a, b, zero):
    """(max weighted degree, initial form with q->1, a1->al, r->be) over monomials not killed by zero pattern."""
    best = None; terms = []
    for mono, cf in K.dict().items():
        if any(mono[3 + i] > 0 for i in zero):      # contains a constant set to zero
            continue
        d = wdeg(mono, a, b)
        if d is None:
            continue
        if best is None or d > best:
            best = d; terms = [(mono, cf)]
        elif d == best:
            terms.append((mono, cf))
    if best is None:
        return None, R(0)
    F = sum(cf * al**mono[1] * be**mono[2] * prod(cs[i]**mono[3 + i] for i in range(4)) for mono, cf in terms)
    return best, F
# exact candidate set: (a,b) must make >=2 terms tie in K2 and >=2 in K1 (or K1 max <= 0), so (a,b) lies on
# a K2 tie-line and a K1 tie-line: enumerate all intersection points, and generic points of coinciding lines.
def degfun(K):
    fs = set()
    for mono in K.dict():
        fs.add((2 * mono[0], mono[1], mono[2]))          # degree = c0 + c1*a + c2*b
    return list(fs)
D1, D2 = degfun(K1), degfun(K2)
def lines(D):
    L = []
    for i in range(len(D)):
        for j in range(i + 1, len(D)):
            f, g = D[i], D[j]
            L.append((f[0] - g[0], f[1] - g[1], f[2] - g[2]))   # c + A a + B b = 0
    return [l for l in L if l != (0, 0, 0)]
L1, L2 = lines(D1), lines(D2)
cands = set()
for l in L1:
    for m in L2:
        det = l[1] * m[2] - l[2] * m[1]
        if det != 0:
            a = QQ(-l[0] * m[2] + m[0] * l[2]) / det
            b = QQ(-l[1] * m[0] + m[1] * l[0]) / det
            cands.add((a, b))
        else:   # parallel or identical: identical -> whole line; sample generic points
            if (l[0] * m[1] - l[1] * m[0] == 0) and (l[0] * m[2] - l[2] * m[0] == 0):
                for t in [QQ(1)/7, QQ(2)/7, QQ(11)/13, QQ(3)/5, QQ(1)/2, QQ(5)/3]:
                    if l[2] != 0:
                        cands.add((t, QQ(-l[0] - l[1] * t) / l[2]))
                    elif l[1] != 0:
                        cands.add((QQ(-l[0]) / l[1], t))
# r = 0 case (b = None): ties in a only
for l in L1 + L2:
    if l[2] == 0 and l[1] != 0:
        cands.add((QQ(-l[0]) / l[1], None))
# extra safety points: K1-max <= 0 situations (all constants zero, r=0 or both constant) and r = 0 samples
for a_ in [QQ(0), QQ(1)/2, QQ(1), QQ(3)/2, QQ(2), QQ(5)/2]:
    cands.add((a_, None)); cands.add((a_, QQ(0)))
cands = sorted([c for c in cands if 0 <= c[0] < 3 and (c[1] is None or c[1] < 4)], key=lambda c: (c[0], -1 if c[1] is None else c[1]))
print("exact candidate (a,b) points:", len(cands))
avals = None
survivors = []
for zero in product([False, True], repeat=4):
    zero_idx = [i for i in range(4) if zero[i]]
    nonzero = [cs[i] for i in range(4) if not zero[i]]
    for (a, b) in cands:
        if True:
            d1, F1 = initial_form(K1, a, b, zero_idx)
            d2, F2 = initial_form(K2, a, b, zero_idx)
            conds = []
            if d1 is not None and d1 > 0: conds.append(F1)
            if d2 is not None and d2 > 0: conds.append(F2)
            # nondegeneracy: al != 0, be != 0 (if r != 0), nonzero constants != 0
            nz = al * prod(nonzero) * (be if b is not None else 1)
            I = R.ideal(conds + [c_ for c_ in cs if c_ in [cs[i] for i in zero_idx]])
            Isat = I.saturation(R.ideal([nz]))[0]
            if R(1) in Isat:
                continue
            d3, F3 = initial_form(K3, a, b, zero_idx)
            F3r = Isat.reduce(F3)
            unit = R(1) in (Isat + R.ideal([F3])).saturation(R.ideal([nz]))[0]   # F3 vanishes nowhere on V(Isat) off nz=0
            survivors.append((zero_idx, a, b, d1, d2, d3, F3r != 0, unit, Isat.groebner_basis()))
print("survivors (zero pattern indices in [c5,c3,c2,c1], a, b, degK1top, degK2top, degK3top, K3top nonzero, K3top unit on V):")
for s in survivors:
    print("  zero=%s a=%s b=%s d1=%s d2=%s d3=%s K3top!=0:%s K3top-unit:%s  leading relations: %s" % s)
