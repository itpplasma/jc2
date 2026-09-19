#!/usr/bin/env python3
"""Exact scoped replay for R27 note 16. Not a JC2 proof."""
import sympy as s

# ----------------------------------------------------------------------
# 1. Packet-13 local form at A0=(u-alpha)^6.
# ----------------------------------------------------------------------
u,w,alpha=s.symbols("u w alpha")
c0,c1,c2=s.symbols("c0 c1 c2")
Aglobal=s.expand((u-alpha)**6)
Ap=s.Poly(Aglobal,u)
aa=[Ap.coeff_monomial(u**i) for i in range(7)]
a0,a1,a2,a3,a4,a5=aa[:6]
Cglobal=s.expand(c0+c1*u+c2*u**2-2*a4*u**3-2*a5*u**4-2*u**5)
Eglobal=s.expand(u**4+a5*u**3+a4*u**2-(c2+a3)*u-(c1+a2))

Cshift=s.Poly(s.expand(Cglobal.subs(u,w+alpha)),w)
C1,C2=s.symbols("C1 C2")
c2sol=s.solve(s.Eq(Cshift.coeff_monomial(w**2),C2),c2)[0]
c1sol=s.solve(s.Eq(Cshift.coeff_monomial(w),C1),c1)[0].subs(c2,c2sol)
Cshift=s.Poly(s.expand(Cshift.as_expr().subs({c2:c2sol,c1:c1sol})),w)
Eshift=s.Poly(s.expand(Eglobal.subs(u,w+alpha).subs({c2:c2sol,c1:c1sol})),w)

assert s.factor(Cshift.coeff_monomial(w**3)+2*alpha**2)==0
assert s.factor(Cshift.coeff_monomial(w**4)-2*alpha)==0
assert Cshift.coeff_monomial(w**5)==-2
assert s.factor(Eshift.coeff_monomial(w**0)-(-C1+alpha*C2+alpha**4))==0
assert s.factor(Eshift.coeff_monomial(w**1)-(-C2-2*alpha**3))==0
assert Eshift.coeff_monomial(w**2)==3*alpha**2
assert Eshift.coeff_monomial(w**3)==-2*alpha
assert Eshift.coeff_monomial(w**4)==1

# ----------------------------------------------------------------------
# 2. b != 0 branch after the exact local scaling b=1 and the necessary
#    conditions C0=0, D0=C1^2/4.
# ----------------------------------------------------------------------
S,z,a,x,y=s.symbols("S z a x y")
# F(S,S z)/S^2:
Fh=(x+2*z
    +S*(2*y*z-1)
    +S**2*(-2*a**3-6*a**2*z**2-y)
    +S**3*(6*a**2*z+8*a*z**3+6*z**5)
    +S**4*(-6*a*z**2-10*z**4)
    +4*S**5*z**3)
# G(S,S z)/S^3:
Gh=(x**2/s.Integer(4)+2*x*z+3*z**2
    +S*(2*y*z**2-z)
    -4*a**2*S**2*z**3
    +S**3*(4*a*z**4+4*z**6)
    -4*S**4*z**5)

# Small truncated-series algebra, enough for gamma_2,...,gamma_5.
N=5
def mul(A,B):
    out=[s.Integer(0)]*(N+1)
    for i,ai in enumerate(A):
        if ai==0: continue
        for j,bj in enumerate(B):
            if i+j>N: break
            if bj!=0: out[i+j]+=ai*bj
    return [s.expand(v) for v in out]

def peval(coeffs,Z):
    powers=[[s.Integer(1)]+[s.Integer(0)]*N]
    for _ in range(1,len(coeffs)):
        powers.append(mul(powers[-1],Z))
    out=[s.Integer(0)]*(N+1)
    for j,c in enumerate(coeffs):
        if c==0: continue
        for i,v in enumerate(powers[j]):
            out[i]+=c*v
    return [s.expand(v) for v in out]

fpolys=[
    None,
    [-1,2*y],
    [-2*a**3-y,0,-6*a**2],
    [0,6*a**2,0,8*a,0,6],
    [0,0,-6*a,0,-10],
    [0,0,0,4],
]
zcoef=[-x/s.Integer(2)]
for n in range(1,N+1):
    Z=zcoef+[s.Integer(0)]*(N+1-len(zcoef))
    known=s.Integer(0)
    for j in range(1,min(5,n)+1):
        known += peval(fpolys[j],Z)[n-j]
    # coefficient of the new z_n in Fh is exactly 2
    zcoef.append(s.factor(-known/2))

gpolys=[
    [x**2/s.Integer(4),2*x,3],
    [0,-1,2*y],
    [0,0,0,-4*a**2],
    [0,0,0,0,4*a,0,4],
    [0,0,0,0,0,-4],
]
gamma=[]
for n in range(N+1):
    val=s.Integer(0)
    for j in range(0,min(4,n)+1):
        val += peval(gpolys[j],zcoef)[n-j]
    gamma.append(s.factor(val))

assert gamma[0]==0 and gamma[1]==0

P2=-4*a**3*x-a**2*x**3+x**2*y**2+1
P3=(64*a**3*x*y+64*a**3+48*a**2*x**3*y-8*a*x**4-x**6
    -16*x**2*y**3+16*y)
P4=(32*a**6+48*a**5*x**2+18*a**4*x**4-32*a**3*x*y**2
    -48*a**2*x**3*y**2+24*a**2*x+16*a*x**4*y+8*a*x**3
    +3*x**6*y+x**5+8*x**2*y**4)
P5=(-64*a**6*y-288*a**5*x**2*y-180*a**4*x**4*y+64*a**4*x**3
    +60*a**3*x**5+64*a**3*x*y**3+9*a**2*x**7+160*a**2*x**3*y**3
    -48*a**2*x*y-32*a**2-80*a*x**4*y**2-48*a*x**3*y
    -21*x**6*y**2-10*x**5*y+x**4-16*x**2*y**5)
assert s.expand(gamma[2]-P2/4)==0
assert s.expand(gamma[3]-P3/32)==0
assert s.expand(gamma[4]-3*P4/32)==0
assert s.expand(gamma[5]-P5/16)==0
GB=s.groebner([P2,P3,P4,P5],a,x,y,order="grevlex")
assert list(GB.exprs)==[1]

# ----------------------------------------------------------------------
# 3. b=0 branch.  High contact forces C0=C1=0; verify the exact
#    alpha-dependent resultant coefficients that then force alpha=0.
# ----------------------------------------------------------------------
S,w,alpha,C2,d0=s.symbols("S w alpha C2 d0")
A=w**6
C=C2*w**2-2*alpha**2*w**3+2*alpha*w**4-2*w**5
D=d0
E=(alpha*C2+alpha**4)+(-C2-2*alpha**3)*w+3*alpha**2*w**2-2*alpha*w**3+w**4
Psi=s.expand(A+S**2*C+S**3*D+S**4*E)
F=s.diff(Psi,w)
G=s.expand(4*Psi-S*s.diff(Psi,S))
R=s.Poly(s.expand(s.resultant(F,G,w)),S)

r15=s.factor(R.coeff_monomial(S**15))
r16=s.factor(R.coeff_monomial(S**16))
r18=s.factor(R.coeff_monomial(S**18))
assert r15==64*d0*(4*C2**3+27*d0**2)**2
assert r16==13824*alpha**4*C2**3*d0**2
target18=256*(8*alpha**6*C2**5+8*alpha**3*C2**6
              +196*alpha**3*C2**3*d0**2+594*alpha**3*d0**4
              +2*C2**7+21*C2**4*d0**2+81*C2*d0**4)
assert s.expand(r18-target18)==0
# Once r15=0 and d0!=0, C2!=0. Then r16=0 forces alpha=0.
# At alpha=0 the r18 coefficient is the note-14 contradiction.
r18_center=s.factor(r18.subs(alpha,0))
# Reduce modulo the relation 4*C2**3+27*d0**2=0; a direct ``subs``
# does not rewrite the C2**6 term in SymPy's expression tree.
r18_mod=s.rem(s.Poly(r18_center,C2),
              s.Poly(4*C2**3+27*d0**2,C2)).as_expr()
assert s.expand(r18_mod-7776*C2*d0**4)==0

print("PASS q=3 sixfold exclusion at every opposite-root position")
print("b!=0 distinguished-branch ideal = 1; b=0 forces alpha=0 then contradicts r18")
