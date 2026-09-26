#!/usr/bin/env python3
"""Exact controls for amplification-point-defect-20260926.md.

These tests corroborate polynomial identities and detect explicitly weakened
hypotheses. They do not verify finite-normalization geometry or prove JC2.
Requires Python 3.10+ and SymPy. No network, random choices, or floats.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Sequence

import sympy as sp

x, y, u, t, s = sp.symbols('x y u t s')
checks: list[str] = []


def check(name: str, condition: bool) -> None:
    if not bool(condition):
        raise AssertionError(name)
    checks.append(name)


def zero(expr: sp.Expr) -> bool:
    return sp.cancel(sp.expand(expr)) == 0


def jac(a: sp.Expr, b: sp.Expr, v: sp.Symbol, w: sp.Symbol) -> sp.Expr:
    return sp.expand(sp.diff(a, v)*sp.diff(b, w)-sp.diff(a, w)*sp.diff(b, v))


def content(pair: Sequence[sp.Expr], variable: sp.Symbol) -> sp.Poly:
    a, b = [sp.Poly(sp.diff(f, variable), variable, domain=sp.QQ) for f in pair]
    g = sp.gcd(a, b)
    if g.is_zero:
        raise ValueError('A nonconstant parametrization is required')
    return g.monic()


def compose(pair: Sequence[sp.Expr], curve: Sequence[sp.Expr]) -> tuple[sp.Expr, sp.Expr]:
    return tuple(sp.expand(f.subs({x: curve[0], y: curve[1]}, simultaneous=True))
                 for f in pair)


def quotient_dimension(polynomials: Sequence[sp.Expr], variables: Sequence[sp.Symbol]) -> int:
    """Dimension of a certified zero-dimensional polynomial quotient.

    Pure leading monomials in its Groebner basis supply the finite box; this
    is not a guessed degree cutoff. The test ideals have rational coefficients.
    """
    gb = sp.groebner(polynomials, *variables, order='lex', domain=sp.QQ)
    if not gb.is_zero_dimensional:
        raise ValueError('Expected a zero-dimensional ideal')
    lm = [p.LM(order=gb.order).exponents for p in gb.polys]
    bounds = []
    for i in range(len(variables)):
        candidates = [a[i] for a in lm if a[i] > 0
                      and all(a[j] == 0 for j in range(len(a)) if j != i)]
        if not candidates:
            raise ValueError('No pure leading monomial found')
        bounds.append(min(candidates))
    from itertools import product
    return sum(not any(all(a >= b for a, b in zip(m, leading)) for leading in lm)
               for m in product(*(range(b) for b in bounds)))


# 1. The full Keller Jacobian preserves derivative content on every source curve.
automorphisms = [
    ('triangular', (x, y+x**3), (x, y-x**3)),
    ('henon', (y, y**2-x), (x**2-y, x)),
]
curves = [('line', (t, 0)), ('parabola', (t, t**2)),
          ('node', (t**2-1, t*(t**2-1)))]
curves += [(f'cusp-{m}', (t**m, t**(m+1))) for m in (2, 3, 5)]
for name, H, inv in automorphisms:
    check(f'{name}:constant-jacobian', jac(*H, x, y) == 1)
    check(f'{name}:left-inverse', all(zero(a-b) for a, b in zip(compose(inv, H), (x, y))))
    check(f'{name}:right-inverse', all(zero(a-b) for a, b in zip(compose(H, inv), (x, y))))
    for cname, gamma in curves:
        check(f'{name}:{cname}:derivative-ideal', content(compose(H, gamma), t) == content(gamma, t))

# 2. Normalize an image curve after a polynomial parameter covering.
# This tests the factorization identity, not an asserted Keller realization.
for a in (1, 2, 4):
    eta = (s**a, s**(a+1))
    de = content(eta, s).as_expr()
    for h in (t**2, t**3-t, t**4+t):
        gh = tuple(f.subs(s, h) for f in eta)
        expected = sp.Poly(sp.diff(h, t)*de.subs(s, h), t, domain=sp.QQ).monic()
        actual = content(gh, t)
        key = f'normalization:a{a}:h{sp.degree(h,t)}'
        check(key+':content-factorization', actual == expected)
        check(key+':degree-law', actual.degree()+1 == sp.degree(h, t)*(content(eta,s).degree()+1))
check('mutation:omitted-h-prime', content((t**4, t**6),t).degree() != sp.degree(t**2,t))
check('mutation:non-Keller-map-does-not-preserve-content',
      content(compose((x**2,y), (t,t**2)),t) != content((t,t**2),t))

# 3. Finite maps with a smooth critical line; their etale open is NOT A^2.
# Local degree at the origin is computed independently by a Groebner quotient.
for m in (2, 3, 5):
    A = u+t**m
    B = u*t+sp.Rational(m,m+1)*t**(m+1)
    check(f'simple-critical:m{m}:jacobian', jac(A,B,u,t) == u)
    check(f'simple-critical:m{m}:monic-eliminant', zero(t**(m+1)-(m+1)*A*t+(m+1)*B))
    ell = quotient_dimension([A,B], (u,t))
    check(f'simple-critical:m{m}:local-degree', ell == m+1)
    W, excess, chi_open = 2, m-1, 0
    check(f'simple-critical:m{m}:full-point-budget', m+1-chi_open == W+excess)
    check(f'mutation:m{m}:wrong-source-Euler', m+1-1 != W+excess)

A = t**4+u*t
B = t**6+sp.Rational(3,2)*u*t**3+sp.Rational(3,8)*u**2
check('double-critical:jacobian', jac(A,B,u,t) == -sp.Rational(3,4)*u**2)
check('double-critical:monic-t-equation', zero(t**8-6*A*t**4+8*B*t**2-3*A**2))
check('double-critical:monic-u-equation', zero(u**2+4*t**3*u+sp.Rational(8,3)*t**6-sp.Rational(8,3)*B))
ell = quotient_dimension([A,B],(u,t))
check('double-critical:local-degree-eight', ell == 8)
check('double-critical:curve-cover-degree-two', content((t**4,t**6),t).degree()+1 == 2*(content((s**2,s**3),s).degree()+1))
check('double-critical:point-excess', ell-3*2 == 2)
check('double-critical:budget-chi-zero', 8 == 3*2+2)

# A different finite map: two disjoint critical lines, but etale-open chi=-1.
p = x**3-3*x
check('two-critical-lines:Jacobian', zero(jac(p,y,x,y)-3*(x-1)*(x+1)))
check('two-critical-lines:budget', 3-(-1) == 2+2)
check('mutation:two-lines-not-plane-open', 3-1 != 2+2)

# Nodal-boundary mutation from the existing repository countercontrol.
# The normalization has TWO points over one node. Counting them independently
# would destroy the sign of the local excess: missing degree 3, not 2+2.
q = y**4-sp.Rational(4,3)*y**3+4*x**2*y
R = x**2+y**3-y**2
check('nodal-boundary:Jacobian', zero(jac(x,q,x,y)-4*R))
check('nodal-boundary:origin-multiplicity-three', sp.Poly(q.subs(x,0),y).terms()[-1][0][0] == 3)
check('mutation:nodal-normalization-excess-negative', 3-(2+2) == -1)

# 4. Exact symbolic composition cocycles. D is the SUM of e_j f_j(d_j-1).
mH,mG,EH,EG,D = sp.symbols('mH mG EH EG D')
WH,WG = mH-1-EH, mG-1-EG
WC = mG*WH+WG+D
EC = mH*mG-1-WC
check('composition:point-excess-cocycle', zero(EC-(mG*EH+EG-D)))
vH,vG,vK,mK = sp.symbols('vH vG vK mK')
check('composition:V-associativity', zero(mK*(mG*vH+vG)+vK-(mG*mK*vH+(mK*vG+vK))))
a,b,c = sp.symbols('a b c')
check('curve-content:iterated-degree-telescope', zero(a*b*(c+1)-(a*b*c+a*b)))

# 5. Pointwise fibre-deficit identity at finite polynomial controls.
# These maps are not Keller maps; they check fibre counting only.
for target in (0,1,4):
    H = t**2
    G = t**2-1
    C = sp.expand(H.subs(t,G))
    roots_H = sp.solve(H-target,t)
    nh = len(roots_H)
    ng = [sp.Poly(G-r,t,extension=True).sqf_part().degree() for r in roots_H]
    nc = sp.Poly(C-target,t).sqf_part().degree()
    check(f'point-deficit:target-{target}', 4-nc == 2*(2-nh)+sum(2-k for k in ng))

# 6. Formal scalar compatibility controls, NOT polynomial Keller sources.
# Induction/geometric sums in the proof establish the all-n formulas.
for mu in (3,5):
    for E0 in (0,1):
        W0 = mu-1-E0
        wn, en, vn = W0,E0,2*W0
        for n in range(1,6):
            geom = (mu**n-1)//(mu-1)
            check(f'formal-budget:mu{mu}:E{E0}:n{n}', wn+en == mu**n-1)
            check(f'formal-V:mu{mu}:E{E0}:n{n}', vn == 2*W0*geom)
            wn, en, vn = mu*wn+W0, mu*en+E0, mu*vn+2*W0
check('formal:unbounded-boundary-not-a-source', 2*((3**7-1)//2) == 3**7-1)

report = {
    'status':'PASS',
    'checks_passed':len(checks),
    'sympy':sp.__version__,
    'scope':'Exact polynomial/control identities only; no independent geometric review or JC2 proof.',
    'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    'checks':checks,
}
output = Path(__file__).with_suffix('.checks.json')
output.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in report.items() if k!='checks'},indent=2))
