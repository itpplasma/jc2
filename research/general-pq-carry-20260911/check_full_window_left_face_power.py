#!/usr/bin/env python3
"""Exact behavioral controls for the full-window face theorem, not a proof.

Predictions: precisely the two proposed Delta=2 rational ODE types survive;
Type I retains its entire one-parameter family. The actual normalized
weighted PDE retains a nonzero infinite tail on a genuine automorphism.
All higher coefficients of a rational initial power stay rational under
arbitrary polynomial moving jets; a first nontrivial character cannot be
cancelled by them. Negative active indices are included in the valuation test.
"""

from functools import reduce
from math import gcd
import sympy as s

u,t,T,x,y,Z=s.symbols("u t T x y Z")
p,c,C,a=s.symbols("p c C a", nonzero=True)


def zero(expr):
    assert s.cancel(s.expand(expr))==0,expr


def jac(f,g,x0=x,y0=y):
    return s.diff(f,x0)*s.diff(g,y0)-s.diff(f,y0)*s.diff(g,x0)


# Complete Type I family, including cancellations of either permitted pole.
phi=(-u**2/s.Integer(2)+c*u+C)/(p*u*(u-c))
zero(p*u*s.diff(phi,u)+p*(1+u/(u-c))*phi+1)
zero(phi.subs(C,-c**2/2)+(u-c)/(2*p*u))
zero(phi.subs(C,0)+(u-2*c)/(2*p*(u-c)))

# Complete Type II expression, symbolic in A and the free nonzero c2.
c1=a*c/2
phi=-(u-c)/(2*p*(u-c1))
zero(p*u*s.diff(phi,u)+p*(a+u/(u-c1)+(1-a)*u/(u-c))*phi+1)
print("PASS both complete symbolic ODE types and Type I cancellation strata")


# Integer exponent reconstruction and the exact initial-power denominator.
for alpha,delta,tt in ((1,1,3),(1,3,4),(3,1,4),(3,3,3),(5,3,2)):
    beta=alpha+2
    hh=(alpha*delta+1)//2
    ee=hh+delta
    pp=delta*tt
    assert gcd(hh,ee)==1 and beta*hh-alpha*ee==1
    ll,rr,ss=(hh-1)*tt,(ee-1)*tt,tt
    assert ll+hh*ss==alpha*pp and rr+ee*ss==beta*pp
    assert hh*rr-ee*ll==pp
    nu=pp//gcd(pp,gcd(rr,ss))
    assert nu==delta

for alpha,delta,tt,jj in ((1,3,4,2),(1,3,4,3),(3,1,4,2),(3,3,4,1)):
    beta=alpha+2
    hh=(alpha*delta+1)//2
    ee=hh+delta
    pp=delta*tt
    ll,rr=hh*jj-tt,ee*jj-tt
    assert ll>=0 and 0<jj<tt
    s1,s2=tt,tt-jj
    assert ll+hh*(s1+s2)==alpha*pp
    assert rr+ee*(s1+s2)==beta*pp
    assert hh*rr-ee*ll==pp
    nu=pp//reduce(gcd,(pp,rr,s1,s2))
    assert nu==delta*tt//gcd(tt,jj)
    for index in range(1-pp,pp+8):
        rational=all((index*mult)%pp==0 for mult in (rr,s1,s2))
        assert rational==(index%nu==0)
print("PASS both integer face reconstructions and all signed-index valuations in declared controls")


# GENUINE polynomial automorphism oracle. These have alpha=0,beta=1,
# outside the residual source theorem. They test the exact general PDE
# and its retained infinite tail, not the source-interface hypotheses.
for n,k,ee,hh in ((2,2,3,1),(3,2,5,2),(5,3,7,2)):
    P=x+y**n
    Q=y+P**k
    zero(jac(P,Q)-1)
    pp,qq,KK=n,n*k,hh
    delta=ee-hh
    aa=ee+n*hh
    bb=(n*k-1)*hh
    LL=(pp+qq)*KK+delta
    Anorm=Z**n+t**aa
    Bnorm=Anorm**k+t**bb*Z
    zero(t**(pp*KK)*P.subs({x:t**ee,y:t**(-hh)*Z})-Anorm)
    zero(t**(qq*KK)*Q.subs({x:t**ee,y:t**(-hh)*Z})-Bnorm)
    bracket=t*jac(Anorm,Bnorm,t,Z)-pp*KK*Anorm*s.diff(Bnorm,Z)
    bracket+=qq*KK*s.diff(Anorm,Z)*Bnorm
    zero(bracket-ee*t**LL)
    assert LL==bb+aa
    for jj in range(1,8):
        coeff=(-1)**jj*s.binomial(s.Rational(1,n),jj)
        previous=(-1)**(jj-1)*s.binomial(s.Rational(1,n),jj-1)
        assert coeff!=0
        zero(ee*jj*coeff+s.Rational(ee,n)*(1-n*(jj-1))*previous)
    assert -s.Rational(1,n)!=0
print("PASS 3 genuine automorphism PDE oracles and 7 retained nonzero tail coefficients each")


# Moving jets: no constancy of the normalized A(t,Z) is assumed. Whenever
# the initial r/p power is rational, binomial expansion gives rational
# higher t coefficients, also for a negative active r.
H=Z**4-Z+2
A0=H**3
A1=Z**11+2*Z**3+1
A2=Z**9-3*Z+4
for rr in (8,2,-2,-4):
    assert rr%2==0
    exponent=s.Rational(rr,6)
    for jj in range(5):
        coefficient=H**(rr//2)*sum(
            s.binomial(exponent,jj-bb)*s.binomial(jj-bb,bb)
            *A1**(jj-2*bb)*A2**bb/A0**(jj-bb)
            for bb in range(jj//2+1))
        assert coefficient.is_rational_function(Z)
    if rr==2:
        assert A1/(3*H**2)!=0
print("PASS nonconstant moving-jet rationality, including negative active indices")


# A low Laurent degree alone supplies no t-order bound. The coefficient
# below is t-integral but fails the actual homogeneous PDE below forcing.
pp,qq,beta,KK=4,7,3,2
row=1-beta*pp
fake=1
obstruction=s.Rational(KK*row,beta)-qq*KK
assert obstruction!=0
threshold=KK*(pp+qq-1)
assert KK*(s.Rational(qq)-s.Rational(row,beta))>threshold
print("PASS hostile low-Laurent-row discriminator and strict general-K threshold")


# Independent review controls for hypotheses easy to lose in later use.
z = s.Symbol("z")

# Genuine translated automorphisms: the root inverse is NOT depressed.
for n, k, e, h, c in ((2, 3, 3, 1, 2), (3, 2, 5, 2, -1)):
    p, q, beta, K = n, n * k, 1, h
    delta = e - h
    a, b = e + n * h, (n * k - 1) * h
    L = (p + q) * K + delta
    P = x + (y + c) ** n
    Q = y + c + P ** k
    zero(jac(P, Q, x, y) - 1)
    A = s.expand(t ** (p * K) * P.subs({x: t**e, y: t ** (-h) * z}))
    B = s.expand(t ** (q * K) * Q.subs({x: t**e, y: t ** (-h) * z}))
    zero(A - ((z + c * t**h) ** n + t**a))
    zero(B - (A**k + t**b * (z + c * t**h)))
    zero(t * jac(A, B, t, z) - p * K * A * s.diff(B, z)
         + q * K * s.diff(A, z) * B - e * t**L)
    assert -c * t**h != 0
    assert a + b == L
    # Derive the first inverse-root tail by the binomial coefficient 1/n.
    first_tail = -t ** (a + b) / n
    first_rhs = -s.Rational(e, n) * t**L
    row = 1 - n
    zero(t * s.diff(first_tail, t) + (K * row - q * K) * first_tail - first_rhs)
print("PASS: 2 nondepressed genuine automorphism Jacobians, weighted equations and first scalar tails")

# A Type II boundary face with l=0, h=2, e=3, p=v=2, j=1.
# This is a face/slice control, not a claimed polynomial Keller pair.
level = x**2 * y**3
F = y * (level - 1) ** 2 * (level - 4)
phi = -(u - 4) / (4 * (u - 1))
tau = x * y * phi.subs(u, level)
zero(jac(F, tau, x, y) - F)
terms = s.Poly(F, x, y).terms()
assert all(-3 * i + 2 * j == 2 for (i, j), coefficient in terms)
assert s.degree(F, y) == 10 and s.degree(F, x) == 6
assert s.Poly(F, x, y).coeff_monomial(y) != 0
print("PASS: Type II l=0 face and direct rational slice, including six nonzero Z roots")

# Integrality alone permits non-beta-multiple pre-scalar rows when K>1.
beta, K, p, q, row = 6, 2, 2, 3, 3
coefficient = t**5
assert row > 1 - beta * p and row % beta != 0
zero(t * s.diff(coefficient, t)
     + (s.Rational(K * row, beta) - q * K) * coefficient)
print("PASS: general-K integral non-beta row; full-window hypothesis cannot be dropped by this argument")

# beta>1 is essential to the strict pre-scalar/tail separation.
beta, K, p, q = 1, 1, 2, 3
row = 1 - beta * p
D0 = K * (p + q - 1)
coefficient = t**D0
zero(t * s.diff(coefficient, t)
     + (s.Rational(K * row, beta) - q * K) * coefficient)
assert coefficient.expand().coeff(t, D0) == 1
print("PASS: beta=1 boundary admits a tail at D0; the stated beta>=2 guard is necessary")

print("ALL CHECKS PASS; completeness and the active-gcd theorem are written proofs")
