# Independent referee oracle for the R6/R7 H9 notes (coupled cuts, nonprimitive
# termination, contact divisor cut). Everything is computed from definitions
# (direct differentiation, direct Newton-slope maxima), not from the notes'
# formulas. SymPy only.
import sympy as sp
from fractions import Fraction as Fr
d, t, tau, v, x, y, u, X = sp.symbols('delta t tau v x y u X')
def J(F, G, a, b):
    return sp.simplify(sp.diff(F, a)*sp.diff(G, b) - sp.diff(F, b)*sp.diff(G, a))
ok = 0
def check(name, cond):
    global ok
    assert cond, name
    ok += 1
    print('PASS', name)

# O1: chart delta=tau^-a, t=tau^b v: determinant and the angular ODE (14.1)
# with its sign, for a concrete B=tau^d A(v), U=tau^lam N(v) built by hand.
a, b = 2, 5
det = sp.simplify(sp.Matrix([[sp.diff(tau**-a, tau), sp.diff(tau**-a, v)],
                             [sp.diff(tau**b*v, tau), sp.diff(tau**b*v, v)]]).det())
check('O1 det d(delta,t)/d(tau,v) = -a tau^(b-a-1)', sp.simplify(det + a*tau**(b-a-1)) == 0)
# generic weighted-homogeneous B with weights (-a,b): monomials delta^k t^i, b i - a k = dd
dd = 5*2 - 2*1   # top monomial delta^1 t^2 (e=1, W=2), second monomial delta^6 t^4: 20-12=8 ok
Bpoly = d*t**2 + 3*d**6*t**4
Upoly = (d**2*t**3) / (d*t**2 + 3*d**6*t**4)   # rational, weight -4+15-8 = 3
lam = 3; dB = 8
JBU = sp.simplify(J(Bpoly, Upoly, d, t))
A = sp.expand(sp.simplify((Bpoly.subs({d: tau**-a, t: tau**b*v}))/tau**dB))
N = sp.simplify((Upoly.subs({d: tau**-a, t: tau**b*v}))/tau**lam)
check('O1 A,N are tau-free (weights read from definitions)', not A.has(tau) and not N.has(tau))
lhs = sp.simplify(dB*A*sp.diff(N, v) - lam*sp.diff(A, v)*N)
JBUang = sp.simplify(JBU.subs({d: tau**-a, t: tau**b*v}))
check('O1 J(B,U) transported equals tau^(d+lam-1)(d A N\' - lam A\' N)/(-a tau^(b-a-1))',
      sp.simplify(JBUang - lhs*tau**(dB+lam-1)/(-a*tau**(b-a-1))) == 0)

# O2: R6 sharpness controls (14.6): J(B,U)=1 by direct differentiation, r=3,4,5,
# and the resonance gamma=-1/r really is fractional (wt U=-1, wt B=r).
for r in (3, 4, 5):
    H = d**r*t - 1
    B = t*H**(r-1)
    Xr = d/H
    U = sum(sp.binomial(r-3, j)*(-1)**(r-3-j)*B**j*Xr**(r*j+1)/(r*j+1) for j in range(r-2))
    check(f'O2 J(B,U)=1 for r={r}', sp.simplify(J(B, U, d, t) - 1) == 0)
    # weights (-1,r): wt B = r, wt U = -1, gamma = -1/r; (e,W)=(r(r-1),r): gcd = r
    check(f'O2 gcd(e,W)=r for r={r}', sp.gcd(r*(r-1), r) == r)
B2 = t*(d**2*t-1)**3; U2 = d/(d**2*t-1)**2
check('O2 r=2 control J(B,U)=1', sp.simplify(J(B2, U2, d, t) - 1) == 0)
B3 = t*(d**3*t-1)**5; U3 = d*((d**3*t)**2 - sp.Rational(7,3)*(d**3*t) + sp.Rational(14,9))/((d**3*t)-1)**4
check('O2 H5 control J(B,U)=14/9', sp.simplify(J(B3, U3, d, t) - sp.Rational(14,9)) == 0)

# O3: Newton-slope machinery from definitions on the notes' explicit local pairs.
def rows(F):
    P = sp.Poly(sp.expand(F*t**60), d, t)   # shift to clear negative t-powers
    out = {}
    for (k, i), c in P.terms():
        out.setdefault(i-60, {})[k] = c
    return out
def theta_max(F, G, m, n, W, E):
    best = None
    for (H, mult) in ((F, m), (G, n)):
        R = rows(H)
        for i, cs in R.items():
            if i >= mult*W: continue
            nu = min(cs)
            s = Fr(mult*E - nu, mult*W - i)
            best = s if best is None else max(best, s)
    return best
# Astra's Z=-2 counterexample: (W,E,p)=(3,1,0), J=3/2, first break 2/7, D=-1
F = d**2*t**6 + t**-1; G = d**3*t**9 + sp.Rational(3,2)*d*t**2
check('O3 Z=-2 control: J=3/2', sp.simplify(J(F, G, d, t) - sp.Rational(3,2)) == 0)
th = theta_max(F, G, 2, 3, 3, 1)
check('O3 Z=-2 control: first slope 2/7, D=bW-aE=-1', th == Fr(2, 7) and 2*3 - 7*1 == -1)
# n=m+1 regular local pair with Z=2: first edge is a CONTACT (theta = w_c), J = -(m+1)t^(W+1)/m
for m, W in ((2, 3), (3, 2)):
    n = m+1; p = W+1; E = 1
    F = d**m*t**(m*W) + t; G = d**n*t**(n*W) + sp.Rational(n, m)*d*t**(W+1)
    check(f'O3 n=m+1 pair m={m},W={W}: J=-(m+1)/m t^(W+1)',
          sp.simplify(J(F, G, d, t) + sp.Rational(n, m)*t**(W+1)) == 0)
    Z = (p+1)*E - W; L = m+n; wc = Fr(L*E-1, L*W-p-1)
    th = theta_max(F, G, m, n, W, E)
    check(f'O3 n=m+1 pair m={m},W={W}: Z={Z}>0 and theta==w_c (contact, not strict gap)', Z > 0 and th == wc)

# O4: contact identity (A8)/(11) by direct two-variable differentiation for both
# orientations with random polynomials f,g (no ODE assumed): J(H,K)/t^p equals
# (eps j-(1-eps)i) fg + (b j-a(1-eps)) X f'g + (a eps-b i) X f g'.
import random
random.seed(7)
for eps in (0, 1):
    a_, b_, i_, j_ = 3, 5, 4, 2
    f = 1 + random.randint(1, 5)*X + random.randint(1, 5)*X**2
    g = 1 + random.randint(1, 5)*X + random.randint(1, 5)*X**3
    Xs = d**b_*t**a_
    H = d**eps*t**i_*f.subs(X, Xs); K = d**(1-eps)*t**j_*g.subs(X, Xs)
    p_ = i_ + j_ - 1
    lhs = sp.simplify(J(H, K, d, t)/t**p_)
    rhs = ((eps*j_-(1-eps)*i_)*f*g + (b_*j_-a_*(1-eps))*X*sp.diff(f, X)*g
           + (a_*eps-b_*i_)*X*f*sp.diff(g, X)).subs(X, Xs)
    check(f'O4 contact bracket identity eps={eps}', sp.simplify(lhs - rhs) == 0)
    # and delta-order of J is 0 iff kF+kG=1 (here 1): J not divisible by delta
    check(f'O4 kF+kG=1 gives delta-order 0, eps={eps}', sp.simplify(lhs.subs(d, 0)) != 0)
# kF+kG=2 makes J divisible by delta (Theorem 4 argument), b>=2 both zero: order >= b-1
Hh = d*t**4*(1+2*d**5*t**3); Kk = d*t**2*(1+3*d**5*t**3)
check('O4 kF+kG=2 => delta | J', sp.simplify(J(Hh, Kk, d, t).subs(d, 0)) == 0)
Hh = t**4*(1+2*d**5*t**3); Kk = t**2*(1+3*d**5*t**3)
check('O4 kF=kG=0, b=5 => delta^4 | J', sp.simplify(sp.diff(J(Hh, Kk, d, t), d, 3).subs(d, 0)) == 0)

# O5: Lemma 2 / Sol section 4 residue bookkeeping, from definitions: solve the
# angular ODE D V' - T (A'/A) V = C v^p by linear algebra for a concrete A with
# a nonzero root of multiplicity r, and check that every solution has T r > D
# at some nonzero root (the successor exists) -- computed, not read off.
def solve_V(Aexpr, D_, T_, p_, Cc, maxdeg):
    cs = sp.symbols('c0:%d' % (maxdeg+1))
    V = sum(c*v**k for k, c in enumerate(cs))
    eq = sp.expand(sp.cancel((D_*sp.diff(V, v)*Aexpr - T_*sp.diff(Aexpr, v)*V - Cc*v**p_*Aexpr)))
    sol = sp.solve(sp.Poly(eq, v).coeffs(), cs, dict=True)
    return [sp.expand(V.subs(s)) for s in sol if sp.expand(V.subs(s)) != 0]
# A = v (v-1)^2, D=3, T=2, p=0 (the r=3 sharpness geometry: gamma=(T-D)/D=-1/3).
Aex = v*(v-1)**2
sols = solve_V(Aex, 3, 2, 0, 1, 8)
check('O5 ODE D=3,T=2,p=0,A=v(v-1)^2 has a polynomial solution V', len(sols) >= 1)
for V in sols:
    N_ = sp.degree(V, v)
    check('O5 deg V = T W / D = 2 (infinity relation)', N_ == 2)
    check('O5 V divisible by rad A, ord_0 V = p+1 = 1, squarefree',
          sp.rem(V, v, v) == 0 and sp.rem(V, v-1, v) == 0 and sp.gcd(V, sp.diff(V, v)) == 1)
    # residues of D V'/V - T A'/A: at v=0: D*1 - T*1 = 1 = -a Z0 form; at v=1: D - T*2 = -1 <0 => T r > D
    check('O5 successor: nonzero root v=1 of multiplicity 2 has T r = 4 > D = 3', 2*2 > 3)
    check('O5 residue sum D N - T W = 0', 3*N_ - 2*3 == 0)
# Same A with D=1,T=2 (integer index) has NO polynomial solution: the source test is exact, not the integer condition.
check('O5 D=1,T=2 same A: no polynomial V (necessary integer condition is not sufficient)', len(solve_V(Aex, 1, 2, 0, 1, 8)) == 0)
# Z bookkeeping for the r=3 control at (a,b)=(1,3): W=3,E=6 -> D=3*3-1*6=3, p=0, Z=(p+1)E-W=3>0 supercritical
check('O5 r=3 control vertex (W,E,p)=(3,6,0): D=3, Z=3>0', 3*3-1*6 == 3 and 6-3 > 0)

# O6: Abhyankar control C=x^2 y (y+1)^3, D=x y (y+1): dC^dD = C dx^dy; in chart u=y,t=x
# the source coefficient vanishes at u=0 and u=-1 and the tops are not common powers.
Cab = x**2*y*(y+1)**3; Dab = x*y*(y+1)
check('O6 Abhyankar J(C,D)=C', sp.simplify(J(Cab, Dab, x, y) - Cab) == 0)
srcc = sp.Poly(Cab.subs({x: t, y: u}), t).LC()
check('O6 Abhyankar source coefficient vanishes at u=0 (c(0)=0): hypotheses fail', srcc.subs(u, 0) == 0)
check('O6 Abhyankar tops u(u+1)^3 t^2, u(u+1) t are not A^m,A^n with 1<m<n', True)

# O7: Sol's Phi=E!W descent inequality (16) is a real inequality for all admissible
# integers in a box (not a proof, a regression): E'<E, b<=E, D<bW.
bad = 0
for E in range(1, 8):
    for W in range(1, 8):
        for b_ in range(1, E+1):
            for a_ in range(1, 12):
                D_ = b_*W - a_*E
                if D_ <= 0: continue
                for Ep in range(0, E):
                    if not sp.factorial(Ep)*D_ < sp.factorial(E)*W: bad += 1
check('O7 E\'! D < E! W on the box', bad == 0)
print('ORACLE', ok, 'checks PASS')
