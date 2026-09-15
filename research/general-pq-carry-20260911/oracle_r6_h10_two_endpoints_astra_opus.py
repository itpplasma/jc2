#!/usr/bin/env python3
"""Independent Opus oracle for R6-4 (r6-h10-two-endpoints-gpt-6-astra-pro-20260915
and its -global-source / -first-source-jets addenda). SymPy only.
Everything is computed from the definitions (chart x = u t^2, y = 1/t; finite end
u = 1+d, t = d^-3 z; infinity u = 1/e, t = e^2 z) and NOT from the note's
formulas (9), (16), (17). Predictions are stated before each block.
"""
import time, random, itertools
import sympy as s

T0 = time.monotonic(); N = 0
def check(ok, label):
    global N
    if not ok: raise AssertionError(label)
    N += 1; print('PASS', label, flush=True)

x, y, u, t, d, e, z, lam, c, kap = s.symbols('x y u t d e z lam c kap')
def jac(F, G, a, b): return s.diff(F, a)*s.diff(G, b) - s.diff(F, b)*s.diff(G, a)
CH = {x: u*t**2, y: 1/t}
FIN = {u: 1+d, t: z/d**3}      # x = (1+d) z^2/d^6, y = d^3/z
INF = {u: 1/e, t: e**2*z}      # x = e^3 z^2,       y = 1/(e^2 z)

# ---------------- O1: chain rule (9)/(16) from definitions, random dense pairs
# Prediction: with O_d := d (f_z g_d - f_d g_z) + 3m f g_z - 3n f_z g, f = d^(3m) F|chart,
# one has O_d == d^E * J_xy(F,G)|chart, E = 3(m+n)-2, as rational functions, for ANY
# polynomial pair (no support hypothesis needed for the identity itself); and
# O_e == -e^I * J_xy|chart, I = 6(m+n)+1.  Checked on random pairs and on the
# Abhyankar pair, for (m,n) in {(2,3),(2,7),(3,7)}.
random.seed(7)
def rand_poly(deg, k=6):
    mons = [x**i*y**j for i in range(deg+1) for j in range(deg+1)]
    return sum(random.randint(-3,3)*m for m in random.sample(mons, k))
pairs = [(rand_poly(4), rand_poly(4)), (rand_poly(5), rand_poly(3)),
         (x**2*y*(y+1)**3, x*y*(y+1)),               # Abhyankar 1994 L3.5 R1
         (x+y**3, y+(x+y**3)**2)]                    # automorphism control
for (F, G) in pairs:
    J = s.expand(jac(F, G, x, y))
    for (m, n) in ((2,3), (2,7), (3,7)):
        E = 3*(m+n)-2; I = 6*(m+n)+1
        Fc = F.subs(CH, simultaneous=True); Gc = G.subs(CH, simultaneous=True)
        f = d**(3*m)*Fc.subs(FIN, simultaneous=True); g = d**(3*n)*Gc.subs(FIN, simultaneous=True)
        Od = d*(s.diff(f,z)*s.diff(g,d) - s.diff(f,d)*s.diff(g,z)) + 3*m*f*s.diff(g,z) - 3*n*s.diff(f,z)*g
        Jd = d**E * J.subs(CH, simultaneous=True).subs(FIN, simultaneous=True)
        check(s.cancel(Od - Jd) == 0, f'(9) finite chain rule from definitions (m,n)={(m,n)} pair {pairs.index((F,G))}')
        B = e**(6*m)*Fc.subs(INF, simultaneous=True); C = e**(6*n)*Gc.subs(INF, simultaneous=True)
        Oe = e*(s.diff(B,z)*s.diff(C,e) - s.diff(B,e)*s.diff(C,z)) + 6*m*B*s.diff(C,z) - 6*n*s.diff(B,z)*C
        Je = -e**I * J.subs(CH, simultaneous=True).subs(INF, simultaneous=True)
        check(s.cancel(Oe - Je) == 0, f'(9) infinity chain rule from definitions (m,n)={(m,n)} pair {pairs.index((F,G))}')
check(s.expand(jac(x**2*y*(y+1)**3, x*y*(y+1), x, y) - x**2*y*(y+1)**3) == 0, 'Abhyankar control: J(C,D) = C')
check(s.simplify(jac(x+y**3, y+(x+y**3)**2, x, y)) == 1, 'automorphism control J = 1')
print(f'--- O1 done {time.monotonic()-T0:.1f}s')

# ---------------- O2: the two-window lemma (Theorem 3 core), linear in J
# Prediction: on the space of polynomials J with support in region (10) of the
# global-source addendum {i,j>=0, 2i-j<=6s-2, 2j-3i<=6s}, the joint conditions
#   every coefficient of d^r z^l in d^E J|chart|FIN vanishes for r < E, and
#   every coefficient of e^r z^l in e^I J|chart|INF vanishes for r < I
# have kernel exactly the constants (dimension 1); either window alone has a
# strictly larger kernel. s = 2 exact over Q by direct SymPy expansion; s = 3, 4
# by modular rank (rank mod p <= rank over Q, so kernel over Q <= kernel mod p,
# and 1 is in the kernel, so equality).
def region(ss):
    return [(i, j) for i in range(18*ss+1) for j in range(30*ss+1)
            if 2*i-j <= 6*ss-2 and 2*j-3*i <= 6*ss]
def window_rows_exact(ss):
    E = 3*ss-2; I = 6*ss+1
    mons = region(ss); fin = {}; inf = {}
    for k, (i, j) in enumerate(mons):
        Wd = s.expand(d**E * (x**i*y**j).subs(CH, simultaneous=True).subs(FIN, simultaneous=True))
        We = s.expand(e**I * (x**i*y**j).subs(CH, simultaneous=True).subs(INF, simultaneous=True))
        for term in s.Add.make_args(Wd):
            r = int(term.as_powers_dict().get(d, 0)); l = int(term.as_powers_dict().get(z, 0))
            cf = term.subs({d: 1, z: 1})
            if r < E: fin.setdefault((r, l), {})[k] = cf
        for term in s.Add.make_args(We):
            r = int(term.as_powers_dict().get(e, 0)); l = int(term.as_powers_dict().get(z, 0))
            cf = term.subs({e: 1, z: 1})
            if r < I: inf.setdefault((r, l), {})[k] = cf
    return mons, fin, inf
def to_matrix(rows, ncol):
    M = []
    for key, row in rows.items():
        M.append([row.get(k, 0) for k in range(ncol)])
    return s.Matrix(M) if M else s.zeros(0, ncol)
mons, fin, inf = window_rows_exact(2)
nc = len(mons)
Mf = to_matrix(fin, nc); Mi = to_matrix(inf, nc)
Mboth = Mf.col_join(Mi)
ker = Mboth.nullspace()
check(len(ker) == 1 and ker[0][mons.index((0, 0))] != 0 and all(ker[0][k] == 0 for k in range(nc) if mons[k] != (0, 0)),
      f's=2: both windows, kernel = constants only ({nc} monomials, {Mboth.rows} rows)')
check(len(Mf.nullspace()) > 1, f's=2: finite window alone leaves kernel dim {len(Mf.nullspace())} > 1')
check(len(Mi.nullspace()) > 1, f's=2: infinity window alone leaves kernel dim {len(Mi.nullspace())} > 1')
print(f'--- O2 exact s=2 done {time.monotonic()-T0:.1f}s')

def window_rows_binom(ss):
    # same map written out by hand: x^i y^j -> (1+d)^i d^(E-3l) z^l, l = 2i-j; at infinity
    # -> e^(I+2l-i) z^l. Cross-checked against the SymPy expansion at s = 2 below.
    E = 3*ss-2; I = 6*ss+1
    mons = region(ss); fin = {}; inf = {}
    for k, (i, j) in enumerate(mons):
        l = 2*i-j
        for a in range(i+1):
            r = E-3*l+a
            if r < E: fin.setdefault((r, l), {})[k] = s.binomial(i, a)
        r = I+2*l-i
        if r < I: inf.setdefault((r, l), {})[k] = 1
    return mons, fin, inf
m2, f2, i2 = window_rows_binom(2)
check(m2 == mons and f2 == fin and i2 == inf, 's=2: hand-written window map equals the SymPy substitution')
def rank_mod(rows, ncol, p=1000003):
    M = [[int(v) % p for v in [row.get(k, 0) for k in range(ncol)]] for row in rows.values()]
    rk = 0; col = 0; R = len(M)
    for col in range(ncol):
        piv = next((r for r in range(rk, R) if M[r][col]), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        inv = pow(M[rk][col], p-2, p)
        M[rk] = [(v*inv) % p for v in M[rk]]
        for r in range(R):
            if r != rk and M[r][col]:
                f = M[r][col]; M[r] = [(a - f*b) % p for a, b in zip(M[r], M[rk])]
        rk += 1
    return rk
for ss in (3, 4):
    mons, fin, inf = window_rows_binom(ss)
    rows = dict(fin); rows.update({('i',)+k: v for k, v in inf.items()})
    rk = rank_mod(rows, len(mons))
    check(len(mons) - rk == 1, f's={ss}: both windows, kernel dim = 1 (constants) mod p; {len(mons)} monomials')
    check(len(mons) - rank_mod(fin, len(mons)) > 1, f's={ss}: finite window alone insufficient')
    check(len(mons) - rank_mod(inf, len(mons)) > 1, f's={ss}: infinity window alone insufficient')
print(f'--- O2 done {time.monotonic()-T0:.1f}s')

# ---------------- O3: controls and bookkeeping
# Abhyankar pair: J = C = x^2 y (y+1)^3 is a polynomial with nonconstant value; the
# two-window test must reject it (prediction: the infinity window fails, since
# R_0(u) = u^2 has degree 2 > 0; the finite window also fails at l = 1..3).
Cab = x**2*y*(y+1)**3
for ss in (2, 3):
    E = 3*ss-2; I = 6*ss+1
    Wd = s.expand(d**E * Cab.subs(CH, simultaneous=True).subs(FIN, simultaneous=True))
    We = s.expand(e**I * Cab.subs(CH, simultaneous=True).subs(INF, simultaneous=True))
    lowd = [tm for tm in s.Add.make_args(Wd) if int(tm.as_powers_dict().get(d, 0)) < E]
    lowe = [tm for tm in s.Add.make_args(We) if int(tm.as_powers_dict().get(e, 0)) < I]
    check(len(lowe) > 0 and len(lowd) > 0, f'Abhyankar J=C rejected by both windows at s={ss} (not a refutation: hypotheses unmet)')
# The pair (C,D) itself does not satisfy the marked hypotheses: f = d^(3m) C|chart has negative d-powers for m = 2
fC = s.expand(d**6 * Cab.subs(CH, simultaneous=True).subs(FIN, simultaneous=True))
check(any(int(tm.as_powers_dict().get(d, 0)) < 0 for tm in s.Add.make_args(fC)), 'Abhyankar pair violates the slope-3 finite Newton condition (outside hypotheses)')
# Rational descent control of the note: (u-1)^4 t/u^7 passes both windows (so polynomiality in x,y is load-bearing)
hid = (u-1)**4*t/u**7
for ss in (2,):
    E = 3*ss-2; I = 6*ss+1
    fd_ = s.cancel(d**E*hid.subs(FIN, simultaneous=True)); fe_ = s.cancel(e**I*hid.subs(INF, simultaneous=True))
    check(s.cancel(fd_/d**(E+1)).subs(d, 0) != s.zoo and s.series(fd_, d, 0, E).removeO() == 0, 'rational control invisible in finite window')
    check(s.series(fe_, e, 0, I).removeO() == 0, 'rational control invisible in infinity window')
# Scaling normalization: x = lam^-5 X, y = lam^3 Y
X, Y = s.symbols('X Y')
face1 = x**3*(x*y**2-lam)**15; face2 = y*(x**2*y**3-c)**2*(x**2*y**3-4*c)
sc = {x: lam**-5*X, y: lam**3*Y}
check(s.expand(face1.subs(sc, simultaneous=True) - X**3*(X*Y**2-1)**15) == 0, 'scaling normalizes the first face to lam = 1')
check(s.expand(face2.subs(sc, simultaneous=True) - Y*(X**2*Y**3-lam*c)**2*(X**2*Y**3-4*lam*c)) == 0, 'scaling sends c -> lam c on the second face')
check(s.simplify(jac(lam**-5*X, lam**3*Y, X, Y) - lam**-2) == 0, 'scaling sends kappa -> lam^-2 kappa')
# Faces in the chart: R^h and u^(6h) K_c(u^2 t)^h from the H5 note's faces (2)
Kc = ((z-c)**2*(z-4*c)/z)**3
check(s.expand(face1.subs(CH, simultaneous=True) - u**3*(u-1)**15*t**6).subs(lam, 1) == 0, 'H5 first face = R(u) t^6 with R = u^3 (u-1)^15')
check(s.cancel(face2.subs(CH, simultaneous=True)**3 - u**6*Kc.subs(z, u**2*t)) == 0, 'H5 second face cubed = u^6 K_c(u^2 t)')
# Coefficient count (12) and the caps (3) from lattice points, h = 1..5
for h in range(1, 6):
    pts = [(i, j) for i in range(18*h+1) for j in range(30*h+1) if 2*i-j <= 6*h and 2*j-3*i <= 6*h]
    raw = len(pts)
    rows = {}
    for (i, j) in pts: rows.setdefault(2*i-j, []).append(i)
    free = 0; capd = 0; cape = 0
    for l, iis in rows.items():
        v = max(0, 3*l-3*h); q = max(0, -(-l//2)); D = max(iis) - q - v
        check(min(iis) == q and max(iis) == 6*h+2*l, f'row bounds h={h} l={l}') if l in (-3*h, 0, 6*h) else None
        free += D+1
        capd = max(capd, (3*h-3*l+v) + q + D); cape = max(cape, v + D)
    check(raw == 72*h*h+15*h+1, f'raw support count h={h}')
    check(2*free == 69*h*h+15*h+2, f'row-space dimension h={h}')
    check(2*(free-(9*h+1)-5*h) == 69*h*h-13*h, f'N_h = (69h^2-13h)/2 at h={h}')
    check(capd == 12*h and cape == 15*h, f'caps 12h, 15h at h={h}')
print(f'ALL PASS: {N} checks, {time.monotonic()-T0:.1f}s')
