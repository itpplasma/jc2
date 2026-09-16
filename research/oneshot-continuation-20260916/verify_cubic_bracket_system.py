#!/usr/bin/env python3
"""Check the arbitrary-coefficient normal-form identity, not existence of a solution."""
import json
from pathlib import Path
import sympy as s
w,a,c=s.symbols('w a c')
K=s.symbols('K0:5')
N=s.symbols('N0:4')
expr=(3*w*w+a)*sum(K[j]*w**j for j in range(5))+sum(N[j]*w**j for j in range(4))
relation=w**3+a*w-c
normal=s.rem(expr,relation,w).expand()
E0=a*K[0]+N[0]+c*(3*K[1]-2*a*K[3]+N[3])+3*c*c*K[4]
E1=-2*a*K[1]+N[1]+2*a*a*K[3]-a*N[3]+3*c*K[2]-5*a*c*K[4]
E2=3*K[0]-2*a*K[2]+N[2]+3*c*K[3]+2*a*a*K[4]
assert s.expand(normal-E0-E1*w-E2*w*w)==0
# Verify K,N are exactly the coefficients of the unreduced bracket.
q,r=s.symbols('q r')
f=s.symbols('f0:3');g=s.symbols('g0:3')
fq=s.symbols('fq0:3');fr=s.symbols('fr0:3')
gq=s.symbols('gq0:3');gr=s.symbols('gr0:3')
F=sum(f[i]*w**i for i in range(3));G=sum(g[i]*w**i for i in range(3))
Fq=sum(fq[i]*w**i for i in range(3));Fr=sum(fr[i]*w**i for i in range(3))
Gq=sum(gq[i]*w**i for i in range(3));Gr=sum(gr[i]*w**i for i in range(3))
k=[sum(fq[i]*gr[j]-fr[i]*gq[j] for i in range(3) for j in range(3) if i+j==m) for m in range(5)]
l=[sum(j*fq[i]*g[j]-i*f[i]*gq[j] for i in range(3) for j in range(3) if i+j==m+1) for m in range(4)]
v=[sum(i*f[i]*gr[j]-j*fr[i]*g[j] for i in range(3) for j in range(3) if i+j==m+1) for m in range(4)]
br=(3*w*w+a)*(Fq*Gr-Fr*Gq)+q*q*(Fq*s.diff(G,w)-s.diff(F,w)*Gq)+2*q*r*(s.diff(F,w)*Gr-Fr*s.diff(G,w))
sub={K[i]:k[i] for i in range(5)}|{N[i]:q*q*l[i]+2*q*r*v[i] for i in range(4)}|{c:q*q*r}
assert s.expand(s.rem(br,w**3+a*w-q*q*r,w)-(E0+E1*w+E2*w*w).subs(sub))==0
result={'status':'PASS','universal_symbolic_remainders':2,'free_coefficient_jets':18}
print(json.dumps(result,indent=2))
Path(__file__).with_name('cubic_bracket_system_results.json').write_text(json.dumps(result,indent=2)+'\n')
