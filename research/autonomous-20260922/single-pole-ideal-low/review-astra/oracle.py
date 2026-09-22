#!/usr/bin/env python3
"""Independent finite valuation kernel and Hamiltonian differential oracle."""
import sympy as s
x,y,t,v,U,R=s.symbols('x y t v U R')
u=x**5*y**2+(2*x**3-x**2)*y+x-1
mon=[x**i*y**j for j in range(6) for i in range(6-j)]
# Build every nonpositive Laurent coefficient, without guessing generators.
cols=[]
for a in mon:
    p=s.Poly(s.expand(a.subs({x:t,y:t**-3+v*t**-2})*t**15),t,v)
    cols.append({(k,l):c for (k,l),c in p.terms() if k<=15})
rows=sorted(set().union(*(c.keys() for c in cols)))
M=s.Matrix([[c.get(k,0) for c in cols] for k in rows])
basis=[s.expand(sum(a*b for a,b in zip(mon,n))) for n in M.nullspace()]
assert list(s.groebner(basis,y,x))==[1]
assert M[:,mon.index(s.Integer(1))] != s.zeros(len(rows),1)
# Negative/mutated control: adding y destroys positive valuation.
def positive(a):
    p=s.Poly(s.expand(a.subs({x:t,y:t**-3+v*t**-2})*t**15),t,v)
    return all(k>15 for (k,l),c in p.terms())
assert positive(x**3*y-1) and not positive(x**3*y-1+y)
# Derive alpha from Hamiltonian identity alpha=-dx/u_y on u=U.
X=R*(R+1)/U
Y=(R-X+1)/X**3
F=s.factor(-s.diff(X,R)/s.diff(u,y).subs({x:X,y:Y}))
assert s.factor(u.subs({x:X,y:Y})-U)==0
assert s.apart(F,R)==-U/(R+1)**2-2*U/(R+1)+2*U/R-U/R**2
# Logarithmic forms for D and E, checked directly after multiplication.
assert s.factor(X*F)==-1/(R*(R+1))
assert s.factor(X*R*F)==-1/(R+1)
print('PASS: full 21-monomial valuation kernel; dimension',len(basis))
print('basis:',basis)
print('PASS: unit ideal, negative mutation, independent Hamiltonian differential, residues, full-space basis forms')
