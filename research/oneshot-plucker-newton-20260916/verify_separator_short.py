#!/usr/bin/env python3
"""Eight-term, integer-coefficient universal separator falsifier; no search."""
from fractions import Fraction as Q
from collections import defaultdict
import sympy as s
import json
q,z,r=s.symbols('q z r')
basis=[z,r,q,z*r,r*r,q*z,q*r,q*q,q*r*r,q*q*r,r**3]
idx={s.expand(v):i for i,v in enumerate(basis)}

def e(a,b):
    i,j=idx[s.expand(a)],idx[s.expand(b)]
    return {(min(i,j),max(i,j)):Q(1 if i<j else -1)} if i!=j else {}

def add(*terms):
    out=defaultdict(Q)
    for c,a in terms:
        for k,v in a.items():out[k]+=Q(c)*v
    return {k:v for k,v in out.items() if v}

def W(a,b):
    out=defaultdict(Q)
    for i,c in a.items():
        for j,d in b.items():
            ij=i+j
            if len(set(ij))<4:continue
            sg=(-1)**sum(ij[k]>ij[l] for k in range(4) for l in range(k+1,4))
            out[tuple(sorted(ij))]+=sg*c*d
    return dict(out)

def beta(a):
    rr=(z*z-1)/(4*q*q)
    total=0
    for (i,j),c in a.items():
        f,g=basis[i].subs(r,rr),basis[j].subs(r,rr)
        total+=s.Rational(c.numerator,c.denominator)*2*q*q*(s.diff(f,q)*s.diff(g,z)-s.diff(f,z)*s.diff(g,q))
    return s.cancel(total)

xi=add((1,e(q,z*r)),(-3,e(z,q*r)))
K=add((1,e(z,q*r)),(1,e(r,q*z)),(1,e(q,z*r)))
A=add((1,e(z,r*r)),(2,e(r,z*r)))
B=add((1,e(z,q*q)),(2,e(q,q*z)))
C=add((2,e(r,q*r)),(1,e(q,r*r)))
D=add((-3,e(z,q*z)),(28,e(q,q*q*r)),(17,e(q*r,q*q)))
E=add((1,e(r,q*q)),(2,e(q,q*r)))
F=add((1,e(z,z*r)),(1,e(r*r,q*q)))
G=e(q,q*q)
H=add((-16,e(r,q*r*r)),(2,e(q,r**3)),(11,e(r*r,q*r)))
I=add((1,e(z*r,q*q)),(2,e(q*z,q*r)))
J=add((3,e(z,r)),(14,e(z*r,q*q*r)),(8,e(q*z,q*r*r)))
L=add((-3,e(r,q)),(3,e(z*r,q*z)),(-14,e(q*r,q*q*r)),(4,e(q*q,q*r*r)))
M=add((4,e(q*r,q*q*r)),(1,e(q*q,q*r*r)))
for name,a in [('K',K),('A',A),('B',B),('C',C),('D',D),('E',E),('F',F),('G',G),('H',H),('I',I),('J',J),('L',L),('M',M)]:
    assert beta(a)==0,(name,beta(a))
assert beta(xi)==1
lhs=add((18,W(xi,xi)))
rhs=add((36,W(xi,K)),(-9,W(A,B)),(6,W(C,D)),(18,W(E,F)),(-6,W(G,H)),(12,W(I,J)),(4,W(L,L)),(56,W(M,M)))
assert lhs==rhs,(lhs,rhs)
print(json.dumps({'status':'PASS','kernel_vectors':13,'integer_certificate_terms':8,'ambient_basis_size':11,'identity':'18 xi^2 = 36 xi K -9 AB +6 CD +18 EF -6 GH +12 IJ +4 L^2 +56 M^2'},indent=2))
