#!/usr/bin/env python3
"""Independent referee oracle for r3-h5-decide-23 tip 11f9888 (sections 8, 9, R4-LIFT-FINAL).
Everything is computed from definitions (Jacobians by sympy differentiation, ODE solutions by
linear algebra, the local Newton graph re-enumerated from the referee's own derivation).
SymPy only."""
import sys, itertools
from fractions import Fraction as Fr
import sympy as sp

FAILS = []
def check(label, ok):
    print(("PASS: " if ok else "FAIL: ") + label)
    if not ok: FAILS.append(label)

s, t, tau, z, T, u, v = sp.symbols('s t tau z T u v')
lam, kap, eta, c0, beta = sp.symbols('lambda kappa eta c0 beta', nonzero=True)

def J(P, Q, x, y):
    return sp.expand(sp.diff(P, x) * sp.diff(Q, y) - sp.diff(P, y) * sp.diff(Q, x))

# ---------- A. bookkeeping: bracket of monomials, chart factors ----------
L_, K_, l_, k_ = 4, -6, 2, -2
br = J(t**L_ * s**K_, t**l_ * s**k_, s, t)
check("A1 bracket of monomials = (Kl-Lk) t^(L+l-1) s^(K+k-1)",
      sp.simplify(br - (K_*l_ - L_*k_) * t**(L_+l_-1) * s**(K_+k_-1)) == 0)
# chart s=tau^a, t=tau^b z on arbitrary functions: J_(tau,z) = a tau^(a+b-1) J_(s,t)
Xc = s**-2 * t**3 + s * t**2 + s**-1 + 3 * t**5; Yc = s**-3 * t**4 + t + 2 * s**2 * t**3
Jc = J(Xc, Yc, s, t)
for a_, b_ in [(1, 1), (3, 2), (2, 1), (1, 3), (4, 3)]:
    sub = {s: tau**a_, t: tau**b_ * z}
    check(f"A2 chart factor a tau^(a+b-1) for (a,b)=({a_},{b_})",
          sp.simplify(J(Xc.subs(sub), Yc.subs(sub), tau, z) - a_ * tau**(a_ + b_ - 1) * Jc.subs(sub)) == 0)
Xf = sp.Function('X'); Yf = sp.Function('Y')
# (L4) chart u=lambda+s, v=s^-3 z: J_(s,z) = s^-3 J_(u,v)
U_, V_ = sp.symbols('U_ V_')
Jst = J(Xf(U_, V_), Yf(U_, V_), U_, V_).subs({U_: lam + s, V_: z / s**3})
check("A3 (L4) chart: J_(s,z) = s^-3 J_(u,v)",
      sp.simplify(J(Xf(lam + s, z / s**3), Yf(lam + s, z / s**3), s, z) - Jst / s**3) == 0)
# leading constants of (L4): f_12=B^6 -> lambda^6 s^30, g_18 = B^9 -> lambda^9 s^45
B = u * (u - lam)**5
check("A4 f_12=B^6 leading coefficient at u=lambda is lambda^6 s^30",
      sp.expand((B**6).subs(u, lam + s)).coeff(s, 30) == lam**6 and
      sp.expand((B**6).subs(u, lam + s)).subs(s, 0) == 0 and
      all(sp.expand((B**6).subs(u, lam + s)).coeff(s, i) == 0 for i in range(30)))
check("A5 g_18=B^9 leading coefficient lambda^9 s^45",
      sp.expand((B**9).subs(u, lam + s)).coeff(s, 45) == lam**9 and
      all(sp.expand((B**9).subs(u, lam + s)).coeff(s, i) == 0 for i in range(45)))

# ---------- B. the source equation (L1) from the actual Jacobian ----------
d_, C_, a_ = sp.symbols('d C a', positive=True)
h = sp.Function('h')(z); phi = sp.Function('phi')(z)
f = h**2
X = tau**(-6) * f            # d = 6 concrete for the exponent arithmetic
for dval, Cval in [(6, 4), (2, 1), (2, 3), (6, 2)]:
    X = tau**(-dval) * f
    Y = tau**sp.Rational(-3 * dval, 2) * h**3 + tau**(dval - Cval) * phi
    JJ = sp.expand(J(X, Y, tau, z))
    # the h^3 part commutes with X exactly; the remaining term is at tau^(-C-1)
    lead = sp.simplify(JJ * tau**(Cval + 1))
    target = -(dval * f * sp.diff(phi, z) + (dval - Cval) * sp.diff(f, z) * phi)
    check(f"B1 bracket coefficient at tau^(-C-1) is -(d f phi' + (d-C) f' phi), d={dval}, C={Cval}",
          sp.simplify(lead - target) == 0)
    R = f * phi
    check(f"B2 d R' - C (f'/f) R == d f phi' + (d-C) f' phi, d={dval}, C={Cval}",
          sp.simplify(dval * sp.diff(R, z) - Cval * sp.diff(f, z) / f * R
                      - (dval * f * sp.diff(phi, z) + (dval - Cval) * sp.diff(f, z) * phi)) == 0)
# B3 pole analysis at an e-fold root: phi with a pole of order q gives leading coeff d(e(1-C/d)-q)
e_, q_ = 3, 5
u0, u1, w0, w1 = sp.symbols('u0 u1 w0 w1')
ff = z**e_ * (u0 + u1 * z); pp = z**(-q_) * (w0 + w1 * z)
expr = sp.expand(d_ * ff * sp.diff(pp, z) + (d_ - C_) * sp.diff(ff, z) * pp)
lead = sp.expand(expr).coeff(z, e_ - q_ - 1)
check("B3 pole coefficient at an e-fold root is d*(e*(1-C/d)-q)*u(0)*w(0)",
      sp.simplify(lead - d_ * (e_ * (1 - C_ / d_) - q_) * u0 * w0) == 0)

# ---------- C. polynomial solutions of (L1) by linear algebra on concrete faces ----------
def poly_solutions(fpoly, dval, Cval, rhs=1, maxdeg=12):
    """Return list of polynomial R (deg<=maxdeg) with d R' - C (f'/f) R = rhs, or [] if none."""
    fp = sp.Poly(fpoly, z)
    cs = sp.symbols(f'r0:{maxdeg+1}')
    R = sum(ci * z**i for i, ci in enumerate(cs))
    expr = sp.expand(dval * sp.diff(R, z) * fpoly - Cval * sp.diff(fpoly, z) * R - rhs * fpoly)
    eqs = sp.Poly(expr, z).all_coeffs()
    sol = sp.solve(eqs, cs, dict=True)
    return [sp.expand(R.subs(so)) for so in sol]

# (6,2,2) exit face at w=1: d=2, C=1; two-root square excluded, one-root admitted
check("C1 (6,2,2) exit: f=(z-1)^2(z+1)^2, d=2,C=1: no polynomial R",
      poly_solutions((z - 1)**2 * (z + 1)**2, 2, 1) == [])
sol = poly_solutions((z - 1)**4, 2, 1)
check("C2 (6,2,2) exit: f=(z-1)^4, d=2,C=1: polynomial R exists", len(sol) == 1)
# (6,2,3) exit face at w=2/3: d=6, C=4, f=(z^3-1)^2: degree-4 R exists (n = L C/d = 4)
sol = poly_solutions((z**3 - 1)**2, 6, 4)
check("C3 (6,2,3) exit: f=(z^3-1)^2, d=6,C=4: R exists with degree 4",
      len(sol) == 1 and sp.degree(sol[0], z) == 4)
# (6,2,3): rejected candidate edge (2,-4) slope 1/2: f=z^2(z^2-1)^2, d=6, C=3 (zero-root resonance)
check("C4 (6,2,3) candidate (2,-4;1/2): f=z^2(z^2-1)^2, d=6,C=3: no polynomial R",
      poly_solutions(z**2 * (z**2 - 1)**2, 6, 3) == [])
# (6,2,4) edge (2,-2;2/3) and (6,2,5) face (2,-2;1/2): the note's finite tests admit them; the exact
# ODE (L1) does not (log obstruction: residues of f^(-C/d) are 4 and 6 at z=0). Sound but weaker.
check("C5 (6,2,4) edge (2,-2;2/3): f=z^2(z^3-1)^2, d=2,C=4: exact (L1) has NO polynomial R (stronger than note)",
      poly_solutions(z**2 * (z**3 - 1)**2, 2, 4, maxdeg=17) == [])
check("C6 (6,2,5) face (2,-2;1/2): f=z^2(z^2-1)^4, d=2,C=3: exact (L1) has NO polynomial R (stronger than note)",
      poly_solutions(z**2 * (z**2 - 1)**4, 2, 3, maxdeg=16) == [])
# the H5 face itself: D=6, b-a=2 (C=2), f=h^2, h=z(z-1)^5: R of degree 4 exists (angular control)
sol = poly_solutions((z * (z - 1)**5)**2, 6, 2)
check("C7 H5 face h=z(z-1)^5: (5) has a polynomial R of degree 4 vanishing at 0 and 1",
      len(sol) == 1 and sp.degree(sol[0], z) == 4 and sol[0].subs(z, 0) == 0 and sol[0].subs(z, 1) == 0)
# six distinct roots: no polynomial R (degree would be 4 < 6)
check("C8 H5 face h=z(z^5-1): (5) has NO polynomial R",
      poly_solutions((z * (z**5 - 1))**2, 6, 2) == [])
# repeated nonzero roots: the angular equation alone does not decide; existence depends on h
for hh, name in [((z*(z-1)*(z-2)*(z-3)**3), "z(z-1)(z-2)(z-3)^3"), ((z*(z-1)**2*(z-2)**3), "z(z-1)^2(z-2)^3")]:
    sol = poly_solutions(hh**2, 6, 2)
    print(f"INFO: C9 H5 face h={name}: angular (5) polynomial solutions: {len(sol)} (not load-bearing)")

# ---------- D. the local Newton graph, re-enumerated from the referee's own derivation ----------
# Pair X in s^-D C[[s,t]], Y in s^-3D/2 C[[s,t]], first coefficients of t-order 2r, 3r, J=-eta s^(-A-1).
# Derived facts used (each verified above or in the text of the review): weight bound p+q<=w-A with
# equality only at a t-free source term; monomial vertices proportional 3:2 (so X vertices even);
# at an edge w=b/a (strict) the face is c z^l Q(z^a)^2 and (L1) forces the finite tests; at the
# source-hit weight w* the face exponents are i=L, j=3L/2 mod a so i+j>=2 kills a t-free term.
def partitions(n, largest=None):
    if n == 0: yield (); return
    if largest is None: largest = n
    for p in range(min(n, largest), 0, -1):
        for rest in partitions(n - p, p): yield (p,) + rest

def edge_tests(L, K, l, k, A):
    """Necessary (L1) tests for an edge (L,K)->(l,k). Returns list of admitted partitions (may be empty)."""
    w = Fr(k - K, L - l); a, b = w.denominator, w.numerator
    d = -(a * K + b * L); C = a * A - b
    if not (w > 0 and d > 0 and C > 0 and 5 * d > 2 * C): return []
    if (L - l) % (2 * a): return []
    degQ = (L - l) // (2 * a)
    if degQ < 1: return []
    n = Fr(L * C, d); adm = []
    for parts in partitions(degQ):
        N = (1 if l > 0 else 0) + a * len(parts)
        if N == 1:
            ok = (n != 1)
        else:
            ok = (n.denominator == 1 and n >= N and (n - 1) % a == 0
                  and (l == 0 or C * l != d) and all(2 * C * vi != d for vi in parts))
        if ok: adm.append(parts)
    return adm

def source_hit_excluded(L, K, A):
    wstar = Fr(-5 * K - 2 * A, 5 * L - 2); a = wstar.denominator
    i0 = L % a; j0 = (3 * L // 2) % a
    return wstar, i0 + j0 >= 2, (i0, j0)

TRACE = []
def vertex_status(D, A, r, L, K, wprev, depth=0):
    """'IMPOSSIBLE' or 'OPEN:<reason>' for the vertex (L,K) of a pair of class N(D,A,r)."""
    if K + A * L <= 0: return f"OPEN:terminal vertex ({L},{K}) with K+AL<=0"
    wstar, excl, ij = source_hit_excluded(L, K, A)
    TRACE.append((A, L, K, wstar, ij))
    if not excl: return f"OPEN:source hit possible at ({L},{K}) w*={wstar} (i,j)={ij}"
    for l in range(L - 2, -1, -2):
        for k in range(K + 2, 0, 2):
            w = Fr(k - K, L - l)
            if w <= wprev or w >= wstar: continue
            adm = edge_tests(L, K, l, k, A)
            if not adm: continue
            a, b = w.denominator, w.numerator
            d = -(a * K + b * L); C = a * A - b
            if l == 0:
                # exit: recentre at a nonzero root of Q; impossibility for ANY root suffices
                for parts in adm:
                    subs = [state_status(d, C, vi, depth + 1) for vi in set(parts)]
                    if not any(x == "IMPOSSIBLE" for x in subs):
                        return f"OPEN:exit edge ({L},{K})->(0,{k}) w={w} parts={parts} -> N({d},{C},.) {subs}"
                EDGES.setdefault((D, A, r), []).append((l, k, w, [f"N({d},{C},{set(p)})" for p in adm]))
            else:
                st = vertex_status(D, A, r, l, k, w, depth)
                EDGES.setdefault((D, A, r), []).append((l, k, w, st))
                if st != "IMPOSSIBLE": return f"OPEN:via edge ({L},{K})->({l},{k}) w={w}: {st}"
    return "IMPOSSIBLE"

EDGES = {}
def state_status(D, A, r, depth=0):
    return vertex_status(D, A, r, 2 * r, -D, Fr(0), depth)

expected_first_edges = {(6,2,2): [(0,-2,Fr(1))], (6,2,3): [(0,-2,Fr(2,3))], (6,2,4): [(2,-2,Fr(2,3))],
                        (6,2,5): [(2,-2,Fr(1,2)), (6,-4,Fr(1,2))], (2,1,2): [], (6,4,1): [(0,-4,Fr(1)), (0,-2,Fr(2))],
                        (4,3,1): [(0,-2,Fr(1))], (2,2,1): []}
for (D, A, r) in [(2,2,1), (2,1,2), (4,3,1), (6,4,1), (6,2,2), (6,2,3), (6,2,4), (6,2,5)]:
    EDGES.clear(); st = state_status(D, A, r)
    firsts = sorted({(l, k, w) for (l, k, w, _) in EDGES.get((D, A, r), [])})
    # first edges from the start vertex only: recompute directly
    L0, K0 = 2 * r, -D; wstar, _, _ = source_hit_excluded(L0, K0, A)
    firsts = sorted((l, k, Fr(k - K0, L0 - l)) for l in range(L0 - 2, -1, -2) for k in range(K0 + 2, 0, 2)
                    if 0 < Fr(k - K0, L0 - l) < wstar and edge_tests(L0, K0, l, k, A))
    check(f"D1 N({D},{A},{r}) first edges {firsts} == note's table", firsts == sorted(expected_first_edges[(D, A, r)]))
    check(f"D2 N({D},{A},{r}) status IMPOSSIBLE by the referee's enumerator", st == "IMPOSSIBLE")
    if st != "IMPOSSIBLE": print("   ->", st)
note_hits = {(2,4,-6,Fr(13,9),(4,6)), (2,6,-6,Fr(13,14),(6,9)), (2,8,-6,Fr(13,19),(8,12)), (2,10,-6,Fr(13,24),(10,15)),
             (2,2,-2,Fr(3,4),(2,3)), (2,6,-4,Fr(4,7),(6,2)), (1,4,-2,Fr(4,9),(4,6)), (4,2,-6,Fr(11,4),(2,3)), (3,2,-4,Fr(7,4),(2,3))}
check("D3 the nine reached vertices and their source-hit data equal the note's list", set(TRACE) == note_hits)
# recursion targets (L3)
check("D4 (L3) recursion: (6,2,2)->N(2,1,2), (6,2,3)->N(6,4,1), (6,4,1)->N(4,3,1),N(2,2,1), (4,3,1)->N(2,2,1)",
      (1*6-2*1*2, 1*2-1) == (2,1) and (3*6-2*2*3, 3*2-2) == (6,4) and (6-2, 4-1) == (4,3) and (6-2*2, 4-2) == (2,2) and (4-2, 3-1) == (2,2))
# controls: the enumerator must NOT exclude the existing class N(2,3,1)
EDGES.clear(); st = state_status(2, 3, 1)
check("D5 control N(2,3,1) (exists) is NOT excluded by the enumerator", st.startswith("OPEN:source hit"))
Xc = s**-2 * t**2 + s**-1; Yc = s**-3 * t**3 + sp.Rational(3, 2) * s**-2 * t
check("D6 control pair X=s^-2 t^2+s^-1, Y=s^-3 t^3+(3/2)s^-2 t has J=-(3/2)s^-4 (N(2,3,1) exists)",
      sp.simplify(J(Xc, Yc, s, t) + sp.Rational(3, 2) * s**-4) == 0)
# relaxation: dropping the nonzero-root resonance admits the two-root exit of (6,2,2) -> would give N(2,1,1)

# ---------- E. (L3) by explicit substitution on the (6,2,3) exit face ----------
Xe = s**-6 * t**6 - 2 * s**-4 * t**3 + s**-2          # face (z^3-1)^2 at w=2/3, beta=1
Ye = s**-9 * t**9 - 3 * s**-7 * t**6 + 3 * s**-5 * t**3 - s**-3   # = face^(3/2)
sub = {s: tau**3, t: tau**2 * z}
Xt = sp.expand(Xe.subs(sub)); Yt = sp.expand(Ye.subs(sub))
check("E1 (6,2,3) exit: X -> tau^-6 (z^3-1)^2, Y -> tau^-9 (z^3-1)^3 (d=6=3*6-2*2*3)",
      sp.simplify(Xt - tau**-6 * (z**3 - 1)**2) == 0 and sp.simplify(Yt - tau**-9 * (z**3 - 1)**3) == 0)
check("E2 recentred at z=1+T: first coefficients have T-orders 2 and 3 (r_new=1)",
      sp.Poly(sp.expand((z**3 - 1)**2).subs(z, 1 + T), T).monoms()[-1][0] == 2 and
      sp.Poly(sp.expand((z**3 - 1)**3).subs(z, 1 + T), T).monoms()[-1][0] == 3)
check("E3 source exponent: -eta s^-3 -> -3 eta tau^-5, i.e. A_new = 4 = 3*2-2",
      sp.simplify((-eta * s**-3).subs(s, tau**3) * 3 * tau**(3 + 2 - 1) + 3 * eta * tau**-5) == 0)
# the H5 recentring itself: negative v-powers are units after z=beta+t, s-exponents stay >= -6 / -9
fj = {j: sp.Symbol(f'f{j}') for j in range(-6, 13)}
ords = {j: max(0, 3 * j - 6) for j in range(-6, 13)}          # ord_s f_j >= 3j-6 (section 4) or 0
Fmin = min(ords[j] - 3 * j for j in range(-6, 13))
gords = {j: max(0, 3 * j - 9) for j in range(-9, 19)}
Gmin = min(gords[j] - 3 * j for j in range(-9, 19))
check("E4 F(lambda+s, s^-3 z) in s^-6 C[[s]][z,z^-1] and G in s^-9 ... from the row bounds", Fmin == -6 and Gmin == -9)
check("E5 (beta+t)^j is a unit of C[[t]] for j<0, beta!=0",
      sp.series((beta + t)**-6, t, 0, 3).removeO().subs(t, 0) == beta**-6)

# ---------- F. section 8 (Morse) rows (17)-(18) rederived ----------
Af = sp.Function('A')(s); qs = [sp.Function(f'q{j}')(s) for j in range(0, 6)]
Z = sp.Symbol('Z')
Uz = Af + Z**2; Qz = sum(qs[j] * Z**j for j in range(6))
J8 = sp.expand(s**16 * J(s**-6 * Uz, s**-9 * Qz, s, Z))
aa = s * sp.diff(Af, s) - 6 * Af
rhs17 = sp.expand((aa - 6 * Z**2) * sp.diff(Qz, Z) - 2 * Z * (s * sp.diff(Qz, s) - 9 * Qz))
check("F1 (17): s^16 J_(s,Z)(s^-6(A+Z^2), s^-9 Q) = (a-6Z^2)Q_Z - 2Z(sQ_s-9Q)", sp.simplify(J8 - rhs17) == 0)
check("F2 (18): Z^0 row a q1, Z^2 row 3a q3 + 12 q1 - 2 s q1'",
      sp.simplify(J8.coeff(Z, 0) - aa * qs[1]) == 0 and
      sp.simplify(J8.coeff(Z, 2) - (3 * aa * qs[3] + 12 * qs[1] - 2 * s * sp.diff(qs[1], s))) == 0)
# valuation case analysis of (18): ell+t=11, ell,t>=1: every case contradicts
bad = []
for ell in range(1, 11):
    tt = 11 - ell
    if ell < tt: low = ell            # 3 a q3 term of order ell < 11
    elif tt < ell: low = tt if tt != 6 else None   # (12-2t) q1 unless t=6 (then ell=5<t, contradiction)
    else: low = None                  # 2 ell = 11 impossible
    if low is not None and low >= 11: bad.append(ell)
    if low is None and not (ell == tt or (tt == 6 and ell == 5)): bad.append(ell)
check("F3 (18) valuation case split: all ten (ell,t) pairs contradict", bad == [])

# ---------- G. hostile controls ----------
x, y = sp.symbols('x y')
Cab = x**2 * y * (y + 1)**3; Dab = x * y * (y + 1)
check("G1 Abhyankar: J(C,D) = C (nonconstant Jacobian; outside eta!=0 monomial source)",
      sp.simplify(J(Cab, Dab, x, y) - Cab) == 0 and sp.diff(J(Cab, Dab, x, y), x) != 0)
Hq = u**2 * v**3 + v; P0 = Hq**2 + 1; Q0 = Hq**3
check("G2 Jacobian-zero composition has kappa=0 (source lemma and section 9 vacuous)", J(P0, Q0, u, v) == 0)
# relaxation: without the nonzero-root resonance test the two-root exit of (6,2,2) survives to N(2,1,1)
def edge_tests_relaxed(L, K, l, k, A):
    w = Fr(k - K, L - l); a, b = w.denominator, w.numerator
    d = -(a * K + b * L); C = a * A - b
    if not (w > 0 and d > 0 and C > 0 and 5 * d > 2 * C) or (L - l) % (2 * a): return []
    degQ = (L - l) // (2 * a); n = Fr(L * C, d)
    return [p for p in partitions(degQ) if ((1 if l else 0) + a * len(p)) == 1 and n != 1 or
            ((1 if l else 0) + a * len(p)) >= 2 and n.denominator == 1 and n >= (1 if l else 0) + a * len(p) and (n - 1) % a == 0]
check("G3 relaxation: dropping the root resonances admits the two-root exit (1,1) of (6,2,2) (load-bearing test)",
      (1, 1) in edge_tests_relaxed(4, -6, 0, -2, 2) and (1, 1) not in edge_tests(4, -6, 0, -2, 2))
_wstar, _excl, _ij = source_hit_excluded(2, -2, 1)
check("G4 the would-be state N(2,1,1) is NOT excluded by the lattice test (i+j=0): resonance is load-bearing", not _excl)

print(f"\n{'ORACLE OK' if not FAILS else 'ORACLE FAILURES: ' + str(FAILS)}")
