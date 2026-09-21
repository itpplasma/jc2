#!/usr/bin/env python3
"""Exact controls for the affine exact-volume open-plane family."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import platform
import sympy as s

a,b,z,t,v=s.symbols('a b z t v')
count=0

def check(ok:bool)->None:
    global count
    if not ok:
        raise AssertionError('exact open-saturation control failed')
    count+=1

def eq(expr:s.Expr)->None:
    check(s.cancel(expr)==0)

def main()->None:
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--output',type=Path,required=True)
    args=ap.parse_args()
    for n in (2,3,5):
        for roots in ((0,1),(2,-1,3),(0,s.I,1-s.I)):
            c0=roots[0]
            p=s.prod(z-c for c in roots)
            q=s.cancel(p/(z-c0))
            zz=c0+a**n*t
            bb=t*q.subs(z,zz)
            eq(a**n*bb-p.subs(z,zz))
            eq((zz-c0)/a**n-t)
            eq(bb/q.subs(z,zz)-t)
            check(s.gcd(p,s.diff(p,z))==1)
            # Pullback of omega and its global primitive to the source plane.
            eq(s.diff(zz,t)/a**n-1)
            alpha_a=s.cancel(a**(1-n)*s.diff(zz,a)/(1-n))
            alpha_t=s.cancel(a**(1-n)*s.diff(zz,t)/(1-n))
            eq(s.diff(alpha_t,a)-s.diff(alpha_a,t)-1)
            for ci in roots:
                check(s.diff(p,z).subs(z,ci)!=0)
                # Literal local chart near L_i: z=ci+a^n*v.
                zc=ci+a**n*v
                bc=s.cancel(p.subs(z,zc)/a**n)
                check(s.denom(bc)==1)
                eq(bc.subs(a,0)-s.diff(p,z).subs(z,ci)*v)
                Aa=s.cancel(a**(1-n)*s.diff(zc,a)/(1-n))
                Av=s.cancel(a**(1-n)*s.diff(zc,v)/(1-n))
                check(s.denom(Aa).free_symbols==set() and s.denom(Av).free_symbols==set())
                eq(s.diff(Av,a)-s.diff(Aa,v)-1)
                tc=(zc-c0)/a**n
                ea=s.cancel(a**n*s.diff(tc,a)/n)
                ev=s.cancel(a**n*s.diff(tc,v)/n)
                eq(s.diff(ev,a)-s.diff(ea,v)-a**(n-1))
                res=s.residue(ea,a,0)
                eq(res+ci-c0)
                if ci!=c0:
                    check(res!=0)
    # n=1 retains a nonzero unweighted residue at the other root.
    eta_a=-(1+a*v)/a
    check(s.residue(eta_a,a,0)==-1)
    data={'status':'PASS_AUTHOR_EXACT_CHECKS','python':platform.python_version(),
          'sympy':s.__version__,'assertions':count,
          'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
          'scope':'Exact samples of source charts, smoothness, volume, global primitive and weighted residue. No Keller map on the enlarged surface is constructed.',
          'independent_review':'NOT_PERFORMED'}
    args.output.write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps(data,indent=2))

if __name__=='__main__':main()
