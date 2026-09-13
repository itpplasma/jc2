#!/usr/bin/env python3
"""Independent exact audit oracles, not a finite substitute for the proof.

Predictions, recorded in universal-left-face-slope-obstruction.md:
the logarithmic ODE and resonance coefficients below must hold exactly;
genuine polynomial Keller controls with monomial initial forms must survive;
repeated/multiple-factor rational-slice controls must not be over-excluded;
the rectangle+zero-endpoint controls must have the predicted actual face.
"""

from fractions import Fraction
from math import gcd
import sympy as s

x, y, u, z = s.symbols("x y u z")


def jac(f, g):
    return s.diff(f, x) * s.diff(g, y) - s.diff(f, y) * s.diff(g, x)


def zero(expr):
    assert s.cancel(s.expand(expr)) == 0, expr


def initial(poly, e, h):
    terms = s.Poly(poly, x, y).terms()
    weight = max(-e * i + h * j for (i, j), _ in terms)
    face = sum(c * x**i * y**j for (i, j), c in terms
               if -e * i + h * j == weight)
    return weight, s.expand(face)


def ode(phi, h, e, l, r, factors):
    omega = h * r - e * l
    residue_sum = sum(S * u / (u - c) for c, S in factors)
    return omega * u * s.diff(phi, u) + (r-l+(e-h)*residue_sum)*phi


# Direct differentiation oracle for two independent factors with fully
# symbolic positive integer powers. This does not differentiate the asserted
# ODE and then merely compare it with itself.
h, e, l, r, S1, S2 = s.symbols("h e l r S1 S2", positive=True, integer=True)
c1, c2 = s.symbols("c1 c2", nonzero=True)
phi = s.Function("phi")
uxy = x**h * y**e
F = x**l * y**r * (uxy-c1)**S1 * (uxy-c2)**S2
tau = x*y*phi(uxy)
expected = -(h*r-e*l)*uxy*s.diff(phi(u), u).subs(u, uxy)
expected -= (r-l+(e-h)*(S1*uxy/(uxy-c1)+S2*uxy/(uxy-c2)))*phi(uxy)
zero(jac(F, tau)/F - expected)
print("PASS symbolic two-factor Jacobian/ODE identity")


# Local leading-order identities are symbolic in the arbitrary pole order.
omega, delta, R, S, A, c = s.symbols("omega delta R S A c", nonzero=True)
m, j = s.symbols("m j", positive=True, integer=True)
principal = A*u**(-m)
zero((omega*u*s.diff(principal,u)+R*principal)*u**m/A-(R-omega*m))
principal = A*z**(-m)
leading = omega*c*s.diff(principal,z)+delta*S*c/z*principal
zero(leading*z**(m+1)/A-c*(delta*S-omega*m))
leading = omega*c*s.diff(principal,z)
zero(leading*z**(m+1)/A+omega*c*m)
principal = A*u**j
zero((omega*u*s.diff(principal,u)+(R+delta*S)*principal)/(A*u**j)
     -(omega*j+R+delta*S))
print("PASS arbitrary-order poles at 0, nonzero roots, ordinary points, infinity")


# These are GENUINE polynomial Keller pairs. The actual weighted initial
# form is a repeated monomial, and the no-finite-pole case has a constant
# solution. This guards the nonmonomial-face hypothesis and negative weights.
for N in (2, 3, 7):
    P = (x+y)**N+x
    Q = x+y
    zero(jac(P,Q)-1)
    for ee, hh in ((2,1),(3,1),(5,2)):
        weight, F0 = initial(P,ee,hh)
        zero(F0-y**N)
        assert weight == hh*N
        xi = x
        psi = jac(F0,xi)
        zero(jac(F0,psi))
        tau0 = s.cancel(F0*xi/psi)
        zero(tau0+x*y/N)
        zero(jac(F0,tau0)-F0)
        zero(ode(-s.Rational(1,N),hh,ee,0,N,())+1)
print("PASS 9 genuine polynomial Keller controls, repeated forms and negative weights")


# Rational-slice controls: they are NOT polynomial Keller pairs. A positive
# integer resonance is only necessary; it may not be treated as an exclusion.
for N in (1,2,5):
    cc = s.Integer(3)
    F0 = (y*(x*y**2-cc))**N
    ph = (cc/u-1)/(2*N)
    zero(ode(ph,1,2,0,N,((cc,N),))+1)
    zero(jac(F0,x*y*ph.subs(u,x*y**2))-F0)

# Only nonzero-root resonance survives here: (r-l)/omega=2/3, whereas
# delta*S_i/omega=1. Repeated factors at two distinct roots are retained.
ph = -(u**2/s.Integer(8)-3*u/s.Integer(5)+1)/((u-1)*(u-2))
F0 = x*y**3*(x**2*y**3-1)**3*(x**2*y**3-2)**3
zero(ode(ph,2,3,1,3,((1,3),(2,3)))+1)
zero(jac(F0,x*y*ph.subs(u,x**2*y**3))-F0)
assert Fraction(3-1,2*3-3*1) == Fraction(2,3)
print("PASS rational-slice controls with origin and multiple repeated-root resonances")


# Exact support oracle. These are source-support controls, not Keller pairs.
# No finite scan is used to infer the universal inequality.
for alpha,p,rr in ((1,3,1),(1,5,2),(2,4,1),(3,6,4)):
    beta = alpha+1
    AA, NN = alpha*p,beta*p
    P = x**AA*y**NN+y**rr+x**AA
    fhat = s.expand(x**p*P.subs(y,u/x))
    assert s.Poly(fhat,x,u)
    zero(fhat.subs(x,0)-u**NN)
    assert s.degree(P.subs(x,0),y)>0
    ratios = [Fraction(AA-i,NN-j) for (i,j),_ in s.Poly(P,x,y).terms() if j<NN]
    theta = max(ratios)
    assert Fraction(alpha,beta)<theta<1
    hh,ee = theta.numerator,theta.denominator
    assert gcd(hh,ee)==1
    weight,F0 = initial(P,ee,hh)
    assert weight == p*(beta*hh-alpha*ee)>0
    assert len(s.Poly(F0,x,y).terms()) == 2
    zero(F0-(x**AA*y**NN+y**rr))
    multiplicity = gcd(AA,NN-rr)
    ll,rr0=0,rr
    assert AA==ll+hh*multiplicity and NN==rr0+ee*multiplicity
    nums=(rr0-ll,(ee-hh)*multiplicity)
    assert sum(nums)==p
    assert all(0<t<weight for t in nums)
print("PASS exact maximal-support face and forbidden Delta=1 resonance controls")


# Added prediction before execution, auditing frozen candidate e184c6a...:
# Delta=2 controls with beta*h-alpha*e=1 must have polynomial primitive
# roots, even with nonzero lower non-power terms. The strict threshold
# M=e control must retain its actual x pole.
def positive_root(P, alpha, beta, p):
    normalized = s.expand(P.subs(y,1/z)*z**(beta*p)/x**(alpha*p))
    series = s.series(normalized**s.Rational(1,p),z,0,beta+1).removeO()
    return s.expand(x**alpha*sum(series.coeff(z,j)*y**(beta-j)
                                for j in range(beta+1)))

RR = x*y**3-3*y
P = RR**2+x**2*y**4+4*x*y**3+x
D = positive_root(P,1,3,2)
zero(D-(x*y**3+(x/2-3)*y+2))
assert s.Poly(D,x,y)
weight,_ = initial(P,2,1)
assert weight == 2
zero(s.expand(x**4*P.subs(y,u/x)).subs(x,0)-u**6)

RR = x**3*y**5-3*x*y**2
P = RR**3+y
D = positive_root(P,3,5,3)
zero(D-RR)
assert s.Poly(D,x,y)
assert s.degree(P.subs(x,0),y)==1
zero(D.subs(x,0))
weight,_ = initial(P,3,2)
assert weight == 3
zero(s.expand(x**6*P.subs(y,u/x)).subs(x,0)-u**15)

P = x**2*y**6+6*y**3
D = positive_root(P,1,3,2)
zero(D-(x*y**3+3/x))
assert s.denom(s.cancel(D)) == x
print("PASS Delta=2 non-power root controls and strict-threshold x-pole contrast")

print("ALL CHECKS PASS; universal proof remains the written review, not these controls")
