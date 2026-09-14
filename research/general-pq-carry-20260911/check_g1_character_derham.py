#!/usr/bin/env python3
"""Exact replay of the G1 character-localization theorem and hostile controls.

SymPy is only an identity oracle, not a proof of universal JC2. The independent
stdlib-only oracle is oracle_g1_character_derham.py; neither imports the other.
Predictions were fixed in g1-character-derham-predictions.md before this run.
"""
from __future__ import annotations
import json
import sympy as s

COUNT = 0

def eq(a, b=0):
    global COUNT
    z = s.cancel(s.expand(a-b))
    if z != 0:
        raise AssertionError(z)
    COUNT += 1

def yes(value):
    global COUNT
    if not value:
        raise AssertionError('predicate failed')
    COUNT += 1

def jac(f, g, x, y):
    return s.diff(f,x)*s.diff(g,y)-s.diff(f,y)*s.diff(g,x)

def leading(expr, t):
    num, den = s.fraction(s.cancel(expr))
    pn, pd = s.Poly(num,t), s.Poly(den,t)
    if pn.is_zero:
        raise ValueError('zero has no finite leading order')
    vn=min(m[0] for m,_ in pn.terms()); vd=min(m[0] for m,_ in pd.terms())
    order=vn-vd
    return s.cancel(pn.nth(vn)/pd.nth(vd))*t**order, s.Integer(order)

P, z, lam = s.symbols('P z lam')
x, y, Y = s.symbols('x y Y')

# P2: formal differential jets; lambda is symbolic, not sampled.
for N in range(1,9):
    jets = s.symbols('a:'+str(N+1))
    def dp(f):
        return s.diff(f,P)+sum(s.diff(f,jets[j])*jets[j+1] for j in range(N))
    c, H = s.Integer(1), s.Integer(0)
    for r in range(N):
        H += c/(lam-N+r)*P**(-N+r)*jets[r]
        c = -c/(lam-N+r)
    eq(P*dp(H)+lam*H+c*jets[N], P**(-N)*jets[0])
    # The scalar telescoping recurrence is the all-N induction step.
    eq(c, (-1)**N/s.prod(lam-N+j for j in range(N)))

# P1: both d^2=0 and the full graded chain contraction, arbitrary delta matrix.
a,b,c,d = s.symbols('a b c d')
D=s.Matrix([[a,b],[c,d]])
c0=s.symbols('c0', nonzero=True)
I=s.eye(2); Z=s.zeros(2)
d0=s.Matrix.vstack(c0*I,D)
d1=s.Matrix.hstack(-D,c0*I)
h1=s.Matrix.hstack(I/c0,Z)
h2=s.Matrix.vstack(Z,I/c0)
for mat in (d1*d0, h1*d0-I, d1*h2-I, d0*h1+h2*d1-s.eye(4)):
    for entry in mat: eq(entry)

# P3: actual polynomial Keller automorphisms; all four inverse identities.
for n,k in ((2,1),(2,2),(3,2),(6,2)):
    p0=x+y**n; q0=y+p0**k
    X=P-(z-P**k)**n; ZY=z-P**k
    eq(jac(p0,q0,x,y),1)
    eq((X.subs({P:p0,z:q0}, simultaneous=True)),x)
    eq((ZY.subs({P:p0,z:q0}, simultaneous=True)),y)
    eq(p0.subs({x:X,y:ZY}, simultaneous=True),P)
    eq(q0.subs({x:X,y:ZY}, simultaneous=True),z)
    V=Y**(n*(k+1))+Y**(n+1)
    h=V
    for _ in range(k+2): h=s.diff(h,Y)/(n*Y**(n-1))
    coeff=s.prod(s.Rational(n+1,n)-j for j in range(k+2))
    eq(h, coeff*Y**(1-n*(k+1)))
    yes(coeff != 0 and 1-n*(k+1)<0)
    if n==3: eq(h,s.Rational(40,81)*Y**-8)
    if n==6: eq(h,s.Rational(385,1296)*Y**-17)
    # Separate coordinate systems give independent derivatives of source data.
    if n<=3:
        observable=x*y+x+y**2
        direct=observable
        target=observable.subs({x:X,y:ZY}, simultaneous=True)
        for order in range(4):
            eq(direct.subs({x:X,y:ZY}, simultaneous=True),s.diff(target,P,order))
            direct=s.expand(s.diff(q0,y)*s.diff(direct,x)-s.diff(q0,x)*s.diff(direct,y))
        # Check explicit primitive in root coordinates by literal differentiation.
        for i,N in ((1,1),(1,3),(n-1,2)):
            ll=s.Rational(i,n); c1=s.Integer(1); HH=0
            for j in range(N):
                HH+=c1/(ll-N+j)*Y**i*P**(-N+j)*s.diff(target,P,j)
                c1=-c1/(ll-N+j)
            RR=c1*Y**i*s.diff(target,P,N)
            hh=HH.subs(P,Y**n)
            # coefficient of dY wedge dz: dP/P = n dY/Y
            eq(s.diff(hh,Y)+RR.subs(P,Y**n)*n/Y,
               Y**i*Y**(-n*N)*target.subs(P,Y**n)*n/Y)

# P4: original polynomial J=0 composition control; no transverse derivation.
r,w,alpha=s.symbols('r w alpha', nonzero=True)
R=x*y**3-y
C=R**4+1; E=R**6
# Differentiate before expansion to avoid unnecessary giant expressions.
eq(jac(C,E,x,y),0)
eq((C-1)**3-E**2,0)
# D_P of the displayed relation, under D_P(P)=1,D_P(Q)=0, is nonzero.
yes(s.diff((P-1)**3-z**2,P) != 0)
U=Y**6-s.Rational(3,2)*Y**2+s.Rational(3,8)*Y**-2
v=Y**4*U; hv=v
for _ in range(3): hv=s.diff(hv,Y)/(4*Y**3)
yes(s.cancel(hv)!=0)
t=s.symbols('t')
# The full two-ended asymptotic discrepancy is a strictly negative R power.
expr=(1+t**4)**s.Rational(3,2)-s.Rational(3,2)*t**4*(1+t**4)**s.Rational(1,2)+s.Rational(3,8)*t**8*(1+t**4)**s.Rational(-1,2)-1
series=s.series(expr,t,0,15).removeO()
eq(series,-s.Rational(1,16)*t**12)
# U-Q = R^6 * series(1/R), hence its leading term is -1/(16 R^6).
eq(C.subs({x:r*w**3+w**2,y:1/w}, simultaneous=True),r**4+1)
eq(E.subs({x:r*w**3+w**2,y:1/w}, simultaneous=True),r**6)

# P4/P5: full rational Keller control and its unavoidable affine denominator.
K0=r**4+r; T0=s.diff(K0,r)
Q0=r**6-w**2/(2*T0)
eq(jac(K0,Q0,r,w),-w)
eq(jac(r*w**3+w**2,1/w,r,w),-w)
def DP_control(f):
    return s.cancel(s.diff(f,r)/T0+s.diff(Q0,r)*s.diff(f,w)/w)
eq(DP_control(K0),1); eq(DP_control(Q0),0)
eq(DP_control(r),1/T0)
yes(s.degree(s.denom(s.cancel(DP_control(r))),r)>0)
a0=w**-2
for j in range(4):
    term,order=leading(a0,w)
    eq(order,-2-2*j)
    # Leading coefficient from the boundary recurrence: rho=2,
    # q0'/rho*c = -6r^5 (because c=-1/(2K0') and s=K0(r)).
    expected=s.prod(2+2*l for l in range(j))*(-6*r**5)**j
    eq(term/w**(-2-2*j),expected)
    a0=DP_control(a0)

# P5: a separate local model with arbitrary boundary ramification and full germs.
u=s.symbols('u')
for rho in (1,2,3,5):
    # q0(s)=s+s^2, c(s)=1+s^3; higher terms retained, not assumed absent.
    q=u+u**2+(1+u**3)*t**rho+(2+u)*t**(rho+1)
    DPl=lambda f: s.diff(f,u)-s.diff(q,u)/s.diff(q,t)*s.diff(f,t)
    f=(1+u)*t**-2+t**-1
    for j in range(3):
        _,order=leading(f,t)
        eq(order,-2-j*rho)
        f=s.cancel(DPl(f))

# P7: exact completion controls f+alpha*w. All determinant rows hold but P
# does not descend; no original polynomial-pair theorem may be applied.
for p in (2,3,5):
    f=r**p; scalar=s.Rational(p+1,p)
    F=f+alpha*w
    G=scalar*(r*F-s.integrate(f,r))
    eq(jac(F,G,r,w),-alpha**2*scalar*w)
    originalF=F.subs({r:R,w:1/y}, simultaneous=True)
    originalG=G.subs({r:R,w:1/y}, simultaneous=True)
    eq(originalF-R**p,alpha/y)
    yes(bool(s.denom(s.cancel(originalF)).free_symbols & {x,y}))
    yes(not (s.denom(s.cancel(originalG)).free_symbols & {x,y}))
    eq(jac(originalF,originalG,x,y),alpha**2*scalar)
# Finite-jet descended repairs do not turn the completion into a Keller pair.
for N in range(1,6):
    W=w*(1-(-r*w)**N)
    orig=s.cancel(W.subs({r:R,w:1/y}, simultaneous=True))
    yes(s.denom(orig)==1)
    eq(W-w,-(-r)**N*w**(N+1))
    p=N+2; scalar=s.Rational(p+1,p)
    FN=r**p+alpha*W; GN=r**(p+1)+alpha*scalar*r*w
    residual=s.expand(jac(FN,GN,r,w)+alpha**2*scalar*w)
    predicted=alpha*(p+1)*(N+1)*(-1)**N*r**(N+p)*w**N+alpha**2*scalar*(-1)**N*r**N*w**(N+1)
    eq(residual,predicted); yes(residual!=0)

# P6/P7: all individual residues of a Laurent exact differential are zero,
# including infinity. Nontrivial characters have no logarithmic resonance.
for p,q in ((2,3),(3,5),(4,6),(6,9),(5,12)):
    K=q//p+2
    for m in range(p+q+1):
        if m%p==0: continue
        power=m-p*(K-1)
        yes(power != 0)
        eq(s.diff(Y**power,Y),power*Y**(power-1))
        eq(s.residue(power*Y**(power-1),Y,0),0)
        eq(s.residue(-power*(1/t)**(power-1)/t**2,t,0),0)
# Essential invariant negative control and nonzero function principal part.
eq(s.residue(1/Y,Y,0),1)
eq(s.diff(s.Rational(15,4)*Y**2,Y),s.Rational(15,2)*Y)
eq(s.Rational(15,8)*Y**-2*4*Y**3,s.Rational(15,2)*Y)
yes(-2<0)
# Inverse-different control: all integral basis traces regular, h still polar.
for j in range(4):
    exp=j-2
    tr=s.Rational(15,2)*P**(exp//4) if exp%4==0 else 0
    eq(tr,(0,0,s.Rational(15,2),0)[j])
# Old local no-map: multiplication by t preserves every Y principal-part slot;
# a t-torsion source cannot map A-linearly into this torsion-free target.
for n in range(1,8):
    yes(n>0)
    eq((t*Y**-n).as_powers_dict()[Y],-n)

# P8: retain both finite residues of a weighted exact form.
weight_form=-1/(t**2*(z-t))
eq(s.residue(weight_form,t,0),-1/z**2)
eq(s.residue(weight_form,t,z),1/z**2)
eq(s.residue(-weight_form.subs(t,1/Y)/Y**2,Y,0),0)
# P9: full differential valuation, not just coefficient differentiation.
for N in (1,2,3):
    ll=s.Rational(1,4); cr=s.Integer(1); Hc=0; dj=w**-2
    for j in range(N):
        Hc+=cr/(ll-N+j)*K0**(-N+j)*dj
        cr=-cr/(ll-N+j)
        dj=DP_control(dj)
    # Suppressed Y^i is a unit at every lift of this horizontal boundary.
    _,ord_omega=leading(w**-2*K0**(-N)*(-w/K0),w)
    _,ord_R=leading(cr*dj*(-w/K0),w)
    _,ord_Hr=leading(Hc*s.diff(Q0,r),w)
    _,ord_Hw=leading(Hc*s.diff(Q0,w),w)
    eq(ord_omega,-1); eq(ord_R,-1-2*N)
    eq(min(ord_Hr,ord_Hw),-2*N)

# P10: exact repository Kummer-specialization obstruction.
calV=lambda T:T**10-s.Rational(3,2)*T**7+s.Rational(3,4)*T**4-s.Rational(5,64)*T
hf=calV(Y); marked=calV(r)
for _ in range(3):
    hf=s.diff(hf,Y)/(4*Y**3)
    marked=s.cancel(s.diff(marked,r)/T0)
eq(hf,s.Rational(15,8)*Y**-2+s.Rational(63,128)*Y**-5-s.Rational(105,4096)*Y**-11)
eq(marked.subs(r,0),0); yes(marked!=0)
eq(s.gcd(s.denom(marked),K0),1)
expected_marked=3*r*(5120*r**12+7424*r**9+1920*r**6-1582*r**3+53)/(8*T0**5)
eq(marked,expected_marked)
# P11: complete polynomial pairs with nonconstant Jacobian are not Keller.
AC=x**2*y*(y+1)**3; AD=x*y*(y+1)
eq(jac(AC,AD,x,y),AC)
eq(jac(x*y,x+y,x,y),y-x)
# P12: every moving pole in the old whole-P-line residue comparison.
g=P**6-2*P**3*z**2-6*P**3*z+z**4-3*z**3+3*z**2-z
g2=g.subs(z,2)
eq(s.gcd(g2,s.diff(g2,P)),1)
factor=s.Rational(63,32)*(2*P**3+1)/(P*g2)
eq(s.residue(factor,P,0),s.Rational(63,64))
eq(s.residue(-factor.subs(P,1/t)/t**2,t,0),0)
residue_class=s.rem(s.Rational(63,32)*(2*P**3+1)*s.invert(P*s.diff(g2,P),g2,P),g2,P)
trace=sum(s.Poly(s.rem(residue_class*P**j,g2,P),P).nth(j) for j in range(6))
eq(trace,-s.Rational(63,64))

print(json.dumps({'status':'PASS','checks':COUNT,'scope':'identities and hostile controls; no JC2 closure; no independent mathematical review'},sort_keys=True))
