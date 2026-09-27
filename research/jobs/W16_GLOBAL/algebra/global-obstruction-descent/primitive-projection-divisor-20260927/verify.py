#!/usr/bin/env python3
"""Exact checks for the primitive-projection descent diagnostic.

These finite polynomial identities verify this explicit control, not JC2,
not the universal divisor-balance hypothesis, and not an independent review.
The three-dimensional Keller map is due to Alpoge's announced example;
see result.md for primary attribution and the exact source/dimension boundary.
"""
from __future__ import annotations

from concurrent.futures import ProcessPoolExecutor
import itertools
import json
import os
from pathlib import Path
import time
import sympy as s

x, y, z, T, U, V, W, v = s.symbols('x y z T U V W v')
F = (
    (1+x*y)**3*z + y**2*(1+x*y)*(4+3*x*y),
    y + 3*x*(1+x*y)**2*z + 3*x*y**2*(4+3*x*y),
    2*x - 3*x**2*y - x**3*z,
)
D = 27*U**2*W**2 - 18*U*V*W + 16*U + V**3*W - V**2
N = 27*U*W**2 - 9*V*W + 8
H = D*T**3 + (4-3*V*W)*T - 2*W
f = W*v**3 - 2*v**2 + V*v - 2*U
S0 = 3*x**3*y*z + 9*x**2*y**2 + 3*x**2*z + 3*x*y - 4
E = (9*x**6*y**2*z**2 + 54*x**5*y**3*z + 18*x**5*y*z**2
     + 81*x**4*y**4 + 72*x**4*y**2*z + 9*x**4*z**2
     + 54*x**3*y**3 - 6*x**3*y*z - 63*x**2*y**2 - 15*x**2*z
     + 3*x*y - 2)
subs = dict(zip((U,V,W), F))


def zero(expr):
    return s.cancel(expr) == 0


def run_group(name):
    n = 0
    def check(statement):
        nonlocal n
        if not bool(statement):
            raise AssertionError(f'{name}: assertion {n+1} failed')
        n += 1

    if name == 'whole_source_jacobian':
        jac = s.Matrix(F).jacobian((x,y,z))
        check(s.expand(jac.det()) == -2)
        # Separate direct permutation formula for the determinant.
        det = 0
        for perm in itertools.permutations(range(3)):
            inv = sum(perm[i] > perm[j] for i in range(3) for j in range(i+1,3))
            det += (-1)**inv * s.prod(jac[i,perm[i]] for i in range(3))
        check(s.expand(det) == -2)
        target = (-s.Rational(1,4), 0, 0)
        for pt in ((0,0,-s.Rational(1,4)), (1,-s.Rational(3,2),s.Rational(13,2)),
                   (-1,s.Rational(3,2),s.Rational(13,2))):
            sub = dict(zip((x,y,z), pt))
            for a,b in zip(F,target): check(a.subs(sub) == b)

    elif name == 'primitive_field_and_reverse_map':
        vv = y + 1/x
        check(zero(f.subs(subs).subs(v,vv)))
        check(zero(s.diff(f,v).subs(subs).subs(v,vv)-2/x))
        check(s.expand(H.subs(subs).subs(T,x)) == 0)
        fp = s.diff(f,v)
        xr = 2/fp
        yr = v - 1/xr
        zr = 2/xr**2 - 3*yr/xr - W/xr**3
        domain = s.QQ.frac_field(U,V,W)
        pf = s.Poly(f,v,domain=domain)
        # The rational inverse is tested in K[v]/(f), not by numerical samples.
        for a,b in zip(F,(U,V,W)):
            num,den = s.fraction(s.cancel(a.subs({x:xr,y:yr,z:zr}, simultaneous=True)-b))
            check(s.Poly(num,v,domain=domain).rem(pf).is_zero)
            check(s.gcd(s.Poly(den,v,domain=domain),pf).degree() == 0)
        check(zero(zr.subs(subs).subs(v,vv)-z))

    elif name == 'resultants_discriminants_and_contents':
        check(s.expand(s.resultant(f,T*s.diff(f,v)-2,v)-4*W*H) == 0)
        check(s.expand(s.discriminant(f,v)+4*D) == 0)
        check(s.expand(s.discriminant(H,T)+4*D*N**2) == 0)
        check(s.Poly(f,v).content() == 1)
        check(s.Poly(H,T).content() == 1)
        # Supports the elementary irreducibility arguments written in the proof.
        check(s.diff(f,U) == -2)
        check(s.degree(f,v) == 3)
        check(s.degree(s.diff(f,v),v) == 2)
        check(s.gcd(27*W**2, -9*V*W+8) == 1)
        check(s.gcd(s.Poly(S0,z).coeff_monomial(z),s.Poly(S0,z).coeff_monomial(1)) == 1)
        check(s.Poly(E,z).content() == 1)
        check(s.factor(s.discriminant(E,z)) == 27*x**4*(8*x*y+11))
        check(s.gcd(8*x*y+11,s.diff(8*x*y+11,y)) == 1)

    elif name == 'source_factorization_and_gradient':
        delta = s.diff(H,T).subs(subs).subs(T,x)
        check(s.expand(delta+2*E) == 0)
        check(s.expand(N.subs(subs)-S0*E) == 0)
        check(s.gcd(S0,E) == 1)
        check(s.gcd(S0,s.diff(S0,z)) == 1)
        check(s.gcd(E,s.diff(E,z)) == 1)
        jac = s.Matrix(F).jacobian((x,y,z))
        adj = jac.adjugate()
        for i,coord in enumerate((U,V,W)):
            lhs = s.diff(H,coord).subs(subs).subs(T,x)
            check(s.expand(lhs + delta*adj[0,i]/(-2)) == 0)

    elif name == 'complete_rational_fibre_collision':
        target = {U:-s.Rational(5,27), V:s.Rational(1,3), W:1}
        pts = [(1,-s.Rational(4,3),5), (1,s.Rational(2,3),-1),
               (-2,s.Rational(7,6),s.Rational(19,8))]
        for pt,want_delta in zip(pts,(0,0,-9)):
            sub = dict(zip((x,y,z),pt))
            for a,b in zip(F,(target[U],target[V],target[W])): check(a.subs(sub) == b)
            check((-2*E).subs(sub) == want_delta)
        check(s.expand(H.subs(target)+(T-1)**2*(T+2)) == 0)
        check(D.subs(target) == -1)
        check(N.subs(target) == 0)
        check(s.discriminant(f,v).subs(target) == 4)
        check(s.expand(f.subs(target) - (v+s.Rational(1,3))*(v-s.Rational(2,3))*(v-s.Rational(5,3))) == 0)
        check(E.subs(dict(zip((x,y,z),pts[2]))) == s.Rational(9,2))
        check(S0.subs(dict(zip((x,y,z),pts[2]))) == 0)
        for pt in pts[:2]: check(S0.subs(dict(zip((x,y,z),pt))) != 0)

    elif name == 'normalization_open_and_slice_boundary':
        # The denominator f_v is a unit in the generic cubic algebra off D=0.
        domain = s.QQ.frac_field(U,V,W)
        aa,bb,gg = s.gcdex(s.Poly(f,v,domain=domain),s.Poly(s.diff(f,v),v,domain=domain))
        check(gg.degree() == 0)
        check((aa*s.Poly(f,v,domain=domain)+bb*s.Poly(s.diff(f,v),v,domain=domain)).as_expr() == 1)
        # Inverting W forces source x to be invertible.  Thus W=1 is NOT an A2 slice.
        check(s.expand(x*(2-3*x*y-x*x*z)-F[2]) == 0)
        zr = (2*x-3*x*x*y-1)/x**3
        check(zero(F[2].subs(z,zr)-1))
        # Point collision under (x,F) is not a failure of the source differential.
        for pt in [(1,-s.Rational(4,3),5),(1,s.Rational(2,3),-1)]:
            matrix = s.Matrix(F).jacobian((x,y,z)).subs(dict(zip((x,y,z),pt)))
            check(matrix.det() == -2)

    elif name == 'positive_controls_and_invalid_transfers':
        # Actual plane automorphism: primitive derivative descends and inverse is polynomial.
        P,Q = x+y*y,y
        hh = T-U+V*V
        check(s.expand(hh.subs({T:x,U:P,V:Q})) == 0)
        check(s.diff(P,x)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,x) == 1)
        check(s.diff(hh,T) == 1)
        check(s.expand((U-V*V).subs({U:P,V:Q})-x) == 0)
        # Saturation of the union without multiplicities is insufficient in a weaker cover.
        zz,ww = s.symbols('zz ww')
        cov = (zz**3,ww/(3*zz**2))
        check(s.simplify(s.Matrix(cov).jacobian((zz,ww)).det()) == 1)
        a = zz-1
        b = zz**2+zz+1
        check(s.expand(a*b-(zz**3-1)) == 0)
        weighted = a*b*b
        check(s.div(weighted,a**2,zz)[1] != 0)
        check(s.div(weighted,b**2,zz)[1] == 0)
        # A deliberately altered Jacobian or relation must be rejected.
        badF = (F[0],F[1],F[2]+x)
        check(s.expand(s.Matrix(badF).jacobian((x,y,z)).det()+2) != 0)
        badH = H + T
        check(s.expand(badH.subs(subs).subs(T,x)) != 0)
        # The actual full-source fibre contradicts unconditional primitive descent.
        check((-2*E).subs({x:1,y:-s.Rational(4,3),z:5}) !=
              (-2*E).subs({x:-2,y:s.Rational(7,6),z:s.Rational(19,8)}))
    else:
        raise ValueError(name)
    return {'group':name,'status':'PASS','assertions':n,'pid':os.getpid()}


def main():
    started = time.monotonic()
    names = ['whole_source_jacobian','primitive_field_and_reverse_map',
             'resultants_discriminants_and_contents','source_factorization_and_gradient',
             'complete_rational_fibre_collision','normalization_open_and_slice_boundary',
             'positive_controls_and_invalid_transfers']
    with ProcessPoolExecutor(max_workers=7) as pool:
        results = list(pool.map(run_group,names))
    report = {'status':'PASS','groups':results,
              'assertions':sum(a['assertions'] for a in results),
              'worker_processes_observed':len({a['pid'] for a in results}),
              'elapsed_seconds':round(time.monotonic()-started,3),
              'sympy_version':s.__version__,
              'scope':'Exact finite identities for the explicit control; no proof of the universal W16 descent hypothesis.',
              'ai_agents_launched':0,'independent_reviews':0,'full_repository_ci':False}
    Path(__file__).with_name('checks.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))

if __name__ == '__main__':
    main()
