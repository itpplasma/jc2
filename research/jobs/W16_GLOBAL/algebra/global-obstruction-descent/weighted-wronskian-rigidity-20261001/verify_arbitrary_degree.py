#!/usr/bin/env python3
"""Exact universal operator identities and independent residue/index controls."""
import sympy as s
x,y,t=s.symbols('x y t')
r,k,ell=s.symbols('r k ell',positive=True,integer=True)
lam,kap=s.symbols('lambda kappa',nonzero=True)
n=(r+1)*ell; B=k*(n-r)+1
def zero(f):
    assert s.simplify(f)==0, f
# All-r kernel equation and the factor forced by independent root orders.
g=t**(r+1)-(r+1)*t+r
zero(s.diff(g,t)-(r+1)*(t**r-1))
zero(k*(ell-1)-B/(r+1)+(k+1)/(r+1))
zero(k*(2*ell-2)-2*B/(r+1)+2*(k+1)/(r+1))
zero(k*(ell-2)-B/(r+1)+(k*(r+2)+1)/(r+1))
C=n*kap/k
zero(C*(k+1)-n*lam-n*((k+1)*kap/k-lam))
# k=1 has a one-dimensional extra degree; check its exact operator.
a,b=s.symbols('a b'); U=a*t+b
actual=k*g*(U+(t-1)*s.diff(U,t))-(k+1)*(t-1)*s.diff(g,t)*U/(r+1)
expected=g*(a*(2*t-1)+b)-2*(t-1)*s.diff(g,t)*U/(r+1)
zero(actual.subs(k,1)-expected)
# An independently built multiplication matrix: no source/equilibrium
# identity is used in computing N,T, so the controls can falsify the lemma.
def norm_data(W,V):
    R=s.degree(W,x)
    assert s.Poly(W,x).LC()==1
    cols=[]
    for i in range(R):
        f=s.Poly(s.rem(s.expand(V*x**i),W,x),x)
        cols.append(s.Matrix([f.nth(j) for j in range(R)]))
    M=s.Matrix.hstack(*cols)
    N=s.factor(M.det())
    T=s.factor(M.adjugate()[R-1,0])
    return N,T
# Universal norm differentiation, independently derived by the chain rule.
a0,b0,c0,d0,ad,bd,cd,dd=s.symbols('a0 b0 c0 d0 ad bd cd dd')
W0=x*x+b0*x+c0; V0=a0*x+d0
N0,T0=norm_data(W0,V0)
f=s.Poly(s.rem(V0*x,W0,x),x)
M0=s.Matrix([[d0,f.nth(0)],[a0,f.nth(1)]])
inv_num=M0.adjugate()[0,0]+M0.adjugate()[1,0]*x
D0=s.diff(W0,x)*(ad*x+dd)-(bd*x+cd)*s.diff(V0,x)
Lnum=s.Poly(s.rem(s.expand(D0*inv_num),W0,x),x).nth(1)
Nprime=sum(s.diff(N0,q)*qd for q,qd in [(a0,ad),(b0,bd),(c0,cd),(d0,dd)])
zero(Nprime-Lnum)
# Ramification of y on W=0: y=x^2, only zero(0,0), det=1.
W=x*x-y; V=x
N,T=norm_data(W,V)
zero(N+y); zero(T+1); zero(s.diff(N,y)-T)
assert s.residue(T/N,y,0)==1
# Two equilibria at the same y: their index contributions both retained.
W=x*x-1; V=y*x
N,T=norm_data(W,V)
zero(N+y*y); zero(T+y); zero(s.diff(N,y)-2*T)
D=s.Matrix([V,-W]).jacobian([x,y]).det()
assert D.subs({x:1,y:0})==D.subs({x:-1,y:0})==2
assert s.residue(T/N,y,0)==1
# Wrong-index mutation: distinct determinants cannot be replaced by one.
V=y*(x+2); N,T=norm_data(W,V)
D=s.Matrix([V,-W]).jacobian([x,y]).det()
assert D.subs({x:1,y:0})==6 and D.subs({x:-1,y:0})==-2
assert s.rem(s.diff(N,y)-2*T,N,y)!=0
assert s.residue(T/N,y,0)==s.Rational(1,6)-s.Rational(1,2)
# Persistent nonreduced W component that misses V=0. Higher x-residues
# contribute a polynomial part and cannot be replaced by simple roots.
W=x*x*(x-1); V=x*y+1
N,T=norm_data(W,V)
zero(N-(y+1)); zero(T-y*y)
D=s.Matrix([V,-W]).jacobian([x,y]).det()
assert D.subs({x:1,y:-1})==1
zero(s.rem(s.diff(N,y)-T,N,y))
zero(T/N-(y-1+1/(y+1)))
zero(s.residue(1/(W*V),x,0)-(y-1))
# Actual Keller source with a middle W coefficient, not a synthetic pair.
p=x**3+x*x+y; q=p*p+x
J=s.diff(p,x)*s.diff(q,y)-s.diff(p,y)*s.diff(q,x)
W=s.expand(3*p*s.diff(q,x)-6*s.diff(p,x)*q)
V=s.expand(3*p*s.diff(q,y)-6*s.diff(p,y)*q)
zero(J+1); zero(W-(-15*x**3-9*x*x+3*y)); zero(V+6*x)
# Monic rescaling of W changes det of the auxiliary field by -1/15.
N,T=norm_data(W/(-15),V)
zero(N+216*y/5); zero(T-36)
zero(s.diff(N,y)+s.Rational(6,5)*T)
# Sharp all-r actual automorphism: r=min(n,m), not r<min(n,m).
p=x**r+y; q=p*p+x
zero(s.diff(p,x)*s.diff(q,y)-s.diff(p,y)*s.diff(q,x)+1)
W=r*p*s.diff(q,x)-2*r*s.diff(p,x)*q
zero(W-(r*y-r*(2*r-1)*x**r))
print('PASS: universal all-r/all-k kernel, root-order and cofactor identities.')
print('PASS: ramified projection, repeated fiber, persistent repeated W component.')
print('PASS: wrong-index mutation and actual middle-coefficient Keller control.')
print('PASS: sharp actual all-r binomial boundary; no general binomial selector inferred.')
