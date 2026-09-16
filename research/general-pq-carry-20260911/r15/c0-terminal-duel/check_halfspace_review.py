#!/usr/bin/env python3
"""Independent exact identities for X1 W/R; symbolic proof remains separate."""
import hashlib,json,platform
from pathlib import Path
import sympy as s
q,w,r,a,b,c=s.symbols('q w r a b c'); T=w*(w-1)
checks=[]
def check(name,e):
    if s.cancel(s.expand(e))!=0: raise AssertionError((name,e))
    checks.append(name)
for n in [2,3,4,6]:
    # Laurent q,w implementation: quotient relation is substituted independently.
    def bracket(F,G): return q**n*(s.diff(F,q)*s.diff(G,w)-s.diff(F,w)*s.diff(G,q))
    for k in range(-6,7):
        for ell in [-4,-1,0,1,3]:
            H=T**max(0,(-k+n-1)//n)*(1+w)
            K=T**max(0,(-ell+n-1)//n)*(2+w*w)
            check(f'W1/n={n}/k={k}/ell={ell}',bracket(q**k*H,q**ell*K)-q**(k+ell+n-1)*(k*H*s.diff(K,w)-ell*s.diff(H,w)*K))
    for h in [s.Integer(0),s.Integer(2),q,q*q+q+1]:
        wp=w+q**n*h; rp=T/q**n+(2*w-1)*h+q**n*h*h
        check(f'shear relation/n={n}/h={h}',q**n*rp-wp*(wp-1))
        check(f'shear q,w/n={n}/h={h}',bracket(q,wp)-q**n)
        check(f'shear q,r/n={n}/h={h}',bracket(q,rp)-(2*wp-1))
        check(f'shear w,r/n={n}/h={h}',bracket(wp,rp)-n*rp*q**(n-1))
        check(f'shear inverse r/n={n}/h={h}',rp-(2*wp-1)*h+q**n*h*h-T/q**n)
    # R uses constant a!=0; do not allow division by a(q).
    h=b/(2*a); f=c+b/2-q**n*b*b/(4*a)
    check(f'R conjugation/n={n}',a*(r+(2*w-1)*h+q**n*h*h)+f-(a*r+b*w+c))
    for f in [q,q*q+q,q**4-3*q+7]:
        F=a*T/q**n+f
        fq=bracket(F,q).subs(w,s.Rational(1,2))
        fw=bracket(F,w).subs(w,s.Rational(1,2))
        fr=bracket(F,T/q**n).subs(w,s.Rational(1,2))
        check(f'critical q/n={n}/f={f}',fq)
        check(f'critical w/n={n}/f={f}',4*q*fw-(4*q**(n+1)*s.diff(f,q)+a*n))
        check(f'critical r/n={n}/f={f}',fr)
print(json.dumps({'status':'PASS','checks':len(checks),'scope':'finite exact identities supporting independent review of unbounded W/R; not all-pair exclusion','python':platform.python_version(),'sympy':s.__version__,'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'names':checks},indent=2))
