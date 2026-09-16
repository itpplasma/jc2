#!/usr/bin/env python3
"""Exact component-lift identities, tail-dual bridge, and all-n Pluecker identity."""
from pathlib import Path
import json
from poisson import *
ROOT=Path(__file__).resolve().parents[1]
rows=[];checks=0
for n in (2,4,6,8):
    for K in range(13):
        cq=lambda j:(-1)**j*s.binomial(2*j+1,j)
        dr=lambda j:(-4)**j*s.rf(s.Rational(1,2)+s.Rational(1,n),j)/s.rf(1+s.Rational(1,n),j)
        # q^n*r is the common formal parameter. No rational elements enter G.
        Gq=parse((2*w-1)*sum(cq(j)*q**(n*j)*r**(j+1) for j in range(K+1)),n)
        Gr=parse(-q*(2*w-1)*sum(dr(j)*q**(n*j)*r**j for j in range(K+1)),n)
        Cq=(4*K+6)*cq(K);Cr=(4*n*K+2*n+4)*dr(K)
        wantq=add(mono(),scale(mono(n*(K+1),K+1),Cq))
        wantr=add(mono(),scale(mono(n*(K+1),K+1),Cr))
        assert bracket(mono(1),Gq,n)==wantq
        assert bracket(mono(0,1),Gr,n)==wantr
        assert 1+Cq*q_dual(n*(K+1),K+1,0,n)==0
        assert 1+Cr*r_dual(n*(K+1),K+1,0,n)==0
        rows.append({'n':n,'K':K,'q_coefficients':[str(cq(j)) for j in range(K+1)],
           'r_coefficients':[str(dr(j)) for j in range(K+1)],'q_tail':str(Cq),'r_tail':str(Cr),
           'q_valuation':n*(K+1),'q_identity':'{q,Gq}=1+q_tail*(q^n*r)^(K+1)',
           'r_identity':'{r,Gr}=1+r_tail*(q^n*r)^(K+1)'})
        checks+=4
N,a,b=s.symbols('n a b');A=(N+1)/(N-1);B=(N+3)/(N-1);C=2*(N+2)/(N-1)
E1=-a-A*b-C;E2=B*b;E3=-a*a-a*b-2*a-b
identity=s.factor(E3-(a+2-C)*E1+((a+1)-A*(a+2-C))*E2/B)
assert s.cancel(identity+12*(N+2)/(N-1)**2)==0;checks+=1
# Closed formulas also satisfy the recurrences for symbolic integer index k.
k=s.symbols('k',integer=True,positive=True)
c=lambda j:(-1)**j*s.factorial(2*j+1)/(s.factorial(j)*s.factorial(j+1))
assert s.simplify((k+1)*c(k)+(4*k+2)*c(k-1))==0;checks+=1
out={'status':'PASS','exact_assertions':checks,'all_n_plucker_constant':str(identity),'component_lifts':rows}
(ROOT/'results'/'recurrences.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='component_lifts'},indent=2))
