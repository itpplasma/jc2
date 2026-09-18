#!/usr/bin/env python3
"""Exact scoped replay for R27 note 15. Not a JC2 proof."""
import sympy as s

S,U=s.symbols("S U")
b2,c0,c1,c2,d0=s.symbols("b2 c0 c1 c2 d0")

A=U**5*(U-1)
B=b2*U**2
C=c0+c1*U+c2*U**2+2*U**4-2*U**5
D=d0-b2*U
E=U**4-U**3-c2*U-c1
Psi=s.expand(A+S*B+S**2*C+S**3*D+S**4*E)
F=s.diff(Psi,U)
G=s.expand(4*Psi-S*s.diff(Psi,S))
R=s.Poly(s.expand(s.resultant(F,G,U)),S)

def ck(k):
    return s.factor(R.coeff_monomial(S**k))

assert ck(7)==-10976*b2**5*c0
assert s.factor(ck(8).subs(c0,0)+1372*b2**4*(4*b2*d0-c1**2))==0

# b2=0 branch.
Rb=s.Poly(s.expand(s.resultant(
    s.diff(Psi.subs(b2,0),U),
    (4*Psi-S*s.diff(Psi,S)).subs(b2,0), U)),S)
def ckb(k):
    return s.factor(Rb.coeff_monomial(S**k))
assert ckb(8)==-200000*c0**4
assert s.factor(ckb(10).subs(c0,0)-5184*c1**5)==0
assert s.factor(ckb(12).subs({c0:0,c1:0})+12500*d0**4)==0

# b2 != 0 branch: c0=0 and b2=c1^2/(4 d0).
b2rel=c1**2/(4*d0)
Pr=s.expand(Psi.subs({c0:0,b2:b2rel}))
Fr=s.diff(Pr,U)
Gr=s.expand(4*Pr-S*s.diff(Pr,S))
Rr=s.Poly(s.cancel(s.resultant(Fr,Gr,U)),S)
r10=s.factor(s.cancel(Rr.coeff_monomial(S**10)))
r11=s.factor(s.cancel(Rr.coeff_monomial(S**11)))
r12=s.factor(s.cancel(Rr.coeff_monomial(S**12)))

target10=-s.Rational(343,1024)*c1**5*(
    c1**7+256*c1*c2**2*d0**4-512*d0**6)/d0**6
assert s.cancel(r10-target10)==0

X,Y=s.symbols("X Y")
# Normalize d0=1 after the weighted scaling.
n11=s.factor(s.cancel(1024*r11.subs({d0:1,c1:X,c2:Y})/X**3))
E11=(
    625*X**11+1232*X**8-6664*X**7*Y+160000*X**5*Y**2
    -320000*X**4-87808*X**3+315392*X**2*Y**2
    -301056*X*Y**3+71680*X-5017600*Y
)
assert s.expand(n11-E11)==0

n12=s.factor(s.cancel(64*r12.subs({d0:1,c1:X,c2:Y})))
E12=(
    875*X**12*Y+21*X**12-243*X**10+1264*X**9*Y
    -2975*X**8*Y**2+10000*X**8-15416*X**7
    +64000*X**6*Y**3+5376*X**6*Y**2-80000*X**6
    +512000*X**5*Y-23968*X**5-62208*X**4*Y**2
    +68992*X**4*Y+8192*X**3*Y**3-33280*X**3
    -21504*X**2*Y**4+166400*X**2*Y+512000*X*Y**2
    -800000
)
assert s.expand(n12-E12)==0

E10=X**7+256*X*Y**2-512
GB=s.groebner([E10,E11],Y,X,order="lex")
assert len(GB.polys)==2
G21=s.Poly(GB.polys[1].as_expr(),X)
targetG21=s.Poly(
    X**21+1536*X**14+65536*X**7-1048576*X**5
    +4194304*X**3-536870912, X)
assert G21==targetG21

rem=s.factor(GB.reduce(E12)[1])
H20=s.Poly(s.together(rem).as_numer_denom()[0],X).primitive()[1]
targetH20=s.Poly(
    X**20-2*X**19+8*X**18-16*X**17+64*X**16-128*X**15
    +960*X**14+512*X**13-1024*X**12+4096*X**11-8192*X**10
    +32768*X**9-65536*X**8+32768*X**7-458752*X**6
    +393216*X**5-4718592*X**4+9437184*X**3-33554432*X**2
    +67108864*X-406847488, X)
assert H20==targetH20
assert s.gcd(G21,H20).degree()==0

# Coordinate-normalization bookkeeping: if A0=u^5(u-a), then
# u=a v, s=a^(1/2) sigma, Psi_new=a^-6 Psi preserves the note-13 form.
a=s.symbols("a", nonzero=True)
assert s.simplify(a**(-6)*a**s.Rational(1,2)*a - a**(-s.Rational(9,2)))==0
# Both b1 and d0 acquire this same factor, so lambda remains nonzero.

print("PASS q=3 [5,1] opposite-face exclusion")
print("strict polar order 24 is incompatible with lambda != 0")
