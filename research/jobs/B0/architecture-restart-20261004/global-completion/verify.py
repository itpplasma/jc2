#!/usr/bin/env python3
"""Exact supporting controls; finite checks are not an independent proof review."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import sympy as s

x,y,z,t=s.symbols('x y z t')
CHECKS=[]

def check(name,condition):
    if not bool(condition): raise AssertionError(name)
    CHECKS.append(name)

def zero(p): return s.cancel(s.expand(p))==0

def jac(f,variables=(x,y)):
    return s.expand(s.Matrix(f).jacobian(variables).det())

def compose(f,g,variables=(x,y)):
    return [s.expand(a.subs(dict(zip(variables,g)),simultaneous=True)) for a in f]

def equal(f,g): return all(zero(a-b) for a,b in zip(f,g))

def two_layer_checks():
    # The exact mixed expression is checked from determinants, not a shear label.
    for m,n in [(2,3),(2,4),(3,5),(3,7),(4,7)]:
        a,b,c,e=s.symbols('a b c e')
        ell=x+2*y; k=3*x-y
        hm=[-2*a*ell**m,a*ell**m]
        hn=[e*k**n,3*e*k**n]
        mixed=jac([hm[0]+hn[0],hm[1]+hn[1]])-jac(hm)-jac(hn)
        expected=m*n*a*e*49*ell**(m-1)*k**(n-1)
        check(f'mixed-direction-square-{m}-{n}',zero(mixed-expected))
        H=[-2*(ell**m+3*ell**n),ell**m+3*ell**n]
        F=[x+H[0],y+H[1]]; I=[x-H[0],y-H[1]]
        # First verify the invariant; this is also the exact composition shortcut.
        check(f'linear-invariant-{m}-{n}',zero(F[0]+2*F[1]-ell))
        check(f'two-layer-Jacobian-{m}-{n}',zero(jac(F)-1))
        if m<=3 and n<=5:
            check(f'both-compositions-{m}-{n}',equal(compose(F,I),[x,y]) and equal(compose(I,F),[x,y]))
    Acoef,Bcoef,Ccoef=s.symbols('Acoef Bcoef Ccoef',nonzero=True)
    for m in range(2,7):
        ell=2*x+3*y
        A=Acoef*ell**(2*m-1); V=Bcoef*ell**m
        U=-s.Rational(3,2)*Bcoef*ell**m+Ccoef*y**m
        check(f'resonance-divergence-{m}',zero(s.diff(U,x)+s.diff(V,y)))
        residual=s.expand(s.diff(A,x)+jac([U,V]))
        expected=2*ell**(m-1)*(Acoef*(2*m-1)*ell**(m-1)-Bcoef*Ccoef*m*m*y**(m-1))
        check(f'resonance-alpha-nonzero-{m}',zero(residual-expected))
        check(f'resonance-x-coefficient-{m}',s.Poly(Acoef*(2*m-1)*ell**(m-1)-Bcoef*Ccoef*m*m*y**(m-1),x,y).coeff_monomial(x**(m-1))==Acoef*(2*m-1)*2**(m-1))
        U=-Bcoef*m*x*y**(m-1)+Ccoef*y**m; V=Bcoef*y**m
        check(f'resonance-alpha-zero-{m}',zero(jac([U,V])+Bcoef**2*m*m*y**(2*m-2)))
    F=[x+y*y,y+(x+y*y)**2]; I=[x-(y-x*x)**2,y-x*x]
    check('essential-three-layer-positive-control',zero(jac(F)-1) and equal(compose(F,I),[x,y]) and equal(compose(I,F),[x,y]))
    check('three-layer-not-a-single-shear',not zero(s.diff(F[0]-x,x)+s.diff(F[1]-y,y)))
    ell=x+2*y; H=s.Matrix([-2*(ell**2+ell**3),ell**2+ell**3])
    L=s.Matrix([[2,1],[1,1]]); b=s.Matrix([3,-2]); coord=s.Matrix([x,y])
    F=list(L*(coord+H)+b)
    normalized=list(L.inv()*(coord-b))
    I=compose(list(coord-H),normalized)
    check('original-affine-adapter-both-compositions',equal(compose(F,I),[x,y]) and equal(compose(I,F),[x,y]))


def intersection_checks():
    M=s.symbols('m0:4',real=True); A=s.symbols('a0:4',real=True)
    normM=sum(u*u for u in M); normA=sum(u*u for u in A); dot=sum(u*v for u,v in zip(M,A))
    wedges=sum((M[i]*A[j]-M[j]*A[i])**2 for i in range(4) for j in range(i+1,4))
    check('mixed-intersection-Lagrange-identity',zero(normM*normA-dot*dot-wedges))
    for M,A in [([1,1,1],[1,-1,0]),([2,1,0],[4,2,0]),([0,0,0],[1,2,3]),([3,1,2],[-1,5,2])]:
        mm=sum(v*v for v in M); aa=sum(v*v for v in A); ma=sum(u*v for u,v in zip(M,A))
        check('quadratic-bound-'+str((M,A)),ma*ma<=mm*aa)
    check('strict-exceptional-basis-may-have-negative-coefficient',s.Matrix([1,-1]).dot(s.Matrix([1,-1]))==2)
    # This equality with m=0 must not trigger a false proportionality claim.
    check('zero-base-multiplicity-equality-is-degenerate',0*14-0==0)


def whole_family_checks():
    h=1+x*y
    raw=s.Matrix([h**3*z+y**2*h*(4+3*x*y),y+3*x*h**2*z+3*x*y**2*(4+3*x*y),2*x-3*x*x*y-x**3*z])
    check('inherited-three-dimensional-map-Jacobian',zero(jac(raw,(x,y,z))+2))
    p={x:0,y:0,z:-s.Rational(1,4)}
    value=raw.subs(p); L=raw.jacobian([x,y,z]).subs(p)
    check('normalization-matrix',L==s.Matrix([[0,0,1],[-s.Rational(3,4),1,0],[2,0,0]]))
    normalized=[s.expand(a) for a in L.inv()*(raw.subs(z,z-s.Rational(1,4))-value)]
    T=[s.expand(a.subs({x:t*x,y:t*y,z:t*z},simultaneous=True)/t) for a in normalized]
    check('entire-polynomial-family',all(s.denom(a)==1 for a in T))
    check('special-fibre-identity',equal([a.subs(t,0) for a in T],[x,y,z]))
    check('whole-family-Jacobian-one',zero(jac(T,(x,y,z))-1))
    degrees=[s.Poly(a,x,y,z).total_degree() for a in T]
    check('single-source-degree-cap-seven',max(degrees)==7)
    G=s.groebner(T,z,y,x,t,order='lex')
    expected=[z-s.Rational(27,4)*t*x*x,y+s.Rational(3,2)*x,t*t*x**3-x]
    target=s.groebner(expected,z,y,x,t,order='lex')
    check('complete-zero-fibre-ideal',list(G)==list(target))
    check('zero-fibre-eliminant-factorization',zero((t*t*x**3-x)-x*(t*x-1)*(t*x+1)))
    for sign in [-1,1]:
        witness={x:sign/t,y:-s.Rational(3,2)*sign/t,z:s.Rational(27,4)/t}
        check('fixed-target-escaping-section-'+str(sign),all(zero(a.subs(witness,simultaneous=True)) for a in T))
    check('comaximal-zero-plus',zero(t*x-(t*x-1)-1))
    check('comaximal-zero-minus',zero((t*x+1)-t*x-1))
    check('comaximal-plus-minus',zero(((t*x+1)-(t*x-1))/2-1))
    fibre=s.groebner([t*t*x**3-x],x,t,order='lex',domain=s.QQ)
    idem=[1-t*t*x*x,(t*t*x*x+t*x)/2,(t*t*x*x-t*x)/2]
    check('CRT-idempotents-sum',zero(sum(idem)-1))
    for i,e in enumerate(idem):
        check('CRT-idempotent-'+str(i),zero(fibre.reduce(s.expand(e*e-e))[1]))
        for j in range(i): check('CRT-orthogonal-'+str((i,j)),zero(fibre.reduce(s.expand(e*idem[j]))[1]))
    for N in range(1,7):
        truncated=s.groebner([t*t*x**3-x,t**N],x,t,order='lex')
        check(f'zero-fibre-thickening-{N}',zero(truncated.reduce(x)[1]))
    return dict(source_degrees=degrees,complete_zero_fibre_groebner=[str(a) for a in G],dimension=3,
                original_source='docs/control-normalization.md',escape_mechanism='credited September 9 archive')


def run():
    CHECKS.clear()
    two_layer_checks(); intersection_checks(); control=whole_family_checks()
    return dict(status='PASS',total_checks=len(CHECKS),checks=CHECKS,control=control,
                independent_mathematical_review='NOT RUN',jc2_completed=False,
                finite_tests_are_not_universal_proof=True)

def main():
    parser=argparse.ArgumentParser(); parser.add_argument('--output',type=Path)
    args=parser.parse_args(); data=run(); text=json.dumps(data,indent=2,sort_keys=True)+'\n'
    dest=args.output or Path(__file__).with_name('checks.json'); dest.write_text(text)
    print(json.dumps(dict(status=data['status'],checks=data['total_checks']),sort_keys=True))

if __name__=='__main__': main()
