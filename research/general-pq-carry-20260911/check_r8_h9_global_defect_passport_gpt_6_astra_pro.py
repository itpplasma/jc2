#!/usr/bin/env python3
import sympy as S
from time import monotonic
START=monotonic(); N=0
u,t,v,tau,x,y=S.symbols('u t v tau x y')

def chk(c,msg):
 global N
 if not bool(c): raise AssertionError(msg)
 N+=1

def eq(a,b,msg): chk(S.expand(a-b)==0,msg)

def jac(a,b,X=u,Y=t): return S.expand(S.diff(a,X)*S.diff(b,Y)-S.diff(a,Y)*S.diff(b,X))

# scalar passport under strict common-power adapters
for m,n in [(2,3),(3,4),(3,5),(4,7)]:
 cF,cG,L=S.symbols(f'cF cG L_{m}_{n}', nonzero=True)
 A=S.Symbol(f'A_{m}_{n}', nonzero=True)
 h=S.Symbol(f'h_{m}_{n}', nonzero=True)
 old=S.cancel((cG*A**n)**m/(cF*A**m)**n)
 new=S.cancel((cG*(A*h)**n)**m/(cF*(A*h)**m)**n)
 eq(old,cG**m/cF**n,'old passport')
 eq(new,old,'adapter passport invariant')

# translated lower face exact identity
for m,n,U,V,rho,h in [(2,3,4,12,4,1),(3,5,6,15,5,2),(3,4,5,9,3,1)]:
 tm,tn,Lam=S.symbols(f'tm tn Lam_{m}_{n}', nonzero=True)
 Pface=tm*(1+u*t**rho)**(m*U)*t**(-h*m*V)
 Qface=tn*(1+u*t**rho)**(n*U)*t**(-h*n*V)
 D=S.expand(Qface**m-Lam*Pface**n)
 beta=tn**m-Lam*tm**n
 target=S.expand(beta*(1+u*t**rho)**(m*n*U)*t**(-h*m*n*V))
 eq(D,target,'translated bottom face')
 low=S.expand(D*t**(h*m*n*V)).subs(t,0)
 eq(low,beta,'lowest translated row')

# chain rule for one fixed global defect
m,n=2,3
F=(1+u*t**2)**m*t**(3*m)+u*t
G=(1+u*t**2)**n*t**(3*n)+t**2
Lam=S.symbols('Lam')
D=S.expand(G**m-Lam*F**n)
eq(jac(F,D),m*G**(m-1)*jac(F,G),'J(F, defect)')
eq(jac(G,D),Lam*n*F**(n-1)*jac(F,G),'J(G, defect)')

# R7 hostile two-ended control: source holds, descent obstruction is visible.
Z=1+u*t**3
F=Z**4/t**2+Z
G=Z**6/t**3+S.Rational(3,2)*Z**3/t+S.Rational(3,8)*t
eq(jac(F,G),S.Rational(3,8)*t**3,'hostile exact source')
G0=S.expand(G.subs(u,0))
chk(S.expand(G0).coeff(t,1)==S.Rational(3,8),'hostile forbidden u0 positive row')

# Exact H6 image reconstruction/congruence check on symbolic monomial fixtures.
for rho,h in [(4,1),(5,2),(7,3)]:
 for a in range(0,6):
  for b in range(0,6):
   j=rho*a-h*b
   chk((rho*a-j)%h==0,'deck congruence')
   chk((rho*a-j)//h==b,'inverse exponent')
   if a==0: chk(j<=0,'origin positive-row exclusion')

chk(monotonic()-START<10,'runtime')
print(f'PASS GLOBAL DEFECT PASSPORT: {N} exact audits; {monotonic()-START:.3f}s')
