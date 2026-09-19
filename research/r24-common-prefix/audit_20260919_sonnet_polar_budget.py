#!/usr/bin/env python3
"""Independent Sonnet audit script for R27_Q3_SMALLEST_POLAR_BUDGET
(note 13, research/r24-common-prefix/13-q3-smallest-source-polar-budget.md).

This is an AUDIT, not a proof and not a replacement for the frozen checker
check_q3_smallest_polar_budget.py. It uses Sage/Singular (not sympy) so the
methods are implementation-independent of the original checker:

  (i)   direct affine critical-scheme length (Groebner basis quotient
        dimension) on several random rational squarefree/lambda!=0 instances;
  (ii)  local intersection multiplicity at [0:1:0] and [1:0:0] via Singular's
        LOCAL standard basis (ordering 'ds') + vdim -- a different algorithm
        from the note's weighted-blowup + resultant-order method;
  (iii) necessity checks: a repeated-root A0 changes the [1:0:0] multiplicity
        away from 30; lambda=0 changes the [0:1:0] multiplicity away from 27;
  (iv)  common-component / degree-9 sanity check on a random instance;
  (v)   fully symbolic (13 free parameters) re-derivation, via Sage power
        series (not sympy .series), that [t^0]P=W^2 and [t^1]P=b1+d0 exactly;
  (vi)  reversibility of the 34 -> 13 parameter reduction: solving the FULL
        stated normalization (all negative t-powers vanish, t^0 row = W^2,
        t^1 row independent of W) as a linear system over the 34 general
        bidegree-(4,6) coefficients reproduces exactly the free parameter set
        {a0..a5,b0,b1,b2,c0,c1,c2,d0} of family (1)-(2).

Deterministic (fixed seeds), no network access. Runtime: well under 300s.
"""
import random

from sage.all import (QQ, PolynomialRing, singular, binomial, matrix, vector)

Rxy = PolynomialRing(QQ, 'x,y')
x, y = Rxy.gens()


def make_P(a, b, c, d0):
    a0, a1, a2, a3, a4, a5 = a
    b0, b1, b2 = b
    c0, c1, c2 = c
    A0 = a0 + a1*y + a2*y**2 + a3*y**3 + a4*y**4 + a5*y**5 + y**6
    B0 = b0 + b1*y + b2*y**2
    C0 = c0 + c1*y + c2*y**2 - 2*a4*y**3 - 2*a5*y**4 - 2*y**5
    D0 = d0 - b2*y
    E0 = y**4 + a5*y**3 + a4*y**2 - (c2+a3)*y - (c1+a2)
    return x**4*A0 + x**3*B0 + x**2*C0 + x*D0 + E0


def squarefree_A0(a):
    Ru = PolynomialRing(QQ, 'u')
    u = Ru.gen()
    a0, a1, a2, a3, a4, a5 = a
    A0u = u**6+a5*u**5+a4*u**4+a3*u**3+a2*u**2+a1*u+a0
    return A0u.gcd(A0u.derivative()).degree() == 0


def local_mult_at_0inf(P):
    Rs = PolynomialRing(QQ, 'sigma,X'); sigma, X = Rs.gens()
    Rf = Rs.fraction_field()
    Phi = Rs(sigma**10 * P.change_ring(Rf)(X/sigma, 1/sigma))
    F = Phi.derivative(X); G = 10*Phi - sigma*Phi.derivative(sigma) - X*F
    singular.eval("ring rA = 0,(sigma,X),ds;")
    singular.eval("ideal IA = %s, %s;" % (str(F).replace('**', '^'), str(G).replace('**', '^')))
    singular.eval("ideal JA = std(IA);")
    return int(singular.eval("vdim(JA);").strip().splitlines()[-1])


def local_mult_at_1inf(P):
    Rs = PolynomialRing(QQ, 'sigma,v'); sigma, v = Rs.gens()
    Rf = Rs.fraction_field()
    Phi1 = Rs(sigma**10 * P.change_ring(Rf)(1/sigma, v/sigma))
    Fy = Phi1.derivative(v); Gx = 10*Phi1 - v*Fy - sigma*Phi1.derivative(sigma)
    singular.eval("ring rB = 0,(sigma,v),ds;")
    singular.eval("ideal IB = %s, %s;" % (str(Fy).replace('**', '^'), str(Gx).replace('**', '^')))
    singular.eval("ideal JB = std(IB);")
    return int(singular.eval("vdim(JB);").strip().splitlines()[-1])


print("=== (i) random-instance affine critical length ===")
random.seed(2026091901)
found = 0
while found < 5:
    a = [QQ(random.randint(-3, 3)) for _ in range(6)]
    b = [QQ(random.randint(-3, 3)) for _ in range(3)]
    c = [QQ(random.randint(-3, 3)) for _ in range(3)]
    d0 = QQ(random.randint(-3, 3))
    if b[1] + d0 == 0 or not squarefree_A0(a):
        continue
    found += 1
    P = make_P(a, b, c, d0)
    I = Rxy.ideal([P.derivative(x), P.derivative(y)])
    assert I.dimension() == 0
    length = I.vector_space_dimension()
    print("instance", found, "lambda=", b[1]+d0, "length=", length)
    assert length == 24

print("=== (ii)+(iii) local intersection multiplicity (Singular 'ds' std basis) ===")
P19 = make_P((1, 0, 0, 0, 0, 0), (0, 1, 0), (0, 0, 0), 0)
m0 = local_mult_at_0inf(P19); m1 = local_mult_at_1inf(P19)
print("sharp sample (19): mult@[0:1:0]=", m0, " mult@[1:0:0]=", m1)
assert m0 == 27 and m1 == 30

random.seed(77)
found = 0
while found < 6:
    a = [QQ(1)] + [QQ(random.randint(-2, 2)) for _ in range(5)]
    b = [QQ(random.randint(-2, 2)) for _ in range(3)]
    c = [QQ(random.randint(-2, 2)) for _ in range(3)]
    d0 = QQ(random.randint(-2, 2))
    if b[1] + d0 == 0:
        continue
    found += 1
    m0v = local_mult_at_0inf(make_P(a, b, c, d0))
    print("lower-coeff-varied", found, "lambda=", b[1]+d0, "mult@[0:1:0]=", m0v)
    assert m0v == 27

a_rep = [0, 0, 1, 1, 1, 1]  # A0 has a double root at u=0
assert not squarefree_A0(a_rep)
m1_rep = local_mult_at_1inf(make_P(a_rep, [0, 1, 0], [0, 0, 0], 0))
print("repeated-root A0: mult@[1:0:0]=", m1_rep, "(necessity check: != 30)")
assert m1_rep != 30

P_lam0 = make_P([1, 0, 0, 0, 0, 0], [0, 0, 0], [0, 0, 0], 0)  # lambda=0
m0_lam0 = local_mult_at_0inf(P_lam0)
print("lambda=0: mult@[0:1:0]=", m0_lam0, "(necessity check: != 27)")
assert m0_lam0 != 27

print("=== (iv) common-component / degree-9 sanity check ===")
Pg = make_P([2, -1, 0, 1, -2, 1], [1, -2, 1], [0, 1, -1], 1)
Px, Py = Pg.derivative(x), Pg.derivative(y)
gxy = Px.gcd(Py)
print("gcd(Px,Py) is a unit (no common component):", gxy.is_unit())
assert gxy.is_unit()
print("deg Px, deg Py =", Px.degree(), Py.degree(), "(top-degree parts both degree 9)")
assert Px.degree() == 9 and Py.degree() == 9

print("=== (v) symbolic terminal-chart identity (independent of sympy) ===")
names = ['a0', 'a1', 'a2', 'a3', 'a4', 'a5', 'b0', 'b1', 'b2', 'c0', 'c1', 'c2', 'd0']
Rrest = PolynomialRing(QQ, names + ['W'])
gv = {n: g for n, g in zip(names + ['W'], Rrest.gens())}
Frest = Rrest.fraction_field()
PS = Frest[['t']]
tt = PS.gen()
Wf = Frest(gv['W'])
Zt = 1 + tt**4*PS(Wf)

def row(coeffs, yv):
    return sum(cc*yv**k for k, cc in enumerate(coeffs))

a_ = [Frest(gv[n]) for n in ['a0', 'a1', 'a2', 'a3', 'a4', 'a5']]
b_ = [Frest(gv[n]) for n in ['b0', 'b1', 'b2']]
c_ = [Frest(gv[n]) for n in ['c0', 'c1', 'c2']]
d0_ = Frest(gv['d0'])
xt = tt*Zt; yt = 1/(tt**2*Zt)
A0y = a_[0]+a_[1]*yt+a_[2]*yt**2+a_[3]*yt**3+a_[4]*yt**4+a_[5]*yt**5+yt**6
B0y = b_[0]+b_[1]*yt+b_[2]*yt**2
C0y = c_[0]+c_[1]*yt+c_[2]*yt**2-2*a_[4]*yt**3-2*a_[5]*yt**4-2*yt**5
D0y = d0_-b_[2]*yt
E0y = yt**4+a_[5]*yt**3+a_[4]*yt**2-(c_[2]+a_[3])*yt-(c_[1]+a_[2])
Pt2 = (xt**4*A0y + xt**3*B0y + xt**2*C0y + xt*D0y + E0y).add_bigoh(2)
c0t, c1t = Pt2[0], Pt2[1]
print("[t^0]P == W^2 (fully symbolic, 13 params):", c0t == PS(Wf)**2)
print("[t^1]P == b1+d0 (fully symbolic, 13 params):", c1t == b_[1]+d0_)
assert c0t == PS(Wf)**2 and c1t == b_[1]+d0_

print("=== (vi) reversibility of the 34 -> 13 parameter reduction ===")
pnames = ['p%d_%d' % (i, j) for i in range(5) for j in range(7)]
free_p = [nm for nm in pnames if nm != 'p4_6']
Rp = PolynomialRing(QQ, free_p)
pvar = dict(zip(free_p, Rp.gens()))

def p(i, j):
    return Rp(1) if (i, j) == (4, 6) else pvar['p%d_%d' % (i, j)]

slots = {}
for i in range(5):
    for j in range(7):
        e, base = i - j, i - 2*j
        kmax = (1 - base)//4
        if kmax < 0:
            continue
        for k in range(0, kmax+1):
            n = base + 4*k
            if n > 1:
                continue
            slots.setdefault(n, {}).setdefault(k, Rp(0))
            slots[n][k] += p(i, j)*binomial(e, k)

eqs = []
for n in sorted(slots):
    for k, expr in sorted(slots[n].items()):
        if n < 0:
            eqs.append((expr, 0))
        elif n == 0:
            eqs.append((expr, 1 if k == 2 else 0))
        elif n == 1 and k != 0:
            eqs.append((expr, 0))

gens = list(pvar.values())
A_rows = [[QQ(e.coefficient({g: 1})) for g in gens] for e, _ in eqs]
b_vec = [QQ(t) - QQ(e.subs({g: 0 for g in gens})) for e, t in eqs]
M = matrix(QQ, A_rows); bb = vector(QQ, b_vec)
print("equations:", len(eqs), " rank:", M.rank(), " free params:", M.ncols()-M.rank())
assert M.ncols() - M.rank() == 13
Mrr = M.augment(bb).rref()
free_cols = [i for i in range(M.ncols()) if i not in Mrr.pivots()]
free_names = set(free_p[i] for i in free_cols)
claimed = {'p4_0', 'p4_1', 'p4_2', 'p4_3', 'p4_4', 'p4_5',
           'p3_0', 'p3_1', 'p3_2', 'p2_0', 'p2_1', 'p2_2', 'p1_0'}
print("free set matches (a0..a5,b0,b1,b2,c0,c1,c2,d0) exactly:", free_names == claimed)
assert free_names == claimed

print("ALL AUDIT CHECKS PASSED")
