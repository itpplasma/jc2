#!/usr/bin/env python3
"""Exact rational separated-component rigidity checks. No Groebner basis.
P5--P6 were recorded in WORKING_PACKET.md before these computations.
Prediction: every rational h and complete polynomial-in-X G with J=kappa!=0
has h affine and G=-(kappa/h')X+P(F). The finite coefficient bound used
below is proved from the full rows in Lemma 1, not posited as an ansatz.
The (2,7),(3,7) unit certificates are for THIS SEPARATED CLASS, not H10 (18).
"""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import signal
import time
import sympy as sp

NOTE=Path(__file__).with_name('r7-h10-rational-separated-rigidity-gpt-6-astra-pro-20260915.md')
START=time.monotonic();TESTS=[];CERTIFICATES=[]
X,s,h,kap=sp.symbols('X s h kappa')

def check(label,value):
    if not bool(value):
        TESTS.append({'label':label,'status':'FAIL'});raise AssertionError(label)
    TESTS.append({'label':label,'status':'PASS'});print('PASS',label)

def zero(label,expr):check(label,sp.cancel(expr)==0)

def jac(f,g,x,y):return sp.diff(f,x)*sp.diff(g,y)-sp.diff(f,y)*sp.diff(g,x)

def fixed_linear_system(m,N,hs,monic=False,free_source=False):
    indices=[(j,k) for j in range(N+1) for k in range((N-j)//m+1)]
    coefficients=sp.symbols('a0:'+str(len(indices)))
    G=sum(c*X**j*hs**k for c,(j,k) in zip(coefficients,indices))
    source=kap if free_source else sp.Integer(1)
    numerator=sp.fraction(sp.together(jac(X**m+hs,G,X,s)-source))[0]
    rows=sp.Poly(sp.expand(numerator),X,s).all_coeffs() if False else [c for _,c in sp.Poly(sp.expand(numerator),X,s).terms()]
    if monic:rows.append(coefficients[indices.index((N,0))]-1)
    variables=(*coefficients,kap) if free_source else coefficients
    A,b=sp.linear_eq_to_matrix(rows,variables)
    rank=A.rank();aug_rank=A.row_join(b).rank()
    return indices,variables,rows,A,b,rank,aug_rank

def unit_certificate(label,variables,rows,A,b):
    for v in A.T.nullspace():
        pairing=(v.T*b)[0]
        if pairing!=0:
            v=-v/pairing
            zero(label+' coefficient cancellation',(v.T*A*sp.Matrix(variables))[0])
            zero(label+' exact unit identity',sum(v[i]*rows[i] for i in range(len(rows)))-1)
            CERTIFICATES.append({'scope':label,'variables':[str(x) for x in variables],
                                 'rows':[str(r) for r in rows],
                                 'cofactors':{str(i):str(v[i]) for i in range(len(rows)) if v[i]!=0},
                                 'identity':'sum cofactors[i]*rows[i] = 1'})
            return
    raise AssertionError('no left-null unit certificate: '+label)

def main(report):
    H=sp.Function('H')(s)
    for m in range(2,6):
        N=7
        gj=[sp.Function('g'+str(j))(s) for j in range(N+1)]
        G=sum(gj[j]*X**j for j in range(N+1))
        J=sp.Poly(jac(X**m+H,G,X,s),X)
        for k in range(N+1):
            upper=gj[k+m] if k+m<=N else 0
            expected=m*sp.diff(gj[k],s)-(k+m)*sp.diff(H,s)*upper
            zero(f'full coefficient recurrence {m,N,k}',J.nth(k+m-1)-expected)
        zero(f'unomitted source row {m,N}',J.nth(0)+sp.diff(H,s)*gj[1])
    for m in [2,3]:
        N=7
        for label,hs,consistent in [('affine',2*s+3,True),('square',s*s,False),
                                     ('inverse',1/s,False),('two_poles',s+1/s,False),
                                     ('inverse_square',s**-2,False)]:
            ids,variables,rows,A,b,rank,aug_rank=fixed_linear_system(m,N,hs)
            check(f'full rational-bound matrix {m,N,label}',(rank==aug_rank)==consistent)
            check(f'full kernel dimension {m,N,label}',len(variables)-rank==N//m+1)
            if not consistent:unit_certificate(f'm={m}, N={N}, h={hs}, J=1',variables,rows,A,b)
        ids,variables,rows,A,b,rank,aug_rank=fixed_linear_system(m,N,s,monic=True,free_source=True)
        check(f'monic separated calibration {m,N} unit',aug_rank==rank+1)
        unit_certificate(f'SEPARATED calibration m={m}, n={N}, h=s, monic G, kappa free',variables,rows,A,b)
    for m in [2,3,4]:
        for shear in [sp.Integer(0),s+1/s]:
            Y=X+shear;F=Y**m+2*s+3
            G=-sp.Rational(1,2)*Y+F**3-2*F+7
            zero(f'affine mate and complete polynomial kernel {m,shear}',jac(F,G,X,s)-1)
    F=X**2+s**-2;G=X*s/(2*F)
    zero('sharp rational-in-X countercontrol',jac(F,G,X,s)-1)
    check('countercontrol really outside C(s)[X]',sp.degree(sp.fraction(sp.cancel(G))[1],X)>0)
    lam,eta=sp.symbols('lambda eta')
    for m,d in [(2,3),(3,2),(4,2)]:
        n=d*m+1;B=sp.binomial(sp.Rational(n,m),d)
        f=X**m+h
        g=sum(sp.binomial(sp.Rational(n,m),k)*h**k*X**(n-m*k) for k in range(d+1))+lam*X+f**2
        zero(f'arbitrary lambda and kernel {m,n}',jac(f,g,X,h)+lam+B*h**d)
        zero(f'zero-lambda stratum {m,n}',jac(f,g.subs(lam,0),X,h)+B*h**d)
        check(f'nonlinear antiderivative degree every lambda {m,n}',sp.degree(lam*h+B*h**(d+1)/(d+1)-s-eta,h)==d+1)
    x,y=sp.symbols('x y');C=x*x*y*(y+1)**3;D=x*y*(y+1)
    zero('Abhyankar variable source',jac(C,D,x,y)-C)
    zero('zero-source kernel',jac(X**2+s,(X**2+s)**3,X,s))
    for m in [2,3,5]:
        for lower in [-1,-2,-4]:
            funcs={j:sp.Function('l'+str(j).replace('-','n'))(s) for j in range(lower,8)}
            G=sum(funcs[j]*X**j for j in funcs)
            J=sp.expand(jac(X**m+H,G,X,s))
            least=J.coeff(X,lower-1)
            zero(f'full negative-block leading row {m,lower}',least+sp.diff(H,s)*lower*funcs[lower])
            check(f'negative-block scalar multiplier nonzero {m,lower}',lower!=0)
    for m,n in [(2,5),(2,7),(3,7),(4,11)]:
        arbitrary_kernel=X**n+2*X**-3+7
        F=X**m+3
        G=kap*s*X**(1-m)/m+arbitrary_kernel
        zero(f'constant-h full Laurent source control {m,n}',jac(F,G,X,s)-kap)
        check(f'constant-h control exact upper degrees {m,n}',
              sp.degree(F,X)==m and sp.degree(sp.expand(G*X**(m+3)),X)-(m+3)==n)
        zero(f'constant-h particular negative source {m,n}',jac(F,kap*s*X**(1-m)/m,X,s)-kap)
    result={'status':'PASS','checks':len(TESTS),'seconds':round(time.monotonic()-START,6),
            'new_result':'AUTHOR PROOF of rational polynomial and complete finite-Laurent separated classification',
            'terminal_full_H10':'OPEN; no reduction of system (18) to this class proved',
            'note_sha256':hashlib.sha256(NOTE.read_bytes()).hexdigest(),
            'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'tests':TESTS,'exact_linear_nullstellensatz_certificates':CERTIFICATES}
    report.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(f"SUMMARY PASS: {len(TESTS)} checks; {len(CERTIFICATES)} exact unit certificates; {result['seconds']} seconds")

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--report',type=Path,default=Path(__file__).with_suffix('.json'))
    args=p.parse_args()
    if hasattr(signal,'SIGALRM'):
        def cap(*_):raise TimeoutError('45-second cap')
        signal.signal(signal.SIGALRM,cap);signal.alarm(45)
    main(args.report)
