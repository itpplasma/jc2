#!/usr/bin/env python3
"""Exact contact/primitive publication checks, not full H10 emptiness.
Predictions: A is triangular and sourced; B has three simple source roots;
the printed corrected primitives solve their ODE and the previous ones do not.
Uses independent linear reconstruction and direct Jacobian differentiation.
"""
from __future__ import annotations
import json, signal, time
from pathlib import Path
import sympy as s
start=time.perf_counter()
count=0

def alarm(_a,_b):
    raise TimeoutError('45 second cap')
signal.signal(signal.SIGALRM,alarm)
signal.alarm(45)

def check(label, test):
    global count
    if not bool(test):
        raise AssertionError(label)
    count+=1
    print('PASS:',label)

def zero(label, expr):
    check(label,s.cancel(expr)==0)

def choose(q,k):
    return s.prod(q-j for j in range(k))/s.factorial(k)

def omega(P,Q,m,n):
    return s.expand(P*Q+n*X*s.diff(P,X)*Q-m*X*P*s.diff(Q,X))

X,b,q,m=s.symbols('X b q m')
P=X-1
coef={4:s.Integer(1)}
for j in range(4,0,-1):
    coef[j-1]=s.cancel(-coef[j]*(m*j-1)/(m*(5-j)))
Q=sum(coef[j]*X**j for j in range(5))
zero('A symbolic contact',omega(P,Q,m,4*m-1)+coef[0])
zero('A truncation',Q-sum((-1)**k*choose(4-1/m,k)*X**(4-k) for k in range(5)))
Ck=[s.expand(sum(choose(q,k-i)*s.binomial(k-i,i)*b**i
                 for i in range(k//2+1))) for k in range(7)]
PB=X**2+X+b
QB=sum(Ck[k]*X**(5-k) for k in range(6))
mq=1/(5-2*q)
zero('B symbolic contact',omega(PB,QB,mq,q*mq)-b*Ck[5]+6*mq*Ck[6]*X)
p=s.cancel(Ck[6]/choose(q,3)); r=s.cancel(Ck[5]/choose(q,3))
zero('B source resultant',s.resultant(p,r,b)+(q-4)*(q-3)**2*(2*q-3)**2*(2*q-1)/6000)
zero('B discriminant',s.discriminant(p,b)-(q-4)*(q-3)**2*(2*q-5)**2*(2*q-3)/400)
zero('B zero stratum',p.subs(b,0)-(q-3)*(q-4)*(q-5)/120)
zero('B repeated root stratum',p.subs(b,s.Rational(1,4))-(2*q-5)*(2*q-3)*(2*q-1)/960)
u,v=s.symbols('u v')
PG=X**2+u*X+v
unknown=s.symbols('a0:5')
QG=X**5+sum(unknown[j]*X**j for j in range(5))
op=omega(PG,QG,3,7)
sol={}
for j in range(4,-1,-1):
    row=s.expand(op.subs(sol)).coeff(X,j+2)
    pivot=row.coeff(unknown[j])
    zero('independent B pivot '+str(j),pivot-3*(5-j))
    sol[unknown[j]]=s.cancel(-(row-pivot*unknown[j])/pivot)
QG=s.expand(QG.subs(sol))
zero('B omitted u=0 stratum has zero source',QG.subs({u:0,X:0}))
zero('B independent truncation',QG.subs({u:1,v:b})-QB.subs(q,s.Rational(7,3)))
z,a=s.symbols('z a'); relation=2*a*a-5*a+5
reports=[]
for family,H,e in [('A',z*(z-1)**4*(z-a),4),('B',z*(z-1)**5,5)]:
    red=(lambda f:s.rem(s.expand(f),relation,a)) if family=='A' else s.expand
    if family=='A':
        vrs=s.symbols('v0:8')
        r3=vrs[0]+vrs[1]*a;r2=vrs[2]+vrs[3]*a;r1=vrs[4]+vrs[5]*a;C=vrs[6]+vrs[7]*a
        expected=z**4-2*(a+4)*z**3/3+(3*a+5)*z**2/2-5*(a+1)*z/6
        expectedC=-5*(a+1)/6
        old=z**4-(a+4)*z**3+(a+9)*z**2/2+(3*a-3)*z/2;oldC=(3*a-3)/2
    else:
        vrs=s.symbols('r3 r2 r1 C');r3,r2,r1,C=vrs
        expected=z**4-s.Rational(10,3)*z**3+s.Rational(35,9)*z**2-s.Rational(14,9)*z
        expectedC=-s.Rational(14,9)
        old=z**4-5*z**3+s.Rational(15,2)*z**2-s.Rational(7,2)*z;oldC=-s.Rational(7,2)
    R=z**4+r3*z**3+r2*z**2+r1*z
    equations=[]
    for c in s.Poly(s.expand(3*H*s.diff(R,z)-2*s.diff(H,z)*R-C*H),z).all_coeffs():
        equations.extend(s.Poly(red(c),a).all_coeffs())
    ans=s.solve(equations,vrs,dict=True)
    check(family+' unique linear reconstruction',len(ans)==1)
    R=s.expand(R.subs(ans[0]));C=s.expand(C.subs(ans[0]))
    zero(family+' printed R agrees',red(R-expected))
    zero(family+' printed source agrees',red(C-expectedC))
    zero(family+' cleared ODE',red(3*H*s.diff(R,z)-2*s.diff(H,z)*R-C*H))
    check(family+' old printed primitive rejected',red(3*H*s.diff(old,z)-2*s.diff(H,z)*old-oldC*H)!=0)
    check(family+' H and R simple at zero',red(s.diff(H,z).subs(z,0))!=0 and red(s.diff(R,z).subs(z,0))!=0)
    if family=='A':
        zero('A source unit at both label roots',red(C*s.invert(C,relation,a)-1))
    reports.append({'family':family,'R':str(R),'C':str(C),'L':2*e-3})
eta,T=s.symbols('eta T')
for family,mm,nn,PP,QQ in [('A',2,7,P,Q.subs(m,2)),('B',3,7,PB,QB.subs(q,s.Rational(7,3)))]:
    relationB=162*b**3-162*b**2+45*b-4
    red=(lambda f:s.rem(s.expand(f),relationB,b)) if family=='B' else s.expand
    C=red(PP.subs(X,0)*QQ.subs(X,0))
    FF=s.expand(eta*T*PP.subs(X,eta**nn*T**(nn-mm)))
    GG=s.expand(T*QQ.subs(X,eta**nn*T**(nn-mm)))
    J=s.expand(s.diff(FF,eta)*s.diff(GG,T)-s.diff(FF,T)*s.diff(GG,eta)-C*T)
    for exp,c in s.Poly(J,eta,T).terms():
        zero(family+' direct sourced Jacobian '+str(exp),red(c))
    num=X*PP**nn;den=QQ**mm
    zero(family+' derivative of contact map',red(s.diff(num,X)*den-num*s.diff(den,X)-C*PP**(nn-1)*QQ**(mm-1)))
    rr=s.degree(PP,X);dd=s.degree(QQ,X)
    check(family+' retained degree one at zero',dd*mm==rr*nn+1)
    check(family+' complete ramification count',rr*(nn-1)+dd*(mm-1)+rr+dd-1==2*dd*mm-2)
signal.alarm(0)
report={'status':'PASS','checks':count,'seconds':round(time.perf_counter()-start,3),
        'primitives':reports,'scope':'Contact classification and primitive repair only; full A/B OPEN.'}
Path(__file__).with_suffix('.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
