#!/usr/bin/env python3
"""Exact independent source controls; finite ranks do not prove rigidity."""
import sympy as S
x,y,t=S.symbols('x y t')
def zero(f):
 assert S.expand(f)==0,f
def jac(P,Q):
 return S.expand(S.diff(P,x)*S.diff(Q,y)-S.diff(P,y)*S.diff(Q,x))
def wr(P,Q):
 n=S.degree(P,x); m=S.degree(Q,x)
 return S.expand(n*P*S.diff(Q,x)-m*S.diff(P,x)*Q)
# Proper-power Wronskians and the claimed Jacobian identity.
controls=[(x**2+y,x**3+S.Rational(3,2)*x*y,3*y**2),
 (x**4+x*y,x**6+S.Rational(3,2)*x**3*y+S.Rational(3,8)*y**2,-S.Rational(9,4)*y**3)]
for P,Q,c in controls:
 n=S.degree(P,x); m=S.degree(Q,x); w=n+m-1
 zero(wr(P,Q)-c)
 zero(jac(P,Q)+S.diff(c,y)/w)
 # Check depression transport in the actual source, including its Jacobian.
 Ps=P.subs(x,x+y**2); Qs=Q.subs(x,x+y**2)
 zero(wr(Ps,Qs)-c)
 zero(jac(Ps,Qs)-jac(P,Q))
 # Independent full linearized coefficient matrix at c != 0.
 P1=P.subs(y,1); Q1=Q.subs(y,1)
 pp=S.symbols('p0:'+str(n-1)); qq=S.symbols('q0:'+str(m-1))
 p=sum(a*x**i for i,a in enumerate(pp))
 q=sum(a*x**i for i,a in enumerate(qq))
 variation=S.expand(n*p*S.diff(Q1,x)+n*P1*S.diff(q,x)-m*S.diff(p,x)*Q1-m*S.diff(P1,x)*q)
 rows=S.Poly(variation,x).all_coeffs()
 mat,_=S.linear_eq_to_matrix(rows,pp+qq)
 assert mat.rank()==n+m-2
# c=0 has a nontrivial deformation, so the nonzero-c hypothesis matters.
zero(S.diff(wr((x**2+t)**2,(x**2+t)**3),t).subs(t,0))
assert S.diff((x**2+t)**2,t).subs(t,0)!=0
# Actual Keller pair outside the producer hypothesis, with both degrees >=2.
P=x**2+y; Q=P**2+x
zero(jac(P,Q)+1)
zero(wr(P,Q)-(2*y-6*x**2))
assert S.degree(wr(P,Q),x)>0
# Dropping the n,m >= 2 condition invalidates the exclusion.
P=x; Q=x**3+y
zero(jac(P,Q)-1);zero(wr(P,Q)+3*y)
print('PASS: exact proper-power Wronskians, source transport and Jacobian identities.')
print('PASS: full tangent ranks at nonzero W; zero-W deformation and two hypothesis mutations.')
