#!/usr/bin/env python3
"""Exact continuation oracle for the nonzero-m three-location theorem.
Predictions: every identity is zero; the d=3 imaginary defect is coprime
to t^2+1; all controls survive. No Groebner bases. The written p-adic proof,
not these regressions, is uniform.
"""
import time
import sympy as s
start=time.perf_counter();count=0

def check(label,condition):
 global count
 if not bool(condition):
  print('FAIL',label)
  raise AssertionError(label)
 print('PASS',label)
 count+=1

def zero(label,expr):check(label,s.cancel(expr)==0)

y,a,t,f,g,d,z,m,b=s.symbols('y a t f g d z m b')
# Independent m!=0 contact jet from the original square equation.
x,Q1,Q2,A2,A3=s.symbols('x Q1 Q2 A2 A3', nonzero=True)
q=Q1*(y-a)+Q2*(y-a)**2
A=A2*(y-a)**2+A3*(y-a)**3
B=m*q/4-b*y/6
E=s.Poly(s.expand((6*(A-q*q/4+B)**2-4*y*A*s.diff(A,y)-6*B*B+b*y*q*q).subs(y,a+x)),x)
A2v=s.Rational(3,4)*Q1**2
zero('m!=0 contact order two',E.nth(2).subs(A2,A2v))
A3v=s.solve(E.nth(3).subs(A2,A2v),A3)[0]
zero('m!=0 cubic contact jet',A3v-(s.Rational(3,2)*Q1*Q2+3*Q1**3*(m-3*a*Q1)/(4*b*a)))
Tc=s.cancel((4*A-q*q+2*m*q-4*b*y)/(8*y*A)).subs({A2:A2v,A3:A3v}).subs(y,a+x)
zero('m!=0 full simple principal part',s.limit(s.diff(x*x*Tc,x),x,0)-(4*b*Q2/(3*Q1**3)+m/(a*Q1)-2))
# q'(0)=0 and the two contact Laurent coefficients.
zv=-g*a/(1+f*a)
zero('marked q derivative',1/a+f+g/zv)
zero('contact separation with d=f+g+1', (a-zv).subs(a,1+t)-(1+t)*(f+g+1+f*t)/(1+f*(1+t)))
T=t*t*y*y/((y-(1+t))**2*(y-1))
zero('residue beta',s.limit((y-1)*T,y,1)-1)
zero('contact leading coefficient',s.limit((y-(1+t))**2*T,y,1+t)-(1+t)**2*t)
zero('contact residue',s.diff(t*t*y*y/(y-1),y).subs(y,1+t)-(t*t-1))
M=t*t+1+2*f*(1+t)**2+2*g*(1+t)*t*(1+f*(1+t))/(d+f*t)
Q=s.expand((t*t+1+2*f*(1+t)**2)*(d+f*t)+2*g*(1+t)*t*(1+f*(1+t)))
zero('denominator clearance',M-Q/(d+f*t))
Qt=s.expand(Q.subs(g,d-f-1).subs(d,3*t**4))
N=s.cancel(Qt/t)
check('Q divisible by t',s.Poly(Qt,t).nth(0)==0)
check('N is integral polynomial',s.Poly(N,t,f).domain==s.ZZ)
zero('N constant',N.subs(t,0)+3*f+2)
zero('N unit when f=-1',N.subs({t:0,f:-1})-1)
zero('D factorization',3*t**4+f*t-t*(3*t**3+f))
for F in range(1,5):
 for G in range(1,5):
  Z=zv.subs({f:F,g:G,a:1+t}); A=1+t; D=F+G+1
  mm=(-A)*(-1)**F*(-Z)**G
  qa=(A-1)**F*(A-Z)**G
  target=-(-1/t)**F*(s.Integer(G)/(D+F*t))**G
  zero(f'm source elimination {F},{G}',mm/(A*qa)-target)
  left=(-1)**(F+1)*G**G
  right=t**F*(D+F*t)**(G-1)*Q.subs({f:F,g:G,d:D})
  zero(f'polynomial master equation {F},{G}',t**F*(D+F*t)**G*(target-M.subs({f:F,g:G,d:D}))-(left-right))
Q3=Q.subs({f:1,g:1,d:3})
defect=s.rem(t*Q3-1,t*t+1,t)
print('d3 imaginary master defect:',defect)
check('d3 imaginary branch excluded',s.gcd(defect,t*t+1)==1)
for p in (2,3,5,7,11):
 for u in range(1,25):
  vp=0;n=2*u
  while n%p==0:vp+=1;n//=p
  check('valuation growth bound',p**(u+vp)>=2*u)
check('alpha=0 discarded by stated hypothesis only',(1+t).subs(t,-1)==0)
zero('zero derivative denominator impossible with g*alpha nonzero',(1+f*a)*zv+g*a)
X,Y=s.symbols('X Y')
def jac(P,Q):return s.expand(s.diff(P,X)*s.diff(Q,Y)-s.diff(P,Y)*s.diff(Q,X))
C=X**2*Y*(Y+1)**3;D=X*Y*(Y+1)
zero('Abhyankar bracket is C, not normalized source',jac(C,D)-C)
P=X+Y**2;Q=Y+P**3
zero('triangular automorphism survives',jac(P,Q)-1)
H=X+Y**2
zero('Jacobian-zero compositions survive',jac(H**2,H**3))
elapsed=time.perf_counter()-start
check('under60',elapsed<60)
print(f'{count} PASS, 0 FAIL; {elapsed:.3f} s. No Groebner computation.')
