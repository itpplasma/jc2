#!/usr/bin/env python3
"""Exact pole-mass-three certificate, both m strata and theta signs.
Prediction frozen before the predecessor probe: each forced u1 at d=3..8
is a unit in Q[t]/(t^4-d/3), possibly except inadmissible t=-1 at d=3.
Actual result: all are units, without exception. A first checker incorrectly
compared an integer gcd of content 3 to 1; using its degree over Q fixes
that normalization bug. No mathematical identity changed. No Groebner.
"""
from fractions import Fraction as F
import argparse
import json
from pathlib import Path
import signal
import time
import sympy as s

T=s.symbols('t')
COUNT=0

def check(label,condition):
    global COUNT
    if not bool(condition): raise AssertionError('FAIL '+label)
    COUNT+=1
    print('PASS '+label,flush=True)

class Quartic:
    def __init__(self,d):
        self.D=F(d,3); self.zero=(F(0),)*4
        self.one=(F(1),F(0),F(0),F(0));self.t=(F(0),F(1),F(0),F(0))
    def scale(self,a,c):return tuple(x*F(c) for x in a)
    def add(self,*aa):return tuple(sum((a[j] for a in aa),F(0)) for j in range(4))
    def mul(self,a,b):
        c=[F(0)]*7
        for i in range(4):
            for j in range(4):c[i+j]+=a[i]*b[j]
        for k in range(6,3,-1):c[k-4]+=self.D*c[k]
        return tuple(c[:4])
    @staticmethod
    def expr(a):return sum(s.Rational(v.numerator,v.denominator)*T**i for i,v in enumerate(a))

def certificate(d):
    r=Quartic(d);add,mul,sc=r.add,r.mul,r.scale
    th=mul(r.t,r.t);rr=add(r.one,sc(th,-2));ir=sc(add(r.one,sc(th,2)),1/(1-4*r.D))
    check(f'd={d}: r inverse on full quartic algebra',mul(rr,ir)==r.one)
    alpha=add(r.one,r.t);pw=r.one;su=r.zero;tau=[]
    for n in range(d+1):
        su=add(su,sc(pw,n+1));tau.append(mul(th,su));pw=mul(pw,alpha)
    rs=[rr]+[sc(x,-2) for x in tau[1:]];inv=[ir]
    for n in range(1,d+1):inv.append(sc(mul(ir,add(*(mul(rs[j],inv[n-j]) for j in range(1,n+1)))),-1))
    vv=[add(*(mul(tau[j],tau[n-j]) for j in range(n+1))) for n in range(d+1)]
    gg=[r.zero]+[add(sc(add(*(sc(mul(rs[j],inv[n-j]),j) for j in range(1,n+1))),F(1,2)),sc(vv[n],-3)) for n in range(1,d+1)]
    uu=[r.one]
    for n in range(1,d+1):uu.append(sc(add(*(mul(gg[j],uu[n-j]) for j in range(1,n+1))),F(1,n)))
    hh=[r.one]
    for n in range(1,d+1):hh.append(sc(add(*(mul(vv[j],hh[n-j]) for j in range(1,n+1))),F(-6,n)))
    sq=[mul(ir,add(*(mul(rs[j],hh[n-j]) for j in range(n+1)))) for n in range(d+1)]
    oo=[r.one]
    for n in range(1,d+1):oo.append(sc(add(sq[n],sc(add(*(mul(oo[j],oo[n-j]) for j in range(1,n))),-1)),F(1,2)))
    check(f'd={d}: independent horizontal recurrence',oo==uu)
    u=r.expr(uu[d-1]);mod=3*T**4-d
    check(f'd={d}: etale quartic includes all complex roots',s.Poly(mod,T,domain=s.QQ).gcd(s.Poly(s.diff(mod,T),T,domain=s.QQ)).degree()==0)
    a,b,gcd=s.gcdex(u,mod,T)
    check(f'd={d}: gcd one',gcd==1)
    check(f'd={d}: expanded Bezout identity',s.expand(a*u+b*mod-1)==0)
    return dict(d=d,u1=str(u),modulus=str(mod),cofactor_u1=str(a),cofactor_modulus=str(b),rhs=1)

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--emit',type=Path);args=parser.parse_args()
    start=time.monotonic()
    if hasattr(signal,'SIGALRM'):
        def cap(*_):raise TimeoutError('55-second cap')
        signal.signal(signal.SIGALRM,cap);signal.alarm(55)
    y,q,A,Ap,m,b,T0=s.symbols('y q A Ap m b T0')
    B=m*q/4-b*y/6;E=6*(A-q*q/4+B)**2-4*y*A*Ap-6*B*B+b*y*q*q
    R=1-2*y*T0;K=q*q-2*m*q+4*b*y-4*A*R
    FF=Ap-6*y*T0*T0*A-b*(1+3*y*T0)+s.Rational(3,2)*m*q*T0
    check('original square identity with independent jets',s.expand(E+4*A*y*FF-(3*q*q/8+3*A*(R-2)/2)*K)==0)
    profile=T*T*y*y/((y-1-T)**2*(y-1))
    check('simple-A residue one',s.cancel(((y-1)*profile).subs(y,1)-1)==0)
    records=[certificate(d) for d in range(3,9)]
    check('R6 both-strata cutoff at most eight',6*1+3*1-1==8 and 5*1+2*1-2+1==6)
    check('degree-zero arbitrary b is not excluded',s.expand(E.subs({q:m,A:-m*m/4+b*y,Ap:b}))==0)
    for a in (s.Rational(1,12),s.Rational(-1,4)):
        check(f'homogeneous control a={a}',s.expand(E.subs({q:y**3,A:a*y**6,Ap:6*a*y**5,m:0,b:0}))==0)
    x,z=s.symbols('x z')
    jac=lambda p,q:s.expand(s.diff(p,x)*s.diff(q,z)-s.diff(p,z)*s.diff(q,x))
    C=x*x*z*(z+1)**3;D=x*z*(z+1)
    check('Abhyankar bracket; no scalar-transfer inference',jac(C,D)==s.expand(C))
    p=x+z*z
    check('triangular automorphism survives',jac(p,z+p**3)==1)
    check('Jacobian-zero composition survives',jac(p**2,p**3)==0)
    if args.emit:
        args.emit.parent.mkdir(parents=True,exist_ok=True)
        args.emit.write_text(json.dumps({'scope':'ell=3, all d by R6 cutoff; NOT unbounded ell','certificates':records},indent=2)+'\n')
    elapsed=time.monotonic()-start;check('under55',elapsed<55)
    if hasattr(signal,'SIGALRM'):signal.alarm(0)
    print(f'SUMMARY {COUNT} PASS, 0 FAIL; {elapsed:.3f} seconds')
    print('AUTHOR PROOF, unreviewed. Arbitrary mixed sector OPEN.')
if __name__=='__main__':main()
