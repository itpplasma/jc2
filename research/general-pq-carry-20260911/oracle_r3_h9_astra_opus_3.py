#!/usr/bin/env python3
"""Independent Opus oracle for r3-h9 note, sections 9-12 (h9c review).
Everything is computed from definitions (Jacobians, substitutions, the
ODE D R' - T (h'/h) R = C z^p solved by linear algebra with symbolic
roots, truncated finite systems for Theorem 5), not from the note's
formulas. SymPy only."""
import itertools, sys, time
import sympy as sp
from sympy import Rational as Q

t0 = time.time()
RES = []
def check(name, ok):
    RES.append((name, bool(ok)))
    print(("PASS " if ok else "FAIL ") + name)

u, t, z, tau, s = sp.symbols('u t z tau s')

def jac(F, G, x, y):
    return sp.expand(sp.diff(F, x)*sp.diff(G, y) - sp.diff(F, y)*sp.diff(G, x))

# ---------- O1: ramified substitution and the Jacobian factor ----------
# u = tau^-a, t = z tau^b  (i.e. delta = s^a, v = z s^-b, tau = 1/s)
a_, b_ = 2, 3
Fr = u**3*t**2 + 5*u*t**-1 + t**-3 + u**2
Gr = u*t**3 - 2*t + 7*u**4*t**-2
J_ut = jac(Fr, Gr, u, t)
sub = {u: tau**-a_, t: z*tau**b_}
lhs = jac(Fr.subs(sub), Gr.subs(sub), z, tau)
rhs = sp.expand(a_*tau**(b_-a_-1)*J_ut.subs(sub))
check("O1 J_(z,tau)(F,G) = a tau^(b-a-1) J_(u,t)(F,G) under u=tau^-a, t=z tau^b",
      sp.simplify(lhs - rhs) == 0)
# source c(u) t^p -> a c z^p tau^((p+1)b-a-1): T-1 with T=(p+1)b-a
p_ = 2; c0 = 3
src = c0*t**p_
srcT = sp.expand(a_*tau**(b_-a_-1)*src.subs(sub))
check("O1b source degree T-1 with T=(p+1)b-a", srcT == a_*c0*z**p_*tau**((p_+1)*b_-a_-1))

# ---------- O2: face bracket D(n f' g - m f g') at tau-degree (m+n)D-1 ----------
m_, n_, D_ = 2, 3, 4
f = z**2*(z-1)**2; g = z**3*(z-1)**3 + 0
Ff = f*tau**(m_*D_); Gg = g*tau**(n_*D_)
top = jac(Ff, Gg, z, tau)
check("O2 J(f tau^mD, g tau^nD) = D(n f' g - m f g') tau^((m+n)D-1)",
      sp.expand(top - D_*(n_*sp.diff(f,z)*g - m_*f*sp.diff(g,z))*tau**((m_+n_)*D_-1)) == 0)
check("O2b common powers h^m, c h^n have zero bracket",
      sp.expand(n_*sp.diff(f,z)*g - m_*f*sp.diff(g,z)) == 0)

# ---------- O3: H5 local data at lambda ----------
lam, kappa = sp.symbols('lambda kappa', nonzero=True)
B = u*(u-lam)**5
A = B**3
delta = sp.symbols('delta')
Ad = sp.expand(A.subs(u, lam+delta))
ordA = min(sp.Poly(Ad, delta).monoms())[0]
check("O3 ord_(u-lambda) B^3 = 15 (H5 top coefficient A = B^3 for F = A^m v^(6m))", ordA == 15)
# primary edge substitution delta = t^-1, v = z t^3: determinant and source
v = sp.symbols('v')
dl_t = sp.diff(t**-1, t); v_z = sp.diff(z*t**3, z); v_t = sp.diff(z*t**3, t)
det = sp.simplify(dl_t*v_z - 0*v_t)
check("O3b determinant of (delta,v)=(t^-1, z t^3) is -t (so |source| = kappa t, p=1)", det == -t)
# pole degree of vertex (6m,15m) at (a,b)=(1,3): 6m*3 - 15m*1 = 3m
check("O3c pole degree of (6,15) at slope 3 is 3 (normalized): new upper degrees 3m,3n", 6*3-15*1 == 3)

# ---------- O4: direct ODE solvability D h R' - T h' R = C z^p h (linear algebra, symbolic roots) ----------
def ode_solvable(h, D, T, p, Nmax):
    """Is there a polynomial R (deg<=Nmax) with D h R' - T h' R = z^p h (C=1)? Generic symbolic roots."""
    cs = sp.symbols('r0:%d' % (Nmax+1))
    R = sum(c*z**i for i, c in enumerate(cs))
    expr = sp.expand(D*h*sp.diff(R, z) - T*sp.diff(h, z)*R - z**p*h)
    eqs = sp.Poly(expr, z).coeffs()
    sol = sp.linsolve(eqs, cs)
    return sol != sp.EmptySet

def partitions(nn, mx=None):
    if mx is None: mx = nn
    if nn == 0: yield (); return
    for first in range(min(nn, mx), 0, -1):
        for rest in partitions(nn-first, first): yield (first,)+rest

def note_conditions_p0(L, l, a, b, part):
    """(R4.5) as I re-derived it by hand for p=0: N=TL/D integer>=2, N=1 mod a, N l != L, 1+a*#parts<=N, N r_i != L."""
    D = L*b - (L*0)  # placeholder
    return None

def edge_ok_p0(L, K, l, k):
    w = Q(K-k, L-l); b, a = w.p, w.q
    D = L*b - K*a; T = b - a
    if D <= 0 or T <= 0 or (L-l) % a: return None
    d = (L-l)//a
    N = Q(T*L, D)
    good = []
    for part in partitions(d):
        ok = (N.q == 1 and N >= 2 and (N-1) % a == 0 and N*l != L and 1 + a*len(part) <= N
              and all(N*r != L for r in part))
        if ok: good.append(part)
    return (w, D, T, N, a, d, good)

def edge_ok_p1(L, K, l, k):
    """11.2 conditions as re-derived: at nonzero roots D != T r_i; at zero 2D != T l;
    either deg R = 2 (a=1, one distinct nonzero root, D = T l, 2D != T L) or
    N = TL/D integer >= 3, N = 2 mod a, N >= e0 + a*#parts, e0 = 1 if (a=1 and D=T l) else 2."""
    w = Q(K-k, L-l); b, a = w.p, w.q
    D = L*b - K*a; T = 2*b - a
    if D <= 0 or T <= 0 or (L-l) % a: return None
    d = (L-l)//a
    N = Q(T*L, D)
    good = []
    for part in partitions(d):
        if any(D == T*r for r in part) or 2*D == T*l: continue
        case2 = (a == 1 and len(part) == 1 and D == T*l and 2*D != T*L)
        e0 = 1 if (a == 1 and D == T*l) else 2
        caseN = (N.q == 1 and N >= 3 and (N-2) % a == 0 and N >= e0 + a*len(part))
        if case2 or caseN: good.append(part)
    return (w, D, T, N, a, d, good)

def build_h(l, a, part):
    betas = sp.symbols('beta0:%d' % len(part))
    h = z**l
    for bt, r in zip(betas, part): h *= (z**a - bt)**r
    return sp.expand(h)

# primary graph, p = 0, w > 1, from (6,15)
def primary_edges(L, K):
    out = {}
    for l in range(1, L):
        for k in range(0, K):
            w = Q(K-k, L-l)
            if w <= 1: continue
            r = edge_ok_p0(L, K, l, k)
            if r and r[6]: out[(l, k)] = (r[0], r[6])
    return out

note_primary = {(6,15): {(1,0):3,(1,2):Q(13,5),(2,3):3,(3,6):3,(3,7):Q(8,3),(4,7):4,(4,9):3,(5,11):4,(5,12):3},
                (5,12): {(1,2):Q(5,2),(3,7):Q(5,2)}, (5,11): {(1,2):Q(9,4),(2,4):Q(7,3)},
                (4,9): {(1,2):Q(7,3)}, (4,7): {(2,3):2}, (3,7): {(1,2):Q(5,2)},
                (3,6): {(1,0):3,(2,3):3}, (2,4): {}, (2,3): {}, (1,2): {}, (1,0): {}}
allok = True
for V, tab in note_primary.items():
    mine = primary_edges(*V)
    mine_s = {e: w for e, (w, parts) in mine.items()}
    if mine_s != tab:
        allok = False; print("  primary mismatch at", V, "mine", mine_s, "note", tab)
check("O4a primary adjacency table (R4.5, own re-derivation) reproduces the note's table exactly", allok)

# complete paths from (6,15): strictly decreasing slopes > 1, end at K <= L
def paths(V, prev, path):
    L, K = V
    if K <= L: yield path; return
    for e, (w, parts) in primary_edges(L, K).items():
        if w < prev: yield from paths(e, w, path+[(e, w)])
P = list(paths((6,15), sp.oo, []))
check("O4b the only complete primary path is (6,15)->(1,0) at slope 3", P == [[((1,0), 3)]])
# direct ODE test of every listed primary edge from (6,15) (generic symbolic roots) vs. note conditions
mism = []; gen_unsolv = []
for (l, k), (w, parts) in primary_edges(6, 15).items():
    b, a = w.p, w.q; D = 6*b - 15*a; T = b - a
    for part in partitions((6-l)//a):
        h = build_h(l, a, part)
        Nmax = max(int(sp.ceiling(Q(T*6, D))), 1) + 1
        direct = ode_solvable(h, D, T, 0, Nmax)
        if direct and (part not in parts): mism.append(((l,k), part, direct))
        if (not direct) and (part in parts): gen_unsolv.append(((l,k), part))
check("O4c no (6,15) edge/partition is directly solvable (generic roots) while excluded by (R4.5): (R4.5) is a valid necessary filter", not mism)
print("  [O4c] allowed by (R4.5) but generically unsolvable (special loci only, as in section 8):", gen_unsolv)
# a rejected candidate, e.g. (6,15)->(2,5) slope 5/2 and (6,15)->(1,1) slope 14/5: no partition solvable
rej = []
for (l, k) in [(2,5), (1,1), (3,5), (4,8), (5,10)]:
    w = Q(15-k, 6-l); b, a = w.p, w.q; D = 6*b-15*a; T = b-a
    if (6-l) % a or D <= 0: rej.append(((l,k), 'no common-power face')); continue
    for part in partitions((6-l)//a):
        h = build_h(l, a, part); Nmax = max(int(sp.ceiling(Q(T*6, D))), 1) + 1
        if ode_solvable(h, D, T, 0, Nmax): rej.append(((l,k), part))
check("O4d five unlisted (6,15) candidates are unsolvable directly for every partition", not [r for r in rej if r[1] != 'no common-power face'])
print("  [O4] time %.1fs" % (time.time()-t0))

# ---------- O5: secondary graph (p=1, w>1/2), (R4.8), (R4.9) ----------
def secondary_edges(L, K):
    out = {}
    for l in range(1, L):
        for k in range(0, K):
            w = Q(K-k, L-l)
            if w <= Q(1,2): continue
            r = edge_ok_p1(L, K, l, k)
            if r and r[6]: out[(l, k)] = (r[0], r[6])
    return out
note_sec = {(3,1): {(2,0): (1, [(1,)])}, (3,2): {(1,0): (1, [(2,)])}, (3,3): {(1,0): (Q(3,2), [(1,)])},
            (3,4): {(1,1): (Q(3,2), [(1,)])}, (3,5): {(1,1): (2, [(2,),(1,1)]), (2,3): (2, [(1,)])},
            (2,3): {(1,1): (2, [(1,)])}, (1,1): {}, (1,0): {}, (2,0): {}}
ok = True
for V, tab in note_sec.items():
    mine = secondary_edges(*V)
    mine_c = {e: (w, sorted(parts)) for e, (w, parts) in mine.items()}
    tab_c = {e: (w, sorted(parts)) for e, (w, parts) in tab.items()}
    if mine_c != tab_c: ok = False; print("  secondary mismatch at", V, mine_c, tab_c)
check("O5a secondary adjacency table (11.2 conditions, own re-derivation) reproduces the note's table exactly", ok)
# direct ODE solvability (p=1) for the listed secondary edges, generic roots; and the two source primitives
beta, eta = sp.symbols('beta eta', nonzero=True)
h2 = z*(z-beta)**2; R2 = z*(z-beta)
check("O5b r=2 primitive: R' - (h2'/h2) R = -z for h2 = z(z-beta)^2, R = z(z-beta)",
      sp.simplify(sp.diff(R2,z) - sp.diff(h2,z)/h2*R2 + z) == 0)
h3 = z*(z**2+eta); R3 = z**2*(z**2+eta)
check("O5c r=3 primitive: 3R' - 4(h3'/h3) R = 2 eta z for h3 = z(z^2+eta), R = z^2(z^2+eta)",
      sp.simplify(3*sp.diff(R3,z) - 4*sp.diff(h3,z)/h3*R3 - 2*eta*z) == 0)
mism = []
for V in [(3,1),(3,2),(3,3),(3,4),(3,5),(2,3)]:
    L, K = V
    for l in range(1, L):
        for k in range(0, K):
            w = Q(K-k, L-l)
            if w <= Q(1,2): continue
            b, a = w.p, w.q; D = L*b-K*a; T = 2*b-a
            if D <= 0 or T <= 0 or (L-l) % a: continue
            listed = secondary_edges(L, K).get((l,k), (None, []))[1]
            for part in partitions((L-l)//a):
                h = build_h(l, a, part); Nmax = max(int(sp.ceiling(Q(T*L, D))), 2) + 1
                if ode_solvable(h, D, T, 1, Nmax) and part not in listed: mism.append((V,(l,k),part))
check("O5d no secondary edge/partition is directly solvable (p=1, generic roots) while excluded by the 11.2 filter", not mism)
if mism: print("  ", mism)
# (R4.8) n L - (n-m) K = 1 at every secondary vertex, symbolic m, n
m, n = sp.symbols('m n', integer=True, positive=True)
r48 = {V: sp.expand(n*V[0] - (n-m)*V[1]) for V in [(3,1),(3,2),(3,3),(3,4),(3,5),(2,3),(1,1),(1,0),(2,0)]}
check("O5e (R4.8) at (3,4),(3,5),(2,3) is 4m-n, 5m-2n, 3m-n (=1 gives R4.9); at the other vertices it is >= m+... > 1",
      r48[(3,4)] == 4*m-n and r48[(3,5)] == 5*m-2*n and r48[(2,3)] == 3*m-n
      and all(sp.Poly(r48[V], m, n).coeffs() and all(c > 0 for c in sp.Poly(r48[V], m, n).coeffs()) for V in [(3,1),(3,2),(3,3),(1,1),(1,0),(2,0)]))
check("O5f (m,n)=(2,3) meets none of (R4.9)", (4*2-3, 5*2-2*3, 3*2-3) == (5, 4, 3))
# the noncommuting event weight lies below the common-power edge at (3,4) and (3,5) for m>=2 (so both alternatives are genuinely open)
check("O5g event slope n/(n-m) at n=4m-1 is (4m-1)/(3m-1) in (4/3, 3/2) for m>=2; at n=3m-1 (3m-1)/(2m-1) in (3/2,2)",
      all(Q(4,3) < Q(4*mm-1, 3*mm-1) < Q(3,2) and Q(3,2) < Q(3*mm-1, 2*mm-1) < 2 for mm in range(2, 12)))
# transformed data at the two repeated-root secondary edges
check("O5h r=2 edge (a,b)=(1,1): D=1 (upper degrees m,n), T=1, new source degree T-1=0, double root at beta",
      (3*1-2*1, 2*1-1) == (1, 1) and sp.Poly(h2, z).as_expr().subs(z, beta) == 0 and sp.diff(h2, z).subs(z, beta) == 0)
check("O5i r=3 edge (a,b)=(2,3): D=3 (upper degrees 3m,3n), T=4, new source degree 3 = W, both roots of z^2+eta simple",
      (3*3-3*2, 2*3-2) == (3, 4) and sp.discriminant(z**2+eta, z) != 0)
# source after the r=3 substitution: J_(zhat,tau) = a c z^p tau^(T-1) with p=1: 2 kappa zhat tau^3, nonzero at zhat^2 = -eta
srcr3 = sp.expand(2*tau**(3-2-1)*(kappa*t).subs({t: z*tau**3}))
check("O5j r=3 transformed source is 2 kappa z tau^3 (W'=3, p'=3, c(gamma) != 0 at gamma^2=-eta)", srcr3 == 2*kappa*z*tau**3)
print("  [O5] time %.1fs" % (time.time()-t0))

# ---------- O6: Theorem 5 and the degree-one repeated-root obstruction: exact truncated finite systems ----------
def finite_system(W, m_, n_, p, e, Du, extra_modes=0):
    """F = A^m t^(mW)+lower, G = A^n t^(nW)+lower, A = u^e (1 + alpha u), unknown lower modes as
    polynomials in u of degree < Du; impose [t^d] J_(u,t)(F,G) = 0 for d > p and [u^0 t^p] J != 0,
    all equations taken mod u^(Du-1) (valid necessary conditions for power-series coefficients).
    Only the modes that can reach rows >= p are unknown: i >= p+1-nW for F, j >= p+1-mW for G."""
    alpha = sp.Symbol('alpha')
    Apoly = u**e*(1 + alpha*u)
    unknowns = []
    def series(name, lo, hi):
        tot = 0
        for i in range(lo, hi+1):
            cs = sp.symbols('%s%d_0:%d' % (name, i+50, Du))
            unknowns.extend(cs)
            tot += sum(c*u**k for k, c in enumerate(cs))*t**i
        return tot
    F = sp.expand(Apoly**m_*t**(m_*W)) + series('f', p+1-n_*W-extra_modes, m_*W-1)
    G = sp.expand(Apoly**n_*t**(n_*W)) + series('g', p+1-m_*W-extra_modes, n_*W-1)
    SH = 4*n_*W + 8
    J = sp.expand(jac(F, G, u, t)*t**SH)
    Jp = sp.Poly(J, t)
    eqs = []
    for (dS,), coeff in zip(Jp.monoms(), Jp.coeffs()):
        d = dS - SH
        if d > p:
            cp = sp.Poly(sp.expand(coeff), u)
            for (k,), c in zip(cp.monoms(), cp.coeffs()):
                if k <= Du-2: eqs.append(c)
    cp_ = Jp.coeff_monomial(t**(p+SH))
    c0 = sp.Poly(sp.expand(cp_), u).coeff_monomial(1) if cp_ != 0 else sp.Integer(0)
    zeta = sp.Symbol('zeta')
    eqs.append(sp.expand(zeta*c0 - 1))
    G_ = sp.groebner([e_ for e_ in eqs if e_ != 0], *unknowns, zeta, alpha, order='grevlex', domain='QQ')
    return list(G_) == [1], len(unknowns)

for (W, p, e, lab) in [(1, 1, 1, "Theorem 5 W=1 p=W"), (1, 0, 1, "Theorem 5 W=1 p=W-1")]:
    t1 = time.time()
    unit, nu = finite_system(W, 2, 3, p, e, Du=4)
    check("O6 %s, (m,n)=(2,3), A=u(1+alpha u), %d unknown coefficients, rows mod u^3: Groebner unit ideal (no pair with c(0)!=0): exact proof of the truncated statement" % (lab, nu), unit)
    print("  [O6] %.1fs" % (time.time()-t1))

def linear_in_G(W, m_, n_, p, e, Du, nF=4):
    """J(F,.) is linear in G: for random rational lower F-modes, is there a G with rows>p vanishing mod u^(Du-1) and [u^0 t^p]J = 1?"""
    import random; random.seed(11)
    Apoly = u**e; SH = 4*n_*W + 8; bad = 0
    for _ in range(nF):
        F = sp.expand(Apoly**m_*t**(m_*W)); gs = []; G = sp.expand(Apoly**n_*t**(n_*W))
        for i in range(p+1-n_*W, m_*W):
            F += sum(sp.Rational(random.randint(-9, 9), random.randint(1, 4))*u**k for k in range(Du))*t**i
        for j in range(p+1-m_*W, n_*W):
            cs = sp.symbols('g%d_0:%d' % (j+50, Du)); gs.extend(cs); G += sum(c*u**k for k, c in enumerate(cs))*t**j
        Jp = sp.Poly(sp.expand(jac(F, G, u, t)*t**SH), t); eqs = []
        for (dS,), coeff in zip(Jp.monoms(), Jp.coeffs()):
            if dS - SH > p:
                cp = sp.Poly(sp.expand(coeff), u)
                for (k,), c in zip(cp.monoms(), cp.coeffs()):
                    if k <= Du-2: eqs.append(c)
        cp_ = Jp.coeff_monomial(t**(p+SH)); c0 = sp.Poly(sp.expand(cp_), u).coeff_monomial(1) if cp_ != 0 else sp.Integer(0)
        eqs.append(sp.expand(c0 - 1))
        if sp.linsolve(eqs, gs) != sp.EmptySet: bad += 1
    return bad == 0
t1 = time.time()
# INFORMATIONAL ONLY (not checks): the linear-in-G test with RANDOM F-tails is not a valid existence oracle
# (a G exists only for special F even in the permitted regime p = W+1), and the u-truncation mod u^4 is too
# weak for the e = 2 obstruction (its Newton contradiction needs [u^5 t^3] J). Recorded, not counted.
print("  info O6c e=2,p=0,W=1 linear-in-G random-F, rows mod u^4, 'no G' =", linear_in_G(1, 2, 3, 0, 2, Du=5), "(truncation too weak: uninformative)")
print("  info O6d W=2,p=2 linear-in-G random-F 'no G' =", linear_in_G(2, 2, 3, 2, 1, Du=5), "(weak evidence only)")
print("  info O6f p=W+1 control regime, random F 'no G' =", linear_in_G(1, 2, 3, 2, 1, Du=5, nF=2), "(shows random-F tests are not existence tests)")
print("  [O6c-f] %.1fs" % (time.time()-t1))
# sharpness controls of 12.1 (recomputed): source degree W+1 permits a pair; noncoprime (2,4) permits source degree W
Wc = 2; Ac = u*t**Wc
Fc = Ac**2 + t; Gc = Ac**3 + Q(3,2)*Ac*t
check("O6d control F=A^2+t, G=A^3+(3/2)At (A=u t^W): source is -(3/2) t^(W+1), i.e. p=W+1 is NOT excluded",
      sp.expand(jac(Fc, Gc, u, t)) == -Q(3,2)*t**(Wc+1))
Fc2 = Ac**2 + t; Gc2 = Fc2**2 + Ac
check("O6e control F=A^2+t, G=F^2+A: source -t^W with indices (2,4), so coprimality is essential",
      sp.expand(jac(Fc2, Gc2, u, t)) == -t**Wc)
# Abhyankar control C = x^2 y (y+1)^3, D = x y (y+1): dC^dD = C dx^dy; top t-forms with u=y, t=x are u(u+1)^3 t^2, u(u+1) t: not A^m, A^n
x, y = sp.symbols('x y')
Cab = x**2*y*(y+1)**3; Dab = x*y*(y+1)
check("O7 Abhyankar J(C,D) = C; top forms u(u+1)^3 t^2 and u(u+1) t are not powers of one A, and the source has c(0)=0: Theorem 5 inapplicable, not refuted",
      sp.expand(jac(Cab, Dab, x, y) - Cab) == 0 and sp.factor(y*(y+1)**3) != sp.factor((y*(y+1))**2)
      and sp.Poly(sp.expand(Cab.subs({x: t, y: u})), t).coeff_monomial(t**2).subs(u, 0) == 0)
# automorphism control P = x + y^16, Q = y + P^2 (chart u=x,t=y): top t-forms t^16 and t^32, ratio 1:2, no simple root of A
Pa = x + y**16; Qa = y + Pa**2
check("O7b automorphism P=x+y^16, Q=y+P^2 is Keller (J=1) with top y-forms y^16, y^32 (indices 1:2, A constant): outside Theorem 5's hypotheses",
      sp.expand(jac(Pa, Qa, x, y)) == 1 and sp.Poly(sp.expand(Qa), y).degree() == 32)
print("TOTAL %d checks, %d PASS, %.1fs" % (len(RES), sum(1 for _, o in RES if o), time.time()-t0))
sys.exit(0 if all(o for _, o in RES) else 1)
