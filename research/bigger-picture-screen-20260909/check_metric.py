#!/usr/bin/env python3
"""Exact metric controls for PCY2; no completeness theorem is being verified."""
from __future__ import annotations
import hashlib
import json
from collections import Counter
from pathlib import Path
import sympy as s


def main() -> None:
    counts: Counter[str] = Counter()
    z,w,Z,W,t = s.symbols('z w Z W t')
    def conj(p): return p.subs({z:Z,w:W,Z:z,W:w},simultaneous=True)
    def zero(p, group):
        p=s.simplify(s.expand(p))
        if p!=0: raise AssertionError((group,p))
        counts[group]+=1
    def nz(p,group):
        if s.simplify(p)==0: raise AssertionError(group)
        counts[group]+=1
    def mz(M,group):
        for e in M: zero(e,group)
    def levi(phi):
        return s.Matrix(2,2,lambda i,j:s.diff(phi,(z,w)[i],(Z,W)[j]))
    def kahler(g):
        return [s.diff(g[1,j],z)-s.diff(g[0,j],w) for j in range(2)]

    B=s.Matrix([[z**2,1],[z**4-1,z**2]])
    zero(B.det()-1,'nonkahler_unit_frame')
    G=B.T*B.applyfunc(conj)
    zero(G.det()-1,'nonkahler_unit_metric')
    zero(G[1,1]-(1+z**2*Z**2),'nonkahler_entry')
    zero(kahler(G)[1]-2*z*Z**2,'nonkahler_torsion_identity')
    nz(kahler(G)[1],'nonkahler_torsion_nonzero')
    velocity=s.Matrix([1,s.diff(-t**3/3-1/t,t)])
    mz(B.subs(z,t)*velocity-s.Matrix([t**-2,0]),'finite_length_polynomial_path')
    zero(s.integrate(t**-2,(t,1,s.oo))-1,'finite_length_polynomial_integral')

    E=s.Matrix([s.exp(z),w*s.exp(-z)])
    J=E.jacobian([z,w])
    zero(J.det()-1,'exponential_jacobian')
    phi=s.exp(z+Z)+w*W*s.exp(-z-Z)
    g=levi(phi)
    mz(g-J.T*J.applyfunc(conj),'exponential_gram')
    zero(g.det()-1,'exponential_metric_determinant')
    for p in kahler(g): zero(p,'exponential_kahler')
    mz(J.subs({z:-t,w:0})*s.Matrix([-1,0])-s.Matrix([-s.exp(-t),0]),
       'finite_length_exponential_path')
    zero(s.integrate(s.exp(-t),(t,0,s.oo))-1,'finite_length_exponential_integral')
    mz(E.subs(z,z+2*s.pi*s.I)-E,'exponential_periodicity')

    for m in (2,3,5):
        F=s.Matrix([z,w+z**m]); J=F.jacobian([z,w])
        phi=z*Z+(w+z**m)*(W+Z**m)
        g=levi(phi)
        mz(g-J.T*J.applyfunc(conj),'shear_levi_gram')
        zero(J.det()-1,'shear_jacobian')
        zero(g.det()-1,'shear_metric_determinant')
        for p in kahler(g): zero(p,'shear_kahler')
        v=s.Matrix([1,-m*t**(m-1)])
        mz(J.subs(z,t)*v-s.Matrix([1,0]),'shear_intrinsic_speed')
        zero((v.T*v)[0]-(1+m**2*t**(2*m-2)),'shear_euclidean_speed')
        inv={z:z,w:w-z**m}
        mz(F.subs(inv,simultaneous=True)-s.Matrix([z,w]),'shear_inverse')
    # Cauchy-Binet for a general 3-by-2 complex matrix, using independent
    # conjugate placeholders. Polynomial specialization then checks one
    # three-profile example; no universal factorization is assumed.
    aa=s.Matrix(3,2,s.symbols('a0:6')); bb=s.Matrix(3,2,s.symbols('b0:6'))
    minor_sum=sum(aa.extract([i,j],[0,1]).det()*bb.extract([i,j],[0,1]).det()
                  for i in range(3) for j in range(i+1,3))
    zero((aa.T*bb).det()-minor_sum,'holomorphic_cauchy_binet')
    F3=s.Matrix([z,w+z**3,z+2*(w+z**3)])
    J3=F3.jacobian([z,w]); g3=J3.T*J3.applyfunc(conj)
    zero(g3.det()-6,'finite_sos_constant_volume')
    for j in range(2):
        zero(J3[2,j]-J3[0,j]-2*J3[1,j],'finite_sos_fixed_plane')
    x,y=s.symbols('x y')
    realphi=x**2+(y+x**2)**2
    mz(s.hessian(realphi,[x,y]).subs({x:0,y:-1})-s.diag(-2,2),
       'real_convexity_falsifier')
    result={'status':'PASS','assertions':sum(counts.values()),'groups':dict(sorted(counts.items())),
       'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
       'sympy':s.__version__,
       'scope':'Exact metric controls only. PCY2 and JC2 remain open; no independent mathematical review.',
       'finite_escape_lengths':{'polynomial_non_kahler':'1','kahler_non_polynomial':'1'},
       'shear_degrees':[2,3,5]}
    print(json.dumps(result,sort_keys=True,indent=2))

if __name__=='__main__': main()
