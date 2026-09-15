#!/usr/bin/env python3
"""R6-2 checker. Predictions BEFORE execution:
(1) discriminant 12d; rational-root exception d=3r^2;
(2) original square retains both homogeneous roots and the degree-zero family;
(3) hostile control brackets are C, 0, 1;
(4) L3 annihilates all quartic branches, with the stated generic and v=24 tops;
(5) implicit-series oracle agrees; the smaller degree ansatz fails;
(6) reversible dilation, exact local order loss three, retained squarefree
    controls, d9 profile count, and the imported m=0 operator all check.
Finite examples are regressions, not universal proofs. No Groebner bases.
"""
import signal
import time
import sympy as sp

START = time.monotonic()
COUNT = 0

def timeout_handler(signum, frame):
    raise TimeoutError("58-second checker cap exceeded")

if hasattr(signal, "SIGALRM"):
    signal.signal(signal.SIGALRM, timeout_handler)
    signal.alarm(58)

def check(name, test):
    global COUNT
    if not bool(test):
        print("FAIL", name)
        raise AssertionError(name)
    COUNT += 1
    print("PASS", name)

def zero(expr):
    return sp.cancel(expr) == 0

def square(q, A, y, m, b, c):
    B = m*q/4-b*y/6
    return (6*(A-q*q/4+B)**2-4*y*A*sp.diff(A,y)-6*B**2
            +b*y*q*q+m*c*y*y*q+2*b*c*y**3)

a, d, th, r = sp.symbols("a d th r")
F = (6-8*d)*a*a-3*a+sp.Rational(3,8)
check("discriminant", sp.discriminant(F,a) == 12*d)
check("theta dictionary", zero(F.subs({d:3*th*th,a:1/(4*(1-2*th))})))
for sign in (-1, 1):
    check("rational exception sign "+str(sign),
          zero(F.subs({d:3*r*r,a:1/(4*(1+sign*2*r))})))
y,x,m,b = sp.symbols("y x m b")
for n in (3,4,7,12,27):
    for root in sp.solve(F.subs(d,n),a):
        check("homogeneous d=%s a=%s"%(n,root),
              zero(square(y**n,root*y**(2*n),y,0,0,0)))
check("degree-zero b-nonzero control",
      zero(square(m,-m*m/4+b*y,y,m,b,0)))
C=x*x*y*(y+1)**3
D=x*y*(y+1)
def bracket(P,Q):
    return sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x)
check("Abhyankar bracket",zero(bracket(C,D)-C))
P=x+y**5
check("composition control",zero(bracket(P**2,P**3)))
check("automorphism control",zero(bracket(P,y+P**3)-1))

# Exact all-parameter identity: coefficients stated in Lemma 2.
t, M, v, Z, u = sp.symbols("t M v Z u")
Delta=(256*y**3+(-9*v*v+336*v-384)*y*y
       +(-24*v*v+660*v+144)*y+4*v*(v*v-33*v-9))
K=(4*(v-24)*y**3+(288*v+2808)*y*y
   +(-18*v**3+639*v*v-1863*v-1620)*y
   +4*v**4-240*v**3+3456*v*v+3348*v+648)
P0=(16*(v*v-33*v-9)*(5*v**3-249*v*v+2574*v+1728)
    +8*(2*v**4-417*v**3+13491*v*v-57294*v+17496)*y
    +16*(2*v**3-141*v*v+3933*v+2916)*y*y-96*(v-24)*y**3)
P1=(-4*(v*v-33*v-9)*(5*v**4-279*v**3+3690*v*v+378*v-1296)
    -6*(14*v**5-1375*v**4+42231*v**3-388458*v*v-318114*v-69336)*y
    -12*(2*v**4-189*v**3+5349*v*v-25236*v+27864)*y*y
    -8*(4*v**3-297*v*v+6426*v-19008)*y**3+192*(v-24)*y**4)
Ps=[P0,P1,sp.Rational(3,2)*sp.diff(Delta,y)*K-Delta*sp.diff(K,y),Delta*K]
G=2*M-4*t-sp.Rational(8,3)*M*t*t-sp.Rational(16,3)*t**3
f=sp.expand(t*G)
fp=sp.diff(f,t)
W=Z**4-2*M*Z**3+4*y*Z*Z+sp.Rational(8,3)*M*y*y*Z+sp.Rational(16,3)*y**3
check("implicit quartic parametrization",
      zero(W.subs({y:f,Z:G})))
check("quartic partial at parametrization",
      zero(sp.diff(W,Z).subs({y:f,Z:G})-G*G*fp))
check("discriminant from definition",
      zero(sp.discriminant(f-y,t)-sp.Rational(4096,27)*Delta.subs(v,M*M)))
derivatives=[G-M/2]
for j in range(3):
    derivatives.append(sp.cancel(sp.diff(derivatives[-1],t)/fp))
certificate=sp.expand(sum(
    P.subs({v:M*M,y:f})*sp.cancel(Dj*fp**5)
    for P,Dj in zip(Ps,derivatives)))
check("L3 all-parameter polynomial certificate",
      sp.Poly(certificate,t,M).is_zero)

def falling(n,j):
    return sp.prod(n-i for i in range(j))
indicial=sp.factor(sum(sp.Poly(P,y).nth(j+3)*falling(d,j)
                       for j,P in enumerate(Ps)))
check("generic all-d leading coefficient",
      zero(indicial-32*(v-24)*(2*d-1)*(4*d-3)*(4*d-1)))
Ps24=[sp.expand(P.subs(v,24)) for P in Ps]
check("v=24 degrees retained",
      [sp.degree(P,y) for P in Ps24]==[2,3,4,5])
indicial24=sp.factor(sum(sp.Poly(P,y).nth(j+2)*falling(d,j)
                         for j,P in enumerate(Ps24)))
check("v=24 all-d leading coefficient",
      zero(indicial24-77760*(2*d-1)*(4*d-3)*(4*d+3)))

# Independent oracle: compute a branch from W, not from its parametrization.
# At M=1 the rational point (-10,-10) is regular.
yy0=zz0=sp.Integer(-10)
WW=W.subs({M:1,y:yy0+u})
vq0=sp.diff(W,Z).subs({M:1,y:yy0,Z:zz0})
check("implicit oracle regular point",vq0!=0)
jet=zz0
for k in range(1,8):
    residue=sp.Poly(sp.expand(WW.subs(Z,jet)),u).nth(k)
    jet-=residue/vq0*u**k
jet=sp.expand(jet)
check("implicit branch jet",all(
    sp.Poly(sp.expand(WW.subs(Z,jet)),u).nth(k)==0 for k in range(8)))
Pshift=[sp.expand(P.subs({v:1,y:yy0+u})) for P in Ps]
def Lop_local(poly):
    return sp.Poly(sp.expand(sum(Pshift[j]*sp.diff(poly,u,j)
                                for j in range(4))),u)
Ljet=Lop_local(jet-sp.Rational(1,2))
check("implicit branch differential oracle",
      all(Ljet.nth(k)==0 for k in range(5)))

# Forecasted failed small ansatz: rank at M=1 proves generic full column rank.
f1=f.subs(M,1)
Bs1=[sp.Poly(sp.cancel(Dj*fp**5).subs(M,1),t).as_expr()
     for Dj in derivatives]
tags=[(j,k) for j in range(4) for k in range(j+3)]
cols=[sp.Poly(sp.expand(Bs1[j]*f1**k),t) for j,k in tags]
mat=sp.Matrix([[col.nth(i) for col in cols] for i in range(27)])
check("failed lower-degree ansatz retained",mat.rank()==18)


# Theorem 3: reversible scaling, local orders, and profile consequences.
rho,eta,Y,QQ,AA,Ader,MM=sp.symbols("rho eta Y QQ AA Ader MM", nonzero=True)
yy,qq,aa,ad,mm,bb,cc=sp.symbols("yy qq aa ad mm bb cc")
Vformal=(sp.Rational(3,8)*qq**4-sp.Rational(3,4)*mm*qq**3
         +sp.Rational(3,2)*bb*yy*qq**2+mm*cc*yy**2*qq+2*bb*cc*yy**3)
Eformal=Vformal-aa*(4*yy*ad-6*aa+3*qq**2-3*mm*qq+2*bb*yy)
scaled=Eformal.subs({yy:rho*Y,qq:eta*QQ,aa:eta**2*AA,
                     ad:eta**2/rho*Ader,mm:eta*MM,
                     bb:eta**2/rho,cc:eta**2/rho**2})
normalized=Eformal.subs({yy:Y,qq:QQ,aa:AA,ad:Ader,mm:MM,bb:1,cc:1})
check("dilation of full equation",zero(scaled-eta**4*normalized))
qs=sp.Function("qs")(y); As=sp.Function("As")(y)
cc0=sp.symbols("cc0")
VV=(sp.Rational(3,8)*qs**4-sp.Rational(3,4)*m*qs**3
    +sp.Rational(3,2)*b*y*qs**2+m*cc0*y*y*qs+2*b*cc0*y**3)
factor=VV-As*(4*y*sp.diff(As,y)-6*As+3*qs**2-3*m*qs+2*b*y)
check("original square versus cofactor identity",zero(square(qs,As,y,m,b,cc0)-factor))
for e in range(1,7):
    approximant=sum(sp.Poly(jet,u).nth(k)*u**k for k in range(e))
    approximant+=(sp.Poly(jet,u).nth(e)+1)*u**e
    contact=Lop_local(approximant-sp.Rational(1,2))
    order=min(mon[0] for mon,coef in contact.terms())
    check("local contact order e="+str(e),order==max(e-3,0))
check("ordinary contact P3 nonzero",Pshift[3].subs(u,0)!=0)

# New budgets do NOT exclude squarefree patterns.
for n in (7,9,12,50):
    check("squarefree hostile profile d="+str(n),
          sum(max(e-3,0) for e in [1]*(2*n))==0)
check("d9 exactly seven two-point profiles",
      [e for e in range(1,10) if min(e,3)+min(18-e,3)>=6]==list(range(3,10)))
check("d9 v24 excludes two-point support",
      all(min(e,3)+min(18-e,3)<7 for e in range(1,18)))
check("one-point cutoff generic",
      [n for n in range(3,15) if 2*n-3<=n+3]==[3,4,5,6])
check("one-point cutoff v24",
      [n for n in range(3,15) if 2*n-3<=n+2]==[3,4,5])

# Regression of the imported m=0 operator; direct chain derivatives.
G0=G.subs(M,0); f0=f.subs(M,0)
Z1=sp.cancel(sp.diff(G0,t)/sp.diff(f0,t))
Z2=sp.cancel(sp.diff(Z1,t)/sp.diff(f0,t))
check("m=0 second-order operator",
      zero(4*f0*f0*(3-4*f0)*Z2-6*f0*Z1+(6-3*f0)*G0))
k=sp.symbols("k",integer=True,positive=True)
origin=4*3*k*(k-1)-6*k+6
top=-16*d*(d-1)-3
check("m=0 origin indicial coefficient",
      sp.expand(origin-6*(2*k-1)*(k-1))==0)
check("m=0 top indicial coefficient",
      sp.expand(top+(4*d-1)*(4*d-3))==0)

print("SUMMARY: %d PASS, 0 FAIL, %.3f s"%(COUNT,time.monotonic()-START))
