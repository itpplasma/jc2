#!/usr/bin/env python3
"""Separate author replay: rational series reversion and raw filling equations.

Does not import either other checker or use the six formulas for v.
This is an algorithmic cross-check, not independent mathematical review.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import platform
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, prod
from pathlib import Path


def mul(a,b,n):
    c=[F(0)]*(n+1)
    for i,x in enumerate(a[:n+1]):
        if x:
            for j,y in enumerate(b[:n+1-i]):
                if y:
                    c[i+j]+=x*y
    return c


def compose(a,t,n):
    ans=[F(0)]*(n+1); power=[F(1)]+[F(0)]*n
    for ai in a[:n+1]:
        if ai:
            ans=[x+ai*y for x,y in zip(ans,power)]
        power=mul(power,t,n)
    return ans


def puiseux(phi,v,n):
    # First build tau=t*phi(t)^(1/4), then revert it one coefficient at a time.
    h=list(phi)+[F(0)]*(n+1-len(phi)); h[0]-=1
    root=[F(1)]+[F(0)]*n; power=root[:]; choose=F(1)
    for k in range(1,n+1):
        power=mul(power,h,n)
        choose*= (F(1,4)-k+1)/k
        root=[x+choose*y for x,y in zip(root,power)]
    tau=[F(0)]+root[:n]
    inv=[F(0),F(1)]+[F(0)]*(n-1)
    for k in range(2,n+1):
        inv[k]=-compose(tau,inv,k)[k]
    assert compose(tau,inv,n)==[F(0),F(1)]+[F(0)]*(n-1)
    return compose(v,inv,n)


def expected(a,b,c):
    return {
      13:6*a*a*c+3*a*b*b-2*b*c,
      14:-(54*a**3*c+27*a*a*b*b-50*a*b*c-12*b**3+4*c*c)/4,
      15:F(19,32)*(46*a**4*c+23*a**3*b*b-74*a*a*b*c-24*a*b**3
                   +16*a*c*c+16*b*b*c),
      17:F(7,2048)*(28710*a**6*c+14355*a**5*b*b-88450*a**4*b*c
          -34800*a**3*b**3+34400*a**3*c*c+74400*a*a*b*b*c
          +14400*a*b**4-24576*a*b*c*c-9600*b**3*c+1024*c**3)}


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--output',type=Path,default=Path('oracle-checks.json'))
    ns=ap.parse_args()
    frames=list(product([F(-1),F(0),F(1)],repeat=3))
    frames.append((F(1),F(-12,5),F(-8,5)))
    jet_comparisons=0
    for a,b,c in frames:
        v=[F(0)]*18
        v[8:12]=[F(1),2*a,a*a+2*b,2*c+2*a*b]
        jet=puiseux([F(1),a,b,c],v,17)
        for j,want in expected(a,b,c).items():
            assert jet[j]==want,(a,b,c,j,jet[j],want)
            jet_comparisons+=1
    for a in [F(-2),F(-1),F(0),F(1),F(2)]:
        v=[F(0)]*16;v[12]=1;v[13]=3*a
        jet=puiseux([F(1),a],v,15)
        assert jet[14]==-3*a*a and jet[15]==F(19,2)*a**3
        jet_comparisons+=2
    global_controls=[]
    for b in [7,9,11]:
        n=3*b-4
        phi=[F(0)]*(b-3);phi[0]=1;phi[b-4]=1
        v=[F(0)]*(n+1);v[8]=1;v[b+4]=2
        jet=puiseux(phi,v,n)
        assert jet[2*b]==-1 and jet[3*b-4]==F(b,2)
        assert all(jet[j]==0 for j in range(9,2*b) if j%4)
        assert all(jet[j]==0 for j in range(2*b+1,3*b-4) if j%2)
        global_controls.append({'b':b,'first':2*b,'second':3*b-4})
    raw_trials=0;records=0;equalities=0;excluded=0
    for p in range(2,8):
        for q in range(p+1,23):
            if gcd(p,q)!=1:
                continue
            L=p+q; beta=F(p*q,L)
            old_orders=[z for z in range(2,q+1) if p%z==0 or q%z==0]
            for t in range(3):
                for old in combinations(old_orders,t):
                    for u in range(3-t):
                        for added in combinations(range(2,L),u):
                            all_orders=old+added
                            if any(gcd(x,y)!=1 for x,y in combinations(all_orders,2)):
                                continue
                            es=[]; valid=True
                            for a in added:
                                if gcd(a,L)!=1:
                                    valid=False;break
                                H=pow(L,-1,a);e=(H*L-1)//a
                                if e<2 or (H>1 and e<=H):
                                    valid=False;break
                                es.append(e)
                            if not valid:
                                continue
                            Q=prod(all_orders)
                            for v in range((L+2)//2+1):
                                raw_trials+=1
                                c=v+u
                                if not c:
                                    continue
                                signed=Q*(2-t-u-2*v)+sum(Q//a for a in old)-sum(Q//a for a in added)
                                if abs(signed)!=L:
                                    continue
                                M=v*(L-1)+sum(es)
                                D0=F(2-t)+sum((F(1,a) for a in old),F(0))
                                J=M-c+p*q*D0-L*(c+1)
                                assert J>=0 and (J>0 or (p,q)==(2,3)),(p,q,old,added,v,J)
                                records+=1;equalities+=int(J==0)
                                T=max(1,beta.numerator//beta.denominator-1)
                                if beta>T+1:
                                    mu=beta*(M-c+D0)
                                    assert mu>(T+1)*(M-c)+c+1
                                    excluded+=1
    out={'status':'PASS_SEPARATE_AUTHOR_ORACLE',
       'python':platform.python_version(),
       'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
       'series_frames':len(frames),'jet_comparisons':jet_comparisons,
       'global_polynomial_controls':global_controls,'raw_filling_trials':raw_trials,
       'raw_filling_records':records,'small_equalities':equalities,
       'capacity_exclusions':excluded,
       'not_certified':['source-to-cap applicability','independent mathematical review',
                        'unrestricted JC2','degree-unbounded geometric coverage']}
    ns.output.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(f'PASS: {jet_comparisons} reversion comparisons; {raw_trials} raw filling trials; {records} records.')

if __name__=='__main__':
    main()
