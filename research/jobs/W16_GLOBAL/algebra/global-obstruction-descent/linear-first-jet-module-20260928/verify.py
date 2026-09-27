#!/usr/bin/env python3
"""Exact controls for the three-generator first-jet module theorem.

Finite identities and examples test the proof. They do not certify its
all-source incidence argument, constitute independent review, or launch agents.
"""
from __future__ import annotations
import json
import os
from fractions import Fraction
from itertools import product
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sympy as sp


def check_group(name: str) -> dict:
    n = 0
    def eq(a, b=0):
        nonlocal n
        assert sp.cancel(sp.expand(a-b)) == 0, (name, a, b)
        n += 1
    def yes(value):
        nonlocal n
        assert bool(value), name
        n += 1
    z, U, V, T, s, t = sp.symbols('z U V T s t')

    if name == 'hermite_interpolation_and_rank':
        for points in [(-2,0,3),(1,2,4),(-5,-1,7),(0,1,2)]:
            basis = []
            for i, p in enumerate(points):
                L = sp.prod((z-q)/sp.Rational(p-q) for j,q in enumerate(points) if i != j)
                h = sp.expand((1-2*sp.diff(L,z).subs(z,p)*(z-p))*L**2)
                k = sp.expand((z-p)*L**2)
                yes(sp.degree(h,z) <= 5 and sp.degree(k,z) <= 5)
                for j,q in enumerate(points):
                    eq(h.subs(z,q), int(i==j)); eq(sp.diff(h,z).subs(z,q))
                    eq(k.subs(z,q)); eq(sp.diff(k,z).subs(z,q), int(i==j))
                basis += [h,k]
            C = sp.Matrix([[sp.diff(z**j,z,der).subs(z,p) for j in range(6)]
                           for p in points for der in (0,1)])
            eq(C.det(), sp.prod((points[j]-points[i])**4 for i in range(3) for j in range(i+1,3)))
            targets = sp.Matrix([3,-1,4,2,-2,5])
            coeff = C.inv()*targets
            yes(C*coeff == targets)
        for points in [(0,1,2,3),(-3,-1,2,6)]:
            E = sp.Matrix([[p**j for j in range(6)] for p in points])
            diff = sp.Matrix([list(E.row(i)-E.row(0)) for i in range(1,4)])
            yes(diff.rank()==3)
        bad = sp.Matrix([[sp.diff(z**j,z,der).subs(z,p) for j in range(6)]
                         for p in (0,0,1) for der in (0,1)])
        yes(bad.det()==0)

    elif name == 'pair_triple_symplectic_incidence':
        A = sp.symbols('A1:4'); B = sp.symbols('B1:4')
        C = sp.symbols('C1:4'); D = sp.symbols('D1:4'); u = sp.symbols('u1:4')
        M = sp.Matrix([[1,C[i]+u[i]*A[i],D[i]+u[i]*B[i]] for i in range(3)])
        pol = sp.Poly(sp.expand(M.det()), *u)
        eq(pol.coeff_monomial(u[0]*u[1]), A[0]*B[1]-A[1]*B[0])
        eq(pol.coeff_monomial(u[0]*u[2]), -(A[0]*B[2]-A[2]*B[0]))
        eq(pol.coeff_monomial(u[1]*u[2]), A[1]*B[2]-A[2]*B[1])
        c2,c3,r1,r2,r3 = sp.symbols('c2 c3 r1 r2 r3', nonzero=True)
        cs = (1,c2,c3); rs=(r1,r2,r3)
        N = sp.Matrix([[1,rs[i]+cs[i]*u[i],1/cs[i]] for i in range(3)])
        f = sp.Poly(sp.expand(N.det()), *u)
        eq(f.coeff_monomial(u[0]), 1/c2-1/c3)
        eq(f.coeff_monomial(u[1]), c2*(1/c3-1))
        eq(f.coeff_monomial(u[2]), c3*(1-1/c2))
        eq(N.det().subs({c2:1,c3:1}))
        for c,d in [(1,1),(2,1),(1,3),(2,3),(-1,2)]:
            identically_zero = sp.Poly(sp.expand(N.det().subs({c2:c,c3:d})),*u).is_zero
            yes(identically_zero == (c==1 and d==1))
        # Pair with parallel dx. Equality of its two jets is impossible if c!=1.
        c,r,v,w=sp.symbols('c r v w', nonzero=True)
        pair=sp.Matrix([c*w+r-v,1/c-1])
        for cv in (2,3,-1): yes(pair[1].subs(c,cv)!=0)
        eq(pair[1].subs(c,1))
        # The two source area forms are equal in these parallel charts.
        eq(sp.det(sp.Matrix([[c,0],[r,1/c]])),1)
        # Independent exact-arithmetic oracle for the exceptional triple stratum.
        frames=[((1,0),(0,1)),((1,0),(1,1)),((0,1),(-1,0)),
                ((1,1),(0,1)),((2,1),(1,1)),((-1,0),(0,-1)),
                ((2,0),(0,Fraction(1,2)))]
        def cross(v,w): return v[0]*w[1]-v[1]*w[0]
        for frame in frames: yes(cross(*frame)==1)
        for fs in product(frames, repeat=3):
            vals=[]
            for slopes in product((0,1), repeat=3):
                jets=[tuple(q[j]+slope*p[j] for j in (0,1))
                      for (p,q),slope in zip(fs,slopes)]
                v=tuple(jets[1][j]-jets[0][j] for j in (0,1))
                w=tuple(jets[2][j]-jets[0][j] for j in (0,1))
                vals.append(cross(v,w))
            yes(all(v==0 for v in vals)==(fs[0][0]==fs[1][0]==fs[2][0]))
        # A constant shift of a conjugate cannot preserve a monic minimal polynomial.
        shift, c0 = sp.symbols('shift c0')
        for degree in range(1,9):
            coeff = sp.symbols('h0:'+str(degree))
            h=z**degree+sum(coeff[j]*z**j for j in range(degree))
            delta=sp.Poly(sp.expand(h.subs(z,z+shift)-h),z)
            eq(delta.coeff_monomial(z**(degree-1)),degree*shift)

    elif name == 'source_shear_and_finite_projection':
        x,y=sp.symbols('x y'); coeff=sp.symbols('c0:6')
        f=sum(coeff[j]*x**j for j in range(6))
        ft=f.subs(x,s)
        eq((y+f).subs({x:s,y:t-ft}, simultaneous=True),t)
        eq((t-ft).subs({s:x,t:y+f}, simultaneous=True),y)
        eq(sp.det(sp.Matrix([[sp.diff(y+f,x),sp.diff(y+f,y)],[1,0]])),-1)
        polys=[x,y,x**5+y,x**10+3*x**5*y+2*y**2,
               x**2*y+y**2+x+1, y**3+x**7+y*x**8]
        for p in polys:
            terms=sp.Poly(p,x,y).terms()
            weight=max(i+5*j for (i,j),a in terms)
            gamma=sum(a*(-coeff[5])**j for (i,j),a in terms if i+5*j==weight)
            yes(gamma!=0)
            # Lower terms of f and t do not change the leading coefficient.
            actual=sp.Poly(sp.expand(p.subs({x:s,y:t-ft}, simultaneous=True)),s)
            eq(actual.coeff_monomial(s**weight),gamma)
            yes(actual.degree()==weight)
        # Full Keller positive controls; first target jets obey the chain rule.
        for m,n0 in [(1,1),(2,2),(3,2),(2,3)]:
            P=x+y**m; Q=y+P**n0
            jac=sp.expand(sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x))
            eq(jac,1)
            t0=y+2*x**5-x**2+3*x
            a=sp.expand(sp.diff(Q,y)*sp.diff(t0,x)-sp.diff(Q,x)*sp.diff(t0,y))
            b=sp.expand(-sp.diff(P,y)*sp.diff(t0,x)+sp.diff(P,x)*sp.diff(t0,y))
            eq(a,sp.diff(t0,x)*sp.diff(Q,y)-sp.diff(Q,x))
            eq(b,sp.diff(P,x)-sp.diff(t0,x)*sp.diff(P,y))
            # Source inverse and t0 are polynomials in the same target ring.
            yi=V-U**n0; xi=U-yi**m
            eq(P.subs({x:xi,y:yi}, simultaneous=True),U)
            eq(Q.subs({x:xi,y:yi}, simultaneous=True),V)

    elif name == 'whole_fibre_module_and_conductor_controls':
        # Local split graph models: finite etale branches over one target.
        for roots in [(sp.Integer(0),),(sp.Integer(0),U),(sp.Integer(0),U,V)]:
            H=sp.prod(T-v for v in roots)
            a=[sp.diff(v,U) for v in roots]; b=[sp.diff(v,V) for v in roots]
            E=sp.Matrix([[1,a[i],b[i]] for i in range(len(roots))])
            yes(E.rank()==len(roots))
            for i,v in enumerate(roots):
                delta=sp.expand(sp.diff(H,T).subs(T,v))
                eq(delta,sp.prod(v-w for j,w in enumerate(roots) if j!=i))
                eq(sp.diff(H,U).subs(T,v),-delta*a[i])
                eq(sp.diff(H,V).subs(T,v),-delta*b[i])
            if len(roots)==3:
                inv=E.inv()
                yes(E*inv==sp.eye(3))
                deltas=sp.diag(*[sp.diff(H,T).subs(T,v) for v in roots])
                yes(sp.simplify(deltas*E*inv-deltas)==sp.zeros(3))
        # Pairwise separation is not enough for linear module generation at triples.
        collinear=sp.Matrix([[1,0,0],[1,1,0],[1,2,0]])
        yes(collinear.rank()==2)
        yes(collinear.row_join(sp.Matrix([0,0,1])).rank()==3)
        four=sp.Matrix([[1,0,0],[1,1,0],[1,0,1],[1,1,1]])
        yes(four.rank()==3)
        yes(four.row_join(sp.Matrix([0,0,0,1])).rank()==4)
        # One point is not sufficient without reducedness/unramifiedness (dual numbers).
        nilpotent=sp.Matrix([[0,0],[1,0]])
        yes(nilpotent**2==sp.zeros(2) and nilpotent!=sp.zeros(2))
        # Full polynomial non-Keller control. Never replace the variable Jacobian by a unit.
        P=s**2; Q=t+s**3-s; J=sp.expand(sp.diff(P,t)*sp.diff(Q,s)-sp.diff(P,s)*sp.diff(Q,t))
        eq(J,-2*s)
        H=(V-T)**2-U*(U-1)**2
        sub={T:t,U:P,V:Q}
        eq(H.subs(sub, simultaneous=True))
        eq(sp.diff(H,V).subs(sub, simultaneous=True)/(2*s),s**2-1)
        eq(sp.diff(H,T).subs(sub, simultaneous=True),J*(s**2-1))
        # Radical nonunit conductor: differentiation need not preserve it.
        yes(sp.rem(sp.diff(s**2-1,s),s**2-1,s)!=0)
        yes(sp.rem(sp.Integer(1),s**2-1,s)!=0)
    else:
        raise ValueError(name)
    return {'name':name,'assertions':n,'pid':os.getpid(),'status':'PASS'}


def main():
    names=['hermite_interpolation_and_rank','pair_triple_symplectic_incidence',
           'source_shear_and_finite_projection','whole_fibre_module_and_conductor_controls']
    with ProcessPoolExecutor(max_workers=4) as pool:
        groups=list(pool.map(check_group,names))
    report={'status':'PASS','groups':groups,'assertions':sum(g['assertions'] for g in groups),
            'worker_processes_observed':len({g['pid'] for g in groups}),
            'sympy_version':sp.__version__,'ai_agents_launched':0,'independent_reviews':0,
            'full_repository_ci':False,
            'scope':'Finite exact controls only; no certification of the all-source incidence proof or W16 closure.'}
    Path(__file__).with_name('checks.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))

if __name__=='__main__':
    main()
