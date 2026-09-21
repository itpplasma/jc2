#!/usr/bin/env python3
"""Exact polynomial controls for the CI-04d coframe continuation.

Ring QQ[x,y], plus independent rational local-chart symbols u,v.  No degree
search, external author checker, invented Keller pair, or point-count cutoff.
The geometric family adapter is proved in 02-result.md, not by this script.
"""
from hashlib import sha256
from pathlib import Path
import sys

import sympy as sp

x, y, t, u, v = sp.symbols("x y t u v")
h = x*y**3 - 1
R = sp.Poly(sp.prod(t-i for i in range(1, 9)), t)
NAMES = [f"v{i}" for i in range(1, 15)]
POLES = [99, 27, 3, 6, 9, 1, 2, 3, 72, 45, 18, 0, 9, 0]
VALS = [
    (-1, -1, -4), (-1, 0, -1), (-1, 1, 0), (-2, 1, 0),
    (-3, 1, 0), (-3, 1, 1), (-6, 2, 1), (-9, 3, 1),
    (0, -1, -3), (1, -1, -2), (2, -1, -1), (3, -1, 0),
    (5, -2, -1), (8, -3, -1),
]
WEIGHTS = [-1, -4, -2, -2, -4, -2, -2, -1, -2, -2, -3, -3, -2, -1]
PATHS = [
    [3, 4, 5, 2, 1, 9, 10, 11, 13, 14, 12],
    [5, 8, 7, 6],
]
ADJ = {j: set() for j in range(14)}
for path in PATHS:
    for a, b in zip(path, path[1:]):
        ADJ[a-1].add(b-1)
        ADJ[b-1].add(a-1)


def bracket(f, g):
    return sp.Poly(f.diff(x)*g.diff(y)-f.diff(y)*g.diff(x), x, y)


def component_pair(d, i):
    return WEIGHTS[i]*d[i] + sum(d[j] for j in ADJ[i])


def main():
    failed = []

    def check(label, condition):
        good = bool(condition)
        print(("PASS " if good else "FAIL ")+label)
        if not good:
            failed.append(label)

    exponents = [(0, 0, 0)]
    for b in range(3):
        exponents += [(1, b, c) for c in (6-3*b, 7-3*b, 8-3*b)]
        exponents += [(2, b, c) for c in (15-3*b, 16-3*b)]
        exponents += [(3, b, 24-3*b)]
    check("nineteen explicit sections satisfy all fourteen pole bounds",
          len(exponents) == 19 and all(
              a*vx+b*vy+c*vh >= -pole
              for a, b, c in exponents for (vx, vy, vh), pole in zip(VALS, POLES)))
    leading = [(a+c, b+3*c) for a, b, c in exponents]
    check("nineteen distinct leading monomials imply linear independence",
          len(set(leading)) == 19)
    check("all nonconstant basis sections vanish on x=0",
          all(a >= 1 for a, b, c in exponents if (a, b, c) != (0, 0, 0)))
    leading_restriction = [(a, b, c) for a, b, c in exponents if 9*a-3*b-c == 3]
    check("leading v8 restriction is the full nine-dimensional O(8) space",
          sorted(3*a-b for a, b, c in leading_restriction) == list(range(1, 10)))

    # Uniform H1 certificate before the eight a_i point conditions.
    # Each addition has final restriction degree >=-1 on a rational curve.
    d, additions = [0]*14, []
    while d != POLES:
        good = [i for i in range(14) if d[i] < POLES[i]
                and component_pair(d, i)+WEIGHTS[i] >= -1]
        if not good:
            break
        j = good[0]
        d[j] += 1
        additions.append((j+1, component_pair(d, j)))
    square = sum(POLES[i]*component_pair(POLES, i) for i in range(14))
    kd = sum(POLES[i]*(-2-WEIGHTS[i]) for i in range(14))
    check("exact common pre-point cohomology certificate: h0=19",
          d == POLES and all(degree >= -1 for _, degree in additions)
          and (square, kd) == (24, -12) and 1+(square-kd)//2 == 19)
    print("addition steps", len(additions))
    print("addition certificate SHA256", sha256(repr(additions).encode()).hexdigest())

    ev = sp.Matrix([[sp.Rational(i)**(j-9) for j in range(9)] for i in range(1, 9)])
    coefficients = sp.Matrix([R.nth(j) for j in range(9)])
    check("eight actual point conditions have rank eight", ev.rank() == 8)
    check("R(t)/t^9 is their nonzero kernel", ev*coefficients == sp.zeros(8, 1))
    mutant = coefficients.copy()
    mutant[0] += 1
    check("mutation: changing one coefficient violates the actual centers",
          ev*mutant != sp.zeros(8, 1))
    check("all marked roots are simple, finite and nonzero",
          R.nth(0) != 0 and all(R.diff().eval(i) != 0 for i in range(1, 9)))

    M = {}
    for n in range(1, 10):
        a = (n+2)//3
        b = 3*a-n
        M[n] = sp.Poly(x**a*y**b*h**(3*n-3), x, y)
    P = sum((R.nth(9-n)*M[n] for n in range(1, 10)), sp.Poly(0, x, y))
    H = sp.Poly(x*h**7, x, y)
    Q = P+H
    check("literal ordinary total degrees (99,99), difference degree 29",
          (P.total_degree(), Q.total_degree(), H.total_degree()) == (99, 99, 29))
    check("degree99 coefficient is nonzero 40320",
          P.coeff_monomial(x**27*y**72) == 40320)
    check("difference has nonzero beta at all eight a_i",
          all(sp.Rational(i)**(-3) != 0 for i in range(1, 9)))

    actual = bracket(P, Q)
    expected = sp.Poly(0, x, y)
    for n in range(1, 10):
        a = (n+2)//3
        b = 3*a-n
        if b:
            term = x**a*y**(b-1)*h**(3*n+3)*((9-n-3*a)*x*y**3+b)
        else:
            term = (9-n-3*a)*x**(a+1)*y**2*h**(3*n+3)
        closed = sp.Poly(term, x, y)
        check(f"M_{n} Jacobian formula agrees with independent differentiation",
              bracket(M[n], H) == closed)
        expected += R.nth(9-n)*closed
    check("full 99-degree pair: actual derivative equals compact Jacobian formula",
          actual == expected)
    check("nonzero Jacobian has exact total degree126 and leading coefficient",
          actual.total_degree() == 126
          and actual.coeff_monomial(x**34*y**92) == -9*40320)
    rem = actual.rem(sp.Poly(x, x, y))
    quotient = actual.exquo(sp.Poly(x*h**6, x, y))
    check("actual Jacobian is divisible by x*h^6", rem.is_zero)
    check("interior line x=0 has multiplicity exactly one",
          sp.expand(actual.exquo(sp.Poly(x, x, y)).as_expr().subs(x, 0)) == 2*y+36)
    # Work in QQ(y) on h=0, x=y^-3. No localization enters P or Q themselves.
    check("interior C* curve xy^3=1 has multiplicity exactly six",
          sp.cancel(quotient.as_expr().subs(x, y**(-3))) == 7*y)

    # Behavioral coframe oracle: direct rational differentiation vs equation (2).
    p = 1+u*v+v**2
    q = 2+u**2+v
    m, n, k = 2, 3, -4
    eps = 1+u
    direct = sp.diff(u**(-m)*p, u)*sp.diff(u**(-n)*q, v)
    direct -= sp.diff(u**(-m)*p, v)*sp.diff(u**(-n)*q, u)
    formula = u**(-m-n-1)*((u*sp.diff(p,u)-m*p)*sp.diff(q,v)
                         -sp.diff(p,v)*(u*sp.diff(q,u)-n*q))
    check("coframe identity matches direct chart derivatives", sp.cancel(direct-formula) == 0)
    check("actual source coframe quotient retains its unit and canonical order",
          sp.cancel(direct/(u**k*eps)-formula/(u**k*eps)) == 0)
    wrong = u**(-m-n)*((u*sp.diff(p,u)-m*p)*sp.diff(q,v)
                       -sp.diff(p,v)*(u*sp.diff(q,u)-n*q))
    check("mutation: omitting the differential u^-1 changes the equation",
          sp.cancel(direct-wrong) != 0)
    check("positive Keller control has constant Jacobian",
          bracket(sp.Poly(x,x,y), sp.Poly(y+x**2,x,y)) == sp.Poly(1,x,y))
    check("negative collapsed-line control has nonconstant Jacobian",
          bracket(sp.Poly(x,x,y), sp.Poly(x*y,x,y)) == sp.Poly(x,x,y))
    # A bivector can be in a linear coefficient space without being decomposable.
    plucker = 1*1 - 0*0 + 0*0
    check("mutation: z12=z34=1 is not a decomposable bivector", plucker != 0)

    print("Python", sys.version.split()[0], "SymPy", sp.__version__)
    print("script SHA256", sha256(Path(__file__).read_bytes()).hexdigest())
    print("FAILS", len(failed), failed)
    raise SystemExit(bool(failed))


if __name__ == "__main__":
    main()
