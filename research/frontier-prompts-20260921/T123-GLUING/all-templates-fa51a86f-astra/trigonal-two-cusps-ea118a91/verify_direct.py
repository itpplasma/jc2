#!/usr/bin/env python3
"""Second author implementation: solve the raw orbifold equation for v.
Does not import check_trigonal or use the five cap-count formulas/R<=11.
This is a second implementation, not independent mathematical review.
"""
from fractions import Fraction as Q
from math import gcd, prod
from itertools import combinations_with_replacement
import json, platform
from pathlib import Path

B = 267

def ds(n):
    return tuple(i for i in range(1,n+1) if n%i==0)

def tuples(values,k):
    return [()] if k==0 else list(combinations_with_replacement(values,k))

def main():
    total = solves = degenerate = 0
    solutions=[]
    for D in range(6,B+1):
        q=D-2; L=D+1
        if q%3==0: continue
        divisors=ds(D)
        for U,V in combinations_with_replacement([u for u in divisors if u>=2],2):
            if U+V>D-1 or 2*(U+V)<D: continue
            r,s=D//U,D//V
            oldvals=sorted(set((3,)+tuple(c for c in ds(q) if c>1)))
            newvals=tuple(a for a in ds(gcd(r,s)) if a>1)
            for t in range(3):
              for h in range(3-t):
                for old in tuples(oldvals,t):
                  for new in tuples(newvals,h):
                    cones=old+new
                    if len(cones)==2 and gcd(*cones)!=1: continue
                    total+=1
                    eta=sum((Q(1,a) for a in new),Q(0))
                    gamma=sum((Q(1,c) for c in old),Q(0))
                    coef=(3*D-r-s)*L-3*q*(D-1)
                    rhs=3*q*(D*eta-h+2-t+gamma)-L*(1+(3*D-r-s)*eta)
                    if coef:
                        x=rhs/coef
                        vals=[int(x)] if x.denominator==1 and 0<=x<=(D+3)//2 else []
                    elif rhs:
                        vals=[]
                    else:
                        degenerate+=1
                        vals=range(0,(D+3)//2+1)
                    for v in vals:
                        if v+h==0: continue
                        solves+=1
                        S=Q(v)+eta
                        M=D*S
                        mu=1+(3*D-r-s)*S
                        if M.denominator!=1 or mu.denominator!=1 or mu<=M:continue
                        indices=[D]*v+[D//a for a in new]
                        if any(e<2 or e%U or e%V for e in indices):continue
                        assert mu*Q(L,3*q)==M-(v+h)+2-t+gamma
                        det=prod(cones)*(mu/Q(3*q)-S)
                        if abs(det)==1:
                            solutions.append([q,U,V,list(old),list(new),v])
    assert not solutions, solutions
    out={'status':'PASS_RAW_ORBIFOLD_CONSUMER','python':platform.python_version(),
         'proved_D_bound':B,'uses_R_bound':False,'uses_five_v_formulas':False,
         'raw_configurations':total,'integer_orbifold_solutions':solves,
         'identically_zero_linear_equations':degenerate,'solutions':solutions,
         'independent_mathematical_review':False}
    Path('direct-checks.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))

if __name__=='__main__':main()
