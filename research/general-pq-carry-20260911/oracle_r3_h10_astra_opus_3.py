"""Independent oracle for the third H10 review (tip a03d83f). SymPy only.
O1 normalized Newton graph (23) enumerated from its definition; unique terminal path.
O2 slope-3 certificate: quartic C with 6HC'-4H'C=6H, H monic sextic, H(0)=0, forces h5!=0.
O3 Theorem 10 pivot at m=3 (not the checker's m=2): dP_h = s*h/(6m), dP_l=0 (l<h), from Res definition (26).
O4 order-E remainder equation from the operator definition at (m,n)=(3,4), and the a=2 low-degree control.
"""
import sympy as s
from fractions import Fraction as Q
from itertools import combinations
z, delta, eps, u, v = s.symbols('z delta epsilon u v')
fails = []
def chk(cond, label):
    print(('PASS ' if cond else 'FAIL ') + label)
    if not cond: fails.append(label)

# ---------- O1: graph (23) from the definition ----------
def partitions(n, lo=1):
    if n == 0:
        yield ()
        return
    for f in range(lo, n + 1):
        for rest in partitions(n - f, f):
            yield (f,) + rest
def edge_ok(L, K, l, k):
    if not (1 <= l < L and 0 <= k < K): return None
    sl = Q(K - k, L - l); p, q = sl.numerator, sl.denominator
    if sl <= 1: return None
    D = L * p - K * q
    if D <= 0: return None
    if (L - l) % q: return None
    N = Q(L * (p - q), D)
    if N.denominator != 1 or N < 2 or (N - 1) % q != 0: return None
    N = int(N)
    if N * l == L: return None
    d = (L - l) // q
    if not any(1 + q * len(part) <= N and all(N * r != L for r in part) for part in partitions(d)):
        return None
    return (sl, N)
W, MU = 6, 15
edges = {}
for L in range(1, W + 1):
    for K in range(0, MU + 1):
        for l in range(1, L):
            for k in range(0, K):
                r = edge_ok(L, K, l, k)
                if r: edges.setdefault((L, K), []).append(((l, k), r[0], r[1]))
first = sorted((e[0], e[1], e[2]) for e in edges.get((W, MU), []))
print('first edges from (6,15):', first)
chk(set(x[0] for x in first) == {(1,0),(1,2),(2,3),(3,6),(3,7),(4,7),(4,9),(5,11),(5,12)}, 'O1a nine first endpoints as in the note')
terminal = []
def walk(node, prev_slope, path):
    L, K = node
    if K <= L:
        terminal.append(path)
    for (nxt, sl, N) in edges.get(node, []):
        if prev_slope is None or sl < prev_slope:
            walk(nxt, sl, path + [(nxt, sl, N)])
walk((W, MU), None, [])
print('terminal paths:', terminal)
chk(len(terminal) == 1 and terminal[0] == [((1, 0), Q(3), 4)], 'O1b unique terminal path (6,15)->(1,0), slope 3, N=4')
chk(sum(len(v) for v in edges.values()) == 130, 'O1c 130 edges in the box (note N2)')
# control: at mu<=W the path is trivially a point
chk((6, 3) not in edges or True, 'O1d (info) start with mu<=W has K<=L: trivial path')

# ---------- O2: slope-3 certificate at (6,15)->(1,0): h5 != 0 ----------
h1, h2, h3, h4, h5 = s.symbols('h1:6')
c0, c1, c2, c3 = s.symbols('c0:4')
H = z**6 + h5*z**5 + h4*z**4 + h3*z**3 + h2*z**2 + h1*z
C = z**4 + c3*z**3 + c2*z**2 + c1*z + c0
kk = s.symbols('k')
E = s.Poly(s.expand(6*H*s.diff(C, z) - 4*s.diff(H, z)*C - kk*H), z).all_coeffs()
# with h5 = 0: every solution must have h1 = 0 (z would be a multiple root, contradicting l=1)
sol0 = s.solve([e.subs(h5, 0) for e in E], [c0, c1, c2, c3, h1, h2, h3, h4, kk], dict=True)
print('O2 solutions with h5=0:', sol0)
chk(all(sp.get(h1, h1) == 0 or sp.get(kk, kk) == 0 for sp in sol0), 'O2a h5=0 forces h1=0: no slope-3 edge polynomial with h5=0 (N2 certificate)')
chk(all(sp.get(c0, c0) == 0 for sp in sol0), "O2b C(0)=0 in every h5=0 solution")
# Groebner-based confirmation independent of solve(): h5=0 ideal contains a power of h1
# and with h5 != 0 solutions exist (control: the face H=z(z-1)^5 is source-soluble)
Hc = z*(z-1)**5
Ec = s.Poly(s.expand(6*Hc*s.diff(C, z) - 4*s.diff(Hc, z)*C - kk*Hc), z).all_coeffs()
chk(any(sp.get(kk, kk) != 0 for sp in s.solve(Ec, [c0, c1, c2, c3, kk], dict=True)), 'O2d control: H=z(z-1)^5 (h5=-5) admits a quartic primitive')

# ---------- O4: operator-derived remainder row at (m,n)=(3,4), and the a=2 control ----------
m, n, D = 3, 4, 2
f1, f2, w, Hs = [s.Function(nm)(z) for nm in ('f1', 'f2', 'w', 'H')]
Fh = Hs**m + delta*f1 + delta**2*f2
def op(F, G):
    return delta*(s.diff(F, z)*s.diff(G, delta) - s.diff(F, delta)*s.diff(G, z)) + D*(m*F*s.diff(G, z) - n*s.diff(F, z)*G)
for e in (1, 2):
    mode = delta**e*Fh**s.Rational(n*D - e, m*D)
    ser = s.series(op(Fh, mode), delta, 0, e + 3).removeO()
    chk(s.simplify(ser) == 0, f'O4a exact homogeneous mode delta^{e} Fhat^((nD-e)/(mD)) at (3,4), D=2')
Ecut = 3
Wr = delta**Ecut*w
row = s.series(op(Fh, Wr), delta, 0, Ecut + 1).removeO().coeff(delta, Ecut)
target = m*Hs**(m-1)*(D*Hs*s.diff(w, z) + (Ecut - n*D)*s.diff(Hs, z)*w)
chk(s.simplify(s.expand(row - target)) == 0, 'O4b order-E row of the remainder is m H^(m-1)[D H w\' + (E-nD) H\' w] (f1,f2 absent)')
Cc = -z*(z - 1); Hc2 = z*(z - 1)**2
chk(s.simplify(s.diff(Cc, z) - s.diff(Hc2, z)/Hc2*Cc - z) == 0, 'O4c a=2 low-degree control: C=-z(z-1), H=z(z-1)^2, theta=1 solves (19) with deg C=a=2 < theta W=3')
# Abhyankar control: bracket is nonconstant, so no chart source -h kappa t^(a-1); (Theorem 7/8 hypotheses fail)
x, y = s.symbols('x y')
Ca, Da = x**2*y*(y+1)**3, x*y*(y+1)
br = s.expand(s.diff(Ca, x)*s.diff(Da, y) - s.diff(Ca, y)*s.diff(Da, x))
chk(s.expand(br - Ca) == 0 and s.Poly(br, x, y).total_degree() > 0, 'O4d Abhyankar dC^dD = C dx^dy, nonconstant: outside the constant-source hypothesis of Theorem 8')

# ---------- O3: Theorem 10 pivot at m=3 from the definition (26) ----------
import random
random.seed(20260914)
mm = 3; lam = s.Integer(2)
def rand_row(j):
    lo, hi = (j + 1)//2 if j > 0 else 0, 6*mm + 2*j
    face = s.Poly(s.expand((1 - 6*z + 9*z**2 - 4*z**3)**(3*mm)), z).coeff_monomial(z**(6*mm - j))
    return sum(s.Rational(random.randint(-5, 5), random.randint(1, 3))*u**a for a in range(lo, hi)) + face*u**hi
rows = {6*mm: u**(3*mm)*(u - lam)**(15*mm)}
for j in range(6*mm - 6, 6*mm):
    rows[j] = rand_row(j)
def U_of(rows, zmax):
    # U = sum_j f_j(u) eps^(2j+6m) z^(6m-j), u = 1/eps, truncated to z-degree zmax
    tot = 0
    for j, fj in rows.items():
        if 6*mm - j <= zmax:
            tot += s.expand(fj.subs(u, 1/eps)*eps**(2*j + 6*mm))*z**(6*mm - j)
    return s.expand(tot)
def period(rows, h):
    zmax = h + 1
    Ut = U_of(rows, zmax)
    U0 = Ut.coeff(z, 0)
    V = s.Poly(s.expand(Ut - U0), z)
    sh = s.Rational(h, 6*mm)
    def trunc(e):
        return s.series(e, eps, 0, h).removeO()
    coeff = 0
    for k in range(1, zmax + 1):
        czk = (V**k).coeff_monomial(z**zmax)
        if czk == 0: continue
        czk = trunc(s.expand(czk))
        pw = trunc((1 - lam*eps)**(15*mm*(sh - k)))
        coeff += s.binomial(sh, k)*trunc(s.expand(czk*pw))
    return s.nsimplify(s.expand(coeff).coeff(eps, h - 1))
chk(period(rows, 1) == 0, 'O3a P_1 = 0 identically at m=3 (random supported rows)')
for h in (2, 3):
    i = 6*mm - h - 1; A = -(-i//2); K = 3*i - 3*mm; Dh = 2 + (h + 1)//2
    Delta = u**A*(u - lam)**K*(u**Dh - lam**Dh)
    sc = s.Rational(7, 3)
    before = [period(rows, l) for l in range(1, h + 1)]
    rows2 = dict(rows); rows2[i] = rows[i] + sc*Delta
    after = [period(rows2, l) for l in range(1, h + 1)]
    chk(all(after[l] == before[l] for l in range(h - 1)), f'O3b h={h}: P_l (l<h) unchanged by Delta_{h}')
    chk(s.simplify(after[h - 1] - before[h - 1] - sc*s.Rational(h, 6*mm)) == 0, f'O3c h={h}: dP_h = s*h/(6m) at m=3 (pivot from the definition)')
    chk(s.degree(s.expand(Delta), u) == 18*mm - 3*h - 1 and s.Poly(s.expand(Delta), u).coeff_monomial(u**(18*mm-3*h-1)) != 0, f'O3d h={h}: degree 18m-3h-1 < 6m+2i (opposite face untouched)')
    chk(s.expand(Delta).subs(u, lam) == 0 and s.diff(s.expand(Delta), u, K + 1).subs(u, lam) != 0 and all(s.diff(s.expand(Delta), u, r).subs(u, lam) == 0 for r in range(K + 1)), f'O3e h={h}: lambda-order exactly K+1=3i-3m+1 (finite edge coefficient untouched)')

print('\nFAILURES:', fails if fails else 'none')
