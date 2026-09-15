#!/usr/bin/env python3
"""Independent Opus oracle for the R7 JC2 bridge (CP/TP notes), computed
from definitions (direct substitution, direct Jacobians, direct series,
direct linear algebra), not from the notes' formulas.

Predictions written before the first run:
O1 CP Theorem 1 on random pairs with lower-weight interior terms, three
   (rho,h) charts: deg_t F_r = rW, top a_r M^r, ord_t = -h r V, bottom tau_r,
   J(F,G) = -h t^(rho-h-1) J(P,Q)(1+ut^rho,t^-h); the (rho,-h)-face of
   P(x+1,y) equals that of P. Abhyankar C,D: J(F,G) = -h t^(rho-h-1) F.
O2 K1,K2: old chart bottoms t^-4m with 1, u^m (D_- = 4m, m); new chart
   bottom 1 at t^-12m for both; J(K^2,K^3)=0; [Eaux,R0]=R0.
O3 Low block in the translated chart, (rho,h)=(3,2), m=1, a=8, b=8:
   nullity of "rows < -a-1 of J(F,G_-)" on the full ambient space = 8,
   on the deck-invariant subspace = 4; N_k has character (-1)^k.
O4 High block on the TP fixture (gamma=2, chi=1): [F^(k/2)]_+ has
   character (-1)^k, k=0..3, with random lower terms present.
O5 (B7) transfer determinant (-1)^(N(N+1)/2) for N=1..5, symbolic xi.
"""
import random, sys
from math import gcd
from functools import reduce
import sympy as sp
from sympy.polys.matrices import DomainMatrix
from sympy import GF

x, y, u, t, xi, eps = sp.symbols('x y u t xi eps')
random.seed(20260915)
FAILS = []
def check(cond, label):
    print(('ok   ' if cond else 'FAIL ') + label)
    if not cond: FAILS.append(label)

def rows(expr):
    """t-degree -> coefficient (rational function of u), via numerator/denominator Polys in t."""
    e = sp.together(sp.expand(expr))
    if e == 0:
        return {}
    num, den = sp.fraction(e)
    Pn = sp.Poly(sp.expand(num), t, domain='ZZ(u)')
    Pd = sp.Poly(sp.expand(den), t, domain='ZZ(u)')
    assert len(Pd.terms()) == 1, 'denominator must be a monomial in t'
    (dk,), dc = Pd.terms()[0]
    return {k[0] - dk: sp.cancel(c.as_expr()/dc.as_expr()) for k, c in Pn.terms() if sp.cancel(c.as_expr()) != 0}

def jac(a, b, v, w):
    return sp.expand(sp.diff(a, v)*sp.diff(b, w) - sp.diff(a, w)*sp.diff(b, v))

def face(p, rho, h):
    """max (rho,-h)-weight and the top-weight part, from the support."""
    P = sp.Poly(p, x, y)
    wmax = max(rho*i - h*j for (i, j), c in P.terms())
    return wmax, sp.expand(sum(c*x**i*y**j for (i, j), c in P.terms() if rho*i-h*j == wmax))

# ---------------- O1: CP Theorem 1 from definitions ----------------
def random_pair(rho, h, r0, s0, es, lams, m, n, U, V):
    R = x**r0*y**s0*sp.prod([(x**h*y**rho - l)**e for l, e in zip(lams, es)])
    W = rho*r0 - h*s0
    out = []
    for r in (m, n):
        a_r = random.choice([2, 3, -1, 5]); tau = random.choice([1, -2, 3, 7])
        p = a_r*sp.expand(R**r)
        if rho*r*U - h*r*V < r*W:      # top vertex below the face: add the pure top row
            p += tau*x**(r*U)*y**(r*V)
        else:                          # top vertex on the face (H6 d=4 shape): tau_r is the face coefficient
            tau = sp.Poly(p, x, y).coeff_monomial(x**(r*U)*y**(r*V))
        assert sp.Poly(p, x, y).degree(y) == r*V and sp.Poly(p, x, y).degree(x) == r*U
        # random interior monomials of strictly lower weight, off the top row
        for _ in range(12):
            i, j = random.randint(0, r*U), random.randint(0, r*V - 1)
            if rho*i - h*j < r*W:
                p += random.randint(-3, 3)*x**i*y**j
        out.append((sp.expand(p), a_r, tau))
    return R, W, out

for (rho, h, r0, s0, es, lams, U, V) in [(3, 2, 1, 0, [1], [1], 3, 4),
                                         (5, 3, 2, 1, [1, 1], [1, -2], 8, 12),
                                         (4, 1, 1, 0, [3], [1], 4, 12)]:
    m, n = 2, 3
    R, W, comps = random_pair(rho, h, r0, s0, es, lams, m, n, U, V)
    M = sp.expand(u**r0*sp.prod([(u**h - l)**e for l, e in zip(lams, es)]))
    Fs = []
    for r, (p, a_r, tau) in zip((m, n), comps):
        wmax, top = face(p, rho, h)
        check(wmax == r*W and sp.expand(top - a_r*R**r) == 0, f'({rho},{h}) r={r}: input face a_r R^r')
        pt = sp.expand(p.subs(x, x + 1))
        wmax2, top2 = face(pt, rho, h)
        check(wmax2 == r*W and sp.expand(top2 - top) == 0, f'({rho},{h}) r={r}: face unchanged by x->x+1')
        F = sp.expand(p.subs({x: 1 + u*t**rho, y: t**(-h)}, simultaneous=True))
        rr = rows(F)
        check(max(rr) == r*W and sp.expand(rr[r*W] - a_r*M**r) == 0, f'({rho},{h}) r={r}: deg_t = rW, top a_r M^r')
        check(min(rr) == -h*r*V and rr[-h*r*V] == tau, f'({rho},{h}) r={r}: ord_t = -hrV, bottom tau_r constant')
        Fs.append(F)
    P, Q = comps[0][0], comps[1][0]
    lhs = jac(Fs[0], Fs[1], u, t)
    rhs = sp.expand(-h*t**(rho-h-1)*jac(P, Q, x, y).subs({x: 1+u*t**rho, y: t**(-h)}, simultaneous=True))
    check(sp.expand(lhs - rhs) == 0, f'({rho},{h}): chain rule J(F,G) = -h t^(rho-h-1) J(P,Q)(1+ut^rho,t^-h)')

# Abhyankar control: J(C,D)=C, so the chart gives J(F,G) = -h t^e F, not a monomial
C = x**2*y*(y+1)**3; D = x*y*(y+1)
check(sp.expand(jac(C, D, x, y) - C) == 0, 'Abhyankar: J(C,D)=C')
for rho, h in [(3, 2), (4, 1)]:
    Fc = sp.expand(C.subs({x: 1+u*t**rho, y: t**(-h)}, simultaneous=True))
    Gc = sp.expand(D.subs({x: 1+u*t**rho, y: t**(-h)}, simultaneous=True))
    check(sp.expand(jac(Fc, Gc, u, t) + h*t**(rho-h-1)*Fc) == 0, f'Abhyankar ({rho},{h}): J(F,G) = -h t^e F (non-monomial, hypothesis kappa const fails)')

# ---------------- O2: K1, K2 controls ----------------
R0 = x*(x*y**4 - 1)**3
X = sp.Symbol('X')
Eaux = x*y*((-4*X**2 + 9*X - 5)/5).subs(X, x*y**4)
check(sp.expand(jac(Eaux, R0, x, y) - R0) == 0, 'K-controls: [Eaux,R0]=R0 (direct bracket)')
for name, K, lead in [('K1', R0 + y**4, lambda m: 1), ('K2', R0 + x*y**8, lambda m: u**m)]:
    check(jac(K**2, K**3, x, y) == 0, f'{name}: J(K^2,K^3)=0 (control, not Keller)')
    for m in (1, 2, 3):
        Km = sp.expand(K**m)
        old = rows(Km.subs({x: u*t**4, y: t**(-1)}, simultaneous=True))
        Am = sp.expand(old[min(old)])
        # divisor-based low index from definitions: gcd(a, finite orders, order at infinity)
        a = -min(old)
        ordsA = [mult for (root, mult) in sp.roots(sp.Poly(Am, u)).items()] if sp.Poly(Am, u).degree() > 0 else []
        Dminus = reduce(gcd, [a] + ordsA + [sp.Poly(Am, u).degree()])
        check(min(old) == -4*m and sp.expand(Am - lead(m)) == 0 and Dminus == (4*m if name == 'K1' else m),
              f'{name} m={m}: old chart bottom t^-4m coeff {lead(m)}, D_- = {Dminus}')
        new = rows(Km.subs({x: 1 + u*t**4, y: t**(-1)}, simultaneous=True))
        check(min(new) == -12*m and new[min(new)] == 1, f'{name} m={m}: translated chart bottom 1 at t^-12m')
        check(max(new) == 4*m and sp.expand(new[4*m] - (u*(u-1)**3)**m) == 0, f'{name} m={m}: translated top (u(u-1)^3)^m at t^4m')

# ---------------- O3: low block completeness, translated chart ----------------
rho, h = 3, 2
R = x*(x**2*y**3 - 1)            # r0=1, s0=0, e=1, W=3, U=3, V=4
p = sp.expand(2*R + 3*x**3*y**4 + x**2*y**2 - y + 2*x*y**3 - x**2*y**3)   # weights 1,2,-2,-3,0 (<W=3), top row pure 3x^3y^4
wmax, top = face(p, rho, h)
check(wmax == 3 and sp.expand(top - 2*R) == 0, 'O3 input: face 2R, W=3')
F = sp.expand(p.subs({x: 1 + u*t**rho, y: t**(-h)}, simultaneous=True))
rr = rows(F); a = -min(rr); tau = rr[min(rr)]
check(a == 8 and tau == 3, f'O3: a = h m V = 8, bottom tau = 3 constant (got a={a}, tau={tau})')
b = 8
# N_k from the DEFINITION: F^(k/a) = tau^(k/a) t^-k (1+E)^(k/a), E = F/(tau t^-a) - 1, binomial series in t
E = sp.expand(F/(tau*t**(-a)) - 1)
def unit_power(q, order):
    """(1+E)^q truncated below t^order, via the binomial series (independent of any recurrence)."""
    acc = sp.S.Zero; Epow = sp.S.One
    for i in range(order + 1):
        acc += sp.binomial(q, i)*Epow
        Epow = sp.expand(Epow*E)
        Epow = sum(c*t**k for k, c in rows(Epow).items() if k <= order) if Epow != 0 else 0
    return sp.expand(acc)
tau_root = sp.Symbol('tr')  # formal a-th root of tau; only its nonzero-ness matters for spans
Ns = {}
for k in range(1, b + 1):
    ser = unit_power(sp.Rational(k, a), k - 1)
    Nk = sp.expand(sum(c*t**(kk - k) for kk, c in rows(ser).items() if kk - k < 0))
    Ns[k] = Nk
    Jk = rows(jac(F, Nk, u, t))
    check(all(kk >= -a - 1 for kk in Jk), f'O3: J(F,N_{k}) has no row below -a-1')
    ch = sp.expand(Nk.subs({u: -u, t: -t}, simultaneous=True) - (-1)**k*Nk)
    check(ch == 0, f'O3: N_{k} has deck character (-1)^{k}')
Nmax = max(sp.Poly(Nk, u).degree() for Nk in Ns.values())
# ambient: G_- = sum g_{k,l} u^k t^l, 0<=k<=Nmax, -b<=l<=-1 ; map to rows < -a-1 of J(F, G_-)
Nmax += 4   # ambient strictly larger than the N_k's u-degrees: tests that no further kernel exists
basis = [(k, l) for l in range(-b, 0) for k in range(0, Nmax + 1)]
lowrows = list(range(-a - b - 1, -a - 1))
Fu, Ft = sp.diff(F, u), sp.diff(F, t)
prime = 2**31 - 1
cols = []
for (k, l) in basis:
    g = u**k*t**l
    J = sp.expand(Fu*sp.diff(g, t) - Ft*sp.diff(g, u))
    Jr = rows(J)
    col = {}
    for rw in lowrows:
        if rw in Jr:
            for (deg,), c in sp.Poly(Jr[rw], u).terms():
                col[(rw, deg)] = int(c)
    cols.append(col)
rowkeys = sorted({key for col in cols for key in col})
mat = [[col.get(key, 0) % prime for col in cols] for key in rowkeys]
dm = DomainMatrix([[GF(prime)(v) for v in row] for row in mat], (len(rowkeys), len(cols)), GF(prime))
rank = dm.rank()
nullity = len(cols) - rank
check(nullity == b, f'O3: nullity of low-row map on full ambient = {nullity} (predicted b = {b}; Nmax={Nmax}, ambient {len(cols)})')
inv_idx = [i for i, (k, l) in enumerate(basis) if (l - rho*k) % h == 0]
dm_inv = DomainMatrix([[GF(prime)(mat[r][i]) for i in inv_idx] for r in range(len(rowkeys))], (len(rowkeys), len(inv_idx)), GF(prime))
null_inv = len(inv_idx) - dm_inv.rank()
check(null_inv == b // h, f'O3: nullity on deck-invariant subspace = {null_inv} (predicted b/h = {b//h})')

# ---------------- O4: high-block deck character on the TP fixture ----------------
rho, h = 3, 2
R = x**2*y*(x**2*y**3 - 1)**2      # r0=2,s0=1,e=2, W=4, gamma=2, chi=1; support (2,1),(4,4),(6,7)
p = sp.expand(R + x**2*y**2 - 2*x*y**5 + x**4*y**6 + 3*y**3)   # weights 2, -7, 0, -6 (<4); top row y^7 pure
wmax, top = face(p, rho, h)
check(wmax == 4 and sp.expand(top - R) == 0, 'O4 input: face R, W=4, gamma=2, chi=1')
F = sp.expand(p.subs({x: 1 + u*t**rho, y: t**(-h)}, simultaneous=True))
rr = rows(F); S = max(rr); A = rr[S]
check(S == 4 and sp.expand(A - u**2*(u**2 - 1)**2) == 0, 'O4: top A = M = u^2(u^2-1)^2 at t^4')
check(sp.expand(F.subs({u: -u, t: -t}, simultaneous=True) - F) == 0, 'O4: F deck invariant')
Ep = sp.expand(F/(A*t**S) - 1)     # series in t^-1 with coefficients in C(u)
def unit_power_inf(q, order):
    acc = sp.S.Zero; Epow = sp.S.One
    for i in range(order + 1):
        acc += sp.binomial(q, i)*Epow
        Epow = sp.expand(Epow*Ep)
        Epow = sum(c*t**k for k, c in rows(Epow).items() if k >= -order) if Epow != 0 else 0
    return sp.expand(acc)
B = u*(u**2 - 1)                    # B^2 = A, gamma = 2 -> D_+ = m*gamma = 2, v = W/gamma = 2
for k in range(0, 4):
    ser = unit_power_inf(sp.Rational(k, 2), 2*k)
    Tk = sp.expand(sum(sp.cancel(c*B**k*t**(kk + 2*k)) for kk, c in rows(ser).items() if kk + 2*k >= 0))
    Jk = rows(jac(F, Tk, u, t))
    check(all(kk <= S - 2 for kk in Jk), f'O4: J(F,T_{k}) has no row >= S-1')
    ch = sp.simplify(Tk.subs({u: -u, t: -t}, simultaneous=True) - (-1)**k*Tk)
    check(ch == 0, f'O4: T_{k} has deck character (-1)^{k} (zeta^(-k h s0/gamma) = (-1)^k)')

# ---------------- O5: (B7) transfer determinant ----------------
for N in range(1, 6):
    a_syms = sp.symbols(f'a0:{N+1}')
    f = sum(a_syms[r]*(u - xi)**r for r in range(N + 1))
    g = sp.expand(eps**N*f.subs(u, 1/eps))
    Mx = sp.Matrix([[sp.Poly(g, eps).coeff_monomial(eps**d).coeff(a_syms[r]) for r in range(N + 1)] for d in range(N + 1)])
    check(sp.simplify(Mx.det() - (-1)**(N*(N+1)//2)) == 0, f'O5: N={N} transfer determinant (-1)^(N(N+1)/2) for symbolic xi')

print('FAILS:', FAILS if FAILS else 'none')
sys.exit(1 if FAILS else 0)
