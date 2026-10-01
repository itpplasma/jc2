#!/usr/bin/env python3
"""Exact independent controls; finite checks do not prove the universal theorem."""
import sympy as s

x, y, a, b, rr, ss = s.symbols('x y a b r s')


def coefficient_at_infinity(expr):
    num, den = s.fraction(s.cancel(expr))
    rem = s.rem(num, den, x)
    degree = s.degree(den, x)
    if degree == 0:
        return s.S.Zero
    return s.cancel(s.Poly(rem, x).coeff_monomial(x**(degree-1))/s.Poly(den, x).LC())


def norm_trace(W, V):
    h = s.Poly(W, x).LC()
    monic = W/h
    degree = s.degree(W, x)
    norm = s.factor(s.resultant(monic, V, x))
    inverse = s.invert(V, monic, x)
    functional = s.cancel(s.Poly(inverse, x).coeff_monomial(x**(degree-1)))
    return norm, functional, h


def check_source(P, Q, aa, bb, check_matrix=False):
    f, g, u, v = [s.diff(F, z) for F, z in [(P,x),(P,y),(Q,x),(Q,y)]]
    kappa = s.expand(f*v-g*u)
    assert kappa != 0 and not kappa.has(x,y)
    W, V = s.expand(aa*P*u-bb*f*Q), s.expand(aa*P*v-bb*g*Q)
    N, trace, h = norm_trace(W,V)
    delta = aa*bb*kappa**2
    assert s.cancel(s.diff(N,y)/N-delta*trace/h) == 0
    phi = (aa-bb)*(s.diff(f,x)*v-s.diff(g,x)*u) + V/kappa*(s.diff(f,x)*s.diff(u,y)-s.diff(g,x)*s.diff(u,x))
    D = s.diff(W,x)*s.diff(V,y)-s.diff(W,y)*s.diff(V,x)
    assert s.cancel(s.rem(s.expand(D-delta-V*phi),W,x)) == 0
    H, z, S0 = s.diff(f,x)/f, g/f, u/f
    reconstructed = kappa*((aa-bb)*H-aa*P/f*H**2)/W-z*H**2-s.diff(z,x)*s.diff(W,x)/W+H*s.diff(z,x)-z/kappa*f**2*s.diff(z,x)*s.diff(S0,x)
    assert s.cancel(phi/W-reconstructed) == 0
    omega = -coefficient_at_infinity(z*f**2*s.diff(z,x)*s.diff(S0,x))/kappa
    assert s.cancel(coefficient_at_infinity(phi/W)-omega) == 0 and omega == 0
    if check_matrix:
        degree = s.degree(W,x)
        M = s.Matrix([[s.Poly(s.rem(V*x**j,W/h,x),x).coeff_monomial(x**i) for j in range(degree)] for i in range(degree)])
        assert s.cancel(M.det()-N) == 0
        T = M.adjugate()[degree-1,0]
        assert s.cancel(trace-T/N) == 0
    return N, trace, h, kappa


for degree in (2,3):
    P, Q = x**degree+y, x**degree+y+x
    N, trace, h, kappa = check_source(P,Q,a,b,check_matrix=(degree==2))
    source_norm = s.resultant(P,Q,x)
    assert s.cancel(s.diff(N/source_norm,y)) == 0
    scaled = s.cancel(a*b*kappa**2*trace/h)
    assert s.cancel(s.limit(scaled.subs(b,1),a,0)-s.diff(source_norm,y)/source_norm) == 0
    check_source(P,Q,degree,degree)  # genuine leading-degree drop
    for shift in (0,2):
        Q0 = Q+shift*P
        assert s.gcd(s.Poly(s.diff(P,x),x),s.Poly(Q0,x)).degree()==0
        assert s.cancel(s.invert(-s.diff(P,y)*Q0,s.diff(P,x),x)).has(a) is False
        check_source(P,Q0,degree,s.degree(Q0,x))
    print(f'PASS: generic weights, degree drop, target shear, inverse limit; n={degree}.')

Y = y+x**2
X = x+Y**2
P, Q = X, Y+X**2
check_source(P,Q,4,8,check_matrix=True)
Yinv = ss-rr**2
xinv = rr-Yinv**2
yinv = Yinv-xinv**2
assert s.expand(xinv.subs({rr:P,ss:Q},simultaneous=True)-x)==0
assert s.expand(yinv.subs({rr:P,ss:Q},simultaneous=True)-y)==0
assert s.expand(P.subs({x:xinv,y:yinv},simultaneous=True)-rr)==0
assert s.expand(Q.subs({x:xinv,y:yinv},simultaneous=True)-ss)==0
print('PASS: full mixed-coefficient Keller control and four exact inverse identities.')

W, V = x**2*(x-1), x+1
N, trace, h = norm_trace(W,V)
assert (N, s.cancel(N*trace)) == (2,1)
assert s.diff(V,x)-s.diff(W,y)==1
assert s.gcd(W,V)==1  # empty equilibrium scheme
assert s.cancel(s.diff(N,y)/N-s.Rational(2,9)*trace/h)==-s.Rational(1,9)
print('PASS: constant-divergence, zero-free field defeats source-free promotion.')

P = x**2+y**2
Q = P+x
W, V = s.expand(2*P*s.diff(Q,x)-2*s.diff(P,x)*Q), s.expand(2*P*s.diff(Q,y)-2*s.diff(P,y)*Q)
N, trace, h = norm_trace(W,V)
assert s.cancel(s.diff(N,y)/N-4*(-2*y)**2*trace/h)==2/y
print('PASS: nonconstant-Jacobian mutation fails the claimed equality.')
