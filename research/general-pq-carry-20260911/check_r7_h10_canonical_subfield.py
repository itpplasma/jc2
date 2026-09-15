#!/usr/bin/env python3
"""Exact canonical-subfield/polar-trace checks; no Groebner basis.
Predictions P2--P4 were frozen in WORKING_PACKET.md before the probes.
The full proofs of rational intersection, all strata, and all indices are
in the note. This script checks from definitions: source primitives and
Poisson generators; reduced field equations and the q=1 fiber; monomial
pole cancellation; the full support maximum; exact field traces using
Newton sums, not the proposed trace formula. No full H10 decision claimed.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import signal
import time
import sympy as sp

NOTE=Path(__file__).with_name('r7-h10-canonical-subfield-and-polar-trace-gpt-6-astra-pro-20260915.md')
START=time.monotonic();TESTS=[]
z,alpha,T,S,q,delta,x,y=sp.symbols('z alpha T S q delta x y')
M=2*alpha**2-5*alpha+5

def check(label,condition):
    if not bool(condition):
        TESTS.append({'label':label,'status':'FAIL'});raise AssertionError(label)
    TESTS.append({'label':label,'status':'PASS'});print('PASS',label)

def ar(expr):
    n,d=sp.fraction(sp.cancel(expr));n=sp.rem(sp.expand(n),M,alpha)
    return sp.cancel(n/d)

def zero(label,expr):check(label,ar(expr)==0)

def jac(f,g,a,b):return sp.diff(f,a)*sp.diff(g,b)-sp.diff(f,b)*sp.diff(g,a)

def order_at_zero(expr,var):
    n,d=sp.fraction(ar(expr))
    def first(poly):
        p=sp.Poly(sp.expand(poly),var)
        for k in range(p.degree()+1):
            c=ar(p.nth(k))
            if c!=0:return k,c
        raise ValueError('zero polynomial')
    vn,cn=first(n);vd,cd=first(d)
    return vn-vd,ar(cn/cd)

def trace_polynomial(poly,degree,coefficients):
    """Newton sums from a monic degree-L equation, independent of ramification."""
    p=sp.Poly(ar(poly),z);maximum=p.degree();sums=[sp.Integer(degree)]
    for k in range(1,maximum+1):
        value=sum(coefficients[i]*sums[k-i] for i in range(1,min(k,degree+1)))
        if k<=degree:value+=k*coefficients[k]
        sums.append(ar(-value))
    return ar(sum(c*sums[power[0]] for power,c in p.terms()))

def source_reconstruction(H):
    # Solve over the quadratic quotient itself, not with alpha generic.
    if H.has(alpha):
        unknown=sp.symbols('r0:8');c0,c1=sp.symbols('source_c0 source_c1')
        trial=z**4+sum((unknown[2*j]+alpha*unknown[2*j+1])*z**j for j in range(4))
        c=c0+alpha*c1
        eq=sp.Poly(ar(3*H*sp.diff(trial,z)-2*sp.diff(H,z)*trial-c*H),z)
        equations=[]
        for row in eq.all_coeffs():equations.extend(sp.Poly(row,alpha).all_coeffs())
        sol=sp.solve(equations,(*unknown,c0,c1),dict=True)
    else:
        unknown=sp.symbols('r0:4');c=sp.Symbol('source_c')
        trial=z**4+sum(unknown[j]*z**j for j in range(4))
        eq=sp.Poly(sp.expand(3*H*sp.diff(trial,z)-2*sp.diff(H,z)*trial-c*H),z)
        sol=sp.solve(eq.all_coeffs(),(*unknown,c),dict=True)
    if len(sol)!=1:raise AssertionError('primitive reconstruction not unique')
    return ar(trial.subs(sol[0])),ar(c.subs(sol[0]))

def main(report):
    for e in [4,5]:
        L=2*e-3
        H=z*(z-1)**4*(z-alpha) if e==4 else z*(z-1)**5
        gamma=(5-alpha)/3;r2=z*z-sp.Rational(7,3)*z+sp.Rational(14,9)
        literal_R=z*(z-1)*(z-alpha)*(z-gamma) if e==4 else z*(z-1)*r2
        literal_C=-sp.Rational(5,6)*(alpha+1) if e==4 else -sp.Rational(14,9)
        R,C=source_reconstruction(H)
        zero(f'R reconstructed from all ODE rows e={e}',R-literal_R)
        zero(f'source reconstructed from all ODE rows e={e}',C-literal_C)
        R=literal_R
        check(f'source nonzero on both label embeddings e={e}',C!=0)
        zero(f'complete primitive polynomial equation e={e}',3*H*sp.diff(R,z)-2*sp.diff(H,z)*R-C*H)
        check(f'R squarefree e={e}',ar(sp.discriminant(R,z))!=0)
        U=H*T**3;V=R*T**2;Z=sp.cancel(V**e/U)
        zero(f'Poisson UV e={e}',jac(U,V,z,T)/T+C*U)
        zero(f'Poisson VZ e={e}',jac(V,Z,z,T)/T+C*Z)
        zero(f'Poisson UZ e={e}',jac(U,Z,z,T)/T+e*C*V**(e-1))
        zero(f'hypersurface relation e={e}',U*Z-V**e)
        for name,f in [('U',U),('V',V),('Z',Z)]:
            n,d=sp.fraction(ar(f))
            check(f'{name} no z denominator e={e}',sp.degree(d,z)==0)
            zero(f'{name} contracts z=0 e={e}',n.subs(z,0))
        D=z*(z-alpha)*(z-gamma)**3 if e==4 else z*r2**3
        numerator=(z-1)**L
        zero(f'reduced degree-L quotient e={e}',H**2*D-R**3*numerator)
        check(f'degree and reducedness e={e}',sp.degree(D,z)==L and ar(D.subs(z,1))!=0)
        fiber=ar(D-numerator)
        check(f'q=1 finite fiber degree e={e}',sp.degree(fiber,z)==L-3)
        check(f'q=1 finite points simple e={e}',ar(sp.discriminant(fiber,z))!=0)
        check(f'q=1 points avoid H e={e}',ar(sp.resultant(fiber,H,z))!=0)
        check(f'q=1 points avoid R e={e}',ar(sp.resultant(fiber,R,z))!=0)
        zero(f'quotient derivative from definitions e={e}',sp.diff(numerator/D,z)+C*H**2/R**4)
        zero(f'q-1 exact leading coefficient e={e}',sp.Poly(ar(numerator-D),z).nth(L-3)-C/3)
        zero(f'field S reconstruction e={e}',(U/V).subs(T,S*R/H)-S)
        zero(f'field U reconstruction e={e}',U.subs(T,S*R/H)-S**3*R**3/H**2)
        zero(f'field V reconstruction e={e}',V.subs(T,S*R/H)-S**2*R**3/H**2)
        for i in range(-2,3):
            for j in range(-2,11):
                expr=sp.cancel(literal_R**j*H**i)
                _,den=sp.fraction(expr)
                pd=sp.Poly(den,z)
                regular=len(pd.terms())==1
                predicted=j>=0 and e*i+j>=0
                check(f'actual Laurent monomial regularity {e,i,j}',regular==predicted)
                if predicted and i<0:
                    zero(f'semigroup reconstruction {e,i,j}',U**i*V**j-Z**(-i)*V**(j+e*i))
        pairs=[(i,j) for i in range(-8,9) for j in range(-8,17)]
        slots=[(e*i+j,3*i+2*j) for i,j in pairs]
        check(f'no same-order/same-T cancellation e={e}',len(slots)==len(set(slots)))
        equation=sp.Poly(ar(q*D-numerator),z)
        coefficients=[ar(equation.nth(L-i)/equation.nth(L)) for i in range(L+1)]
        zero(f'plane y identity e={e}',1/(z*(S*R/H)**3)-H**3/(z*S**3*R**3))
        tr=trace_polynomial(q**3*(H/z)**3,L,coefficients)
        valuation,leading=order_at_zero(tr.subs(q,1+delta),delta)
        check(f'exact Newton-sum trace pole e={e}',valuation==-5)
        zero(f'exact Newton-sum trace coefficient e={e}',leading-3*(C/3)**5)
        check(f'trace factor-three mutation rejected e={e}',ar(leading-(C/3)**5)!=0)
    for hsize in [1,2,3,5,7]:
        support=[(i,j) for i in range(18*hsize+1)
                 for j in range(max(0,2*i-6*hsize),(6*hsize+3*i)//2+1)]
        maximum=max(5*j-8*i for i,j in support)
        atmax=[(i,j) for i,j in support if 5*j-8*i==maximum]
        check(f'unique full-support polar maximum h={hsize}',maximum==15*hsize and atmax==[(0,3*hsize)])
        check(f'full support count h={hsize}',len(support)==72*hsize*hsize+15*hsize+1)
    xx=(1+1/T)*z*z*T**6;yy=1/(z*T**3)
    zero('full source chart sign',jac(xx,yy,z,T)+T)
    P=x+y**3;Q=y+P**2
    zero('triangular automorphism retained',jac(P,Q,x,y)-1)
    C=x*x*y*(y+1)**3;D=x*y*(y+1)
    zero('Abhyankar variable-source control',jac(C,D,x,y)-C)
    zero('zero-source composition',jac(P**2,P**7,x,y))
    uu,tt,eps,dd,zz=sp.symbols('uu tt eps dd zz')
    hidden=(uu-1)**4*tt/uu**7
    zero('hidden defect finite image',hidden.subs({uu:1+dd,tt:zz/dd**3})-dd*zz/(1+dd)**7)
    zero('hidden defect infinity image',hidden.subs({uu:1/eps,tt:eps**2*zz})-eps**5*(1-eps)**4*zz)
    result={'status':'PASS','checks':len(TESTS),'seconds':round(time.monotonic()-START,6),
            'new_results':'AUTHOR PROOF; independent review pending','terminal_full_H10':'OPEN',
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
