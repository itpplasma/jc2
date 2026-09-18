#!/usr/bin/env python3
"""Exact scoped checks for the R26 Q17/Q16 Hermite collapse."""
import sympy as S

checks=[]
def check(name, cond):
    ok=bool(S.simplify(cond))
    checks.append((name,ok))
    if not ok:
        raise AssertionError(name)

T=S.symbols("T")
a=S.symbols("a1:10")
Ahat=1+sum(a[i-1]*T**i for i in range(1,10))
def cp(power,n):
    return S.expand(S.series(Ahat**power,T,0,n+1).removeO()).coeff(T,n)

b={n:S.expand(cp(S.Rational(5,3),n)) for n in range(1,10)}
c43={n:S.expand(cp(S.Rational(4,3),n)) for n in range(0,5)}

r,w,h,s,P12,P11,P10,P9,P8,P7,P6,eta=S.symbols(
    "r w h s P12 P11 P10 P9 P8 P7 P6 eta")
lp,lq=S.symbols("lambda_P lambda_Q", nonzero=True)
sub={
    a[0]:r**2*h/(lp*r**3),
    a[1]:r*s/(lp*r**3),
    a[2]:P12/(lp*r**3),
    a[3]:P11/(lp*r**3),
    a[4]:P10/(lp*w*r**3),
    a[5]:P9/(lp*w*r**3),
    a[6]:P8/(lp*w*r**3),
    a[7]:P7/(lp*w*r**3),
    a[8]:P6/(lp*w*r**3),
}
def literal_Q(depth):
    corr=-eta/(3*w*r)*c43[depth-5]
    return S.factor(lq*w*r**5*(b[depth]+corr).subs(sub))

Q18,Q17,Q16=(literal_Q(d) for d in (7,8,9))
n18,d18=S.fraction(S.together(Q18))
n17,d17=S.fraction(S.together(Q17))
n16,d16=S.fraction(S.together(Q16))
check("Q18 denominator r^2", d18.as_powers_dict().get(r,0)==2)
check("Q17 denominator r^3", d17.as_powers_dict().get(r,0)==3)
check("Q16 denominator r^4", d16.as_powers_dict().get(r,0)==4)

U,V,W=S.symbols("U V W")
uvsub={
    s:(U+h**2)/(3*lp),
    P12:(W+3*h*U+h**3)/(27*lp**2),
}
N17=S.expand(S.factor(n17/(5*lq*w)).subs(uvsub))
N16=S.expand(S.factor(-n16/(5*lq*w)).subs(uvsub))

def rc(expr,k):
    return S.factor(S.Poly(S.expand(expr),r).coeff_monomial(r**k))

F8=3*U**4-3*U**3*h**2+6*U**2*W*h-U*W**2+W**2*h**2
F9=(81*U**4*h-36*U**3*W-27*U**3*h**3
    +81*U**2*W*h**2-27*U*W**2*h+W**3+9*W**2*h**3)
check("Q17 r0 is F8", S.expand(rc(N17,0)-F8)==0)
check("Q17 r1", S.expand(rc(N17,1)+81*lp**3*P11*(3*U**2+2*W*h))==0)
check("Q17 r2", S.expand(rc(N17,2)-243*lp**4/w*(2*P10*W+27*P11**2*lp**2*w))==0)
check("Q16 r0 is F9", S.expand(rc(N16,0)-F9)==0)
check("Q16 r1", S.expand(rc(N16,1)+1458*lp**3*P11*(3*U**2*h-U*W+W*h**2))==0)
check("Q16 r2", S.expand(rc(N16,2)-2187*lp**4/w*(3*P10*U**2+2*P10*W*h+27*P11**2*h*lp**2*w))==0)
check("Q16 r3", S.expand(rc(N16,3)+13122*lp**5/w*(27*P10*P11*lp**2+P9*W))==0)

# At an h-contact double root, W of exact order one would make W^3
# the unique order-three term of the Q16 numerator.
z=S.symbols("z")
u1,w1,h1,r2=S.symbols("u1 w1 h1 r2", nonzero=True)
lead=F9.subs({U:u1*z,W:w1*z,h:h1*z})
check("h-contact Q16 unique order-3 term", S.expand(lead).coeff(z,3)==w1**3)
check("Q16 r1 layer starts above order 3",
      S.expand((r2*z**2)*(3*(u1*z)**2*(h1*z)
                -(u1*z)*(w1*z)+(w1*z)*(h1*z)**2)).coeff(z,3)==0)

# Once r|W, r|hU, r|U^2, introduce polynomial quotients.
A,Y,Z,X=S.symbols("A Y Z X")
L8=3*A**2-3*h*Y*A+6*h*A*Z-U*Z**2+h**2*Z**2
rr=S.symbols("rr")
G=S.groebner([U**2-rr*A,U*h-rr*Y], U,h,rr,A,Y,Z, order="lex")
F8red=G.reduce(S.expand(F8.subs(W,rr*Z)))[1]
check("F8 quotient L8", S.expand(F8red-rr**2*L8)==0)

quad=X**2-(3*A+2*h*Z)*X+L8
Delta=S.expand((3*A+2*h*Z)**2-4*L8)
Delta2=-3*A**2+12*U*Y**2-12*U*Y*Z+4*U*Z**2
check("Q17 discriminant raw",
      S.expand(Delta-(-3*A**2+12*A*Y*h-12*A*Z*h+4*U*Z**2))==0)
check("Q17 discriminant syzygy form",
      S.factor(Delta-Delta2-12*(Y-Z)*(A*h-U*Y))==0)

# Q16 first residue after dividing by r^2.
H16=(9*A**2*h-4*A*U*Z-6*A*X*h+2*U*X*Z
     +X**2*h-2*X*Z*h**2+Z**2*h**3)
P11x=X/(81*lp**3)
M=(F9
   +r*(-1458*lp**3*P11x*(3*U**2*h-U*W+W*h**2))
   +r**2*(2187*lp**4/w*(3*P10*U**2+2*P10*W*h
                          +27*P11x**2*h*lp**2*w)))
M=M.subs(W,r*Z)
G2=S.groebner([U**2-r*A,U*h-r*Y], U,h,r,A,Y,Z,
              order="lex", domain=S.EX)
Mred=S.factor(G2.reduce(S.expand(M))[1])
coef2=S.factor(S.Poly(S.expand(Mred),r).coeff_monomial(r**2))
check("Q16 first residue H16", S.expand(coef2-9*H16)==0)

# U-simple double root: Q17 gives t^2-3t+3=0 and Q16 gives 3Y=2Z.
t,A0,u0,Y0,Z0,eps=S.symbols("t A0 u0 Y0 Z0 eps", nonzero=True)
h0=u0*Y0/A0
Hloc=S.expand(H16.subs({
    A:A0, U:u0*eps, h:h0*eps, X:t*A0, Y:Y0, Z:Z0
}))
H1=S.factor(Hloc.coeff(eps,1))
H1red=S.rem(S.Poly(H1,t),S.Poly(t**2-3*t+3,t)).as_expr()
check("Q16 U-simple Hermite factor",
      S.factor(H1red + A0*u0*(t-2)*(3*Y0-2*Z0))==0)
check("t=2 is not Q17 root", (t**2-3*t+3).subs(t,2)!=0)

# Centered quadratic and the final P10 pivot.
C=X-h*Z-S.Rational(3,2)*A
check("centered Q17 identity", S.expand(4*C**2-Delta-4*quad)==0)
p10coef=2187*lp**4/w*(3*A+2*h*Z)-13122*lp**5/w*27*P11x*lp**2
check("Q16 final P10 coefficient",
      S.factor(p10coef + 4374*lp**4*C/w)==0)

print(f"R26_F2_Q17_Q16_PASS {sum(ok for _,ok in checks)}/{len(checks)}")
for name,ok in checks:
    print(f"{'PASS' if ok else 'FAIL'}: {name}")
