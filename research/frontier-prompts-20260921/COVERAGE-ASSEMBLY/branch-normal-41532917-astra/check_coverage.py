#!/usr/bin/env python3
"""Exact controls for coverage/branch-normal source deductions.

This checks finite algebra, permutations and set bounds, not the existence
of a plane Keller source, the topology of tube paths, or universal generation.
It is author-written; no independent-review status is asserted.
"""
from __future__ import annotations
import argparse
import itertools as it
import json
import math
import platform
import sys
from collections import deque
from typing import Iterable
import sympy as sp

Perm = tuple[int, ...]


def compose(p: Perm, q: Perm) -> Perm:
    return tuple(p[q[i]] for i in range(len(p)))


def inverse(p: Perm) -> Perm:
    out = [0] * len(p)
    for i, j in enumerate(p):
        out[j] = i
    return tuple(out)


def transposition(n: int, i: int, j: int) -> Perm:
    p = list(range(n)); p[i], p[j] = p[j], p[i]
    return tuple(p)


def group(n: int, generators: Iterable[Perm]) -> set[Perm]:
    gs = tuple(generators)
    assert all(sorted(g) == list(range(n)) for g in gs)
    identity = tuple(range(n)); seen = {identity}; queue = deque([identity])
    while queue:
        p = queue.popleft()
        for q in gs:
            r = compose(p, q)
            if r not in seen:
                seen.add(r); queue.append(r)
    return seen


def fixed(n: int, gs: Iterable[Perm]) -> set[int]:
    gs = tuple(gs)
    return {i for i in range(n) if all(g[i] == i for g in gs)}


def conjugate(g: Perm, p: Perm) -> Perm:
    return compose(compose(g, p), inverse(g))


def normal_closure(n: int, L: set[Perm], generators: Iterable[Perm]) -> set[Perm]:
    return group(n, (conjugate(g, p) for g in L for p in generators))


def expect_failure(fn, label: str) -> None:
    try:
        fn()
    except (AssertionError, ValueError):
        return
    raise AssertionError('mutation was not detected: ' + label)


def equal(a, b) -> None:
    assert a == b, (a, b)


def local_controls(mutation: str | None) -> dict:
    n = 6; O = set(range(n))
    c1 = transposition(n, 0, 1); c2 = transposition(n, 1, 2)
    ell = transposition(n, 3, 4)
    L = group(n, [c1, c2, ell])
    Nc = normal_closure(n, L, [c1]); Nl = normal_closure(n, L, [ell])
    Rc, Rl, A = {2, 3, 4, 5}, {0, 1, 2, 5}, {5}
    equal(len(L), 12); equal(len(Nc), 6); equal(len(Nl), 2)
    equal(O - Rc, {0, 1}); equal(O - Rl, {3, 4})
    assert (O - fixed(n, Nc)).isdisjoint(O - fixed(n, Nl))
    assert Rc <= fixed(n, [c1]) and Rl <= fixed(n, [ell])
    equal(fixed(n, L) & Rc & Rl, A)
    Delta = n - (n - len(Rc)) - (n - len(Rl)) - len(A)
    ac = len(Rc - fixed(n, Nc)); al = len(Rl - fixed(n, Nl))
    equal((ac, al, Delta), (1, 0, 1))
    if mutation == 'full-local':
        equal(len(Rc - fixed(n, L)) + len(Rl - fixed(n, L)), Delta)
    expect_failure(lambda: equal(len(Rc - fixed(n, L)) + len(Rl - fixed(n, L)), Delta),
                   'full local group substituted for branch normal subgroup')
    # A missing degree-one sheet is fixed but NOT retained.
    equal(fixed(2, group(2, [])) & {1}, {1})
    expect_failure(lambda: equal(len(fixed(2, group(2, []))), 1), 'fixed means retained')
    # Rewhiskering aligns sets and may destroy ordinary generation (C285 control).
    a = transposition(3, 0, 1); b = transposition(3, 1, 2)
    g = transposition(3, 0, 2)
    equal(len(group(3, [a, b])), 6)
    equal(conjugate(g, b), a); equal(len(group(3, [a, conjugate(g, b)])), 2)
    equal(fixed(3, [a, conjugate(g, b)]), {2})
    expect_failure(lambda: equal(len(group(3, [a, conjugate(g, b)])), 6),
                   'generation invariant under independent conjugation')
    # Node: its two branch views cannot both be the same component retained set.
    u, v = transposition(5, 0, 1), transposition(5, 2, 3)
    N = group(5, [u, v]); R1 = {2, 3, 4}; R2 = {0, 1, 4}
    equal(len(R1 & R2 & fixed(5, N)), 1)
    expect_failure(lambda: equal(R1, R2), 'collapse intrinsic branch occurrences')
    return {'local_group_order': len(L), 'branch_normal_orders': [len(Nc), len(Nl)],
            'branch_losses': [ac, al], 'Delta': Delta, 'detected_local_mutations': 4}


def analytic_controls(mutation: str | None) -> dict:
    x, y, T, a, t, u, v = sp.symbols('x y T a t u v')
    disc = sp.discriminant(T**3 + x*T - y, T)
    equal(sp.expand(disc), -4*x**3 - 27*y**2)
    equal(sp.factor(4*a**3 + 27*(t**3+a*t)**2), (a+3*t**2)**2*(4*a+3*t**2))
    # Finite cubic cover; remove exactly its ramification divisor a+3t^2=0.
    equal(sp.det(sp.Matrix([[1, 0], [t, 3*t**2+a]])), 3*t**2+a)
    equal(sp.det(sp.Matrix([[2*u, 0], [0, 1]])), 2*u)
    # The first model has chi(C* x C)=0, not the whole-plane Euler input.
    equal(3-2-1, 0)
    A, B = sp.symbols('A B')
    p=t**2*(t-1)*(t-A); q=t**3*(t-1)*(t-B)
    f=sp.Poly(sp.cancel(sp.diff(p,t)/t),t)
    g=sp.Poly(sp.cancel(sp.diff(q,t)/t**2),t)
    resultant=sp.factor(sp.resultant(f.as_expr(),g.as_expr(),t))
    expected=15*A**2*B-20*A**2-16*A*B**2+22*A*B+8*A-9*B
    equal(sp.expand(resultant-expected),0)
    # A separate Sylvester determinant identity, not a second independent review.
    fc=f.all_coeffs(); gc=g.all_coeffs()
    syl=sp.Matrix([fc+[0],[0]+fc,gc+[0],[0]+gc])
    equal(sp.expand(syl.det()-resultant),0)
    if mutation == 'resultant':
        equal(resultant.subs({A:2,B:3}), -68)
    equal(resultant.subs({A:2,B:3}), -67)
    pp=sp.expand(p.subs(A,2)); qq=sp.expand(q.subs(B,3))
    equal(sp.gcd(sp.diff(pp,t),sp.diff(qq,t)),t)
    equal(sp.factor(sp.gcd(pp,qq)),t**2*(t-1))
    equal((sp.degree(pp,t),sp.degree(qq,t)),(4,5))
    equal((sp.diff(pp,t).subs(t,1),sp.diff(qq,t).subs(t,1)),(-1,-2))
    equal((pp.subs(t,2),qq.subs(t,2)),(0,-8))
    equal((pp.subs(t,3),qq.subs(t,3)),(18,0))
    expect_failure(lambda: equal(resultant.subs({A:2,B:3}),-68), 'altered resultant')
    return {'discriminant':str(disc), 'resultant':str(resultant),
            'resultant_at_2_3':-67, 'sample_derivative_gcd':'t',
            'sample_common_coordinate_gcd':'t**2*(t-1)',
            'scope':'finite normalization target curves and analytic local covers; not a Keller counterexample'}


def rigid_multibranch_control() -> dict:
    """Exact finite algebra for the (4,5) rigid target calibration."""
    t,u,z,w=sp.symbols('t u z w')
    p=t**4-3*t**3+2*t**2; q=t**5-4*t**4+3*t**3
    f=z**3-3*z**2+2*z+(3-2*z)*w
    g=z**4-4*z**3+3*z**2+(-3*z**2+8*z-3)*w+w**2
    for poly, expected in [(p,f),(q,g)]:
        diff=sp.cancel((poly-poly.subs(t,u))/(t-u))
        sym,rem,mapping=sp.symmetrize(diff,[t,u],formal=True)
        equal(rem,0)
        equal(sp.expand(sym.subs({mapping[0][0]:z,mapping[1][0]:w})-expected),0)
    T=z*(z-1)*(z-2)/(2*z-3)
    H=z**3-7*z**2+20*z-18
    equal(sp.factor(g.subs(w,T)*(2*z-3)**2),-z*(z-1)**2*H)
    equal(f.subs({z:sp.Rational(3,2)}),sp.Rational(-3,8))
    equal(sp.gcd(H,sp.diff(H,z)),1)
    equal(sp.gcd(H,sp.together(z*z-4*T).as_numer_denom()[0]),1)
    C=t**6-7*t**5+16*t**4-14*t**3+8*t**2+12*t-48
    equal(sp.expand(sp.resultant(H,(2*z-3)*(t*t-z*t)+z*(z-1)*(z-2),z)-3*C),0)
    equal(sp.gcd(C,sp.diff(C,t)),1)
    assert C.subs(t,0)!=0 and C.subs(t,1)!=0
    det=sp.cancel((sp.diff(p,t)*sp.diff(q,t).subs(t,u)-sp.diff(q,t)*sp.diff(p,t).subs(t,u))/(t-u))
    sym,rem,mapping=sp.symmetrize(det,[t,u],formal=True); equal(rem,0)
    sym=sym.subs({mapping[0][0]:z,mapping[1][0]:w})
    equal(sp.factor(sym),-w*(20*w*w-45*w*z+88*w+20*z*z-64*z+36))
    equal(sp.gcd(H,sp.together(sym.subs(w,T)).as_numer_denom()[0]),1)
    def jets(poly):
        poly=sp.sympify(poly)
        return [sp.expand(poly).coeff(t,i) for i in range(4)]+[poly.subs(t,1),sp.diff(poly,t).subs(t,1)]
    M=sp.Matrix.hstack(*[sp.Matrix(jets(poly)) for poly in [1,p,q,p*p,p*q,q*q]])
    equal(M.rank(),3)
    cs=sp.symbols('c0:5'); J=sp.Matrix(jets(sum(cs[i]*t**i for i in range(5))))
    constraints=[sp.factor((v.T*J)[0]) for v in M.T.nullspace()]
    equal(sp.linsolve(constraints,cs),sp.FiniteSet((cs[0],0,2*cs[4],-3*cs[4],cs[4])))
    # Full algebra, including the branch at parameter 1, is essential.
    cusp_only=M[:4,:]; cusp_J=J[:4,:]
    cusp_constraints=[sp.factor((v.T*cusp_J)[0]) for v in cusp_only.T.nullspace()]
    equal(len(cusp_constraints),1)
    expect_failure(lambda: equal(len(cusp_constraints),len(constraints)), 'omit smooth branch in conductor')
    return {'coordinate_degrees':[4,5], 'nonorigin_nodes':3,
            'local_jet_algebra_rank':3, 'canonical_low_degree_space':'span(1,p)',
            'collision_cubic':str(H), 'six_distinct_parameters_polynomial':str(C),
            'scope':'exact target-curve geometry and conductor calibration, not a Keller realization'}


def finite_set_controls() -> dict:
    tested=0; applicable=0
    # Each sheet has state 0=missing, 1=retained-but-excluded, 2=good.
    # One exclusion-set per component already proves/checks the union-bound form.
    for n in range(1,6):
        O=set(range(n)); records=[]
        for z in it.product(range(3),repeat=n):
            R={i for i in O if z[i]!=0}; B={i for i in O if z[i]==1}
            records.append((R,B))
        for h in (1,2):
            for rs in it.product(records,repeat=h):
                tested+=1
                spent=sum(n-len(R)+len(B) for R,B in rs)
                W=set.intersection(*(R-B for R,B in rs))
                assert len(W)>=n-spent
                if spent<=n-1:
                    applicable+=1; assert W
    # Algebraic identity and finite guards for the external-defect obstruction.
    symbolic_e,symbolic_b,D,E=sp.symbols('e b D E')
    equal(sp.expand((symbolic_e+D+E+1)-symbolic_b*symbolic_e-D),
          sp.expand(1-(symbolic_b-1)*symbolic_e+E))
    budget_tests=0
    for e,b,dy,other in it.product(range(2,10),range(2,6),range(10),range(21)):
        mu=e+dy+other+1; ny=mu-b*e-dy; budget_tests+=1
        equal(ny>=0,other>=(b-1)*e-1)
        if ny>=0: assert other>=2*b-3
        if other==0: assert ny<0
    # Allowing the minimum external defect removes the arithmetic contradiction.
    equal(1-(2-1)*2+1,0)
    return {'set_instances':tested,'positive_budget_instances':applicable,
            'external_defect_instances':budget_tests}


def reduce_degrees(p, q, t) -> tuple:
    p=sp.Poly(p,t,domain=sp.QQ); q=sp.Poly(q,t,domain=sp.QQ)
    history=[]
    while p.degree()>0 and q.degree()>0:
        if p.degree()>q.degree(): p,q=q,p
        m,n=p.degree(),q.degree(); history.append((m,n))
        if n % m: break
        c=q.LC()/p.LC()**(n//m)
        old=m+n; q=q-c*p**(n//m)
        assert max(0,p.degree())+max(0,q.degree())<old
    if p.degree()<=0 or q.degree()<=0:
        other=q if p.degree()<=0 else p
        if other.degree()!=1:
            raise ValueError('nonbirational constant-coordinate boundary')
    return p.as_expr(),q.as_expr(),history


def coordinate_controls() -> dict:
    t=sp.symbols('t')
    p,q,h=reduce_degrees(t**2,t**4+t**3,t)
    equal((sp.degree(p,t),sp.degree(q,t)),(2,3))
    p,q,h2=reduce_degrees(t**3,t**9+2*t**6+t**4+t,t)
    equal((sp.degree(p,t),sp.degree(q,t)),(3,4))
    p,q,h3=reduce_degrees(t**4+t,(t**4+t)**3+t**6+1,t)
    equal((sp.degree(p,t),sp.degree(q,t)),(4,6))
    p,q,_=reduce_degrees(t,t**5+t**2+1,t)
    assert p==t and sp.degree(q,t)<=0
    expect_failure(lambda: reduce_degrees(t**2,t**4,t), 'nonbirational parametrization')
    x,y,U,V=sp.symbols('x y U V')
    P=x+y**2; Q=y+P**3; Binv=V-U**3; Ainv=U-Binv**2
    source={U:P,V:Q}; target={x:Ainv,y:Binv}
    equal(sp.expand(Ainv.subs(source,simultaneous=True)),x)
    equal(sp.expand(Binv.subs(source,simultaneous=True)),y)
    equal(sp.expand(P.subs(target,simultaneous=True)),U)
    equal(sp.expand(Q.subs(target,simultaneous=True)),V)
    equal(sp.expand(sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x)),1)
    equal((sp.Poly(P,x,y).total_degree(),sp.Poly(Q,x,y).total_degree()),(2,6))
    return {'r1_examples':3,'nonbirational_mutation_detected':True,
            'separate_inverse_identities_checked':4,'automorphism_coordinate_degrees':[2,6]}


def main() -> None:
    parser=argparse.ArgumentParser()
    parser.add_argument('--mutate',choices=['full-local','resultant'])
    args=parser.parse_args()
    out={'python':platform.python_version(),'sympy':sp.__version__,
         'local':local_controls(args.mutate),'analytic':analytic_controls(args.mutate),
         'sets':finite_set_controls(),'coordinates':coordinate_controls(),
         'rigid_multibranch':rigid_multibranch_control(),
         'verdict':'PASS: exact scoped author controls only; no universal computation or independent review'}
    print(json.dumps(out,indent=2,sort_keys=True))


if __name__=='__main__':
    main()
