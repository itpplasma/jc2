#!/usr/bin/env python3
"""Exact modular-resultant certificates for h=1,s=2, both m strata.

Prediction frozen in the precursor probe: the canonical marked coefficient
and contact value should have no common admissible parameter for d=3..11.
The probe gave coprimality without any boundary-factor removal. This oracle
verifies exact degree bounds are attained, both independent recurrences, and
NONZERO SYLVESTER DETERMINANTS at good primes. These determinants certify
nonzero characteristic-zero resultants, not a generic modular unit ideal.
The all-d theorem separately uses the proved R6 cutoff d<=11. No Groebner.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import signal
import time
from typing import Any
import sympy as s
from sympy.polys.rings import ring

COUNT=0
CASES=[(3,1009,1),(3,1009,1008),(4,1009,237),(4,1009,772),
       (5,1009,347),(5,1009,662),(6,1009,439),(6,1009,570),
       (7,1009,217),(7,1009,792),(8,1009,116),(8,1009,893),
       (9,1009,149),(9,1009,860),(10,1009,26),(10,1009,983),
       (11,1019,397),(11,1019,622)]

def check(label: str,condition: Any) -> None:
    global COUNT
    if not bool(condition):raise AssertionError('FAIL '+label)
    COUNT+=1
    print('PASS '+label,flush=True)

def coefficient_system(d: int, theta: int, prime: int):
    K=s.GF(prime);R,t=ring('t',K);one,zero=R.one,R.zero
    th=K.convert(theta);rr=K.one-2*th
    inv=lambda a:K.exquo(K.one,K.convert(a))
    L=t*t+2*t+2-th;nw=2*t*(th-1)-(t+4)*L
    den=[one,2*t-2*L,(L-4*t+2)*L,(2*t-4)*L**2,2*L**3]
    num=[one*th,nw];tau=[]
    for n in range(d+1):
        tau.append((num[n] if n<2 else zero)-sum((den[j]*tau[n-j]
                     for j in range(1,min(4,n)+1)),zero))
    quad=[one]
    for n in range(1,d+1):
        quad.append(-2*t*quad[n-1]-(2*L*quad[n-2] if n>=2 else zero))
    p_inv=[sum(((j+1)*L**j*quad[n-j] for j in range(n+1)),zero)
           for n in range(d+1)]
    tau2=[th*p_inv[n]+(nw*p_inv[n-1] if n else zero) for n in range(d+1)]
    check(f'd={d},theta={theta}: independent rational-series inversion',tau==tau2)
    rho=[one*rr]+[-2*v for v in tau[1:]];iv=[one*inv(rr)]
    for n in range(1,d+1):
        iv.append(-inv(rr)*sum((rho[j]*iv[n-j] for j in range(1,n+1)),zero))
    vv=[sum((tau[j]*tau[n-j] for j in range(n+1)),zero) for n in range(d+1)]
    gg=[zero]+[inv(2)*sum((j*rho[j]*iv[n-j] for j in range(1,n+1)),zero)-3*vv[n]
               for n in range(1,d+1)]
    U=[one]
    for n in range(1,d+1):
        U.append(inv(n)*sum((gg[j]*U[n-j] for j in range(1,n+1)),zero))
    HH=[one]
    for n in range(1,d+1):
        HH.append(-6*inv(n)*sum((vv[j]*HH[n-j] for j in range(1,n+1)),zero))
    squared=[inv(rr)*sum((rho[j]*HH[n-j] for j in range(n+1)),zero) for n in range(d+1)]
    UU=[one]
    for n in range(1,d+1):
        UU.append(inv(2)*(squared[n]-sum((UU[j]*UU[n-j] for j in range(1,n)),zero)))
    check(f'd={d},theta={theta}: independent horizontal square',U==UU)
    check(f'd={d},theta={theta}: coefficient degree bounds',all(not v or v.degree()<=3*n for n,v in enumerate(U)))
    f=U[d-1]
    g=sum((U[n]*L**(d-n) for n in range(d)),zero)-th*inv(rr)*U[d]
    return f,g

def sylvester_det(a: list[int],b: list[int],p: int) -> int:
    n,m=len(a)-1,len(b)-1;size=n+m
    mat=[[0]*size for _ in range(size)]
    for i in range(m):mat[i][i:i+n+1]=a
    for i in range(n):mat[m+i][i:i+m+1]=b
    det=1
    for col in range(size):
        row=next((j for j in range(col,size) if mat[j][col]%p),None)
        if row is None:return 0
        if row!=col:mat[col],mat[row]=mat[row],mat[col];det=-det
        pivot=mat[col][col]%p;det=det*pivot%p;ip=pow(pivot,-1,p)
        for j in range(col+1,size):
            factor=mat[j][col]*ip%p
            if factor:
                for k in range(col+1,size):mat[j][k]=(mat[j][k]-factor*mat[col][k])%p
                mat[j][col]=0
    return det%p

def do_case(d: int,p: int,theta: int) -> dict[str,Any]:
    label=f'd={d},p={p},theta={theta}'
    check(label+': good prime',s.isprime(p) and p>d and p!=2 and p!=3)
    check(label+': correct leading root and unit r',(3*theta*theta-d)%p==0 and (1-2*theta)%p!=0)
    f,g=coefficient_system(d,theta,p)
    check(label+': exact prescribed degrees attained',f.degree()==3*(d-1) and g.degree()==3*d)
    a=[int(f.get((i,),0))%p for i in range(f.degree(),-1,-1)]
    b=[int(g.get((i,),0))%p for i in range(g.degree(),-1,-1)]
    determinant=sylvester_det(a,b,p)
    check(label+': independent Sylvester determinant nonzero',determinant!=0)
    resultant=int(f.resultant(g))%p
    check(label+': subresultant agrees with Sylvester',resultant==determinant)
    check(label+': independent Euclidean gcd is one',f.gcd(g).degree()==0)
    return dict(d=d,p=p,theta=theta,degree_f=f.degree(),degree_g=g.degree(),
                f_coefficients_desc=a,g_coefficients_desc=b,resultant_mod_p=determinant,
                degree_bound_f=3*(d-1),degree_bound_g=3*d)

def main() -> None:
    parser=argparse.ArgumentParser();parser.add_argument('--emit',type=Path);args=parser.parse_args()
    start=time.monotonic()
    if hasattr(signal,'SIGALRM'):
        def cap(*_: Any) -> None:raise TimeoutError('55-second cap')
        signal.signal(signal.SIGALRM,cap);signal.alarm(55)
    y,t,th,u,v,w=s.symbols('y t theta u v w')
    H=y-1;S=y*y+u*y+v;N=th*y*y*(y+w)
    remainder=s.Poly(s.rem(N-H*H*s.diff(S,y),S,y),y)
    check('residue elimination gives the conic',s.expand(v*remainder.nth(1)-u*remainder.nth(0)-(u*u+2*u*v+(2-th)*v*v-2*v))==0)
    L=t*t+2*t+2-th;nw=2*t*(th-1)-(t+4)*L
    subst={u:2*t/L,v:2/L,w:nw/(th*L)}
    check('rational parametrization retains both residue equations',all(s.cancel(remainder.nth(i).subs(subst))==0 for i in (0,1)))
    check('normalization uses only nonzero constant S coefficient',s.expand((t*v)**2+2*(t*v)*v+(2-th)*v*v-2*v-v*(L*v-2))==0)
    Pt=(y-1)**2*(L*y*y+2*t*y+2);Nt=y*y*(th*L*y+nw)
    check('profile equals original rational function',s.cancel(N.subs(subst)/(H*H*S.subs(subst))-Nt/Pt)==0)
    x=s.symbols('x');den=1+(2*t-2*L)*x+(L-4*t+2)*L*x*x+(2*t-4)*L**2*x**3+2*L**3*x**4
    check('scaled reciprocal denominator from definition',s.expand(den-(1-L*x)**2*(1+2*t*x+2*L*x*x))==0)
    check('scaled reciprocal numerator from definition',s.cancel((Nt/Pt).subs(y,1/(L*x))/(L*x)-(th+nw*x)/den)==0)
    q,A,Ap,m,b,T0=s.symbols('q A Ap m b T0')
    B=m*q/4-b*y/6;E=6*(A-q*q/4+B)**2-4*y*A*Ap-6*B*B+b*y*q*q
    RR=1-2*y*T0;KK=q*q-2*m*q+4*b*y-4*A*RR
    FF=Ap-6*y*T0*T0*A-b*(1+3*y*T0)+s.Rational(3,2)*m*q*T0
    check('original square with independent jets',s.expand(E+4*A*y*FF-(3*q*q/8+3*A*(RR-2)/2)*KK)==0)
    records=[do_case(*case) for case in CASES]
    check('entire finite degree list covered in both residual signs',all(sum(row['d']==d for row in records)==2 for d in range(3,12)))
    check('R6 cutoff valid for both m strata',6+3*2-1==11 and 5+2*2-2+1==8)
    check('rational leading-root split only at d=3 in this range',[d for d in range(3,12) if s.sqrt(s.Rational(d,3)).is_Rational]==[3])
    check('degree-zero b control survives',s.expand(E.subs({q:m,A:-m*m/4+b*y,Ap:b}))==0)
    for aval in (s.Rational(1,12),s.Rational(-1,4)):
        check('homogeneous b=0 branch '+str(aval),s.expand(E.subs({q:y**3,A:aval*y**6,Ap:6*aval*y**5,m:0,b:0}))==0)
    z=s.symbols('z');p=1009
    hostile=s.Poly(p*z+1,z,modulus=p)
    check('bad reduction control loses degree and must be rejected',hostile.degree()==0 and s.degree(p*z+1,z)==1)
    if args.emit:
        args.emit.parent.mkdir(parents=True,exist_ok=True)
        args.emit.write_text(json.dumps({'scope':'h=1,s=2 only; all d through proved R6 cutoff','certificate_type':'nonzero characteristic-zero univariate resultants via good-prime Sylvester determinants','cases':records},indent=2)+'\n')
    elapsed=time.monotonic()-start;check('standalone under55',elapsed<55)
    if hasattr(signal,'SIGALRM'):signal.alarm(0)
    print(f'SUMMARY {COUNT} PASS, 0 FAIL; {elapsed:.3f} seconds')
    print('AUTHOR PROOF, unreviewed. No exclusion of arbitrary pole mass.')
if __name__=='__main__':main()
