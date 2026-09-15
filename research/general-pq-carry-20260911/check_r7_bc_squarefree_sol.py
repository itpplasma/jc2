#!/usr/bin/env python3
"""Exact regressions for r7-bc-squarefree-gpt-5-6-sol-20260915.md.
No Groebner bases, numerical root decisions, network access, or external CAS.
Uniform statements are proved in the note; finite loops are regressions.
"""
import sympy as s

y,t,m,b,c,lam=s.symbols('y t m b c lam')
count=0

def ck(name,x):
    global count
    if not bool(x): raise AssertionError(name)
    count+=1

def z(name,x): ck(name,s.cancel(s.expand(x))==0)

def F(d): return (6-8*d)*lam**2-3*lam+s.Rational(3,8)
def red(x,d): return s.rem(s.expand(x),F(d),lam)

def defs(A,q,mv,bv,cv):
    B=mv*q/4-bv*y/6
    E=s.expand(6*(A-q**2/4+B)**2-4*y*A*s.diff(A,y)-6*B**2+bv*y*q**2+mv*cv*y**2*q+2*bv*cv*y**3)
    V=s.expand(s.Rational(3,8)*q**4-s.Rational(3,4)*mv*q**3+s.Rational(3,2)*bv*y*q**2+mv*cv*y**2*q+2*bv*cv*y**3)
    M=s.expand(4*y*s.diff(A,y)-6*A+3*q**2-3*mv*q+2*bv*y)
    return E,V,M

def trace_weights(P):
    """Tr(y^j/P') in QQ[y]/P via exact quotient multiplication."""
    P=s.Poly(P,y,domain=s.QQ); n=P.degree(); mon=P.monic(); inv=s.invert(P.diff(),P)
    coeff=[mon.nth(i) for i in range(n)]
    powers=[s.Integer(n)]
    for k in range(1,n):
        v=-k*mon.nth(n-k)-sum(mon.nth(n-j)*powers[k-j] for j in range(1,k))
        powers.append(s.cancel(v))
    vec=[inv.nth(i) for i in range(n)]; out=[]
    for _ in range(2*n+2):
        out.append(s.cancel(sum(vec[i]*powers[i] for i in range(n))))
        top=vec[-1]; vec=[s.Integer(0)]+vec[:-1]; vec=[vec[i]-top*coeff[i] for i in range(n)]
    return out

def tr(num,w):
    p=s.Poly(s.expand(num),y)
    return s.expand(sum(p.nth(i)*w[i] for i in range(p.degree()+1))) if not p.is_zero else s.Integer(0)

# Ambient identity and cofactor warning.
A,q,Ap,qp=s.symbols('A q Ap qp')
B=m*q/4-b*y/6
Es=6*(A-q**2/4+B)**2-4*y*A*Ap-6*B**2+b*y*q**2+m*c*y**2*q+2*b*c*y**3
V=s.Rational(3,8)*q**4-s.Rational(3,4)*m*q**3+s.Rational(3,2)*b*y*q**2+m*c*y**2*q+2*b*c*y**3
M=4*y*Ap-6*A+3*q**2-3*m*q+2*b*y
z('square=V-AM',Es-V+A*M)
G=2*m-4*b*t-s.Rational(8,3)*m*c*t**2-s.Rational(16,3)*b*c*t**3; f=t*G
Vp=s.diff(V,y)+s.diff(V,q)*qp
z('ambient derivative',Vp.subs({y:f,q:G},simultaneous=True)-s.Rational(3,8)*G**2*(qp*s.diff(f,t)-s.diff(G,t)))
a=t**2-1; H=a*(t+2)
z('cofactor derivative',s.rem(s.diff(H,t),a,t)-(2+4*t))

# Slope degree thresholds and leading scalar identity.
for d in range(3,31):
    for N,omit in ((2*d,4),(2*d-1,2)):
        r=N-omit
        ck('slope degree',4+N+r>4*d-1)
        ck('sharp one less',4+N+r-1==4*d-1)
    z('leading scalar',red(lam*((8*d-6)*lam+3)-s.Rational(3,8),d))

# All-degree zero-prefix control: exact residual, squarefreeness, first trace.
for d in range(3,10):
    N=2*d-1; A=lam*y**(2*d)+y**2+y; q=y**d
    E,V,M=defs(A,q,0,1,1)
    K=(8*d-4)*lam+3; J=(8*d-6)*lam+s.Rational(3,2)
    expected=-K*y**(2*d+2)-J*y**(2*d+1)-2*y**4
    z('residual formula',red(E,d)-expected)
    P=s.Poly(s.cancel(V/y**3),y,domain=s.QQ); U=s.cancel(A/y)
    ck('P squarefree',s.gcd(P,P.diff()).degree()==0)
    bad=-s.Rational((N-1)**(N-1),N**N)
    ck('U squarefree at leading roots',F(d).subs(lam,bad)!=0)
    z('K nonzero certificate',F(d).subs(lam,-s.Rational(3,8*d-4))-s.Rational(3*(d*d-d+1),2*(2*d-1)**2))
    w=trace_weights(P); ep=s.diff(s.cancel(expected/y**3),y)
    for k in range(2*d-2): z('zero prefix',tr(y**k*ep,w))
    z('first trace',tr(y**(2*d-2)*ep,w)+s.Rational(8,3)*N*K)

# Triangular trace transform on formal residual rows.
for d in range(3,7):
    rows={j:s.Symbol(f'e{j}') for j in range(4,2*d+1)}
    E=sum(rows[j]*y**j for j in rows)
    for mv in (0,1):
        _,V,_=defs(lam*y**(2*d)+y**2+y-s.Rational(mv**2,4),y**d+mv,mv,1,1)
        sh=3 if mv==0 else 0; P=s.Poly(s.cancel(V/y**sh),y,domain=s.QQ); n=P.degree()
        h=[s.Integer(1)]
        for r in range(1,2*d-3): h.append(s.cancel(-sum(P.nth(n-i)/P.LC()*h[r-i] for i in range(1,r+1))))
        w=trace_weights(P); der=s.diff(s.cancel(E/y**sh),y)
        for j in range(4,2*d+1):
            got=tr(y**(4*d-j)*der,w)
            want=s.Rational(8,3)*sum((ell-sh)*rows[ell]*h[ell-j] for ell in range(j,2*d+1))
            z('triangular row',got-want)

# Mason m=0 control: K squarefree and exact radical degree.
G0=-4*t-s.Rational(16,3)*t**3
for d in range(3,11):
    K=s.Poly(t**d*G0**(d-1)-1,t,domain=s.QQ); X=s.Poly(t**d*G0**(d-1),t,domain=s.QQ)
    ck('K degree',K.degree()==4*d-3); ck('K squarefree',s.gcd(K,K.diff()).degree()==0)
    radX=X.exquo(s.gcd(X,X.diff())); ck('rad X degree',radX.degree()==3)
    ck('Mason slack',max(X.degree(),K.degree())<radX.degree()+K.degree())

print(f'TOTAL: {count} PASS, 0 FAIL')
print('Scope: regressions for stated lemmas; terminal squarefree bc!=0 sector OPEN.')
