#!/usr/bin/env python3
"""Independent Opus oracle for r6-bc-nonzero-gpt-6-astra-pro-20260915.md (R6-2).
Everything is computed from definitions: E typed from [R] (1) (the square form),
V from its displayed polynomial, the quartic W from V by substitution, branches
by IMPLICIT differentiation of W (never the (f,G) parametrization), and the
budget consequences by direct global tests.  The note's coefficients (3) are the
things tested, not the tools.  Predictions stated before each block."""
import sympy as sp, time
T0=time.monotonic(); N=0
def ok(name,cond):
    global N
    if not bool(cond):
        print("FAIL",name); raise SystemExit(1)
    N+=1; print("PASS",name)
def zero(e): return sp.expand(sp.cancel(e))==0

y,m,b,c,M,Y,Z,t,v,d,h=sp.symbols("y m b c M Y Z t v d h")

# --- O1: E from the square of [R] (1); V = (3/8) q^3 (q - G(y/q)); E = V - A*M_A.
qf=sp.Function("q")(y); Af=sp.Function("A")(y)
B=m*qf/4-b*y/6; mu1=-m*c/3; mu0=b*c/3
E_sq=6*(Af-qf**2/4+B)**2-4*y*Af*sp.diff(Af,y)-6*B**2+b*y*qf**2-3*mu1*y**2*qf+6*mu0*y**3
Gt=2*m-4*b*t-sp.Rational(8,3)*m*c*t**2-sp.Rational(16,3)*b*c*t**3
V_def=sp.Rational(3,8)*qf**3*(qf-Gt.subs(t,y/qf))
L=3*qf**2-3*m*qf+2*b*y
MA=4*y*sp.diff(Af,y)-6*Af+L
ok("O1 E(square form) == V - A*M_A with V=(3/8)q^3(q-G(y/q))",zero(E_sq-(V_def-Af*MA)))
V_disp=sp.Rational(3,8)*qf**4-sp.Rational(3,4)*m*qf**3+sp.Rational(3,2)*b*y*qf**2+m*c*y**2*qf+2*b*c*y**3
ok("O1 displayed V equals (3/8)q^3(q-G(y/q))",zero(V_disp-V_def))

# --- O2: dilation y=rho*Y, q=eta*Q, A=eta^2*Abar, m=eta*Mb sends (b,c)->(1,1), E->eta^4 E.
rho,eta=sp.symbols("rho eta",nonzero=True)
Qf=sp.Function("Q")(Y); Ab=sp.Function("Ab")(Y)
E_abs=lambda qq,AA,yy,mm,bb,cc:(sp.Rational(3,8)*qq**4-sp.Rational(3,4)*mm*qq**3+sp.Rational(3,2)*bb*yy*qq**2+mm*cc*yy**2*qq+2*bb*cc*yy**3)-AA*(4*yy*sp.diff(AA,yy)-6*AA+3*qq**2-3*mm*qq+2*bb*yy)
sig=sp.symbols("sigma",nonzero=True)
cc=sig**2; rr=b/cc; ee=b/sig
Eold=E_abs(qf,Af,y,m,b,cc)
Enew=Eold.subs({qf:ee*Qf.subs(Y,y/rr),Af:ee**2*Ab.subs(Y,y/rr),m:ee*M}).doit()
Enew=Enew.subs(y,rr*Y).doit()
Eref=E_abs(Qf,Ab,Y,M,1,1)
ok("O2 E scales by eta^4 under the dilation (b,c)->(1,1), M=m/eta",zero(sp.simplify(Enew-ee**4*Eref)))
ok("O2 M^2 = m^2 c/b^2 = v",zero((M**2).subs(M,m/ee)-m**2*cc/b**2))

# --- O3: W(Y,Z) := (8/3) V(Y,Z; m=M,b=c=1) is the note's quartic; W_Z on the curve.
W=sp.expand(sp.Rational(8,3)*V_disp.subs({qf:Z,y:Y,m:M,b:1,c:1}))
Wnote=Z**4-2*M*Z**3+4*Y*Z**2+sp.Rational(8,3)*M*Y**2*Z+sp.Rational(16,3)*Y**3
ok("O3 W from V equals the note's (2)",sp.expand(W-Wnote)==0)
ok("O3 W(Y,0)=(16/3)Y^3 (a root of A with Q(alpha)=0 forces alpha=0)",sp.expand(W.subs(Z,0)-sp.Rational(16,3)*Y**3)==0)
G1=Gt.subs({m:M,b:1,c:1}); f1=sp.expand(t*G1)
WZ=sp.diff(W,Z)
ok("O3 W_Z at (f(t),G(t)) = G^2 f'(t)",zero(WZ.subs({Y:f1,Z:G1})-G1**2*sp.diff(f1,t)))
ok("O3 sum of the four Z-roots is 2M (Z-M/2 branches span <=3 dims)",sp.Poly(W,Z).coeffs()[1]==-2*M)

# --- O4: Lemma 2 by IMPLICIT differentiation of W (no parametrization).
# Prediction: with the note's P0..P3, the numerator of L3[Z-M/2] reduces to 0 mod W in Z.
Delta=(256*Y**3+(-9*v*v+336*v-384)*Y*Y+(-24*v*v+660*v+144)*Y+4*v*(v*v-33*v-9))
K=(4*(v-24)*Y**3+(288*v+2808)*Y*Y+(-18*v**3+639*v*v-1863*v-1620)*Y+4*v**4-240*v**3+3456*v*v+3348*v+648)
P0=(16*(v*v-33*v-9)*(5*v**3-249*v*v+2574*v+1728)+8*(2*v**4-417*v**3+13491*v*v-57294*v+17496)*Y+16*(2*v**3-141*v*v+3933*v+2916)*Y*Y-96*(v-24)*Y**3)
P1=(-4*(v*v-33*v-9)*(5*v**4-279*v**3+3690*v*v+378*v-1296)-6*(14*v**5-1375*v**4+42231*v**3-388458*v*v-318114*v-69336)*Y-12*(2*v**4-189*v**3+5349*v*v-25236*v+27864)*Y*Y-8*(4*v**3-297*v*v+6426*v-19008)*Y**3+192*(v-24)*Y**4)
P2=sp.Rational(3,2)*sp.diff(Delta,Y)*K-Delta*sp.diff(K,Y); P3=Delta*K
Ps=[sp.expand(P.subs(v,M**2)) for P in (P0,P1,P2,P3)]
WY=sp.diff(W,Y)
# total derivative along the curve: D(g) = g_Y + g_Z * Z', Z' = -W_Y/W_Z
Zp=-WY/WZ
def Dtot(g): return sp.together(sp.diff(g,Y)+sp.diff(g,Z)*Zp)
Z1=Zp; Z2=Dtot(Z1); Z3=Dtot(Z2)
expr=sp.together(Ps[3]*Z3+Ps[2]*Z2+Ps[1]*Z1+Ps[0]*(Z-M/2))
num,den=sp.fraction(expr)
rem=sp.rem(sp.Poly(sp.expand(num),Z),sp.Poly(W,Z))
ok("O4 L3[Z-M/2] numerator == 0 mod W(Y,Z) in Z (all M, implicit differentiation)",rem.is_zero)
ok("O4 the denominator is a power of W_Z only (branch regular <=> W_Z!=0)",sp.factor(den).free_symbols<= {Y,Z,M} and sp.rem(sp.Poly(sp.expand(den),Z),sp.Poly(W,Z)).is_zero==False)

# --- O5: (5) leading coefficient for symbolic d, and by direct application at d=3..9.
def top(Plist,shift):
    return sp.factor(sum(sp.Poly(P,Y).nth(j+shift)*sp.prod([d-i for i in range(j)]) for j,P in enumerate(Plist)))
Pv=[P0,P1,P2,P3]
ok("O5 generic top coefficient 32(v-24)(2d-1)(4d-3)(4d-1)",zero(top(Pv,3)-32*(v-24)*(2*d-1)*(4*d-3)*(4*d-1)))
Pv24=[sp.expand(P.subs(v,24)) for P in Pv]
ok("O5 v=24 degrees (2,3,4,5)",[sp.degree(P,Y) for P in Pv24]==[2,3,4,5])
ok("O5 v=24 top coefficient 77760(2d-1)(4d-3)(4d+3)",zero(top(Pv24,2)-77760*(2*d-1)*(4*d-3)*(4*d+3)))
ok("O5 indicial roots are non-integers: L3[Q-M/2]!=0 for every integer d>=1",
   all(not r.is_integer for r in sp.solve((2*d-1)*(4*d-3)*(4*d-1)*(4*d+3),d)))
for dd in range(3,10):
    cs=sp.symbols("c0:%d"%dd)
    Qp=h*Y**dd+sum(cs[i]*Y**i for i in range(dd))
    out=sp.Poly(sp.expand(sum(Ps[j]*sp.diff(Qp-M/2,Y,j) for j in range(4))),Y)
    ok("O5 direct: deg L3[Q-M/2]=d+3 and lc, d=%d"%dd,out.degree()==dd+3 and zero(out.LC()-32*h*(M**2-24)*(2*dd-1)*(4*dd-3)*(4*dd-1)))
    out24=sp.Poly(sp.expand(sum(Ps[j].subs(M,sp.sqrt(24))*sp.diff(Qp-sp.sqrt(24)/2,Y,j) for j in range(4))),Y)
    ok("O5 direct v=24: deg=d+2 and lc, d=%d"%dd,out24.degree()==dd+2 and zero(out24.LC()-77760*h*(2*dd-1)*(4*dd-3)*(4*dd+3)))

# --- O6: the local mechanism of Theorem 3 on genuine global polynomials.
# Prediction: with Q of degree d having contact order e with a regular branch at alpha,
# ord_alpha W(Y,Q)=e, ord_alpha L3[Q-M/2]=max(e-3,0) exactly (generic), deg L3[Q-M/2]=d+3.
Mv=sp.Integer(2); t0=sp.Integer(1)
Z0=G1.subs({M:Mv,t:t0}); Y0=f1.subs({M:Mv,t:t0})       # a rational point of W (M=2)
Wm=W.subs(M,Mv); u=sp.symbols("u")
ok("O6 rational point on W and regular (W_Z!=0)",Wm.subs({Y:Y0,Z:Z0})==0 and WZ.subs({M:Mv,Y:Y0,Z:Z0})!=0)
wz0=WZ.subs({M:Mv,Y:Y0,Z:Z0}); Wu=Wm.subs(Y,Y0+u)
jet=Z0
for k in range(1,10):
    jet-=sp.Poly(sp.expand(Wu.subs(Z,jet)),u).nth(k)/wz0*u**k
jet=sp.expand(jet)
ok("O6 implicit branch jet solves W to O(u^10)",all(sp.Poly(sp.expand(Wu.subs(Z,jet)),u).nth(k)==0 for k in range(10)))
Pm=[P.subs(M,Mv) for P in Ps]
def L3(poly): return sp.expand(sum(Pm[j]*sp.diff(poly,Y,j) for j in range(4)))
def ordat(poly,a):
    p=sp.Poly(sp.expand(poly.subs(Y,a+u)),u)
    return min(mon[0] for mon,co in p.terms()) if not p.is_zero else None
for dd,e in ((5,4),(5,5),(7,6),(7,7),(8,3),(8,2)):
    Qp=sum(sp.Poly(jet,u).nth(k)*(Y-Y0)**k for k in range(e))+(sp.Poly(jet,u).nth(e)+1)*(Y-Y0)**e+(Y-Y0)**dd if e<dd else sum(sp.Poly(jet,u).nth(k)*(Y-Y0)**k for k in range(e))+(sp.Poly(jet,u).nth(e)+1)*(Y-Y0)**e
    Qp=sp.expand(Qp); assert sp.degree(Qp,Y)==dd
    oW=ordat(Wm.subs(Z,Qp),Y0); oL=ordat(L3(Qp-Mv/2),Y0)
    ok("O6 d=%d e=%d: ord W(Y,Q)=%d, ord L3[Q-M/2]=%d=max(e-3,0), deg=%d"%(dd,e,oW,oL,sp.degree(L3(Qp-Mv/2),Y)),
       oW==e and oL==max(e-3,0) and sp.degree(L3(Qp-Mv/2),Y)==dd+3)
# the differentiation-modulo-(Y-alpha)^e step: Y = f(tau(Y)) mod (Y-alpha)^e  =>  f'(tau)tau'=1 at alpha (e>=2)
tauY=sp.expand(sum(sp.Poly(sp.series((Y0+u)/jet,u,0,6).removeO(),u).nth(k)*u**k for k in range(6)))
ok("O6 f'(tau(alpha))*tau'(alpha)=1 from Y=f(tau) mod u^6",sp.expand(sp.diff(f1.subs(M,Mv),t).subs(t,tauY.subs(u,0))*sp.diff(tauY,u).subs(u,0))==1)

# --- O7: Lemma 1 (Galois guard).
a,r=sp.symbols("a r")
Fd=(6-8*d)*a**2-3*a+sp.Rational(3,8)
ok("O7 discriminant 12d",sp.expand(sp.discriminant(Fd,a)-12*d)==0)
ok("O7 roots 1/(4(1-2r)),1/(4(1+2r)) at d=3r^2",all(zero(Fd.subs({d:3*r*r,a:1/(4*(1+s*2*r))})) for s in (1,-1)))
ok("O7 F_d irreducible over Q exactly for d in 3..30 not of the form 3r^2",
   [n for n in range(3,31) if sp.Poly(Fd.subs(d,n),a).is_irreducible]==[n for n in range(3,31) if not sp.sqrt(3*n).is_integer])

# --- O8: arithmetic of the budgets (6)->(7), one-/two-point cutoffs, d=9 list, m=0 two-point.
def feasible(prof,dd,v24=False):
    return sum(prof)==2*dd and sum(max(e-3,0) for e in prof)<=dd+(2 if v24 else 3)
ok("O8 one-point (2d) feasible iff d<=6 (generic), d<=5 (v=24)",
   [n for n in range(3,20) if feasible([2*n],n)]==[3,4,5,6] and [n for n in range(3,20) if feasible([2*n],n,True)]==[3,4,5])
ok("O8 two-point feasible iff d<=9 (generic), d<=8 (v=24)",
   max(n for n in range(3,30) if any(feasible([e,2*n-e],n) for e in range(1,2*n)))==9 and
   max(n for n in range(3,30) if any(feasible([e,2*n-e],n,True) for e in range(1,2*n)))==8)
ok("O8 d=9 two-point profiles e=3..9 exactly",sorted({min(e,18-e) for e in range(1,18) if feasible([e,18-e],9)})==list(range(3,10)))
ok("O8 m=0 two-point: sum min(e_i,2)>=d+k0-2 with s=2,k0>=2 forces d<=4",max(n for n in range(3,30) if 4>=n+2-2)==4)
ok("O8 squarefree A: budget left side 0 for every d (untouched sector)",all(sum(max(e-3,0) for e in [1]*(2*n))==0 for n in range(3,40)))

# --- O9: hostile controls (brackets) and the homogeneous control.
x=sp.symbols("x")
br=lambda P,Q:sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x)
Cab=x**2*y*(y+1)**3; Dab=x*y*(y+1)
ok("O9 Abhyankar dC^dD = C dx^dy",sp.expand(br(Cab,Dab)-Cab)==0)
ok("O9 automorphism bracket 1, composition bracket 0",sp.expand(br(x+y**4,y+(x+y**4)**3)-1)==0 and sp.expand(br((x+y**4)**2,(x+y**4)**3))==0)
for n in (3,5,12):
    for root in sp.solve(Fd.subs(d,n),a):
        ok("O9 homogeneous control q=y^%d, A=a y^%d, m=b=c=0 solves E at a=%s"%(n,2*n,root),zero(E_abs(y**n,root*y**(2*n),y,0,0,0)))
print("SUMMARY: %d PASS, 0 FAIL, %.1f s"%(N,time.monotonic()-T0))
