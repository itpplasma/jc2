#!/usr/bin/env python3
"""Regressions for the six-case boundary lemma, not a source realization test."""
from __future__ import annotations
import argparse
import hashlib
import json
import platform
from fractions import Fraction as F
from itertools import combinations
from math import gcd
from pathlib import Path
import sympy as sp


def divisors(n):
    return [d for d in range(2,n+1) if n%d==0]


def records(p,q):
    L=p+q
    inherited=sorted(set(divisors(p)+divisors(q)))
    def emit(old,added,v):
        if v.denominator!=1 or v<0:
            return
        v=int(v); c=v+len(added)
        if not c or (len(added)==1 and v==0):
            return
        if any(gcd(x,y)!=1 for x,y in combinations(old+added,2)):
            return
        indices=[]; orders=[]
        for A in added:
            if gcd(A,L)!=1:
                return
            H=pow(L,-1,A); e=(H*L-1)//A
            if e<2 or (H>1 and H>=e):
                return
            indices.append(e); orders.append(H)
        M=v*(L-1)+sum(indices)
        D0=F(2-len(old))+sum((F(1,B) for B in old),F(0))
        yield {'old':old,'added':added,'v':v,'c':c,'M':M,'D0':D0,
               'H':orders,'e':indices,'mu':F(p*q,L)*(M-c+D0)}
    yield from emit([],[],F(L+2,2))
    for B in inherited:
        yield from emit([B],[],F(L+B+1,2*B))
    for B,C in combinations(inherited,2):
        yield from emit([B,C],[],F(L+B+C,2*B*C))
    for A in range(2,L):
        yield from emit([],[A],F(L+A-1,2*A))
        for B in inherited:
            yield from emit([B],[A],F(L-B+A,2*B*A))
    for A,B in combinations(range(2,L),2):
        yield from emit([],[A,B],F(L-A-B,2*A*B))


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--output',type=Path,default=Path('boundary-checks.json'))
    ns=ap.parse_args()
    named=[]
    def check(name,condition):
        ok=bool(condition); named.append({'name':name,'pass':ok})
        if not ok:
            raise AssertionError(name)
    def equal(name,left,right=0):
        check(name,sp.cancel(left-right)==0)
    L,X,B,C,a,b=sp.symbols('L X B C a b')
    def gap(v,old,added):
        c=v+len(added)
        S=v+sum(1/z for z in added)
        D0=2-len(old)+sum(1/z for z in old)
        return (L-1)*S-c+X*D0-L*(c+1)
    G=X-L-1
    equal('row00',gap((L+2)/2,[],[]),2*G)
    equal('row10',gap((L+B+1)/(2*B),[B],[]),(B+1)*G/B)
    equal('row20',gap((L+B+C)/(2*B*C),[B,C],[]),
          ((X-1)*(B+C)-L*(B*C+1))/(B*C))
    equal('row01',gap((L+a-1)/(2*a),[],[a]),2*G)
    equal('row11',gap((L-B+a)/(2*B*a),[B],[a]),
          ((B+1)*G-L*(B-1)*(1-1/a))/B)
    equal('row02',gap((L-a-b)/(2*a*b),[],[a,b]),
          2*X-3*L-2+L*(a+b-1)/(a*b))
    x,y=sp.symbols('x y')
    N=(B*C*x*y-1)*(B+C)-(B*x+C*y)*(B*C+1)
    equal('different_factor_x_increment',sp.diff(N,x),
          B*(C*y*(B+C)-B*C-1))
    equal('different_factor_lower_corner',N.subs({x:2,y:1}),B*C*C-3*B-2*C)
    equal('different_factor_small_corner',N.subs({B:3,C:2,x:3,y:1}),8)
    Q=B*C;D=B+C;r=Q-D
    Nsame=(Q*r-1)*D-(Q+r)*(Q+1)
    equal('same_factor_corner',Nsame,Q*((Q-D)*(D-1)-Q-2))
    equal('same_factor_B2',((Q-D)*(D-1)-Q-2).subs(B,2),(C-4)*(C+1))
    equal('same_factor_23', (6*7-1)*5-(6+7)*7,114)
    count=0; shifts=0; excluded=0; equalities=[]; row_counts={}
    for p in range(2,16):
        for q in range(p+1,61):
            if gcd(p,q)!=1:
                continue
            L0=p+q; beta=F(p*q,L0)
            for z in records(p,q):
                count+=1
                key=f"{len(z['old'])},{len(z['added'])}"
                row_counts[key]=row_counts.get(key,0)+1
                c0,M,D0=z['c'],z['M'],z['D0']
                J=M-c0+p*q*D0-L0*(c0+1)
                assert J>=0,(p,q,z,J)
                assert J>0 or (p,q)==(2,3),(p,q,z,J)
                if J==0:
                    equalities.append({'p':p,'q':q,'old':z['old'],
                        'added':z['added'],'v':z['v'],'M':M,'mu':str(z['mu'])})
                for k in (1,3,19):
                    M1=M+L0*k
                    J1=M1-c0+p*q*D0-L0*(c0+1)
                    assert J1-J==L0*k
                    shifts+=1
                T=max(1,beta.numerator//beta.denominator-1)
                if beta>T+1:
                    assert z['mu']>(T+1)*(M-c0)+c0+1,(p,q,T,z)
                    excluded+=1
    check('all_six_patterns_exercised',len(row_counts)==6)
    check('only_small_equalities',len(equalities)==2)
    # Integral two-cap residue identity is independently tested, without rows.
    residue_rows=0
    for A in range(2,51):
        for E in range(A+1,81):
            if gcd(A,E)!=1:
                continue
            h=pow(E,-1,A); k=pow(A,-1,E); LL=A+E
            assert E*h+A*k==A*E+1
            assert (h*LL-1)//A+(k*LL-1)//E==LL
            residue_rows+=1
    # Deliberate omitted-hypothesis controls.
    J_noninteger_v=F(10,3)-F(5,6)+6*F(5,6)-5*(F(5,6)+1)
    check('mutation_nonintegral_caps_fails',J_noninteger_v<0)
    # p=2,q=5, old cones 2,3, c=1: 3 does not divide either degree.
    check('mutation_wrong_inherited_origin_fails',F(6-1)+10*F(5,6)-14<0)
    # Fractional e=4/3 in the second cap is not an actual ramification index.
    check('mutation_fractional_tail_fails',F(2)+F(4,3)-2+12-15<0)
    check('T0_numeric_control_retained', F(6,5)*(8-2+F(3,2))==9 and 9==8+1)
    out={'status':'PASS_REGRESSION_NOT_UNIVERSAL_SOURCE_REVIEW',
        'python':platform.python_version(),'sympy':sp.__version__,
        'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'named':named,'named_count':len(named),'six_case_records':count,
        'shift_controls':shifts,'capacity_exclusions':excluded,
        'two_cap_residue_rows':residue_rows,'row_counts':row_counts,
        'small_equalities':equalities,
        'scope':'p=2..15, p<q<=60 for regressions; universal proof is in capacity-boundary.md'}
    ns.output.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(f'PASS: {len(named)} named checks; {count} six-case records; '
          f'{shifts} shifts; {residue_rows} independent residue rows.')

if __name__=='__main__':
    main()
