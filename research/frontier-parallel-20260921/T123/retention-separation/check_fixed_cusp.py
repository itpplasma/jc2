#!/usr/bin/env python3
"""Exact fixed-discriminant ramification controls; no JC2 certificate."""
from __future__ import annotations
import hashlib
import json
from math import gcd
from pathlib import Path
import sys
import sympy as sp


def run():
    s,t,u,v=sp.symbols('s t u v')
    cases=[]
    for k in range(1,31):
        P=t**2+s**(2*k)
        Q=t**3+sp.Rational(3,2)*s**(2*k)*t
        J=sp.diff(P,s)*sp.diff(Q,t)-sp.diff(P,t)*sp.diff(Q,s)
        assert sp.expand(J-3*k*s**(4*k-1))==0
        H=sp.expand(Q**2-P**3)
        assert sp.expand(4*H+s**(4*k)*(3*t**2+4*s**(2*k)))==0
        assert sp.expand(t**3-3*P*t+2*Q)==0
        assert sp.expand((P-t**2)**(2*k)-s**(4*k*k))==0
        assert sp.expand(P.subs(s,0)-t**2)==0
        assert sp.expand(Q.subs(s,0)-t**3)==0
        # On each retained branch t=c*s^k, 3*c^2+4=0.
        c=sp.symbols('c')
        remP=sp.rem(sp.expand(P.subs(t,c*s**k)),3*c*c+4,c)
        remQ=sp.rem(sp.expand(Q.subs(t,c*s**k)),3*c*c+4,c)
        assert sp.expand(remP+sp.Rational(1,3)*s**(2*k))==0
        assert sp.expand(remQ-c*sp.Rational(1,6)*s**(3*k))==0
        cases.append({'k':k,'surface_degree':6*k,'normal_index':4*k,
                      'missing_normalized_degree':1,'each_retained_normalized_degree':k,
                      'local_defect':2*k,'source_Euler':0,
                      'Orevkov_A2_all_branches_bijective':k==1})
    # Orevkov's stated classification parameters: test only legal rows.
    classified=0
    for k1 in range(1,8):
      for k2 in range(1,8):
       if gcd(k1,k2)!=1:continue
       for l1 in range(0,8):
        for l2 in range(0,8):
         # case (a)
         d1=k1+k2+l2*k1*k2;d2=l1*k1*k2
         if l1>=1 and d2>=2 and gcd(l1,d1)==1:
            N=l1*d1;e=l1+l2+1
            assert gcd(d1,d2)==1 and N<=d1*d2
            assert 0<=N-e<=(d1-1)*(d2-1)
            classified+=1
         # case (b)
         m1=k2*l2+1;m2=k1*l1+1
         if k1+l2>1 and k2+l1>1 and gcd(m1,m2)==1:
            d1=k1*m1;d2=k2*m2;N=m1*m2;e=l1+l2+1
            assert min(d1,d2)>1 and gcd(d1,d2)==1
            assert N<=d1*d2 and 0<=N-e<=(d1-1)*(d2-1)
            classified+=1
    # A2 must not be inferred from degree one on the missing branch alone.
    assert cases[1]['missing_normalized_degree']==1
    assert cases[1]['each_retained_normalized_degree']==2
    assert cases[1]['local_defect']>2
    return {'status':'PASS_SCOPED_EXACT_CONTROLS','python':sys.version.split()[0],
            'sympy':sp.__version__,'explicit_family_cases':cases,
            'legal_Orevkov_parameter_rows_checked':classified,
            'dropped_A2_countercontrol':True,'Keller_counterexample':False,
            'independent_mathematical_review':'NOT_RUN',
            'sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}

if __name__=='__main__':
    print(json.dumps(run(),indent=2,sort_keys=True))
