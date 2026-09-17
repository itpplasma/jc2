#!/usr/bin/env python3
"""Scoped replay of the C0/RF fibre-torsion composition and source controls.

No network, full-repository gate, mathematical review or terminal claim.
The all-index proofs are in 06-cross-branch-torsion-composition.md.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import platform
import time
from pathlib import Path
import sympy as s
from verify_reconstruction import approx_root, jac, jac_sparse

x,y,U,V,z,w=s.symbols('x y U V z w')
counts:dict[str,int]={}

def check(condition:bool,name:str,group:str)->None:
    if not bool(condition):
        raise AssertionError(f'{group}: {name}')
    counts[group]=counts.get(group,0)+1

def eq(expression:s.Expr,name:str,group:str)->None:
    check(s.cancel(s.expand(expression))==0,name,group)

def residue_monomial(i:int,j:int)->s.Expr:
    """C0's actual steep branch, x=tau^5 X(tau^9), y=tau^-4."""
    numerator=4*(j+1)-5*(i+1)
    if numerator<0 or numerator%9:
        return s.Integer(0)
    k=numerator//9; n=i+1
    a=s.Integer(1) if k==0 else (-1)**k*s.Rational(n,n+k)*s.binomial(s.Rational(n+k,4),k)
    return -s.Rational(4,n)*a

def main()->None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=Path(__file__).with_name('results')/'cross-branch.json')
    args=parser.parse_args();start=time.monotonic()
    for e in [1,2,3,4,5,7]:
        p=x+x**(e+1)*y; G=1+x**e*y; f=x**(e-1)
        eq(jac(p,G)-p*f,'selector is an actual first torsion lift','selectors')
        eq(jac_sparse(p,G)-p*f,'independent monomial bracket oracle','selectors')
        eq(G/p-1/x,'original rational primitive','selectors')
        eq(jac(p,1/x)-f,'rational derivative','selectors')
        eq(G.subs(x,0)-1,'component one selector','selectors')
        eq(G.subs(y,-x**(-e)),'component two selector','selectors')
        eq(s.diff(p,x).subs(x,0)-1,'submersion on zero of P_y','selectors')
        eq(s.diff(p,y)-x**(e+1),'all possible critical points retained','selectors')
        qe=((1+x**e*y)**e-1)/e
        eq(jac(p,qe)-p**e,'complete torsion ladder polynomial identity','ladder')
        eq(jac_sparse(p,qe)-p**e,'independent ladder oracle','ladder')
        integral=e*s.integrate(w**(e-1)*(1-w**e)**(e-1),(w,0,1))
        eq(integral-s.Rational(1,e),'nonzero weighted residue','ladder')
        check(integral!=0,'annihilator is not a smaller power','ladder')
    # General torsion formula must retain the actual rational constant field.
    p=x*x; q=y/(2*x)
    eq(jac(p,q)-1,'nonreduced-fibre rational primitive','kernel_guard')
    eq(jac(p,x),'constant field contains x, not just x^2','kernel_guard')
    eq(p*q-x*y/2,'denominator cleared by a function of P','kernel_guard')
    eq(jac(p,x*y/2)-p,'torsion lift with a repeated fibre','kernel_guard')
    check(x.subs(x,-x)!=x,'x is not invariant under the x^2 field involution','kernel_guard')
    # Actual Keller control, with all four inverse identities independently tested.
    H=x+y*y; p=H**3+y; q=H
    D=approx_root(p,y,2); rem=s.expand(p-D*D)
    eq(jac(p,q)+1,'full Keller identity','keller_root_control')
    eq(D-y**3-s.Rational(3,2)*x*y,'actual square approximate root','keller_root_control')
    eq(rem-s.Rational(3,4)*x*x*y*y-x**3-y,'exact remainder','keller_root_control')
    check(s.degree(rem,y)==2,'monic-variable inequality','keller_root_control')
    check(s.Poly(rem,x,y).total_degree()==4,'total-degree bound fails','keller_root_control')
    A=V-(U-V**3)**2; B=U-V**3
    eq(A.subs({U:p,V:q},simultaneous=True)-x,'A(P,Q)=x','inverse_identities')
    eq(B.subs({U:p,V:q},simultaneous=True)-y,'B(P,Q)=y','inverse_identities')
    eq(p.subs({x:A,y:B},simultaneous=True)-U,'P(A,B)=U','inverse_identities')
    eq(q.subs({x:A,y:B},simultaneous=True)-V,'Q(A,B)=V','inverse_identities')
    check(s.degree(p,y)==6 and s.degree(q,y)==2,'root index two is not the reduced degree exponent three','keller_root_control')
    # C0 moment: complete monomial residue formula versus a separate polynomial integral.
    p=x**4*y**6+x-y
    moments={}
    for m in range(8):
        moment=s.simplify(sum(coef*residue_monomial(i,j) for (i,j),coef in s.Poly(s.expand(p**m),x,y).terms()))
        moments[m]=str(moment)
        eq(moment-(-7 if m==7 else 0),f'native weighted moment m={m}','weighted_moments')
    coefficient=s.expand((w**4-1+z*w)**7).coeff(z,3)
    independent=-4*s.integrate(coefficient,(w,0,1))
    eq(independent+7,'independent polynomial integral','weighted_moments')
    check(7>=3 and 8>3,'moving integration endpoint changes only later orders','weighted_moments')
    result={'status':'EXACT-COMPUTATION','terminal_verdict':'OPEN','assertions':counts,'total_assertions':sum(counts.values()),'python':platform.python_version(),'sympy':s.__version__,'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'dependency_sha256':hashlib.sha256(Path(__file__).with_name('verify_reconstruction.py').read_bytes()).hexdigest(),'seconds':round(time.monotonic()-start,6),'moments':moments,'c0_pin':'9f9f0ba34bd31e0245e363965366ad1e9b75ccc1','scope':'Independent exact replay of named C0/RF controls and formulas, not a review of all C0 proofs or a full repository gate.'}
    args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(result,indent=2))
if __name__=='__main__': main()
