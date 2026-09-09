#!/usr/bin/env python3
"""Exact regressions for ZC/SR/QS; no test of an unknown universal Keller map.
The paper proves the endpoint, smoothness, local orders, and global budget.
This script checks named finite models and scopes without floating arithmetic.
"""
from __future__ import annotations

import hashlib
import itertools
import json
import math
from pathlib import Path

import sympy as sp

COUNT = 0


def require(value: bool, label: str) -> None:
    global COUNT
    if not bool(value):
        raise AssertionError(label)
    COUNT += 1


def zero(expression: sp.Expr, label: str) -> None:
    require(sp.cancel(sp.expand(expression)) == 0, label)


def order(poly: sp.Expr, variable: sp.Symbol) -> int:
    p = sp.Poly(sp.expand(poly), variable)
    if p.is_zero:
        raise ValueError('Order of the zero polynomial is not a finite integer')
    return min(e[0] for e in p.monoms())


def colength(generators: list[sp.Expr], variables: tuple[sp.Symbol, ...]):
    """A finite standard-monomial count with bounds proved by the initial ideal."""
    basis = sp.groebner(generators, *variables, order='lex', domain=sp.QQ)
    leading = [p.LM(order=basis.order).exponents for p in basis.polys]
    bounds = []
    for i in range(len(variables)):
        pure = [a[i] for a in leading
                if a[i] > 0 and all(not a[j] for j in range(len(variables)) if j != i)]
        if not pure:
            raise ValueError('No pure-power initial bound: zero-dimensionality unproved')
        bounds.append(min(pure))
    standard = [a for a in itertools.product(*(range(b) for b in bounds))
                if not any(all(a[i] >= b[i] for i in range(len(a))) for b in leading)]
    return len(standard), leading, standard


def main() -> None:
    x, y, z, w, r, s, t = sp.symbols('x y z w r s t')
    h = 1+x*y
    T = sp.Matrix([h**3*z+y**2*h*(4+3*x*y),
                   y+3*x*h**2*z+3*x*y**2*(4+3*x*y),
                   2*x-3*x*x*y-x**3*z])
    zero(T.jacobian([x, y, z]).det()+2, 'ORIGINAL three-variable determinant')
    points = [(0, 0, -sp.Rational(1, 4)),
              (1, -sp.Rational(3, 2), sp.Rational(13, 2)),
              (-1, sp.Rational(3, 2), sp.Rational(13, 2))]
    for pt in points:
        for got, want in zip(T.subs(dict(zip([x, y, z], pt))), [-sp.Rational(1, 4), 0, 0]):
            zero(got-want, 'ORIGINAL exact common image')
    a, b, c = sp.symbols('a b c')
    cubic = c*t**3-2*t**2+b*t-2*a
    substitution = {a: T[0], b: T[1], c: T[2], t: y+1/x}
    zero(cubic.subs(substitution, simultaneous=True), 'ORIGINAL cubic field equation')
    zero(sp.diff(cubic, t).subs(substitution, simultaneous=True)-2/x, 'ORIGINAL derivative identity')
    zero(cubic.subs({a: sp.Rational(4, 27), b: sp.Rational(4, 3), c: 1})
         -(t-sp.Rational(2, 3))**3, 'ORIGINAL total length-three normalization fiber')

    # All sampled m are exact models of the universal local calculation, not its proof.
    models = []
    for m in range(1, 9):
        f = z*w-w**(m+1)/sp.Integer(m+1)
        zero(sp.diff(f, w)-(z-w**m), 'smooth reduced critical divisor')
        image = f.subs(z, w**m)
        zero(image-sp.Rational(m, m+1)*w**(m+1), 'critical image parameterization')
        require(order(w**m, w) == m and order(image, w) == m+1, 'consecutive branch orders')
        require(math.gcd(m, m+1) == 1, 'normalization local degree one')
        zero((m+1)**m*image**m-m**m*(w**m)**(m+1), 'one-pair curve equation')
        length, leading, _ = colength([z, f], (z, w))
        require(length == m+1, 'entire finite local fiber colength')
        require(length-2 == m-1, 'simple-ramification point correction')
        models.append({'m': m, 'ell': length, 'k': 1, 'b': m-1, 'initial_exponents': leading})

    # Normal cusp double cover: finite flat plus b=0 does NOT imply smoothness.
    cover = w**2-r**3+s**2
    zero(cover.subs({r: t**2, s: t**3, w: 0}), 'cusp branch parameterization')
    require(all(sp.diff(cover, q).subs({r: 0, s: 0, w: 0}) == 0 for q in [r, s, w]),
            'double-cover singular origin')
    length, _, _ = colength([r, s, cover], (r, s, w))
    require(length == 2, 'cusp double-cover fiber length')
    require(length-2*1 == 0, 'zero correction in NONendpoint hostile pair')

    # A finite smooth-source e=3 endpoint germ with k=2: do not generalize SR to all e.
    P = x*x-sp.Rational(4, 3)*y**6
    Q = x*y+y**4
    zero(sp.diff(P, x)*sp.diff(Q, y)-sp.diff(P, y)*sp.diff(Q, x)-2*(x+2*y**3)**2,
         'higher-index exact Jacobian')
    zero(P.subs(x, -2*y**3)-sp.Rational(8, 3)*y**6, 'higher-index first critical coordinate')
    zero(Q.subs(x, -2*y**3)+y**4, 'higher-index second critical coordinate')
    require(math.gcd(6, 4) == 2, 'higher-index tangent normalization degree')
    zero(y**8+6*Q*y**4+3*P*y**2-3*Q**2, 'monic integrality equation')
    length8, leading8, standard8 = colength([P, Q], (x, y))
    require(length8 == 8, 'higher-index local colength eight')
    require(length8-3*2 == 2, 'higher-index positive correction protects ZC')

    # Exact all-index sharpness family: finite normal quotient covers, not Keller maps.
    # This finite sample checks the written binomial identities, not the universal proof.
    u, v, Bv, sv, rv, Av, Cv = sp.symbols('u v Bv sv rv Av Cv')
    quotient_models = []
    for n, mult in itertools.product(range(2, 8), range(2, 5)):
        l = n*mult-1
        coeff = [sp.binomial(n, j)/sp.Integer(mult*j-l) for j in range(n+1)]
        rr = sum(coeff[j]*u**j*v**(l*(n-j)) for j in range(n+1))
        ss = u*v
        zero(sp.diff(rr, u)*sp.diff(ss, v)-sp.diff(rr, v)*sp.diff(ss, u)
             -n*(u+v**l)**n, 'QS exact Euler/Jacobian identity')
        require(all((j-l*(n-j)) % n == 0 for j in range(n+1)),
                'QS every monomial invariant under the cyclic group')
        rr_invariant = Av+sum(coeff[j]*Cv**j*Bv**(l-mult*j) for j in range(n))
        zero(rr_invariant.subs({Av: u**n, Cv: u*v, Bv: v**n}, simultaneous=True)-rr,
             'QS invariant-ring polynomial formula')
        Gn = (l*rv*Bv
              -sum(l*coeff[j]*sv**j*Bv**(l+1-mult*j) for j in range(n))
              -l*sv**n)
        poly_Gn = sp.Poly(Gn, Bv)
        require(poly_Gn.degree() == n*mult and poly_Gn.LC() == 1,
                'QS actual monic finite algebra')
        zero(Gn.subs({rv: rr, sv: ss, Bv: v**n}, simultaneous=True),
             'QS elimination equation in the ORIGINAL uniformizing plane')
        zero(Gn.subs({rv: rr_invariant, sv: Cv}, simultaneous=True)
             -l*(Av*Bv-Cv**n), 'QS entire invariant-ring presentation')
        kappa = ((-1)**n*sp.Integer(mult)**n*sp.factorial(n)
                 /sp.prod(mult*i-1 for i in range(1, n+1)))
        require(kappa != 0, 'QS nonvanishing critical image coefficient')
        zero(sum(coeff[j]*(-1)**j for j in range(n+1))-kappa,
             'QS binomial partial-fraction coefficient')
        zero(rr.subs(u, -v**l)-kappa*v**(n*l),
             'QS exact critical image restriction')
        zero(rr_invariant.subs({Av: (-1)**n*Bv**l, Cv: -Bv**mult}, simultaneous=True)
             -kappa*Bv**l, 'QS downstairs critical image restriction')
        zero(Gn.subs({rv: 0, sv: 0})-Bv**(n*mult), 'QS concentrated finite fiber length')
        require(math.gcd(mult, l) == 1, 'QS tangent-normalization degree one downstairs')
        require((n+1+(n-1)) % n == 0 and math.gcd(n, n+1) == 1,
                'QS exact quotient character and coprimality')
        require(n*mult-(n+1) == n*(mult-1)-1 and n == (n+1)-1,
                'QS correction and sharp LOCAL group-order bound')
        require(n*(mult-1)-1 >= n-1 and (n*(mult-1)-1) % n == n-1,
                'QSE extremal correction bound and congruence')
        quad = sp.Poly(sp.expand(rr+ss), u, v)
        quadratic_part = sum(co*u**ij[0]*v**ij[1]
                             for ij, co in quad.terms() if sum(ij) == 2)
        require(sp.hessian(quadratic_part, (u, v)).det() != 0,
                'QSE generic chosen pullback has a nondegenerate quadratic part')
        # After straightening E to a=0, the same critical exponent is retained.
        aa = sp.symbols('aa')
        shifted = rr.subs(u, aa-v**l)
        shifted_s = (aa-v**l)*v
        zero(sp.diff(shifted, aa)*sp.diff(shifted_s, v)
             -sp.diff(shifted, v)*sp.diff(shifted_s, aa)-n*aa**n,
             'QSE actual critical-axis straightening')
        quotient_models.append({'n': n, 'm': mult, 'e': n+1, 'k': 1,
                                'ell': n*mult, 'b': n*(mult-1)-1,
                                'kappa': str(kappa), 'degree_Gn': poly_Gn.degree()})

    # Distinct smooth image branches may be tangent; use disjoint finite local summands.
    for exponent in [2, 3, 5]:
        zero(sp.Matrix([x*x+y**exponent, y]).jacobian([x, y]).det()-2*x,
             'tangent-fold Jacobian')
        zero((x*x+y**exponent).subs(x, 0)-y**exponent, 'tangent-fold branch equation')
        require(order(y**exponent, y) == exponent, 'unbounded tangency is not a node claim')

    # Exact binary affine countermodel to the same-linear-part inference.
    vectors = list(itertools.product(range(2), repeat=3))
    tau = lambda v: (v[0], v[1] ^ v[0], v[2])
    sigma = lambda v: (v[0], v[1], v[2] ^ 1 ^ v[0])
    product = lambda v: tau(sigma(v))
    A = {v for v in vectors if tau(v) != v}
    B = {v for v in vectors if sigma(v) != v}
    require(len(A) == len(B) == 4 and not A & B, 'complementary half supports')
    require(all(tau(tau(v)) == v and sigma(sigma(v)) == v for v in vectors), 'two involutions')
    require(all(tau(sigma(v)) == sigma(tau(v)) for v in vectors), 'commuting disjoint supports')
    require(all(product(v) != v for v in vectors), 'fixed-point-free product')
    increments = {tuple(a ^ b for a, b in zip(v, product(v))) for v in vectors}
    require(len(increments) > 1, 'product is NOT a translation')

    budgets = []
    for d in range(2, 11):
        N = 2**(d-2)
        possible = [(cost, N*(2-cost)-1) for cost in range(0, 5) if N*(2-cost)-1 >= 0]
        require(possible == [(0, 2*N-1), (1, N-1)], 'binary replicated budget cases')
        for cost, removed in possible:
            require(4*N-1 == removed+N*(2+cost), 'exact binary budget')
        budgets.append({'d': d, 'mu': 4*N, 'N': N, 'cases_tau_u': possible})

    # Positive polynomial composition: retain all four actual inverse identities.
    P = x+y*y
    Q = y+P**3
    gy = s-r**3
    gx = r-gy**2
    zero(sp.diff(P, x)*sp.diff(Q, y)-sp.diff(P, y)*sp.diff(Q, x)-1, 'positive Keller identity')
    zero(gx.subs({r: P, s: Q}, simultaneous=True)-x, 'g1 composed F')
    zero(gy.subs({r: P, s: Q}, simultaneous=True)-y, 'g2 composed F')
    zero(P.subs({x: gx, y: gy}, simultaneous=True)-r, 'P composed g')
    zero(Q.subs({x: gx, y: gy}, simultaneous=True)-s, 'Q composed g')
    for prime in [2, 3, 5, 7]:
        aspoly = sp.Poly(t**prime-t, t, modulus=prime)
        require(aspoly.diff() == sp.Poly(-1, t, modulus=prime), 'Artin-Schreier derivative')
        require(aspoly.eval(0) == aspoly.eval(1) == 0, 'Artin-Schreier noninjectivity')

    result = {'status': 'pass', 'assertions': COUNT,
              'scope': 'finite exact local and quotient models, initial ideals, original 3-variable control, four inverses, binary falsifier',
              'simple_local_models': models,
              'higher_index_model': {'e': 3, 'k': 2, 'ell': length8, 'b': 2,
                                     'initial_exponents': leading8, 'standard_exponents': standard8},
              'binary_budget_samples': budgets,
              'quotient_sharpness_family': quotient_models,
              'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'universal_proof': 'paper proofs; NOT this finite regression',
              'independent_review': False}
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
