#!/usr/bin/env python3
"""Exact checks for the odd critical map Z. No Groebner bases.
Predictions: equations (4)-(6) vanish identically; reduced exact examples have
deg Z=2 ell; local pole/zero models reproduce the stated ramification orders.
Finite examples are regressions only; the proof is algebraic in the note.
"""
import time
import sympy as s

START=time.perf_counter(); COUNT=0
x,y=s.symbols('x y')

def check(label,cond):
    global COUNT
    if not bool(cond):
        print('FAIL',label); raise AssertionError(label)
    COUNT+=1; print('PASS',label)

def zero(label,e): check(label,s.cancel(e)==0)

# Direct functional identity, with Z an independent function.
Zf=s.Function('Z')(x)
Tf=1/(2*x*(Zf+x))
Jf=x*s.diff(Tf,x)+Tf+2*x*x*Tf*Tf
zero('chain-rule critical identity',Jf+s.diff(Zf,x)/(2*(Zf+x)**2))
Rf=Zf/(Zf+x)
zero('R dictionary',Rf-(1-2*x*x*Tf))

# Independent algebra in P,N,D with generic jets.
P,N,Pp,Np=s.symbols('P N Pp Np')
D=P-2*y*N
Z=D/(2*x*N)
# Substitute y=x^2 only after differentiating polynomial data by y.
Zx=s.cancel(Z.subs(y,x*x))
# encode d/dx P(x^2)=2x Pp etc by an independent jet replacement
raw=s.diff(Zx,x)
# SymPy treated P,N as symbols; replace via a hand-derived derivative.
Zxprime=s.cancel(((Pp-2*N-2*y*Np)*2*x)*(2*x*N)-D*(2*N+4*x*x*Np)/(1) )
Zxprime=s.cancel(Zxprime/(2*x*N)**2).subs(y,x*x)
T=N/P
Ty=(Np*P-N*Pp)/P**2
J=2*y*Ty+T+2*y*T*T
rhs=s.cancel(-Zxprime/(2*(P/(2*x*N))**2)).subs(y,x*x)
zero('P,N critical identity',rhs-J.subs(y,x*x))
zero('Z+x algebra',s.cancel(Zx+x-P/(2*x*N)))

# Exact reduced rational families. p0!=0 and gcd(P,N)=1 by construction.
for ell in range(3,9):
    th=s.Rational(ell+1,ell+2)
    P0=y**ell+2*y+1
    N0=th*y**(ell-1)+y**2
    g=s.gcd(P0,N0)
    if g!=1:
        # deterministic perturbation, still preserving y^2|N
        N0=th*y**(ell-1)+3*y**2
    check(f'gcd fixture ell={ell}',s.gcd(P0,N0)==1)
    D0=s.expand(P0-2*y*N0)
    num=s.Poly(D0.subs(y,x*x),x)
    den=s.Poly(2*x*N0.subs(y,x*x),x)
    check(f'reduced fixture ell={ell}',s.gcd(num,den).degree()==0)
    check(f'degree numerator ell={ell}',num.degree()==2*ell)
    check(f'degree denominator ell={ell}',den.degree()==2*ell-1)
    z=s.cancel(num.as_expr()/den.as_expr())
    zero(f'oddness ell={ell}',z.subs(x,-x)+z)
    check(f'infinity local degree one ell={ell}',
          s.degree(num.as_expr(),x)-s.degree(den.as_expr(),x)==1)

# Local pole order r>=2: T=c/(y-a)^r gives Z' nonzero at either lift.
a=s.Integer(4); x0=s.Integer(2); c=s.Integer(3)
for r in range(2,7):
    Tloc=c/(x*x-a)**r
    Zloc=s.cancel(1/(2*x*Tloc)-x)
    # Z+x has exact order r at x0, while Z' has nonzero value -1.
    u=s.symbols('u')
    ser=s.series((Zloc+x).subs(x,x0+u),u,0,r+2).removeO().expand()
    check(f'pole order translates to Z+x order r={r}',
          s.Poly(ser,u).as_dict().get((r,),0)!=0 and
          all(s.Poly(ser,u).as_dict().get((j,),0)==0 for j in range(r)))
    zero(f'contact-like pole is unramified r={r}',s.diff(Zloc,x).subs(x,x0)+1)

# Simple residue-one pole: the linear term of Z+x is exactly u and cancels -x.
Tloc=1/(x*x-a)
Zloc=s.cancel(1/(2*x*Tloc)-x)
zero('residue-one simple pole critical derivative',s.diff(Zloc,x).subs(x,x0))
check('residue-one simple pole has simple ramification',
      s.diff(Zloc,x,2).subs(x,x0)!=0)

# Zero of T of order g at nonzero alpha -> ramified pole of Z, J zero order g-1.
u=s.symbols('u')
for g in range(1,6):
    # use y-alpha=(x-x0)(x+x0), hence exact local zero order g
    Tloc=(x*x-a)**g
    Zloc=s.cancel(1/(2*x*Tloc)-x)
    Jloc=s.cancel(x*s.diff(Tloc,x)+Tloc+2*x*x*Tloc*Tloc)
    # ord J at x0
    js=s.series(Jloc.subs(x,x0+u),u,0,g+2).removeO().expand()
    poly=s.Poly(js,u)
    first=min(k[0] for k,v in poly.terms() if v!=0)
    check(f'T zero gives J order g-1, g={g}',first==g-1)
    # 1/Z is a local parameter to power g; derivative criterion confirms map ramification g-1.
    invz=s.cancel(1/Zloc)
    iz=s.series(invz.subs(x,x0+u),u,0,g+2).removeO().expand()
    p=s.Poly(iz,u)
    firstz=min(k[0] for k,v in p.terms() if v!=0)
    check(f'Z pole local degree g={g}',firstz==g)

check('under 55 seconds',time.perf_counter()-START<55)
print(f'{COUNT} PASS, 0 FAIL; {time.perf_counter()-START:.3f} seconds')
