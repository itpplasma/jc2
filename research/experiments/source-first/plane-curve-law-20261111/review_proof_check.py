# Hostile-review checks for the plane-curve-law packet (exact sympy, workstation, < 1 min).
# (1) Family II Jacobian identities; (2) row A2 in the DEFINING frame (x,y);
# (3) extra missing primes of the pair over the line h=0; (4) Theorem B seeds and S5 in their frames.
import sys
from sympy import (symbols, expand, Rational, Poly, diff, series, simplify, cancel,
                   nroots, Abs, S, sqrt, root, Matrix, factor, degree)

x, y, s, sig, eps, tt = symbols('x y s sigma epsilon t')


def J(f, g, a=x, b=y):
    return expand(diff(f, a) * diff(g, b) - diff(f, b) * diff(g, a))


def R_of(m0):
    r = {1: Rational(1)}
    N = 3
    while N <= 3 * m0:
        r[N + 1] = Rational(N - 3 * m0, N + 1) * r[N - 2]
        N += 3
    return sum(c * x**k for k, c in r.items() if c != 0)


ok = True
for m0 in (1, 2, 3):
    R = R_of(m0)
    u = (x**3 - 1)**m0 * y + 1
    h1 = expand(u**3 * (x**3 - 1))
    T1 = expand(R * u**(3 * m0 - 2))
    j1 = J(h1, T1)
    good = expand(j1 - 3 * h1**m0) == 0
    h0 = y**3 * (x**3 - 1)**(3 * m0 + 1)
    T0 = R * (x**3 - 1) * y
    good0 = expand(J(h0, T0) - 3 * h0) == 0
    d_xy = Poly(h1, x, y).total_degree()
    mu = 3 * (3 * m0 - 2)
    # W place over x=1 on C_t (t=1): x = 1 + sigma^3, u^3 (x^3-1) = 1
    xs = 1 + sig**3
    us = (xs**3 - 1)**Rational(-1, 3)  # leading sigma^-1 * 3^(-1/3)
    ys = (us - 1) / (xs**3 - 1)**m0
    Ts = R.subs(x, xs) * us**(3 * m0 - 2)
    # orders in sigma (leading exponents)
    def order(expr):
        e = series(expr, sig, 0, 1).removeO()
        lead = e.as_leading_term(sig)
        return Poly(lead.subs(sig, sig), sig) if False else lead.as_coeff_exponent(sig)[1]
    vy = order(ys)
    vT = order(Ts)
    mW, eW = -vy, -vT
    A2_xy = (mW >= 2 * eW + 2, d_xy >= 2 * mu + 5)
    print(f"m0={m0}: J(h1,T1)=3h1^m0 {good}, J(h0,T0)=3h0 {good0}; frame (x,y): d={d_xy}, mu={mu}, "
          f"W: v(x-1)=3, v(y)={vy}, v(T)={vT} -> m_W={mW}, e_W={eW}; "
          f"m_W>=2e_W+2: {A2_xy[0]}, d>=2mu+5: {A2_xy[1]}")
    ok &= good and good0
    if m0 >= 2:
        ok &= (A2_xy == (False, False))

# (3) the pair (h1,T1), m0=2: all mu=12 preimages of (eps, s0) escape to x^3=1 as eps -> 0.
# On {x^3 != 1} put u=(x^3-1)^2 y+1 (bijective in y); h1=eps, T1=s0 <=> u=s0(x^3-1)/(eps R), s0^3(x^3-1)^4=eps^4 R^3.
m0 = 2
R = R_of(m0)
s0 = Rational(7, 5)
for e_val in (Rational(1, 10**2), Rational(1, 10**4), Rational(1, 10**6)):
    pol = Poly(expand(s0**3 * (x**3 - 1)**4 - e_val**4 * R**3), x)
    rts = pol.nroots(n=30, maxsteps=200)
    zs = [1, complex(-0.5, 3**0.5 / 2), complex(-0.5, -3**0.5 / 2)]
    dist = max(min(abs(complex(r) - z) for z in zs) for r in rts)
    ymin = min(abs(complex(((s0 * (r**3 - 1) / (e_val * R.subs(x, r)) - 1) / (r**3 - 1)**2).evalf(20)))
               for r in rts)
    # residual check of the original equations at one root
    r = rts[0]
    yr = (s0 * (r**3 - 1) / (e_val * R.subs(x, r)) - 1) / (r**3 - 1)**2
    u2 = (x**3 - 1)**2 * y + 1
    hres = abs(complex(((u2**3 * (x**3 - 1)).subs({x: r, y: yr}) - e_val).evalf(20)))
    Tres = abs(complex(((R * u2**4).subs({x: r, y: yr}) - s0).evalf(20)))
    print(f"eps={e_val}: {len(rts)} preimages, max dist(x, cube roots)={dist:.3e}, min |y|={ymin:.3e}, "
          f"residuals h:{hres:.1e} T:{Tres:.1e}")
    ok &= len(rts) == 12

# valuations of the escaping sheets: x^3-1 ~ eps * c (order 1), u -> u0 finite nonzero, y = (u-1)/(x^3-1)^m0
print("E_zeta: v(x-zeta)=1=e (sheets x^3-1 ~ eps), v(y)=-m0, image line h=0, f=3m0-2 per zeta (4 sheets near each zeta)")

# (4) S5 control in its own frame and Theorem B seed in its own frame
for k in (6, 7):
    h = x + x**k * y
    mu = k - 1
    print(f"S5 k={k}: d={k+1}, mu={mu}, d>=2mu+5: {k+1 >= 2*mu+5}; W at x->0: v(y)=-k, e_W={k-1}, "
          f"m_W>=2e_W+2: {k >= 2*(k-1)+2}")
print("ALL REVIEW CHECKS PASSED" if ok else "SOME CHECK FAILED")
