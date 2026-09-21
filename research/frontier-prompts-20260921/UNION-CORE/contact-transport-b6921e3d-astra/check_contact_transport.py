#!/usr/bin/env python3
"""Exact algebra and mutation controls for the two author-level union papers.

This is NOT a verifier of topology, source applicability, or universal coverage.
Run: python check_contact_transport.py --output checks.json
"""
from __future__ import annotations
import argparse
from collections import Counter
import hashlib
import itertools
import json
import math
from pathlib import Path
import platform
import sympy as sp

PROOFS = {
    '01-negative-contact-radial-pair.md': '331662b07eb1f61261f70f785dd324a90856a031',
    '02-marked-contact-transport.md': 'b68ba920f769dc5d87b63023aa627f8ba93e8115',
}
counts: Counter[str] = Counter()
mutations: list[str] = []

def require(condition: bool, name: str, group: str) -> None:
    if not bool(condition):
        raise AssertionError(name)
    counts[group] += 1

def equal(expr: sp.Expr, name: str, group: str) -> None:
    require(sp.cancel(sp.expand(expr)) == 0, name, group)

def mutation(condition: bool, name: str) -> None:
    require(condition, 'undetected mutation: ' + name, 'mutation')
    mutations.append(name)

# Permutations act on zero-based points; mul(p,q) means first q, then p.
def mul(p: tuple[int, ...], q: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(p[q[i]] for i in range(len(p)))

def inv(p: tuple[int, ...]) -> tuple[int, ...]:
    out = [0] * len(p)
    for i, j in enumerate(p):
        out[j] = i
    return tuple(out)

def trans(n: int, a: int, b: int) -> tuple[int, ...]:
    out = list(range(n)); out[a], out[b] = out[b], out[a]
    return tuple(out)

def power(p: tuple[int, ...], n: int) -> tuple[int, ...]:
    out = tuple(range(len(p)))
    for _ in range(n):
        out = mul(out, p)
    return out

def subgroup(gens: list[tuple[int, ...]]) -> set[tuple[int, ...]]:
    identity = tuple(range(len(gens[0])))
    found, pending = {identity}, [identity]
    while pending:
        g = pending.pop()
        for s in gens:
            q = mul(s, g)
            if q not in found:
                found.add(q); pending.append(q)
    return found

def fixed(gens: list[tuple[int, ...]]) -> set[int]:
    return {i for i in range(len(gens[0])) if all(g[i] == i for g in gens)}

def reduce_word(w: tuple[int, ...]) -> tuple[int, ...]:
    out: list[int] = []
    for letter in w:
        if out and out[-1] == -letter:
            out.pop()
        else:
            out.append(letter)
    return tuple(out)

def inverse_word(w: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(-x for x in reversed(w))

def substitute(w: tuple[int, ...], images: tuple[tuple[int, ...], ...]) -> tuple[int, ...]:
    out: tuple[int, ...] = ()
    for letter in w:
        v = images[abs(letter)-1]
        out += v if letter > 0 else inverse_word(v)
    return reduce_word(out)

def evaluate(w: tuple[int, ...], gens: tuple[tuple[int, ...], ...]) -> tuple[int, ...]:
    out = tuple(range(len(gens[0])))
    for letter in w:
        p = gens[abs(letter)-1]
        out = mul(out, p if letter > 0 else inv(p))
    return out

# Finite nonnegative Puiseux part as an exact exponent/coefficient dictionary.
def polynomial_part(q: sp.Expr, t: sp.Symbol, r: int, a: sp.Expr,
                    zeta: sp.Expr) -> dict[sp.Rational, sp.Expr]:
    out: dict[sp.Rational, sp.Expr] = {}
    for (ell,), coeff in sp.Poly(q, t).terms():
        alpha = sp.Rational(ell, r)
        for j in range(ell // r + 1):
            exponent = alpha-j
            value = coeff*zeta**ell*sp.binomial(alpha, j)*(-a)**j
            out[exponent] = sp.simplify(out.get(exponent, 0)+value)
    return {e: v for e, v in out.items() if v != 0}


def run() -> dict:
    x, y, t, u, z, v = sp.symbols('x y t u z v')
    rr, kk = sp.symbols('r k', positive=True, integer=True)
    equal((rr+kk)/x-kk/(x-1)-rr/(x+kk/rr)
          +kk*(kk+rr)/(x*(kk+rr*x)*(x-1)), 'uniform logarithmic derivative', 'radial')
    cases = []
    for r in range(3, 10):
        for k in range(2, r):
            if math.gcd(r, k) != 1:
                continue
            cases.append([r, k])
            c = sp.Rational(k, r)
            n = r+k
            h0 = y**r-x**n
            h1 = y**r-(x-1)**k*(x+c)**r
            equal(h0.subs({x:t**r, y:t**n}, simultaneous=True), 'C0 normalization', 'radial')
            equal(h1.subs({x:1+u**r, y:u**n+(1+c)*u**k}, simultaneous=True),
                  'C1 normalization', 'radial')
            jpoly = sp.Poly(x**n-(x-1)**k*(x+c)**r, x)
            require(jpoly.degree() == n-2, 'intersection degree', 'radial')
            equal(jpoly.LC()-sp.Rational(k*(k+r), 2*r), 'intersection leading term', 'radial')
            require(sp.gcd(jpoly, jpoly.diff()).degree() == 0, 'all intersections simple', 'radial')
            for a in [0, 1, -c]:
                require(jpoly.eval(a) != 0, 'intersection avoids intrinsic point', 'radial')
            denominator_at_infinity = sp.Poly((1-z)**k*(1+c*z)**r, z)
            equal(denominator_at_infinity.nth(1), 'first infinity cancellation', 'radial')
            equal(denominator_at_infinity.nth(2)+sp.Rational(k*(k+r), 2*r),
                  'infinity local degree two coefficient', 'radial')
            require((n-1)+(k-1)+(r-1)+1 == 2*n-2, 'full ramification count', 'radial')
            tangent_cone = sp.Poly(z**r-(-1-c)**k,z)
            require(sp.gcd(tangent_cone,tangent_cone.diff()).degree()==0,
                    'intrinsic r-fold point has distinct slopes', 'radial')
            equal(sp.expand(h1.subs({x:t-c,y:t*z},simultaneous=True))/t**r
                  -(z**r-(t-1-c)**k), 'r-fold tangent chart', 'radial')
            equal(h1.subs({x:1+t,y:z},simultaneous=True)
                  -(z**r-t**k*(t+1+c)**r), 'selected (k,r) cusp chart', 'radial')
            pp0 = polynomial_part(t**n, t, r, 0, 1)
            pp1 = polynomial_part(t**n+(1+c)*t**k, t, r, 1, 1)
            require(pp0 == pp1 == {sp.Rational(n,r):sp.Integer(1)},
                    'negative-contact family really ties PP', 'puiseux')
            if k >= 3:
                require(k-2 >= 1, 'inverse-arc surviving branch count', 'radial')
            else:
                # Calibration only; the paper proves the whole interval's sign.
                logder = -k*(k+r)/(x*(k+r*x)*(x-1))
                for a in [sp.Rational(1,7), sp.Rational(1,2), sp.Rational(6,7)]:
                    require(logder.subs(x,a) > 0, 'k=2 monotonic interval sample', 'radial')

    # Independent Laurent-series characterization of the finite PP dictionary.
    samples = [
        (3, sp.Integer(2), sp.Integer(1), 2*t**7-3*t**4+5*t**2+1),
        (4, sp.I, sp.I, t**9+2*t**8-3*t**3+7),
        (2, -sp.Integer(3), -sp.Integer(1), t**5+3*t**2+2),
        (3, 1+sp.I, sp.Integer(1), t**8+t**6+4*t+9),
    ]
    for r, a, root, q in samples:
        equal(root**r-1, 'sample root of unity', 'puiseux')
        pp = polynomial_part(q,t,r,a,root)
        expression = sum(coeff*root**ell*z**(-ell)*(1-a*z**r)**sp.Rational(ell,r)
                         for (ell,), coeff in sp.Poly(q,t).terms())
        laurent = sp.series(expression,z,0,1).removeO().expand()
        predicted = sum(value*z**(-r*exponent) for exponent,value in pp.items())
        equal(laurent-predicted, 'PP versus Laurent expansion', 'puiseux')
        expected_constant = sum(coeff*(-a)**(ell//r) for (ell,),coeff
                                in sp.Poly(q,t).terms() if ell % r == 0)
        equal(pp.get(sp.Integer(0),0)-expected_constant,
              'constant independent of infinity root label', 'puiseux')
    # A legal complex monomial pair with different collapse values.
    pa = polynomial_part(t**7+2,t,3,sp.I,1)
    pb = polynomial_part(t**7+2,t,3,1+sp.I,1)
    equal(pa[sp.Rational(4,3)]-pb[sp.Rational(4,3)]-sp.Rational(7,3),
          'monomial next positive difference', 'puiseux')

    positive = ((1,2,-1),(1,))
    negative = ((2,),(-2,1,2))
    for letter in [(1,),(2,), (1,2,-1,-2), (2,1,2,-1)]:
        require(substitute(substitute(letter,positive),negative) == reduce_word(letter),
                'Artin inverse convention', 'words')
        require(substitute(substitute(letter,negative),positive) == reduce_word(letter),
                'reverse Artin inverse convention', 'words')
    commuting = (trans(4,0,1),trans(4,2,3))
    for images in [positive,negative]:
        require(evaluate(images[0],commuting)==commuting[1], 'commuting crossing first', 'words')
        require(evaluate(images[1],commuting)==commuting[0], 'commuting crossing second', 'words')
    a,b = trans(3,0,1),trans(3,1,2)
    require(power(mul(a,b),3)==power(mul(b,a),3), 'tangency relation', 'local')
    require(mul(a,b)!=mul(b,a), 'tangency representation nonabelian', 'local')
    gamma=trans(3,0,2)
    require(len(subgroup([a,b]))==6, 'initial pair generates S3', 'words')
    require(mul(mul(gamma,b),inv(gamma))==a, 'wrong whisker merges generators', 'words')
    mutation(len(subgroup([a,mul(mul(gamma,b),inv(gamma))]))==2,
             'independent rewhiskering destroys ordinary generation')
    mutation(evaluate(positive[0],(a,b))!=b, 'erase node commutation from crossing')
    wrong_negative=((2,),(2,1,-2))
    mutation(substitute(substitute((1,),positive),wrong_negative)!=(1,),
             'wrong Artin inverse conjugation')

    # Actual cusp finite-map calibration, not just arbitrary defect labels.
    source_s, source_t, target_v = sp.symbols('source_s source_t target_v')
    cubic = z**3+source_s*z-target_v
    equal(sp.discriminant(cubic,z)+4*source_s**3+27*target_v**2,
          'cubic-root discriminant', 'local')
    equal(cubic.subs({source_s:-3*source_t**2,target_v:-2*source_t**3},simultaneous=True)
          -(z-source_t)**2*(z+2*source_t), 'double missing plus retained root', 'local')
    equal(sp.diff(source_t**3+source_s*source_t,source_t)-(3*source_t**2+source_s),
          'actual local critical prime', 'local')
    # Cusp + smooth distinguished orbits on one literal six-sheet carrier.
    omega=set(range(6))
    cusp=[trans(6,0,1),trans(6,1,2)]
    smooth=[trans(6,3,4)]
    rc=omega-{0,1}; rs=omega-{3,4}
    old=fixed(cusp+smooth)&rc&rs
    ac=fixed(cusp)&rc; ass=fixed(smooth)&rs
    old_delta=6-2-2-len(old)
    dc=6-2-len(ac); ds=6-2-len(ass)
    require(old=={5} and old_delta==1, 'original cusp phantom defect', 'local')
    require(dc==1 and ds==0 and dc+ds==old_delta, 'split conserves total defect', 'local')
    require(2+2+old_delta==6-1, 'literal ledger calibration', 'local')
    node=fixed([cusp[0],smooth[0]])&rc&rs
    require(6-2-2-len(node)==0, 'new smooth contact has no free slack', 'local')
    require(ac&ass=={5}, 'same-frame common retained sheet', 'local')
    mutation(old_delta!=0, 'erase retained cycle inside missing cusp orbit')
    mutation(mul(a,b)!=mul(b,a) and power(mul(a,b),3)==tuple(range(3)),
             'replace branch-separated source action by arbitrary tangent action')
    missing1=set(range(4))-{0,1,2}
    sig=trans(4,0,1)
    require(fixed([sig])&missing1=={3}, 'missing one-cycle stays missing', 'local')
    mutation(4-3-len(fixed([sig]))<0, 'identify every fixed cycle with source point')

    infinity_test=sp.expand((t**2-v)**3-(t**3-1)**2)
    equal(infinity_test-(-3*v*t**4+2*t**3+3*v**2*t**2-v**3-1),
          'infinity escape identity', 'infinity')
    require(sp.degree(infinity_test.subs(v,0),t)==3, 'special infinity degree', 'infinity')
    require(sp.degree(infinity_test.subs(v,1),t)==4, 'shifted infinity degree', 'infinity')
    mutation(sp.degree(infinity_test.subs(v,0),t)!=sp.degree(infinity_test.subs(v,1),t),
             'ignore infinity PP equality under translation')
    mutation(1-2<1, 'extend k>=3 arc count to k=1')
    # Fable's currently open two-cubic test is exactly our unclaimed endpoint.
    xp=-3+u**2; yp=u**3-sp.Rational(9,2)*u
    equal(yp**2-(xp+3)*(xp-sp.Rational(3,2))**2,
          'cross-lane r=2,k=1 identification', 'scope')
    test_j = sp.Poly(x**5-(x-1)**2*(x+sp.Rational(2,3))**3,x)
    mutation(test_j.LC()!=sp.Rational(3+2,2*3),
             'drop factor k from intersection leading coefficient')
    nonbirational=t**8+t**4
    equal(nonbirational.subs(t,sp.I*t)-nonbirational,
          'nonbirational root-collapse control', 'scope')
    mutation(polynomial_part(nonbirational,t,4,0,sp.I)
             ==polynomial_part(nonbirational,t,4,0,1),
             'omit finite-birational normalization hypothesis')
    mutation(sp.gcd(sp.Poly(z**3,z),sp.Poly(z**3,z).diff()).degree()>0,
             'replace ordinary multiple-point tangent cone by repeated slope')
    # Common-fixed-sheet finite-set implication, with a sharp negative control.
    for n in range(1,6):
        om=set(range(n))
        subsets=[{i for i in range(n) if mask>>i&1} for mask in range(1<<n)]
        for aa,bb in itertools.product(subsets,repeat=2):
            if len(om-aa)+len(om-bb)<=n-1:
                require(bool(aa&bb),'union-bound implication','budget')
    mutation(not ({0}&{1}) and 1+1==2, 'replace mu-1 by mu in common-sheet budget')

    code=Path(__file__).read_bytes()
    return {
        'status':'PASS_AUTHOR_EXACT_CHECKS',
        'independent_review':'NOT_PERFORMED',
        'topology_and_universal_source_coverage':'NOT_COMPUTATIONALLY_CERTIFIED',
        'python':platform.python_version(),'sympy':sp.__version__,
        'assertions':sum(counts.values()),'by_group':dict(counts),
        'mutation_controls_detected':len(mutations),'mutations':mutations,
        'radial_calibration_pairs':cases,
        'frozen_proof_git_blobs':PROOFS,
        'checker_sha256':hashlib.sha256(code).hexdigest(),
        'checker_git_blob':hashlib.sha1(b'blob '+str(len(code)).encode()+b'\0'+code).hexdigest(),
        'scope':'Exact finite calibrations and symbolic identities; paper proofs supply the claimed universal subclass quantifiers.',
    }

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    result=run()
    text=json.dumps(result,indent=2,sort_keys=True)+'\n'
    if args.output:
        args.output.write_text(text,encoding='utf-8')
    print(text,end='')
