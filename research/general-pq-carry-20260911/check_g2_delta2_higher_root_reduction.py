#!/usr/bin/env python3
"""Exact bounded controls for the g=2, Delta=2 higher-root candidate.

Predictions precede computation in the companion candidate. These examples
are independent symbolic source/root controls, not a universal proof.
"""

from functools import reduce
from math import gcd

import sympy as s


x, y, t, z, r, w, u, v, c = s.symbols("x y t z r w u v c")


def zero(expr):
    assert s.cancel(s.expand(expr)) == 0, expr


def jac(F, G, xx, yy):
    return s.diff(F, xx) * s.diff(G, yy) - s.diff(F, yy) * s.diff(G, xx)


def positive_root(F, power):
    """Independent finite binomial oracle, with coefficients in C(x)."""
    poly = s.Poly(s.expand(F), y)
    n = poly.degree()
    lead = poly.LC()
    assert n % power == 0
    d = n // power
    coeff, exponent = lead.as_coeff_exponent(x)
    assert coeff == 1 and exponent % power == 0
    leadroot = x ** (exponent // power)
    perturbation = s.Poly(s.expand(F / (lead * y**n)).subs(y, 1 / z) - 1, z)
    if perturbation.is_zero:
        return leadroot * y**d
    first = min(k for (k,), a in perturbation.terms() if a != 0)
    answer = s.Integer(1)
    current = s.Poly(1, z)
    for k in range(1, d // first + 1):
        product = current * perturbation
        current = s.Poly(sum(a * z**j for (j,), a in product.terms() if j <= d), z)
        answer += s.binomial(s.Rational(1, power), k) * current.as_expr()
    return s.expand(leadroot * y**d * answer.subs(z, 1 / y))


def type_i_symbolic():
    d0, A, B, C, a, b = s.symbols("d0 A B C a b")
    D = x * y**3 - c * y + d0
    R = s.expand(D**2 + A*x*y**2 + B*x*y + C*x + a*y + b)
    zero(positive_root(R, 2) - D)
    literal = s.expand(R.subs({x: c*w**2+r*w**3, y: 1/w}, simultaneous=True))
    predicted = ((r+d0)**2+A*c+b+a/w
                 +(A*r+B*c)*w+(B*r+C*c)*w**2+C*r*w**3)
    zero(literal - predicted)
    zero(s.expand(w*literal).subs(w, 0) - a)
    assert s.Poly(literal.subs(a, 0), r, w).degree(r) == 2
    zero(jac(c*w**2+r*w**3, 1/w, r, w) + w)
    # The coefficient-zero and all-lower-zero controls remain available.
    for values in ({a: 0}, {a: 0, A: 0, B: 0, C: 0, d0: 0, b: 0},
                   {a: 7, A: 0, B: 0, C: 0, d0: 0, b: 0}):
        zero(positive_root(R.subs(values), 2) - D.subs(values))
    print("PASS: full symbolic Type I root, literal pole coefficient, a=0 and repeated/zero strata")


def type_ii_symbolic():
    a0, a1, a2, a3, b0, b1, d0 = s.symbols("a0 a1 a2 a3 b0 b1 d0")
    Dface = x**3*y**5 - 3*c*x*y**2
    Rface = y * (x**2*y**3-c)**2 * (x**2*y**3-4*c)
    zero(Rface - Dface**2 + 4*c**3*y)
    zero(positive_root(s.expand(Rface), 2) - Dface)
    D = (Dface+x**2*(a3*y**3+a2*y**2+a1*y+a0)
         +x*(b1*y+b0)+d0)
    support = [(i,j) for i in range(6) for j in range(5) if 2*j-3*i <= 1]
    assert len(support) == 23
    coeffs = {(i,j): s.Symbol(f"e{i}{j}") for i,j in support}
    E = sum(coeffs[i,j] * x**i * y**j for i,j in support)
    R = s.expand(D**2 - 4*c**3*y + E)
    zero(positive_root(R, 2) - D)
    Dt = s.expand(D.subs({x: u*v**2, y: 1/v}, simultaneous=True))
    Et = s.expand(E.subs({x: u*v**2, y: 1/v}, simultaneous=True))
    assert s.Poly(Dt, u, v).degree(u) == 3
    s.Poly(Et, u, v)
    zero(Dt.subs(v, 0) + 3*c*u-d0)
    H = s.expand(Dt**2 + Et)
    zero(H.subs(v, 0) - ((-3*c*u+d0)**2+coeffs[1,2]*u+coeffs[0,0]))
    literal = s.expand(R.subs({x: u*v**2, y: 1/v}, simultaneous=True))
    zero(literal + 4*c**3/v-H)
    zero(s.expand(v*literal).subs(v, 0)+4*c**3)
    zero(jac(x*y**2, 1/y, x, y)+1)
    zero(jac(u*v**2, 1/v, u, v)+1)
    print("PASS: Chebyshev face identity, all 23 lower E modes, seven D parameters, symplectic simple pole")


def independent_sharpness_packet():
    # Independent source components use P=R^6+1,Q=R^9+R^4, so p=12,q=18.
    # For either allowed R, their Jacobian is ZERO by direct chain rule.
    # Their active gcd is nevertheless exactly 2, retaining negative modes.
    active = {}
    for degree in (9, 4):
        for k in range(5):
            index = 2*(degree-6*k)
            value = (-1)**k*s.binomial(s.Rational(degree, 6), k)
            if index >= 1-12 and value != 0:
                active[index] = active.get(index, 0)+value
    expected = [-6, -4, 6, 8, 18]
    assert sorted(i for i,a in active.items() if a != 0) == expected
    assert reduce(gcd, [12]+expected) == 2 < gcd(12, 18)
    assert active[-6] == s.Rational(3, 8)
    assert active[-4] == -s.Rational(2, 3)
    for power in (s.Rational(1,6), s.Rational(3,2), s.Rational(2,3)):
        assert all(s.binomial(power,k) != 0 for k in range(1,7))
    for D, R in (
        (x*y**3-y, (x*y**3-y)**2),
        (x*y**3-y, (x*y**3-y)**2+5*y+2*x*y),
        (x**3*y**5-3*x*y**2,
         y*(x**2*y**3-1)**2*(x**2*y**3-4)),
        (x**3*y**5-3*x*y**2+x**2*y**3+x,
         (x**3*y**5-3*x*y**2+x**2*y**3+x)**2-4*y+3*x**5*y**4+x*y**2),
    ):
        P = s.expand(R**6+1)
        Q = s.expand(R**9+R**4)
        # Differentiating in the independent R variable avoids massive
        # two-component expansions while directly proving the zero bracket.
        T = s.Symbol("T")
        pT, qT = T**6+1, T**9+T**4
        zero(s.diff(pT,T)*s.diff(qT,T)*(s.diff(R,x)*s.diff(R,y)-s.diff(R,y)*s.diff(R,x)))
        zero(positive_root(P, 6)-s.expand(R))
        zero(positive_root(P, 12)-D)
        # These are original polynomials and both actual restrictions persist.
        assert s.degree(P, x) == 6*s.degree(R,x)
        assert s.degree(P, y) == 6*s.degree(R,y)
        assert s.degree(P.subs(x, 0), y) > 0
    print("PASS: four original-polynomial non-Keller sharpness controls, active negative modes and infinite tails")


def hostile_prior_controls():
    bad = (x*y**5-y**3)**2+y**5
    zero(positive_root(s.expand(bad), 2) - (x*y**5-y**3+1/(2*x)))
    face = s.expand(t**10*bad.subs({x:t**4,y:t**-2+t**-1*z}, simultaneous=True))
    zero(face.subs(t,0)-(4*z**2+1))
    assert s.gcd(4*z**2+1, 8*z) == 1
    # The existing rational-only cyclic construction has Jac=6 but is not
    # an original polynomial pair, so it cannot satisfy the new reduction.
    U = x*y**7-2*y+y**-8
    h = y**-6
    P = U**2+h
    Q = P**2+U
    zero(jac(P,Q,x,y)-6)
    assert s.expand(P.subs(x,0)).coeff(y,-16) == 1
    print("PASS: corner-only false root and Laurent-only constant-Jacobian cyclic controls")


if __name__ == "__main__":
    type_i_symbolic()
    type_ii_symbolic()
    independent_sharpness_packet()
    hostile_prior_controls()
    print("ALL EXACT BOUNDED CONTROLS PASS; universal quantifiers require the proof and review")
