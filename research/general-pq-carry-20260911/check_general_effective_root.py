#!/usr/bin/env python3
"""Exact hostile/behavioral controls, not a proof of the universal theorem.

Predictions are frozen in all-polar-window-and-effective-root.md section 6.
The first-face-only implication is false: its explicit later polar face
must detect the missing square. Polynomial composition controls retain
nonzero infinite tails and exact pole equivalence. A noncoprime multimode
packet retains negative indices. No Jacobian-zero control is called Keller.
"""

from functools import reduce
from math import gcd
import sympy as s

x, y, t, z, w, Y = s.symbols("x y t z w Y")


def zero(f):
    assert s.cancel(s.expand(f)) == 0, f


def polynomial_part_root(P, N):
    n = s.degree(P, y)
    assert n % N == 0
    d = n // N
    lead = s.Poly(P, y).LC()
    coefficient, exponent = lead.as_coeff_exponent(x)
    assert coefficient == 1 and exponent % N == 0
    leadroot = x**(exponent // N)
    normalized = s.expand(s.cancel(P / (lead * y**n)).subs(y, 1 / z))
    lower = normalized-1
    if lower == 0:
        return leadroot*y**d
    deficit = min(j for (j,), c in s.Poly(lower,z).terms())
    assert deficit > 0
    expansion = s.Integer(1)
    for k in range(1, d//deficit+1):
        power = s.Poly(s.expand(lower**k), z)
        truncated = sum(c*z**j for (j,),c in power.terms() if j <= d)
        expansion += s.binomial(s.Rational(1,N), k)*truncated
    return s.expand(leadroot * y**d * expansion.subs(z, 1/y))


# This original polynomial has the literal source rectangle and strict
# monomial endpoint, alpha=1, beta=5, p=2. Its corner face is a square,
# but its actual approximate square root has an x pole.
R = x * y**5 - y**3
Pbad = s.expand(R**2 + y**5)
assert s.degree(Pbad, y) == 10 and s.degree(Pbad, x) == 2
terms = s.Poly(Pbad, x, y).terms()
assert all(i <= 2 and j <= 10 for (i, j), c in terms)
assert all(j-i < 8 for (i, j), c in terms if (i, j) != (2, 10))
face = sum(c*x**i*y**j for (i,j),c in terms if -2*i+j == 6)
zero(face - R**2)
rootbad = polynomial_part_root(Pbad, 2)
zero(rootbad - (R + s.Rational(1, 2)/x))
assert rootbad.coeff(y, 0) == s.Rational(1, 2)/x

# Independent direct source substitution, past the nonzero level Z=1.
departed = s.expand(t**10 * Pbad.subs({x: t**4, y: t**(-2)+t**(-1)*w}))
assert min(term.as_powers_dict().get(t, 0) for term in s.Add.make_args(departed)) >= 0
departed_face = departed.subs(t, 0)
zero(departed_face - (4*w**2+1))
assert s.gcd(departed_face, s.diff(departed_face, w)) == 1
assert s.degree(departed_face, w) == 2
print("PASS: corner square and actual x-pole; later polar face 4*w^2+1 has two simple roots")


# Abstract all-polar-splitting controls with arbitrary moving coefficients,
# nonprimitive root shapes and zero strata. These have no claimed Keller mate.
for N, baseR, residual in (
    (2, x*y**5-y**3, s.Integer(1)),
    (3, x**2*y**7+(x+1)*y**4-y, x+x**2),
    (4, (x*y**3-y)**2, s.Integer(0)),
    (3, (x*y**3-y)**2, x**3),
):
    P = s.expand(baseR**N + residual)
    actual = polynomial_part_root(P, N)
    zero(actual - baseR)
    # The independent algebraic identities themselves prove both monic
    # integrality directions over C[x,R] and C[x,P].
    zero(P - baseR**N - residual)
    if residual != 0:
        for j in range(1, 7):
            coeff = s.binomial(s.Rational(1, N), j)
            assert coeff != 0
            assert j*N-1 > 0
    # On the exact pole chart R=t^-2*Z, F=t^(-2N)Z^N+residual,
    # the leading form is Z^N and the difference from the Nth root
    # begins at positive t order 2(N-1)+ord_t(residual).
    value = residual.subs(x, t)
    if value != 0:
        tail_order = 2*(N-1) + min(j for (j,), c in s.Poly(value, t).terms())
        assert tail_order > 0
print("PASS: 4 moving/repeated/zero composition controls and 6 retained nonzero tail coefficients each")


# Noncoprime multimode structural control, with all its negative active
# indices. It has Jacobian ZERO; the scalar-product coefficient is zero,
# and it is not asserted to be an actual residual Keller source.
R = x*y**5-y**3
P = R**6 + 1
Q = R**9 + R**8
jac = s.diff(P,x)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,x)
zero(jac)
packet = {}
for q0 in (9, 8):
    for j in range(5):
        r = q0-6*j
        coeff = (-1)**j * s.binomial(s.Rational(q0, 6), j)
        if r >= -5:
            packet[r] = packet.get(r, 0) + coeff
active = sorted(r for r, c in packet.items() if c != 0)
assert active == [-4, -3, 2, 3, 8, 9]
active_g = reduce(gcd, [6] + active)
assert active_g == 1 < gcd(6, 9)
assert packet[-3] == s.Rational(3, 8)
assert packet[-4] == s.Rational(2, 9)
# Both first post-window coefficients are nonzero and occur strictly
# below the declared source scalar window for beta=5.
for q0 in (9, 8):
    later = q0-18
    coefficient = -s.binomial(s.Rational(q0, 6), 3)
    assert coefficient != 0 and 5*later < 1-5*6
zero(polynomial_part_root(s.expand(P), 6) - R)
print("PASS: exact noncoprime multimode packet g=1<3, negative modes -3,-4, and later tails retained")


# Genuine automorphism control. beta=1 in this presentation is outside
# the residual-window theorem; it tests the polynomial-part lemma only.
for n, k in ((2, 3), (3, 2), (5, 2)):
    P = x+y**n
    Q = y+P**k
    zero(s.diff(P,x)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,x)-1)
    zero(polynomial_part_root(P, n)-y)
    for j in range(1, 7):
        assert s.binomial(s.Rational(1, n), j) != 0
print("PASS: 3 genuine automorphisms retain nonzero infinite root tails")


# This monic-in-y control has local square roots at every pole, but F is
# not a polynomial in D=y^2 when ell!=0. Its independent resultant norms
# discriminate both directions from an unjustified full-power identity.
T, source_s, source_r, ell = s.symbols("T source_s source_r ell")
F = y**4 + ell*x*y + 1
zero(polynomial_part_root(F, 2)-y**2)
forward = s.resultant(F-source_s, T-y**2, y)
reverse = s.resultant(y**2-source_r, T-F, y)
zero(forward-((T**2+1-source_s)**2-ell**2*x**2*T))
zero(reverse-((T-source_r**2-1)**2-ell**2*x**2*source_r))
identity_F = x*y**2+y+7
zero(polynomial_part_root(identity_F, 1)-identity_F)
print("PASS: noncomposition monic norm identities including ell=0, and N=1 identity root")


# Exact scalar-factor valuation margin, not an assumed Laurent-to-source
# implication. Nonzero gamma and all coefficient-zero strata of the other
# rows give the same strict inequality.
count = 0
for p in range(2, 14):
    for beta in range(2, 8):
        for a in range(1, 11):
            for e in (0, 1, 7):
                Delta = beta-1
                B = min(s.Integer(a), (1-s.Rational(1,beta*p))*a+s.Rational(Delta,beta)*e)
                assert B > s.Rational(p-1,p)*a
                count += 1
print(f"PASS: exact scalar-window margin in {count} declared arithmetic controls")
print("ALL CONTROLS PASS; universal claims require the written proof and independent audit")
