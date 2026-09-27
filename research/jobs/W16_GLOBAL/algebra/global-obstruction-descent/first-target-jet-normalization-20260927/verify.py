#!/usr/bin/env python3
"""Exact controls for the first-target-jet normalization theorem.

These finite tests do not certify the all-source generic-value argument.
No AI agents or independent mathematical reviewers are launched.
"""
from __future__ import annotations

import json
import os
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sympy as sp

x, y, t, s, U, V, lam = sp.symbols('x y t s U V lam')


class Checks:
    def __init__(self, name: str):
        self.name, self.count = name, 0

    def equal(self, left, right=0):
        self.count += 1
        if sp.cancel(sp.expand(left - right)) != 0:
            raise AssertionError(f'{self.name}: identity {self.count} failed')

    def require(self, condition):
        self.count += 1
        if not condition:
            raise AssertionError(f'{self.name}: condition {self.count} failed')

    def result(self):
        return dict(name=self.name, assertions=self.count, pid=os.getpid(), status='PASS')


def jac(P, Q, z=x, w=y):
    return sp.expand(sp.diff(P, z)*sp.diff(Q, w)-sp.diff(P, w)*sp.diff(Q, z))


def jet_data(P, Q, slope):
    """Build polynomial jets after verifying the constant-J entrance.

    Monicity is checked. Generic pair-fibre regularity is an additional
    theorem hypothesis; this helper does not compute its exceptional set.
    """
    P, Q, slope = map(sp.sympify, (P, Q, slope))
    kap = jac(P, Q)
    if kap == 0 or kap.free_symbols:
        raise ValueError('A nonzero constant source Jacobian is required')
    coord = y+slope*x
    aa = sp.expand((slope*sp.diff(Q,y)-sp.diff(Q,x))/kap)
    bb = sp.expand((sp.diff(P,x)-slope*sp.diff(P,y))/kap)
    adapted = sp.Poly(P.subs({x:s, y:t-slope*s}, simultaneous=True), s)
    d = sp.Poly(P,x,y).total_degree()
    if adapted.degree()!=d or adapted.LC()==0 or adapted.LC().has(t):
        raise ValueError('This direction fails the constant-leading-coefficient entrance')
    return coord, aa, bb, kap, d, adapted.as_expr()


def derivations_and_coordinates():
    c = Checks('complete_source_derivations_and_coordinate_maps')
    controls = [(x+y**2,y), (x+(y+x**2)**2,y+x**2),
                (x+(y+x**2)**3,y+x**2), (x+(y+x**3)**2,y+x**3)]
    for P,Q in controls:
        for slope in (1,2):
            coord,aa,bb,kap,d,Pt = jet_data(P,Q,slope)
            dp=lambda f: sp.expand((sp.diff(Q,y)*sp.diff(f,x)-sp.diff(Q,x)*sp.diff(f,y))/kap)
            dq=lambda f: sp.expand((-sp.diff(P,y)*sp.diff(f,x)+sp.diff(P,x)*sp.diff(f,y))/kap)
            c.equal(dp(P),1); c.equal(dp(Q)); c.equal(dq(P)); c.equal(dq(Q),1)
            c.equal(dp(coord),aa); c.equal(dq(coord),bb)
            c.equal(dp(bb),dq(aa))
            sub={x:s,y:t-slope*s}
            Qt=sp.expand(Q.subs(sub,simultaneous=True))
            c.equal(jac(Pt,Qt,t,s),-kap)
            c.equal(aa.subs(sub,simultaneous=True),-sp.diff(Qt,s)/kap)
            c.equal(bb.subs(sub,simultaneous=True),sp.diff(Pt,s)/kap)
            c.equal(coord.subs(sub,simultaneous=True),t)
            c.equal((t-slope*s).subs({t:coord,s:x},simultaneous=True),y)
            c.require(sp.Poly(Pt,s).degree()==d)
    return c.result()


def finite_module_certificates():
    c = Checks('finite_free_module_and_reconstruction_controls')
    for m,n in ((2,2),(2,3),(3,2)):
        slope=sp.Integer(2)
        q=t-slope*s+s**m
        p=s+q**n
        d=m*n
        modulus=sp.Poly(p-U,s,domain=sp.QQ[t,U])
        def reduce(f):
            return sp.rem(sp.Poly(f,s,domain=sp.QQ[t,U]),modulus).as_expr()
        powers=[sp.Integer(1)]
        for k in range(1,d+1): powers.append(reduce(powers[-1]*q))
        M=sp.Matrix([[sp.expand(powers[k]).coeff(s,j) for k in range(d)] for j in range(d)])
        determinant=sp.factor(M.det(method='domain-ge'))
        c.require(determinant in (sp.Integer(1),sp.Integer(-1)))
        c.equal(reduce(U-q**n),s)
        c.equal(reduce((q-t)**0),1)
        # Multiplication by q, computed independently from the power-column map.
        Cq=sp.Matrix([[sp.expand(reduce(s**k*q)).coeff(s,j) for k in range(d)] for j in range(d)])
        H=sp.factor(Cq.charpoly(V).as_expr())
        c.equal(reduce(H.subs(V,q)))
        c.equal(H,sp.resultant(p-U,V-q,s))
        # Source reconstruction uses complete outputs, not truncated jets.
        P0=x+(y+x**m)**n; Q0=y+x**m
        c.equal(P0-Q0**n,x)
        c.equal(Q0-(P0-Q0**n)**m,y)
        c.require(sp.Poly(p,s).LC()==1)
    return c.result()


def pair_separation_controls():
    c=Checks('pair_differential_and_critical_direction_controls')
    # Local symplectic correspondence, NOT an actual self-fibre of a plane Keller counterexample.
    r=x+y**2
    x2=r; y2=y+r**2
    c.equal(jac(x2,y2),1)
    w=sp.expand(x2-x)
    rho=-(y2-y)/w
    phi=sp.expand(y2+lam*x2-y-lam*x)
    c.equal(phi,w*(lam-rho))
    c.equal(sp.diff(phi,x),sp.diff(w,x)*(lam-rho)-w*sp.diff(rho,x))
    c.equal(sp.diff(phi,y),sp.diff(w,y)*(lam-rho)-w*sp.diff(rho,y))
    c.equal(sp.diff(rho,x),-2*r/y**2)
    c.equal(rho.subs(x,-y**2),0)
    c.equal(sp.diff(rho,y).subs(x,-y**2),0)
    # Bad direction lambda=0: distinct branches have equal value AND first jets.
    bad={x:-1,y:1,lam:0}
    c.equal(phi.subs(bad)); c.equal(sp.diff(phi,x).subs(bad)); c.equal(sp.diff(phi,y).subs(bad))
    c.require((x2.subs(bad),y2.subs(bad)) != (-1,1))
    # Good level lambda=-1, at a full exact pair: nonzero derivative jump.
    good={x:0,y:1,lam:-1}
    c.equal(phi.subs(good)); c.require(sp.diff(phi,x).subs(good)!=0)
    # A constant-slope component must be excluded as a value, not called a smooth curve.
    rho_constant=-(y-y)/y**2
    c.equal(rho_constant,0)
    c.equal(lam*y**2,y+lam*(x+y**2)-(y+lam*x))
    # For general two graph branches, the target-jet differences are exactly d(phi).
    f1=y+lam*x; f2=y2+lam*x2
    c.equal(sp.diff(f2,x)-sp.diff(f1,x),sp.diff(phi,x))
    c.equal(sp.diff(f2,y)-sp.diff(f1,y),sp.diff(phi,y))
    return c.result()


def scope_controls():
    c=Checks('normalization_and_missing_hypothesis_controls')
    p=s**2; q=t+s**3-s
    c.equal(jac(p,q,t,s),-2*s)
    c.equal(sp.diff(p,s)/2,s)
    c.equal(p.subs(s,1),p.subs(s,-1)); c.equal(q.subs(s,1),q.subs(s,-1))
    c.require(sp.Integer(1)!=sp.Integer(-1))
    # Finite bijective cusp normalization does not give ring equality.
    c.equal((s**3)**2,(s**2)**3)
    c.equal(sp.diff(s**2,s).subs(s,0)); c.equal(sp.diff(s**3,s).subs(s,0))
    c.require(all(k!=1 for k in (0,2,3,4,5,6)))
    q2=t+s*(s**2-1)**2
    kap=jac(p,q2,t,s)
    aa=sp.cancel(sp.diff(q2,s)/kap); bb=sp.cancel(-sp.diff(p,s)/kap)
    c.equal(kap,-2*s)
    c.equal(q2.subs({s:1,t:0}),0); c.equal(q2.subs({s:-1,t:0}),0)
    c.equal(aa.subs(s,1),0); c.equal(aa.subs(s,-1),0)
    c.equal(bb,1)
    c.require(kap.subs(s,1)!=0 and kap.subs(s,-1)!=0)
    # The helper rejects nonconstant J and the nonmonic projection direction.
    for P,Q,slope in ((x**2,y+x**3-x,1),(x**3,y+x**5,1),(x+y**2,y,0)):
        try: jet_data(P,Q,slope)
        except ValueError: c.require(True)
        else: raise AssertionError('An invalid entrance was accepted')
    return c.result()


def main():
    started=time.monotonic()
    groups=[derivations_and_coordinates,finite_module_certificates,
            pair_separation_controls,scope_controls]
    with ProcessPoolExecutor(max_workers=4) as pool:
        results=list(pool.map(run_group,groups))
    report=dict(status='PASS',groups=results,
                assertions=sum(r['assertions'] for r in results),
                worker_processes_observed=len({r['pid'] for r in results}),
                elapsed_seconds=round(time.monotonic()-started,3),
                sympy_version=sp.__version__,ai_agents_launched=0,
                independent_mathematical_reviews=0,full_repository_ci=False,
                scope='Finite exact controls; the all-source proof is in result.md. No W16 closure.')
    Path(__file__).with_name('checks.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


def run_group(fn):
    return fn()


if __name__=='__main__':
    main()
