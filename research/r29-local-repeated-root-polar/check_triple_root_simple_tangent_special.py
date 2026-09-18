#!/usr/bin/env python3
"""Exact scoped replay for R29 note 07. Not a JC2 proof."""
import sympy as s

v,S,z=s.symbols('v S z')
a,d,e,b,lam=s.symbols('a d e b lam')
C1,C2=s.symbols('C1 C2')


def local_KH(a0,b0,d0,e0,C20):
    """Normalized simple-shared-tangent local pair, f=w=1."""
    c1=-2*b0-3
    lam0=2+b0-a0*b0
    A=v**3*(v**3+d0*v**2+e0*v+1)
    B=b0*v**2
    C=(c1*v+C20*v**2+(-2*a0**2+2*a0*d0-2*e0)*v**3
       +(2*a0-2*d0)*v**4-2*v**5)
    E=((-c1+a0*C20+a0**4-a0**2*e0+2*a0)
       +(-C20-2*a0**3+a0**2*d0-1)*v
       +(3*a0**2-2*a0*d0+e0)*v**2+(-2*a0+d0)*v**3+v**4)
    D=lam0+a0*b0-b0*v
    Psi=s.expand(A+S*B+S**2*C+S**3*D+S**4*E)
    F=s.diff(Psi,v)
    G=s.expand(4*Psi-S*s.diff(Psi,S))
    K=s.cancel(F.subs(S,v*z)/v**2)
    H=s.cancel(G.subs(S,v*z)/v**3)
    return s.expand(K),s.expand(H)


def hensel_coeffs(K,H,N,red=lambda x:s.cancel(x)):
    """Coefficients of K(v,z_*(v)), H(v,z_*)=0, z_*(0)=1."""
    Kp=s.Poly(K,v); Hp=s.Poly(H,v)
    kc=[red(Kp.coeff_monomial(v**i)) for i in range(Kp.degree()+1)]
    hc=[red(Hp.coeff_monomial(v**i)) for i in range(Hp.degree()+1)]
    hz=red(s.diff(hc[0],z).subs(z,1))

    def powc(qs,m,n):
        arr=[s.Integer(0)]*(n+1); arr[0]=1
        delta=[0]+list(qs)
        for _ in range(m):
            out=[s.Integer(0)]*(n+1)
            for i,x in enumerate(arr):
                if x==0: continue
                for j,y in enumerate(delta):
                    if i+j>n: break
                    if y!=0: out[i+j]=red(out[i+j]+red(x*y))
            arr=out
        return arr[n]

    def comp(poly,qs,n):
        out=0
        for m in range(s.degree(poly,z)+1):
            p=powc(qs,m,n)
            if p!=0:
                out=red(out+red(s.diff(poly,z,m).subs(z,1)*p/s.factorial(m)))
        return out

    qs=[]
    for n in range(1,N+1):
        qt=qs+[s.Integer(0)]
        c=0
        for i,h in enumerate(hc):
            if i<=n: c=red(c+comp(h,qt,n-i))
        qs.append(red(-c/hz))
    out=[]
    for n in range(N+1):
        c=0
        for i,k in enumerate(kc):
            if i<=n: c=red(c+comp(k,qs,n-i))
        out.append(red(c))
    return out

# ----------------------------------------------------------------------
# A. special absolute root position a=-1
# ----------------------------------------------------------------------
X=s.symbols('X')
K,H=local_KH(s.Integer(-1),b,d,e,C2)
ks=hensel_coeffs(K,H,4)
assert ks[0]==ks[1]==0

# P2=0 written in the adapted jet X=2*C2+4e+3.
P2=(4*C2**2+16*C2*e+12*C2+b**2+4*b+16*e**2+24*e+12)
Csub=(X-4*e-3)/2
Q=s.expand(P2.subs(C2,Csub))
assert s.expand(Q-(X**2+(b+1)*(b+3)))==0

# Reduce polynomial numerators modulo Q.
def remQ(expr):
    num=s.together(expr).as_numer_denom()[0]
    return s.factor(s.rem(s.Poly(num,X),s.Poly(Q,X)).as_expr())

r3=remQ(ks[3].subs(C2,Csub))
t3=-2*(b+3)*(X*(b**2-4*b-20)+4*e*(b+1)*(b+3))
# Same zero equation; primitive scalar depends on the chosen Hensel normalization.
assert s.factor(r3/t3) in (s.Integer(1),s.Integer(-1),s.Rational(1,1)/2,s.Integer(2)) or s.factor(r3-t3)==0

# Legal branch has lambda=2(b+1)!=0 and b!=-3, hence solve k3 for e.
esol=-X*(b**2-4*b-20)/(4*(b+1)*(b+3))
r4=remQ(ks[4].subs(C2,Csub).subs(e,esol))
# Remove harmless nonzero prefactor and compare the linear d equation.
L4=(16*X*b**2+96*X*b+144*X+3*b**4+40*b**3+132*b**2+16*b-304
    -16*(b+1)*(b+3)**2*d)
assert s.factor(s.resultant(r4,L4,d))==0

dsol=(16*X*b**2+96*X*b+144*X+3*b**4+40*b**3+132*b**2+16*b-304)/(16*(b+1)*(b+3)**2)
C2sol=s.cancel((X-4*esol-3)/2)

# Work exactly in Q(b)[X]/(Q) after the first four contacts.
dom=s.QQ.frac_field(b,z)
mod=s.Poly(X**2+(b+1)*(b+3),X,domain=dom)
def redQ(expr):
    expr=s.cancel(expr); num,den=s.fraction(expr)
    nr=s.rem(s.Poly(num,X,domain=dom),mod).as_expr()
    if X in den.free_symbols:
        inv=s.invert(s.Poly(den,X,domain=dom),mod).as_expr()
        return s.cancel(s.rem(s.Poly(nr*inv,X,domain=dom),mod).as_expr())
    return s.cancel(nr/den)
K4,H4=local_KH(s.Integer(-1),b,dsol,esol,C2sol)
ks4=hensel_coeffs(K4,H4,6,redQ)
assert all(redQ(ks4[i])==0 for i in range(5))
L5=(-8*X*b**5-91*X*b**4-416*X*b**3-892*X*b**2-688*X*b+160*X
    +3*b**6+106*b**5+1135*b**4+5696*b**3+14948*b**2+19920*b+10656)
L6=(396*X*b**7+7982*X*b**6+62730*X*b**5+239740*X*b**4+424968*X*b**3
    +139936*X*b**2-531200*X*b-507264*X+235*b**8+1043*b**7-20946*b**6
    -245366*b**5-1164084*b**4-2980008*b**3-4244208*b**2-3104320*b-899648)
assert redQ(ks4[5]+L5/(8*(b+3)**5))==0
assert redQ(ks4[6]+L6/(64*(b+1)*(b+3)**6))==0
GB=s.groebner([Q,L5,L6],X,b,order='lex')
assert len(GB.polys)==1 and GB.polys[0].as_expr()==1

# ----------------------------------------------------------------------
# B. generic position a!=-1 but adapted jet X=0
# ----------------------------------------------------------------------
r=s.symbols('r') # r=a+1
ar=r-1
br=-8*r**2-1
dr=2*(r**2-3*r+1)/r
C2r=-2*e-s.Rational(3,2)
Kr,Hr=local_KH(ar,br,dr,e,C2r)
ksr=hensel_coeffs(Kr,Hr,6)
assert all(s.factor(ksr[i])==0 for i in range(4))
Q4=320*r**4+4016*r**2-2176*r+289
assert s.factor(ksr[4]-3*Q4/(128*(2*r-1)*(2*r+1)))==0
N5=(-8192*e*r**2+4352*e*r-578*e+2816*r**6+8192*r**5+37376*r**4
    -21888*r**3-7140*r**2+4960*r-595)
assert s.factor(ksr[5]+N5/(32*(2*r-1)**2*(2*r+1)**2))==0
assert s.factor(s.diff(N5,e)+2*(64*r-17)**2)==0
assert Q4.subs(r,s.Rational(17,64))!=0
esolr=(2*r-1)*(2*r+1)*(704*r**4+2048*r**3+9520*r**2-4960*r+595)/(2*(64*r-17)**2)
N13=(1268776960*r**13+3690987520*r**12+26020413440*r**11+48845291520*r**10
    +85377224704*r**9-17975148544*r**8-293824638976*r**7+283090128896*r**6
    -58139675520*r**5-43075917312*r**4+30138317632*r**3-8040057792*r**2
    +1035224877*r-53453440)
num6=s.factor(s.together(ksr[6].subs(e,esolr)).as_numer_denom()[0])
assert s.rem(s.Poly(num6,r),s.Poly(N13,r)).is_zero or s.rem(s.Poly(N13,r),s.Poly(num6,r)).is_zero
assert s.gcd(s.Poly(Q4,r),s.Poly(N13,r)).degree()==0

print('PASS triple-root simple-tangent special strata')
print('a=-1 and X=0 branches both satisfy I(F,G)<=12; generic a!=-1, X!=0 remains')