#!/usr/bin/env python3
"""Exact symbolic identities for the (2,3) two-critical-value necessity theorem.
No possible Keller pair is manufactured by checking these necessary identities.
"""
import sympy as s
import json

t,A,C,lam,mu,nu,R,kappa=s.symbols('t A C lam mu nu R kappa')
d=s.symbols('d1:7'); e=s.symbols('e1:7')
checks=0

def ck(x):
    global checks
    assert x
    checks+=1

def tr(f,n):return s.series(f,t,0,n).removeO().expand()

# Independently solve F(S,w)=H^2 in the coefficient ring, H=1/t.
h=s.Integer(1)
for k in range(1,7):
    base=tr(h*h+C*t*t+sum(d[j-1]*t**(j+2)*tr((h-A*t)**(-j),7-j) for j in range(1,5)),k+1)
    h+=-base.coeff(t,k)*t**k/2
    ck(tr(h*h+C*t*t+sum(d[j-1]*t**(j+2)*tr((h-A*t)**(-j),7-j) for j in range(1,5)),k+1).coeff(t,k)==0)

g=tr(h**3+(3*C/s.Integer(2)+lam)*h*t*t+(mu+3*d[0]/2)*t**3+sum(e[j-1]*t**(j+3)*tr((h-A*t)**(-j),4-j) for j in range(1,4)),7)
ck(g.coeff(t,0)==1);ck(g.coeff(t,1)==0);ck(g.coeff(t,2)==lam);ck(g.coeff(t,3)==mu)
# At every marked point all d_j=R^j D_j and e_j=R^j E_j vanish.
zero={v:0 for v in d+e}
ck(s.expand(g.coeff(t,4).subs(zero)+(3*C*C+4*lam*C)/8)==0)
ck(s.expand(g.coeff(t,5).subs(zero))==0)
ck(s.expand(g.coeff(t,6).subs(zero)+(C**3+lam*C*C)/8)==0)
# Exact implicit-derivative prefactor kappa R/((S-A)^2 F_S).
fs=2*h/t-sum(j*d[j-1]*t**(j+1)*tr((h-A*t)**(-j-1),6-j) for j in range(1,5))
factor=tr(kappa*R*t*t/(h-A*t)**2/fs,6)
ck(s.expand(factor.coeff(t,3)-kappa*R/2)==0)
ck(s.expand(factor.coeff(t,4)-kappa*R*A)==0)
ck(s.expand(factor.coeff(t,5)-kappa*R*(3*A*A+s.Rational(3,2)*C)/2)==0)

# Critical-value separation and common elliptic pencil.
Delta=s.symbols('Delta');cp=-2*lam/3+Delta/2;cm=-2*lam/3-Delta/2
M=lambda c:(c**3+lam*c*c)/8
level=lambda c:-c*(c/2+lam)**2
ck(s.factor(-M(cp)+M(cm))==-Delta**3/32)
ck(s.factor(level(cp)-level(cm))==-Delta**3/16)
U,V,c,ss=s.symbols('U V c ss')
curve=(U-c)*(U+c/2+lam)**2
pencil=U**3+2*lam*U**2+(lam**2+2*nu)*U-c*(c/2+lam)**2
ck(s.rem(s.expand(curve-pencil),3*c*c+4*lam*c+8*nu,c)==0)
# Normalized cubics, both nodes, and common pencil levels.
for cc in (s.Integer(1),s.Integer(-1)):
    pp=ss*ss+cc;gg=ss**3+3*cc*ss/2
    ck(s.expand(gg*gg-pp**3+3*pp/4)==-cc/4)
    f=V*V-(U-cc)*(U+cc/2)**2
    node={U:-cc/2,V:0}
    ck(f.subs(node)==0)
    ck(s.diff(f,U).subs(node)==0 and s.diff(f,V).subs(node)==0)
    ck(s.det(s.hessian(f,(U,V))).subs(node)!=0)
# A nonempty necessary-data locus: the two-critical-value condition alone
# is not a contradiction. This polynomial is NOT asserted to give a pair.
w=s.symbols('w');D=8*w*(w-1)+1;R0=w-s.Rational(1,2);kap=-4
ck(s.expand(s.diff(D,w)+4*kap*R0)==0)
ck(D.subs(w,0)==1 and D.subs(w,1)==1 and D.subs(w,s.Rational(1,2))==-1)
ck(s.rem(D*D-1,R0*w*(w-1),w)==0)
# Exact etale self-map, used for existence transfer, NEVER as a source automorphism.
q=s.symbols('q');z=2*w-1;rr=w*(w-1)/q**2
qp=2*q*z;wp=z*z;rp=rr
br=lambda f,g:s.cancel(q*q*(s.diff(f,q)*s.diff(g,w)-s.diff(f,w)*s.diff(g,q)))
ck(s.cancel(qp*qp*rp-wp*(wp-1))==0)
ck(s.expand(br(qp,wp)-2*qp*qp)==0)
ck(s.expand(br(qp,rp)-2*(2*wp-1))==0)
ck(s.expand(br(wp,rp)-4*qp*rp)==0)
Rfun=s.Function('R')(w)
Rnew=2*z*Rfun.subs(w,wp)
ck(s.simplify(s.diff(wp,w)*Rfun.subs(w,wp)-2*Rnew)==0)
print(json.dumps({'status':'PASS' ,'symbolic_assertions':checks,
 'scope':'formal coefficient, nodal-pencil and exact marked-polynomial identities; no bracket-one existence claim'},indent=2))
