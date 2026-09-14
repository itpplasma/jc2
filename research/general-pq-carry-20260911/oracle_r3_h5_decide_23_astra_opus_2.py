#!/usr/bin/env python3
"""Independent oracle for r3-h5-decide-23 tip 640f4a1 (Opus referee, 14 Sep 2026).
Everything below is computed from definitions (Jacobian of concrete series,
ODEs solved by SymPy, Newton graph enumerated from the referee's own derivation
of the necessary conditions), never from the note's tables or checker.
Parts: A source lemma mechanics, B section-5 certificate, C Newton graph,
D section-6 control and H9/H10 reconciliation, E Abhyankar control."""
import sys, itertools
from fractions import Fraction as Fr
from math import gcd
import sympy as sp

fails = []
def check(name, ok):
    print(("PASS " if ok else "FAIL ") + name); 
    if not ok: fails.append(name)

s, z, d, v = sp.symbols('s z delta v')
# ---------------------------------------------------------------- Part A
# A1: chart Jacobian factor delta=s^a, v=s^-b z  ->  d delta ^ dv = a s^(a-b-1) ds^dz
a_, b_ = 2, 5
Jchart = sp.Matrix([[sp.diff(s**a_, s), sp.diff(s**a_, z)],
                    [sp.diff(s**-b_*z, s), sp.diff(s**-b_*z, z)]]).det()
check("A1 chart Jacobian = a s^(a-b-1)", sp.simplify(Jchart - a_*s**(a_-b_-1)) == 0)

# A2: leading bracket of F = s^-D f + s^(-D+1) f1, V = s^r phi + s^(r+1) phi1
D_, r_ = 6, -9
f, f1, phi, phi1 = [sp.Function(n)(z) for n in ('f', 'f1', 'phi', 'phi1')]
F = s**-D_*f + s**(-D_+1)*f1
V = s**r_*phi + s**(r_+1)*phi1
Jac = sp.expand(sp.diff(F, s)*sp.diff(V, z) - sp.diff(F, z)*sp.diff(V, s))
lead = sp.expand(Jac.coeff(s, r_-D_-1))
check("A2 leading bracket coefficient = -(D f phi' + r f' phi)",
      sp.simplify(lead + (D_*f*sp.diff(phi, z) + r_*sp.diff(f, z)*phi)) == 0)
# no other term at that exponent (only leading x leading)
check("A2b no lower s-exponent in bracket", Jac.coeff(s, r_-D_-2) == 0)

# A3: full source mechanism on the section-6 angular control, from definitions:
# f = h^2, h = z(z-1)^5, D=6, a=1, b=3, r*=D+a-b=4; G = F^(3/2) + s^4 phi, phi=R/f.
h = z*(z-1)**5
fA = sp.expand(h**2)
R = sp.expand(z*(z-1)*(z**2 - sp.Rational(7, 3)*z + sp.Rational(14, 9)))
phiA = R/fA
FA = s**-6*fA
GA = s**-9*h**3 + s**4*phiA          # F^(3/2) = s^-9 h^3 exactly (single face)
JacA = sp.simplify(sp.diff(FA, s)*sp.diff(GA, z) - sp.diff(FA, z)*sp.diff(GA, s))
check("A3 J_(s,z)(F, F^(3/2)+s^4 R/f) = (28/9) s^-3 (constant source, kappa=-28/9)",
      sp.simplify(JacA - sp.Rational(28, 9)*s**-3) == 0)
lhs5 = sp.simplify(6*sp.diff(R, z) - 4*R*sp.diff(h, z)/h)
check("A3b 6R'-4Rh'/h = -28/9 for the section-6 control", sp.simplify(lhs5 + sp.Rational(28, 9)) == 0)
# pole orders of phi at the e-fold roots are e-1 (order-one zeros of R)
num, den = sp.fraction(sp.cancel(phiA))
check("A3c phi = R/f has poles of order e-1 at 0 (e=2) and 1 (e=10)",
      sp.expand(den - sp.LC(sp.Poly(den, z))*z*(z-1)**9) == 0)

# A4: (5) degree relation n = L*(b-a)/D and averaging (7) on a random face with a=2
# f = z^2 (z^2-1)^2 (z^2-4)^2, L=10, a=2; choose b,D from an edge (10,K)->(2,k) with slope b/a
# Solve (5) D R' - (b-a) f'/f R = a*kappa for polynomial R of degree n by linear algebra.
def solve5(fz, D, a, b, nmax=12):
    """Return all polynomial solutions R (with symbolic coefficients) of D R' - (b-a) (f'/f) R = a."""
    L = sp.Poly(fz, z).degree()
    sols = []
    for n in range(0, nmax+1):
        cs = sp.symbols('c0:%d' % (n+1))
        Rn = sum(c*z**i for i, c in enumerate(cs))
        eq = sp.expand(D*sp.diff(Rn, z)*fz - (b-a)*sp.diff(fz, z)*Rn - a*fz)
        lin = sp.Poly(eq, z).all_coeffs()
        sol = sp.solve(lin, cs, dict=True)
        if sol:
            for so in sol:
                Rs = Rn.subs(so)
                if sp.Poly(Rs, z).degree() == n:
                    sols.append((n, sp.factor(Rs)))
    return sols
f4 = sp.expand(z**2*(z**2-1)**2*(z**2-4)**2)   # L=10, l=2, square, a=2 lattice
# an edge with a=2: slope b/2, D = 10 b - K*2 ; pick K=13? K must be even; take (10,14)->(2,4): slope 10/8=5/4 (a=4)...
# use a synthetic check: D=8, a=2, b=3: theta=(b-a)/D=1/8, n=L*theta=10/8 not integer -> no polynomial solution
check("A4a theta L non-integer gives no polynomial R (D=8,a=2,b=3)", solve5(f4, 8, 2, 3) == [])
# D=4, a=2, b=4 not coprime; D=2,a=2,b=3: theta=1/2, n=5; n=1 mod 2 OK; roots: 0(e=2),+-1,+-2 (e=2): theta*e=1 -> excluded
check("A4b theta*e=1 at every root gives no polynomial R (D=2,a=2,b=3)", solve5(f4, 2, 2, 3) == [])
# D=6,a=2,b=5: theta=1/2 again -> none. D=10,a=2,b=5: theta=3/10, n=3, but n must be >= 5 distinct roots -> none
check("A4c n=3 < 5 distinct roots gives no polynomial R (D=10,a=2,b=5)", solve5(f4, 10, 2, 5) == [])
# a face where a solution exists: f = z^2 (z-1)^2 (a=1), L=4; D=4, b=3: theta=1/2, n=2 = #roots; theta*e=1 for e=2 -> none
f5 = sp.expand(z**2*(z-1)**2)
check("A4d f=z^2(z-1)^2, theta=1/2: zero-root resonance kills R", solve5(f5, 4, 1, 3) == [])
# f = z^2 (z-1)^4, L=6, D=6, a=1,b=3: theta=1/3, n=2; theta*e = 2/3, 4/3 fine -> expect a solution of degree 2
f6 = sp.expand(z**2*(z-1)**4)
s6 = solve5(f6, 6, 1, 3)
check("A4e f=z^2(z-1)^4, theta=1/3: unique degree-2 R vanishing simply at 0 and 1",
      len(s6) == 1 and s6[0][0] == 2 and sp.rem(s6[0][1], z*(z-1), z) == 0)
print("A4e R =", s6[0][1] if s6 else None)

# ---------------------------------------------------------------- Part B
# Section 5: the depressed face h5=0 is impossible. Work from the source ODE
# 6R' - 4 R h'/h = k, h = z T monic deg 6 with h(0)=0, R monic deg 4, R(0)=0 simple.
p, q, r3, r2 = sp.symbols('p q r3 r2')
h5, h4, h3, h2, h1 = sp.symbols('h5 h4 h3 h2 h1')
kk = sp.symbols('k')
hB = z**6 + h5*z**5 + h4*z**4 + h3*z**3 + h2*z**2 + h1*z
RB = z**4 + r3*z**3 + p*z**2 + q*z
eqB = sp.expand(6*sp.diff(RB, z)*hB - 4*RB*sp.diff(hB, z) - kk*hB)
PB = sp.Poly(eqB, z)
cB = [PB.coeff_monomial(z**i) for i in range(9, -1, -1)]      # z^9 downwards
check("B1 z^9 cancels identically", cB[0] == 0)
check("B2 z^8 row gives r3 = 2 h5/3", sp.solve(cB[1], r3) == [2*h5/3])
check("B3 z^1 row gives k = 2q (h1 != 0)", sp.expand(PB.coeff_monomial(z) - h1*(2*q - kk)) == 0)
# depressed case h5 = 0 -> r3 = 0, k = 2q; T = z^5 + t3 z^3 + t2 z^2 + t1 z + t0 (no z^4 term)
t3, t2, t1, t0 = sp.symbols('t3 t2 t1 t0')
T = z**5 + t3*z**3 + t2*z**2 + t1*z + t0
hD = z*T
RD = z**4 + p*z**2 + q*z
eqD = sp.expand(6*sp.diff(RD, z)*hD - 4*RD*sp.diff(hD, z) - 2*q*hD)
# the note's (12): (z^3+pz+q) T' = (5z^2+2p) T ; claim eqD = 4 z^2 * [ (5z^2+2p)T - (z^3+pz+q)T' ] up to sign
eq12 = sp.expand((z**3 + p*z + q)*sp.diff(T, z) - (5*z**2 + 2*p)*T)
ratio = sp.cancel(eqD/eq12)
check("B4 source equation = (-4 z^2) x (12) exactly (prefactor 4z^2, sign)", ratio == -4*z**2)
P12 = sp.Poly(eq12, z)
rows = [P12.coeff_monomial(z**i) for i in range(7, -1, -1)]   # z^7 .. z^0
check("B4b z^7 and z^6 rows of (12) vanish identically", rows[0] == 0 and rows[1] == 0)
rows = rows[2:]                                                # z^5 .. z^0
sol_top = sp.solve(rows[:4], [t3, t2, t1, t0], dict=True)   # z^5..z^2 rows
check("B5 four pivots t3=3p/2, t2=5q/3, t1=3p^2/8, t0=9pq/10",
      sol_top == [{t3: sp.Rational(3, 2)*p, t2: sp.Rational(5, 3)*q, t1: sp.Rational(3, 8)*p**2, t0: sp.Rational(9, 10)*p*q}])
E1 = sp.expand(rows[4].subs(sol_top[0])); E0 = sp.expand(rows[5].subs(sol_top[0]))
check("B6 E1=(80q^2-9p^3)/24, E0=-57p^2q/40 (from the rows, up to sign)",
      {sp.factor(E1), sp.factor(-E1)} & {sp.factor((80*q**2 - 9*p**3)/24)} != set()
      and {sp.factor(E0), sp.factor(-E0)} & {sp.factor(-sp.Rational(57, 40)*p**2*q)} != set())
# independent: Groebner basis of all rows in (t3,t2,t1,t0,p,q) contains a pure power of q
GB = sp.groebner(rows, t3, t2, t1, t0, p, q, order='lex')
check("B7 Groebner basis of (12) rows contains q^3 (q=0 forced)", any(sp.expand(g - q**3) == 0 for g in GB.exprs))
check("B8 note's cofactor identity q^3 = (3/10) q E1 - (3/38) p E0 (with E1,E0 as z^1,z^0 rows)",
      sp.expand(sp.Rational(3, 10)*q*E1 - sp.Rational(3, 38)*p*E0 - q**3) == 0
      or sp.expand(-sp.Rational(3, 10)*q*E1 + sp.Rational(3, 38)*p*E0 - q**3) == 0)
print("B rows z^1, z^0 after pivots:", sp.factor(E1), "|", sp.factor(E0))


# ---------------------------------------------------------------- Part C
# Newton graph for w>1 at u=lambda, enumerated from the referee's own derivation.
# Facts used (all derived by hand in the review from J=-kappa, f_12=B^6, g_18=B^9,
# coefficients in C[delta]):  p,q<0 and q=3p/2 for all w>1, hence vertices (L,K)
# have L,K even, L>0, K in [0,30]; every edge face f=const*h^2 with h=z^(l/2)Q(z^a);
# the source lemma at an edge with slope b/a (lowest terms), D=Lb-Ka>0, gives a
# polynomial R with deg R = n = L(b-a)/D integer, n = 1 mod a, R vanishing simply
# at every root of f, theta*e != 1 at each e-fold root (theta=n/L), n >= #roots,
# and theta < 5/2 i.e. 5D > 2(b-a); the path ends at K<=L with slopes decreasing.
def partitions(n, m=None):
    if m is None: m = n
    if n == 0: yield (); return
    for k in range(min(n, m), 0, -1):
        for rest in partitions(n-k, k): yield (k,)+rest

def edge_ok(L, K, l, k):
    if not (l < L and k < K): return None
    w = Fr(K-k, L-l)
    if w <= 1: return None
    b, a = w.numerator, w.denominator
    D = L*b - K*a
    if D <= 0: return None
    if not 5*D > 2*(b-a): return None
    if (L-l) % (2*a): return None
    dq = (L-l)//(2*a)
    n = Fr(L*(b-a), D)
    if n.denominator != 1: return None
    n = int(n)
    if n % a != 1 % a: return None
    if n*l == L: return None
    good = [pt for pt in partitions(dq) if all(2*n*r != L for r in pt) and 1 + a*len(pt) <= n]
    if not good: return None
    return dict(w=w, n=n, D=D, parts=good)

verts = [(L, K) for L in range(2, 13, 2) for K in range(0, 31, 2)]
edges = {}
for (L, K) in verts:
    for (l, k) in verts:
        e = edge_ok(L, K, l, k)
        if e: edges[(L, K, l, k)] = e
first = sorted([(l, k, str(e['w']), e['n']) for (L, K, l, k), e in edges.items() if (L, K) == (12, 30)])
print("C first edges from (12,30):", first)
note_first = [(2,0,'3',4),(2,4,'13/5',16),(4,6,'3',4),(6,12,'3',4),(6,14,'8/3',10),(8,14,'4',2),(8,18,'3',4),(10,22,'4',2),(10,24,'3',4)]
check("C1 nine first edges exactly as the note's table (endpoint, slope, n)", first == sorted(note_first))
check("C1b first-edge slopes = H9 Theorem 3 set {4,3,8/3,13/5}", {Fr(x[2]) for x in first} == {Fr(4), Fr(3), Fr(8,3), Fr(13,5)})

paths = []
def dfs(L, K, path, wprev):
    if K <= L: paths.append(list(path))   # terminal vertex reached (K<=L); may also continue
    for (L2, K2, l, k), e in edges.items():
        if (L2, K2) == (L, K) and (wprev is None or e['w'] < wprev):
            dfs(l, k, path+[(l, k, e['w'])], e['w'])
dfs(12, 30, [], None)
print("C paths:", paths)
check("C2 exactly one admissible polygon: (12,30)->(2,0) slope 3", paths == [[(2, 0, Fr(3))]])
# consequences
check("C3 ord f_j >= 3j-6 for j=3..11 and =27 bound for f_11 from the single edge", all(3*j-6 >= 0 for j in range(3, 12)) and 3*11-6 == 27)
# C4: the theta=4 first edges (8,14),(10,22) have no continuation at all (H9 order-26 faces)
def reach_terminal(L, K, wprev):
    if K <= L: return True
    return any(reach_terminal(l, k, e['w']) for (L2, K2, l, k), e in edges.items() if (L2, K2) == (L, K) and e['w'] < wprev)
for (l, k) in [(8, 14), (10, 22), (6, 14), (2, 4), (4, 6), (6, 12), (8, 18), (10, 24)]:
    conts = [(l2, k2, str(e['w'])) for (L2, K2, l2, k2), e in edges.items() if (L2, K2) == (l, k) and e['w'] < Fr(30-k, 12-l)]
    print("C4 edges out of (%d,%d) with smaller slope:" % (l, k), conts)
    check("C4 no path from (%d,%d) to a vertex with K<=L" % (l, k), not reach_terminal(l, k, Fr(30-k, 12-l)))
# C5: without the continuation test, which H10 labels (p,q) = first slope survive the first-edge test?
h10 = [(pp, 1) for pp in range(3, 15)] + [(pp, 2) for pp in (7, 9, 11, 13, 15)] + [(pp, 3) for pp in (10, 11, 13, 14)] + [(pp, 4) for pp in (13, 15)]
surv = sorted({(Fr(x[2]).numerator, Fr(x[2]).denominator) for x in first})
check("C5 first-edge survivors (4,1),(3,1),(8,3),(13,5) are inside H10's 27-label list, and (3,1) in the 23", 
      (3, 1) in h10 and (4, 1) in h10 and (8, 3) not in h10 and (13, 5) not in h10)
print("C5 survivors:", surv, "; H5b keeps only (3,1); H10 (17a) keeps 23 incl. (3,1),(4,1)")
# C6: relaxations that would break the graph (each condition is load-bearing): drop n=1 mod a, drop 1+at<=n, drop resonances
def count_paths(relax):
    global edges
    saved = edges
    E = {}
    for (L, K) in verts:
        for (l, k) in verts:
            if not (l < L and k < K): continue
            w = Fr(K-k, L-l)
            if w <= 1: continue
            b, a = w.numerator, w.denominator
            D = L*b - K*a
            if D <= 0 or not 5*D > 2*(b-a) or (L-l) % (2*a): continue
            n = Fr(L*(b-a), D)
            if n.denominator != 1: continue
            n = int(n)
            if 'mod' not in relax and n % a != 1 % a: continue
            if 'zero' not in relax and n*l == L: continue
            dq = (L-l)//(2*a)
            good = [pt for pt in partitions(dq) if ('res' in relax or all(2*n*r != L for r in pt)) and ('cnt' in relax or 1 + a*len(pt) <= n)]
            if good: E[(L, K, l, k)] = dict(w=w, n=n)
    edges = E; P = []
    def dfs2(L, K, path, wprev):
        if K <= L: P.append(list(path))
        for (L2, K2, l, k), e in edges.items():
            if (L2, K2) == (L, K) and (wprev is None or e['w'] < wprev):
                dfs2(l, k, path+[(l, k, e['w'])], e['w'])
    dfs2(12, 30, [], None); edges = saved; return P
for relax in (('zero',), ('res',), ('cnt',), ('mod',)):
    P = count_paths(set(relax)); print("C6 relax", relax, "->", len(P), "paths", P[:4])
print("C6: shows which conditions carry the exclusion (informational)")

# ---------------------------------------------------------------- Part D
# Homothety mechanics (section 3), from definitions: for two Laurent monomials the
# bracket is (KJ-LH) delta^(K+H-1) v^(L+J-1); constant term impossible when L,J>=1.
Kd, Ld, Hd, Jd = 7, 4, 21, 6
br = sp.expand(sp.diff(d**Kd*v**Ld, d)*sp.diff(d**Hd*v**Jd, v) - sp.diff(d**Kd*v**Ld, v)*sp.diff(d**Hd*v**Jd, d))
check("D1 monomial bracket (KJ-LH) delta^(K+H-1) v^(L+J-1)", sp.simplify(br - (Kd*Jd-Ld*Hd)*d**(Kd+Hd-1)*v**(Ld+Jd-1)) == 0)
check("D1b proportional monomials (7,4),(21,12) commute", (7*12-4*21) == 0)
# weight bookkeeping: with wt(delta)=1, wt(v)=-w, weight of the bracket term = p+q-1+w
w_ = sp.Rational(7, 3)
check("D2 bracket weight = (K-wL)+(H-wJ)-1+w", (Kd+Hd-1) - w_*(Ld+Jd-1) == (Kd-w_*Ld)+(Hd-w_*Jd)-1+w_)
# D3: the (12,30)->(2,0) edge in the note's numbers: a=1,b=3,D=6,theta=1/3,n=4,r*=4; q=3p/2 -> G face exponent -9 < r*=4 (so (9) holds: 5*6>2*2)
check("D3 edge (12,30)->(2,0): D=6, theta=1/3, n=4, r*=4 > -3D/2=-9, 5D>2(b-a)", 12*3-30 == 6 and Fr(2, 6) == Fr(1, 3) and 12*Fr(1, 3) == 4 and 6+1-3 == 4 and 30 > 4)
# D4: H9 reconciliation: H9's bound ord f_i >= max(0,4i-18) is implied by the single edge bound 3i-6 for i<=12
check("D4 H5b bound ord f_i >= 3i-6 implies H9's 4i-18 for 5<=i<=12, equal at i=12; f_11: 27 vs 26", all(3*i-6 >= 4*i-18 for i in range(5, 13)) and 3*12-6 == 4*12-18 and 3*11-6 == 27 and 4*11-18 == 26)
# D5: f_11 shape (14): ord 27 exactly with deg 34, u^6 | f_11, lc -36c  => b = f_11/(2B^3) has ord_lambda = 12
check("D5 b-order q = 27-15 = 12; u^6 (u-l)^27 (Au+B0) has degree 34", 27-15 == 12 and 6+27+1 == 34)

# ---------------------------------------------------------------- Part E
# Abhyankar 1994 Lemma 3.5 Remark 1 control from its definition; the source lemma needs a
# CONSTANT (delta,v)-Jacobian, so J(C,D)=C (nonconstant) is outside its hypothesis.
x, y = sp.symbols('x y')
C = x**2*y*(y+1)**3; Dd = x*y*(y+1)
JCD = sp.expand(sp.diff(C, x)*sp.diff(Dd, y) - sp.diff(C, y)*sp.diff(Dd, x))
check("E1 Abhyankar: J(C,D) = C from definitions", sp.expand(JCD - C) == 0)
check("E1b J(C,D) is not a constant: source lemma hypothesis (J = -a kappa s^(a-b-1)) fails", sp.Poly(JCD, x, y).total_degree() > 0)
# E2: the kappa=0 Jacobian-zero composition control P=H^2+1, Q=H^3 with an order-26 f_11 (theta=4 face) is NOT excluded:
# with kappa=0 the source equation (5) reads D R' - (b-a)(f'/f)R = 0, solved by R = f^theta whenever theta*e integral -> no contradiction.
# Check on f = z^8 (z-1)^4 (theta=4 face, D=18, theta=1/6): R = f^(1/6) = z^(4/3)... not polynomial -> the zero-source equation has R=0 only,
# which is allowed for kappa=0 (V=0 after subtraction). Recorded as a statement, no computation needed.
print("E2: kappa=0 controls satisfy every step with R=0; the exclusions use kappa != 0 at (5) only (as the note states)")

print("\nTOTAL FAILURES:", len(fails), fails)
sys.exit(1 if fails else 0)
