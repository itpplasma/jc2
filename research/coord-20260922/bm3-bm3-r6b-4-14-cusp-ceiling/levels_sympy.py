#!/usr/bin/env python3
"""Level polynomials for Case A of (4,14): q=trunc14(h4p^4+h5p^5+h6p^6+h7p^7),
h7 from row 15 (so N>=17). Greedy approximate-root remainder of q^2 by
{p^k, q p^k}: odd t-coefficients A1,A3,.. (A_i at t^(28-i)) after pseudo-
reducing all even degrees above. Writes Singular input for the ideals."""
import sympy as sp, json
t,b,h4,h5,h6=sp.symbols('t b h4 h5 h6')
p=t**2+t**3+b*t**4
P=[sp.Integer(1)]
for k in range(1,14): P.append(sp.expand(P[-1]*p))
co=lambda e,m: sp.expand(e).coeff(t,m)
hs={4:h4,5:h5,6:h6}
def row(m): return sp.expand(sum(hs[k]*co(P[k],m) for k in hs))
R={}
for k,m in [(7,15),(8,16),(9,18),(10,20),(11,22),(12,24)]:
    x=sp.Symbol('x'); hs[k]=x; hs[k]=sp.expand(sp.solve(row(m),x)[0])
    for r in (17,19,21,23):
        if r not in R and r<2*(k+1): R[r]=sp.numer(sp.together(row(r)))
H=sum(hs[k]*P[k] for k in (4,5,6,7))
q=sp.expand(sum(co(H,m)*t**m for m in range(0,15)))
q=sp.expand(q*7)  # clear the 1/7 of h7
c14=sp.factor(co(q,14))
def levels(q,upto=9):
    r=sp.expand(q**2); A={}
    for d in range(28,28-upto-1,-1):
        c=co(r,d)
        if d%2==1: A[28-d]=sp.factor(c); continue
        if c==0: continue
        if d%4==0: D=P[d//4]
        else: D=sp.expand(q*P[(d-14)//4])
        r=sp.expand(co(D,d)*r-c*D)
    return A
A=levels(q)
out={'c14':str(c14),'q':str(q)}
for i in (1,3,5,7,9): out['A%d'%i]=str(A[i])
for r in R: out['r%d'%r]=str(sp.factor(R[r]))
json.dump(out,open('levels.json','w'),indent=1)
print('c14 =',c14)
print('A1 =',A[1])
for i in (3,5,7,9): print('A%d terms'%i,len(sp.Add.make_args(sp.expand(A[i]))), 'deg_h', sp.Poly(A[i],h4,h5,h6).total_degree())
