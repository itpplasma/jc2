#!/usr/bin/env sage
# Exact Nori numbers for a polynomial curve C = image(t -> (p(t), q(t))), one place at infinity.
#   * resolves ONLY the branch at infinity (embedded resolution of branch + line at infinity to an
#     SNC boundary meeting the strict transform transversally at a non-corner point), by exact
#     blowups of the parametrized branch (power series in u = 1/t over QQ);
#   * finite singularity profile from the double-point scheme (nodes; unibranch points resolved
#     by the same blowup routine; multibranch non-nodal points are reported and NOT costed);
#   * Nori number  N = C~^2 - 2 #nodes  after resolving infinity and all non-nodal finite points,
#     cross-checked against  N = 3d - 2 - sum_inf m_i - sum_fin m_i, and delta_inf against the genus.
# Imported statement (docs/literature-statements.yaml NORI83-P327, QUOTED-CHECKED, nodal form only):
#   N > 0  =>  pi_1(A^2 \ C) abelian.   N <= 0 decides nothing.
# Usage: sage nori_infinity.sage "<p>" "<q>"     (polynomials in t with rational coefficients)
# Worker SI-crossed-corridor, 21 Sep 2026.  Evidence only (computation).
import sys
from sage.all import *
R = PolynomialRing(QQ, 't'); t = R.gen()
p = R(sage_eval(sys.argv[1], locals={'t': t})); q = R(sage_eval(sys.argv[2], locals={'t': t}))
if p.degree() > q.degree():
    p, q = q, p
a, d = p.degree(), q.degree()
print("p =", p); print("q =", q); print("degrees (deg p, deg q) = (%d, %d), gcd = %d, d = deg C = %d" % (a, d, gcd(a, d), d))
N = 40 + 6 * d
L = LaurentSeriesRing(QQ, 'u', default_prec=N); u = L.gen()
def series_at_infinity(f):
    return sum(QQ(c) * u**(-k) for k, c in enumerate(f.list()))

def blowup_sequence(A, Bs, bdA, bdB, label):
    """Embedded resolution of the branch (A(u), B(u)) at the origin; bdA/bdB: are {A=0}/{B=0} boundary
    components through the origin.  Returns the multiplicity list (all blowups, including the
    multiplicity-one ones needed for SNC transversality at a non-corner point)."""
    mults = []
    for step in range(200):
        oa, ob = A.valuation(), Bs.valuation()
        assert oa > 0 and ob > 0, (oa, ob)
        m = min(oa, ob)
        nbd = int(bdA) + int(bdB)
        if m == 1 and nbd == 1 and ((bdA and oa == 1) or (bdB and ob == 1)):
            break            # smooth branch, transversal to the single boundary component: done
        mults.append(m)
        if oa <= ob:
            A, Bs = A, Bs / A
            bdA, bdB = True, bdB    # E_new = {A = 0}; strict transform of {B = 0} stays {B' = 0}
            c = Bs[0]
            if c != 0:
                Bs = Bs - c; bdB = False
        else:
            A, Bs = A / Bs, Bs
            bdA, bdB = bdA, True
            c = A[0]
            if c != 0:
                A = A - c; bdA = False
        if (A != 0 and A.valuation() >= N - 5) or (Bs != 0 and Bs.valuation() >= N - 5):
            raise RuntimeError("precision exhausted at " + label)
    return mults

# ---- branch at infinity: chart (X, Z) = (x/y, 1/y) at (0:1:0); line at infinity L = {Z = 0}
X = series_at_infinity(p) / series_at_infinity(q); Z = 1 / series_at_infinity(q)
assert X.valuation() == d - a and Z.valuation() == d
m_inf = blowup_sequence(X, Z, False, True, "infinity")
S1, S2 = sum(m_inf), sum(m*m for m in m_inf)
delta_inf = sum(m*(m-1) for m in m_inf) // 2
print("infinity multiplicity sequence:", m_inf)
print("  sum m_i = %d, sum m_i^2 = %d, delta_inf(blowups) = %d, C~^2 (infinity resolved only) = %d" % (S1, S2, delta_inf, d*d - S2))

# ---- finite double-point scheme
T2 = PolynomialRing(QQ, ['t1', 't2'], order='degrevlex'); t1, t2 = T2.gens()
P1 = T2((p(t1) - p(t2)) // (t1 - t2)); P2 = T2((q(t1) - q(t2)) // (t1 - t2))
I = T2.ideal([P1, P2])
assert I.dimension() == 0, "double-point scheme not finite: parametrization not birational or degenerate"
length = I.vector_space_dimension()
delta_fin = length // 2
print("double-point scheme length = %d  =>  delta_fin = %d ; genus check: (d-1)(d-2)/2 - delta_inf - delta_fin = %d (must be 0)"
      % (length, delta_fin, (d-1)*(d-2)//2 - delta_inf - delta_fin))
nodes = 0; unibranch = []; multibranch_bad = []
for Q_ in I.primary_decomposition():
    Pr = Q_.radical(); mult = Q_.vector_space_dimension() // Pr.vector_space_dimension()
    on_diag = (t1 - t2) in Pr
    npts = Pr.vector_space_dimension()      # number of geometric points (over Qbar) in this component
    if not on_diag:
        if mult == 1:
            nodes += npts // 2 if npts % 2 == 0 else 0   # (a,b) and (b,a) may lie in one Galois orbit
            if npts % 2 == 1:
                multibranch_bad.append(("odd orbit?", str(Pr.gens())))
        else:
            multibranch_bad.append((mult, npts, str(Pr.gens())))
    else:
        unibranch.append((mult, npts, Pr))
print("nodes (transversal double points): %d" % nodes)
E_fin_sum = 0; E_fin_sq = 0; delta_unib = 0
for mult, npts, Pr in unibranch:
    # local branch at each diagonal point t = t0 (npts conjugate points; all have the same sequence)
    g = Pr.elimination_ideal([t2]).gens()[0].univariate_polynomial()
    K = QQ if g.degree() == 1 else NumberField(g, 'w')
    t0 = -g[0] / g[1] if g.degree() == 1 else K.gen()
    Lk = LaurentSeriesRing(K, 'v', default_prec=N); v = Lk.gen()
    A = sum(K(c) * (t0 + v)**k for k, c in enumerate(p.list())); Bs = sum(K(c) * (t0 + v)**k for k, c in enumerate(q.list()))
    A = A - A[0]; Bs = Bs - Bs[0]
    ms = blowup_sequence(A, Bs, False, False, "finite t0=%s" % t0)
    dl = sum(m*(m-1) for m in ms) // 2
    print("  unibranch finite point(s) t0 root of %s (%d point(s)): local double-point length %d = 2*delta_loc, multiplicity sequence %s (delta %d, sum m %d, sum m^2 %d)"
          % (g, npts, mult, ms, dl, sum(ms), sum(m*m for m in ms)))
    assert 2 * dl == mult
    E_fin_sum += npts * sum(ms); E_fin_sq += npts * sum(m*m for m in ms); delta_unib += npts * dl
if multibranch_bad:
    print("  WARNING multibranch non-nodal finite points (not costed):", multibranch_bad)
print("profile check: 2*nodes + 2*delta(unibranch) = %d vs 2*delta_fin = %d" % (2*nodes + 2*delta_unib, 2*delta_fin))
Csq = d*d - S2 - E_fin_sq
Nori = Csq - 2*nodes
print("C~^2 after resolving infinity and all unibranch finite points = %d ; 2*nodes = %d" % (Csq, 2*nodes))
print("NORI NUMBER N = C~^2 - 2 nodes = %d ; identity check 3d-2 - sum_inf m - sum_fin m = %d" % (Nori, 3*d - 2 - S1 - E_fin_sum))
print("Nori (nodal form, NORI83-P327) applies (N > 0):", Nori > 0)
