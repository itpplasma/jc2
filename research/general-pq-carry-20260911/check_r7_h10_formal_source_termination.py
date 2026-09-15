#!/usr/bin/env python3
"""Exact source/termination controls; no Groebner basis.
Predictions fixed in WORKING_PACKET.md before the probes:
1. The exact algebraic germs have J=T^(W-2), including (2,7),(3,7).
2. The inverse coefficients have the displayed infinite binomial pattern.
3. Every finite truncation first fails in row W-2-d(K+1), with D_K != 0.
4. The literal calibration polynomials, not merely reconstructed substitutes,
   satisfy the same identities. Full H10 system (18) is NOT decided here.
"""
from __future__ import annotations
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import re
import signal
import time
import sympy as sp

NOTE=Path(__file__).with_name('r7-h10-formal-source-termination-gpt-6-astra-pro-20260915.md')
START=time.monotonic()
TESTS=[]
X,h,u,T,x,y=sp.symbols('X h u T x y')

def check(label, condition):
    if not bool(condition):
        TESTS.append({'label':label,'status':'FAIL'})
        raise AssertionError(label)
    TESTS.append({'label':label,'status':'PASS'})
    print('PASS',label)

def zero(label, expr):
    check(label, sp.cancel(expr)==0)

def jac(f,g,a,b):
    return sp.diff(f,a)*sp.diff(g,b)-sp.diff(f,b)*sp.diff(g,a)

def conv(a,b,cap):
    out=[Fraction(0) for _ in range(cap+1)]
    for i,c in enumerate(a):
        if not c: continue
        for j,d in enumerate(b[:max(0,cap-i+1)]):
            if d: out[i+j]+=c*d
    return out

def power(a,n,cap):
    out=[Fraction(1)]+[Fraction(0)]*cap
    for _ in range(n):out=conv(out,a,cap)
    return out

def inverse_recursion(a,d,cap):
    # Independent order-by-order solution of h+a*h^(d+1)=s.
    out=[Fraction(0)]*(cap+1)
    for j in range(1,cap+1):
        out[j]=(Fraction(1) if j==1 else Fraction(0))-a*power(out,d+1,j)[j]
    return out

def calibrations(text):
    for m,n,eq in [(2,7,7),(3,7,8)]:
        d=(n-1)//m;B=sp.binomial(sp.Rational(n,m),d)
        expected=sum(sp.binomial(sp.Rational(n,m),k)*h**k*X**(n-m*k) for k in range(d+1))+X
        match=re.search(r'^    g=(.+?)\.\s*\('+str(eq)+r'\)',text,re.M)
        if not match:raise ValueError('literal calibration missing: '+str(eq))
        literal=sp.sympify(match.group(1).replace('^','**'),locals={'X':X,'h':h})
        zero(f'literal G calibration {m,n}',literal-expected)
        zero(f'literal source calibration {m,n}',jac(X**m+h,literal,X,h)+1+B*h**d)
        suffix='A' if m==2 else 'B'
        for name,value in [('B_'+suffix,B),('a_'+suffix,B/(d+1))]:
            mm=re.search(r'\b'+name+r'=([^,\n]+)',text)
            if not mm:raise ValueError(name)
            zero('literal '+name,sp.sympify(mm.group(1))-value)

def main(report):
    text=NOTE.read_text(encoding='utf-8')
    calibrations(text)
    for m in range(2,6):
        for d in range(1,5):
            n=d*m+1;q=sp.Rational(n,m);B=sp.binomial(q,d)
            f=X**m+h
            g=sum(sp.binomial(q,k)*h**k*X**(n-m*k) for k in range(d+1))+X
            zero(f'complete polynomial seed J {m,n}',jac(f,g,X,h)+1+B*h**d)
            af=Fraction(int(B.p),int(B.q))/(d+1)
            cap=5*d+1
            coeff=inverse_recursion(af,d,cap)
            closed=[Fraction(0)]*(cap+1)
            for j in range(6):
                exponent=d*j+1
                if exponent<=cap:
                    closed[exponent]=Fraction((-1)**j*int(sp.binomial((d+1)*j,j)),exponent)*af**j
            check(f'independent inverse coefficients {m,n}',coeff==closed)
            check(f'six nonzero tail coefficients {m,n}',all(coeff[d*j+1] for j in range(6)))
            for K in range(4):
                last=d*K+1
                trunc=coeff[:last+1]
                maxdeg=(d+1)*last-1
                derivative=[(j+1)*trunc[j+1] for j in range(last)]
                p=power(trunc,d,maxdeg)
                bp=[Fraction(int(B.p),int(B.q))*v for v in p];bp[0]+=1
                residual=conv(bp,derivative,maxdeg);residual[0]-=1
                first=next(i for i,c in enumerate(residual) if c)
                predicted=d*(K+1)
                D=Fraction((-1)**K*int(sp.binomial((d+1)*(K+1),K+1)))*af**(K+1)
                check(f'first retained negative defect {m,n,K}',first==predicted and residual[first]==D and D!=0)
            if (m,n) in [(2,3),(2,7),(3,7),(4,9)]:
                for W in range(1,5):
                    ft=f.subs(X,u*T**W);gt=g.subs(X,u*T**W)
                    ht=-1/(T**2*(1+B*h**d))
                    dtf=sp.diff(ft,T)+sp.diff(ft,h)*ht
                    dtg=sp.diff(gt,T)+sp.diff(gt,h)*ht
                    source=sp.diff(ft,u)*dtg-dtf*sp.diff(gt,u)
                    zero(f'implicit full Laurent source {m,n,W}',source-T**(W-2))
                    zero(f'composition gauge source {m,n,W}',
                         sp.diff(ft,u)*(dtg+2*ft*dtf)-dtf*(sp.diff(gt,u)+2*ft*sp.diff(ft,u))-source)
    # Ordinary hostile controls, computed independently in plane coordinates.
    P=x+y**3;Q=y+P**2
    zero('triangular automorphism retained',jac(P,Q,x,y)-1)
    C=x*x*y*(y+1)**3;D=x*y*(y+1)
    zero('Abhyankar is a variable-source control',jac(C,D,x,y)-C)
    zero('zero-source composition retained',jac(P**2,P**7,x,y))
    # A wrong calibration coefficient must fail, rather than be reconstructed away.
    g=X**7+sp.Rational(7,2)*h*X**5+sp.Rational(35,8)*h*h*X**3+sp.Rational(35,16)*h**3*X+2*X
    check('mutated added-X coefficient rejected',sp.expand(jac(X**2+h,g,X,h)+1+sp.Rational(35,16)*h**3)!=0)
    result={'status':'PASS','checks':len(TESTS),'seconds':round(time.monotonic()-START,6),
            'terminal_full_H10':'OPEN','new_results':'AUTHOR PROOF; no independent review',
            'full_calibrations':{'2,5':'existing reviewed exclusion, not recomputed here','2,7':'OPEN','3,7':'OPEN'},
            'note_sha256':hashlib.sha256(NOTE.read_bytes()).hexdigest(),
            'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'tests':TESTS}
    report.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(f"SUMMARY PASS: {len(TESTS)} checks in {result['seconds']} seconds")

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--report',type=Path,default=Path(__file__).with_suffix('.json'))
    args=parser.parse_args()
    if hasattr(signal,'SIGALRM'):
        def timeout_handler(*_):raise TimeoutError('45-second cap')
        signal.signal(signal.SIGALRM,timeout_handler);signal.alarm(45)
    main(args.report)
