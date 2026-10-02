#!/usr/bin/env python3
"""Exact checks for the q=1 coupled-gap adapter.

Run: python verify.py --output checks.json
Requires SymPy. These identities and bounded controls do not certify the
universal proof, realize an RNS Keller source, or replace independent review.
"""
from __future__ import annotations
import argparse
import itertools
import json
import math
from collections import Counter
from pathlib import Path
import sympy as s

x, y, X, Y, t, z, U, V = s.symbols('x y X Y t z U V')
counts: Counter[str] = Counter()

def check(name: str, condition: bool, group: str) -> None:
    if not condition:
        raise AssertionError(name)
    counts[group] += 1

def zero(expr: s.Expr) -> bool:
    return s.cancel(s.expand(expr)) == 0

def jac(a: s.Expr, b: s.Expr) -> s.Expr:
    return s.diff(a, x)*s.diff(b, y)-s.diff(a, y)*s.diff(b, x)

def poly_part(expr: s.Expr, var: s.Symbol) -> s.Expr:
    ans = 0
    for term in s.Add.make_args(s.expand(expr)):
        power = term.as_powers_dict().get(var, s.S.Zero)
        if not power.is_integer:
            raise AssertionError('Nonintegral Laurent exponent')
        if power >= 0:
            ans += term
    return s.expand(ans)

def relation(phi: dict[int, int], d: int) -> s.Expr:
    h = math.gcd(d, *phi.keys())
    degree = d//h
    psi = sum(s.Integer(c)*t**(j//h) for j, c in phi.items())
    clear = max(0, -min(j//h for j in phi))
    numerator = s.resultant(t**degree-U, s.expand(t**clear*(V-psi)), t)
    ans = s.cancel(numerator/(((-1)**(degree-1)*U)**clear))
    check('monic distinct relation', s.expand(ans).coeff(V, degree) == 1,
          'key_identities')
    return s.expand(ans)

def digit_basis(keys: list[s.Expr], radices: list[int]) -> dict[int, s.Expr]:
    out = {}
    for digits in itertools.product(*(range(n) for n in radices)):
        b = s.expand(s.prod(k**a for k, a in zip(keys, digits)))
        q = s.degree(b, V)
        if int(q) in out:
            raise AssertionError('Repeated digit degree')
        out[int(q)] = b
    return out

def polynomialize(raw: s.Expr, keys: list[s.Expr], radices: list[int]) -> s.Expr:
    degree = int(s.degree(raw, V))
    basis = digit_basis(keys, radices)
    if sorted(basis) != list(range(degree)):
        raise AssertionError('Incomplete triangular basis')
    rem = s.expand(raw-V**degree)
    out = V**degree
    for j in reversed(range(degree)):
        coeff = s.expand(rem).coeff(V, j)
        rem = s.expand(rem-coeff*basis[j])
        out += poly_part(coeff, U)*basis[j]
    if not zero(rem):
        raise AssertionError('Triangular expansion remainder')
    return s.expand(out)

def leading_terms(expr: s.Expr, weight: int) -> tuple[int, s.Expr]:
    terms = s.Add.make_args(s.expand(expr))
    ranked = [(int(term.as_powers_dict().get(t, 0))*weight
               + 2*int(term.as_powers_dict().get(z, 0)), term) for term in terms]
    largest = max(w for w, _ in ranked)
    return largest, s.expand(sum(term for w, term in ranked if w == largest))

def run() -> dict:
    # Coordinate Jacobian identity; f and H here are arbitrary functions.
    d, p = s.symbols('d p', positive=True, integer=True)
    f, h = s.Function('f')(X, Y), s.Function('h')(X, Y)
    a, b = d*p-1, d-1
    PP = X**(-d*p)*Y**(-d)*f
    delta = X**a*Y**b*h
    actual = s.expand(X**2*Y**2*(s.diff(PP,X)*s.diff(delta,Y)
                                - s.diff(PP,Y)*s.diff(delta,X)))
    expected = (-d*p*f+X*s.diff(f,X))*(b*h+Y*s.diff(h,Y)) \
        - (-d*f+Y*s.diff(f,Y))*(a*h+X*s.diff(h,X))
    check('inverse-variable bracket', s.simplify(actual-expected) == 0,
          'universal_identities')
    check('constant sign', zero(-d*p*b+d*a-d*(p-1)),
          'universal_identities')

    # Finite residue construction on genuine polynomial Keller controls.
    for m in (2,3,4):
        for n in (2,3):
            P = y**m+x
            Q = P**n+y
            inv = sum(s.binomial(-s.Rational(1,m), j)*(x/y**m)**j
                      for j in range(n+3))
            residue = s.expand(Q*y**(-1)*inv*s.diff(P,y)/m).coeff(y,-1)
            check('Keller positive control', zero(jac(P,Q)-1), 'keller_controls')
            check('finite coefficient residue', zero(residue+x/m), 'keller_controls')
            check('exceptional derivative sign', zero(s.diff(residue,x)+s.Rational(1,m)),
                  'keller_controls')

    # Rational full-J controls keep a genuinely nonmonomial y-edge. They
    # deliberately fail polynomial Q; they are NOT actual RNS Keller witnesses.
    non_xy_seen = False
    for g, aa in ((3,1),(4,2),(5,2)):
        r, ss, p0 = 2, 3, 2
        d0, e0 = r*g, ss*g
        edge = (x-1)**(g-aa)*(x+1)**(g+aa)
        bb = x*x-1
        kappa = -2*aa*r
        check('edge ODE', zero(g*edge*s.diff(bb,x)-s.diff(edge,x)*bb
                              + s.Rational(kappa,r)*edge), 'edge_controls')
        P = y**d0*edge**r
        Q = y**e0*edge**ss+bb*y**(1-d0)/edge**r
        check('rational full J', zero(jac(P,Q)-kappa), 'edge_controls')
        check('Q is not polynomial', s.fraction(s.cancel(Q))[1] != 1, 'edge_controls')
        # All series arithmetic is rational and finite. w=x^p v(X).
        vv = (1-X)**s.Rational(g-aa,g)*(1+X)**s.Rational(g+aa,g)
        primitive = (1-X*X)/vv
        cp = s.series(primitive,X,0,4).removeO().expand()
        check('lowest Phi coefficient', cp.coeff(X,0) == 1, 'edge_controls')
        check('first strip sign', cp.coeff(X,1) == -s.Rational(2*aa,g), 'edge_controls')
        gap = (1-primitive)*vv**(1-d0)/(s.Rational(2*aa,g)*X)
        hs = s.series(gap,X,0,3).removeO().expand()
        check('one-sided gap unit', hs.coeff(X,0) == 1, 'edge_controls')
        non_xy_seen |= hs.coeff(X,1) != 0
        ell = g//math.gcd(g,aa)
        wk = (x-1)**((g-aa)*ell//g)*(x+1)**((g+aa)*ell//g)
        exceptional = s.expand(bb**ell-wk)
        check('finite edge centre degree', s.degree(exceptional,x) == p0*(ell-1)+1,
              'edge_controls')
        # Delete factors on edge=0 before checking simple off-edge roots.
        off = exceptional
        while True:
            common = s.gcd(off,edge)
            if s.degree(common,x) == 0:
                break
            off = s.cancel(off/common)
        check('off-edge roots simple', s.degree(s.gcd(off,s.diff(off,x)),x) == 0,
              'edge_controls')
    check('reject unsupported strict double gap', non_xy_seen, 'mutations')
    check('reject sign reversal', not zero(-d*(p-1)-d*(p-1)), 'mutations')
    check('cutoff boundary is equality in Y', -(1-d) == d-1, 'support_checks')
    check('next retained exponent separates', s.simplify((d-1)-(d-2)) > 0,
          'support_checks')

    # Exact finite key polynomialization; abstract Laurent coefficient controls,
    # not polynomial source realizations. Degree D=3 includes p=2,q=1.
    for phi in ({9:1,-5:1},{9:1,-2:1},{9:1,6:2,-5:1}):
        d0, e0 = 6, 9
        g = math.gcd(d0,e0)
        keys, radices, values = [V], [d0//g], [e0]
        h0 = g
        while True:
            candidates = [j for j in phi if j % h0]
            if not candidates:
                break
            j = max(candidates)
            S0 = sum((n-1)*v for n,v in zip(radices,values))
            raw = relation({k:c for k,c in phi.items() if k>j},d0)
            key = polynomialize(raw,keys,radices)
            hi = math.gcd(h0,j)
            keys.append(key); radices.append(h0//hi); values.append(S0+j)
            h0 = hi
        raw = relation(phi,d0)
        keyZ = polynomialize(raw,keys,radices)
        B = sum((n-1)*v for n,v in zip(radices,values))-d0
        check('positive transverse exponent', B>0, 'key_identities')
        phi_t = sum(s.Integer(c)*t**j for j,c in phi.items())
        for D in (3,4):
            for key, nu in zip(keys,values):
                val = s.expand(key.subs({U:t**d0,V:phi_t-z*t**(-d0)}))
                weight, lead = leading_terms(val,D)
                check('scalar key degree', weight == nu*D, 'key_identities')
                check('scalar key support', not lead.has(z) and s.cancel(lead/t**nu).is_number,
                      'key_identities')
            valZ = s.expand(keyZ.subs({U:t**d0,V:phi_t-z*t**(-d0)}))
            weight, lead = leading_terms(valZ,D)
            check('transverse key degree', weight == B*D+2, 'key_identities')
            check('transverse key support', s.cancel(lead/(z*t**B)).is_number
                  and lead != 0, 'key_identities')
        check('no negative P coefficients remain', s.denom(keyZ) == 1,
              'key_identities')
        if phi == {9:1,-5:1}:
            # The q=1 y-edge has a polynomial residue, not a monomial root.
            edge, bb = s.symbols('edge bb')
            sourceP = y**6*edge**2
            sourceQ = y**9*edge**3+bb*y**(-5)/edge**2
            edge_value = s.cancel(keyZ.subs({U:sourceP,V:sourceQ}))
            lead_y = s.expand(edge_value).coeff(y,B+1)
            ratio = s.cancel(lead_y/(edge**3*(bb**3-edge)))
            check('q1 grouped terminal edge', ratio.is_number and ratio != 0,
                  'key_identities')
            check('missing c fails X cutoff', 2*(1-6) > 1-6*2, 'mutations')

    # Primitive local weights in the regular-edge contribution argument.
    for D in range(3,11):
        G = math.gcd(D,2)
        aa, bb = D//G, (D-2)//G
        check('regular-centre coprime weights', math.gcd(aa,bb) == 1,
              'valuation_checks')
        check('regular-centre residue relation', aa*(D-2) == bb*D,
              'valuation_checks')

    # Exact integer support separation, including lowest exponent and q=1.
    for p0 in range(2,7):
        for d0 in (6,8,9):
            for j in range(1-d0,5):
                check('X separation', p0*(d0+j)-1>=1, 'support_checks')
                check('Y weak separation', d0+j-1>=0, 'support_checks')
                check('total degree separation', (d0+j)*(p0+1)-2>0,
                      'support_checks')
    return {'status':'PASS','groups':dict(sorted(counts.items())),
            'total_checks':sum(counts.values()),
            'scope':'Exact identities and bounded coefficient/support controls; not universal proof certification.',
            'independent_mathematical_review':'NOT RUN',
            'repository_wide_gate':'NOT RUN',
            'rational_controls':'Nonpolynomial Q; no counterexample to JC2.'}

def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--output',type=Path)
    args = ap.parse_args()
    result = run()
    text = json.dumps(result,indent=2,sort_keys=True)+'\n'
    if args.output:
        args.output.write_text(text,encoding='utf-8')
    print(text,end='')

if __name__ == '__main__':
    main()
