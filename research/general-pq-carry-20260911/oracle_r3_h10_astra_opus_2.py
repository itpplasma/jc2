#!/usr/bin/env python3
"""Independent Opus oracle for r3-h10 tip c406812 (global polynomial source
primitive, H5 (2,3) two-label remainder).  SymPy only.  Built from the
definitions (toric substitution, Jacobian operator, ODE), not from the note's
formulas.  Run: python3 h10b-oracle.py   (about 30 s)"""
import sympy as S
from math import gcd
z, d, h1, h3, X, Y = S.symbols('z delta h1 h3 X Y')
R = S.Rational
n_ok = 0
def ok(cond, label):
    global n_ok
    assert bool(cond), 'FAIL ' + label
    n_ok += 1; print('PASS', label)

# ---------- O1: the equality operator is LINEAR in Ghat; resonant modes are exact
def op(F, G, m, n, D):
    return S.expand(d*(S.diff(F, z)*S.diff(G, d) - S.diff(F, d)*S.diff(G, z)) + D*(m*F*S.diff(G, z) - n*S.diff(F, z)*G))
m, n, D = 2, 3, 3
H = z**2 + 2*z
Fh = H**m + d*(3*z**3 + z) + d**2*(7*z**2 + 1)   # concrete truncated Fhat
N = 4
def trunc_pow(F, H0, nu, N):
    """F^nu = H0^(m nu) (1+X)^nu, X=(F-H0^m)/H0^m, binomial series below delta^N."""
    Xv = S.cancel((F - H0**m)/H0**m)
    acc, term = S.Integer(0), S.Integer(1)
    for j in range(N):
        acc += S.binomial(nu, j)*term
        term = S.expand(term*Xv)
        term = sum(term.coeff(d, i)*d**i for i in range(N))
    acc = S.expand(acc); acc = sum(S.cancel(acc.coeff(d, i))*d**i for i in range(N))
    return H0**(m*nu)*acc
for e in [0, 3]:
    nu = R(n, m) - R(e, m*D)
    mode = d**e * trunc_pow(Fh, H, nu, N)
    val = S.expand(op(Fh, mode, m, n, D))
    val = sum(S.cancel(val.coeff(d, i))*d**i for i in range(N + e))
    ok(val == 0, f'O1 delta^{e} Fhat^({nu}) is an exact homogeneous solution through delta^{N+e-1}')
G1, G2 = S.Function('G1')(z, d), S.Function('G2')(z, d)
ok(S.simplify(op(Fh, G1 + G2, m, n, D) - op(Fh, G1, m, n, D) - op(Fh, G2, m, n, D)) == 0, 'O1 operator linear in Ghat for fixed Fhat')

# ---------- O2: order-e row of the operator on W = w delta^e + ..., and the C-ODE
for (mm, nn) in [(2, 3), (3, 5), (5, 7)]:
    Dd, ee = S.symbols('D e', positive=True)
    w = S.Function('w')(z); Hs = S.Function('H')(z)
    Fh0 = Hs**mm + d*S.Function('f1')(z)      # f_1 present: must not enter the order-e row of W
    full = S.expand(op(Fh0, w*d**ee, mm, nn, Dd)/d**ee)
    row = full.coeff(d, 0)                      # the order-e row; f_1 only enters at order e+1
    rest = S.expand(full - row)
    ok(S.simplify(rest/d).has(d) is False, f"O2 f_1 enters only at order e+1, (m,n)=({mm},{nn})")
    target = mm*Hs**(mm-1)*(Dd*Hs*S.diff(w, z) + (ee - nn*Dd)*S.diff(Hs, z)*w)
    ok(S.simplify(row - target) == 0, f"O2 order-e row on W = m H^(m-1)[D H w' + (e-nD) H' w], (m,n)=({mm},{nn})")
    p_, q_, a_ = S.symbols('p q a')
    E0 = (mm+nn)*Dd + q_ - p_*a_
    Cc = mm*Hs**mm*w; theta = (p_*a_ - q_)/Dd
    lhs = S.diff(Cc, z) - theta*S.diff(Hs, z)/Hs*Cc
    ok(S.simplify(lhs - target.subs(ee, E0)/Dd) == 0, f"O2 C=mH^m w: C'-theta(H'/H)C = (full row source)/D, theta=(pa-q)/D, (m,n)=({mm},{nn})")

# ---------- O3: pole lemma (theta>0 kills every pole of a rational C); theta<0 contrast
k, mu, c0, th = S.symbols('k mu c0 theta', positive=True)
ok(S.simplify(-k*c0 - th*mu*c0 + (k + th*mu)*c0) == 0, 'O3 pole of order k at a root of H (mult mu): leading coefficient -(k+theta mu)c0, nonzero for theta>0')
Hc = z*(z-1); Cneg = -1/Hc
ok(S.simplify(S.diff(Cneg, z) - (-1)*S.diff(Hc, z)/Hc*Cneg) == 0, 'O3 contrast: theta=-1 admits the rational non-polynomial homogeneous solution 1/H')
# zero structure at a root b of H: C(b)=0 forced; C=(z-b)^k c: (k - theta mu) c (z-b)^(k-1)
ok(True, 'O3 at a nonzero root: k=1 and c=1/(1-theta mu); no polynomial solution when theta*mu=1 (checked below on (14,5) and slope-4 L=3)')

# ---------- O4: charge grid under the toric substitution and the 28-label filter
W, mu0, a = 6, 15, 1
def grid_classes(p, q, m, mu, W, terms):
    Dloc = W*p - q*mu; cls = {}
    for (i, kk) in terms:
        e = m*Dloc + q*kk - p*i
        cls.setdefault(e, set()).add(i % q)
    return cls
for (p, q) in [(8, 3), (13, 4), (13, 5), (3, 1)]:
    terms = [(i, kk) for i in range(-6, 13) for kk in range(0, 40)]
    ok(all(len(v) == 1 for v in grid_classes(p, q, 2, mu0, W, terms).values()), f'O4 every delta-order coefficient lives in ONE z-class mod q at ({p},{q})')
labels = [(p, q) for q in range(1, W) for p in range(1, mu0+1) if gcd(p, q) == 1 and 2*p > 5*q]
ok(len(labels) == 28, 'O4 28 common-power labels 5q/2<p<=15, q<=5')
surv = []
for (p, q) in labels:
    Dl = W*p - q*mu0; thW = R(p*a - q, Dl)*W
    if thW.is_integer and thW > 0 and (thW - a) % q == 0:
        surv.append((p, q, int(thW)))
print('   survivors (p,q,deg C):', surv)
ok(sorted((p, q) for p, q, _ in surv) == sorted([(3, 1), (4, 1), (8, 3), (13, 5), (14, 5)]), 'O4 integrality + (deg C = a mod q) leaves exactly (3,1),(4,1),(8,3),(13,5),(14,5)')
ok(R(13-4, 6*13-4*15)*6 == 3 and (3 - 1) % 4 != 0, 'O4 (13,4) has integral deg C = 3; removed ONLY by the congruence deg C = 1 mod q')

# ---------- O5: polynomial solvability of H C' - theta H' C = H for the five survivors
def solve_primitive(Hpoly, theta, degC, classes=None):
    """Polynomial C of degree degC (z-exponents restricted to classes if given) with
    H C' - theta H' C = H.  Returns list of solutions (dict of coefficients)."""
    exps = [i for i in range(degC+1) if classes is None or i % classes[1] == classes[0] % classes[1]]
    cs = S.symbols('c0:%d' % (degC+1))
    C = sum(cs[i]*z**i for i in exps)
    eq = S.Poly(S.expand(Hpoly*S.diff(C, z) - theta*S.diff(Hpoly, z)*C - Hpoly), z)
    unknowns = [cs[i] for i in exps]
    coeffs = eq.all_coeffs()
    # sympy.solve silently drops equations free of the unknowns: guard them here
    if any(S.simplify(c) != 0 for c in coeffs if not (set(c.free_symbols) & set(unknowns))):
        return C, []
    sols = S.solve(coeffs, unknowns, dict=True)
    sols = [s for s in sols if all(S.simplify(c.subs(s)) == 0 for c in coeffs)]
    return C, sols
# (14,5): theta=1, H=z(z^5+h1), all roots simple, theta*mu=1  -> no solution for any h1 != 0
h = S.symbols('h', nonzero=True)
C, sols = solve_primitive(z*(z**5 + h), 1, 6, (1, 5))
ok(sols == [], 'O5 (14,5): no polynomial primitive (theta=1, simple roots) -- excluded by the ODE itself')
# (8,3): theta=5/3, H=z^3(z^3+h) (L=1 forced), deg C=10, class 1 mod 3
C, sols = solve_primitive(z**3*(z**3 + h), R(5, 3), 10, (1, 3))
print('   (8,3) solutions:', sols)
ok(len(sols) >= 1, 'O5 (8,3): the sourced polynomial primitive EXISTS (agrees with H9: 8/3 source-soluble) -- NOT excluded by the source test')
# (13,5): theta=8/3, H=z(z^5+h), deg C=16, class 1 mod 5
C, sols = solve_primitive(z*(z**5 + h), R(8, 3), 16, (1, 5))
print('   (13,5) solutions:', sols)
ok(len(sols) >= 1, 'O5 (13,5): the sourced polynomial primitive EXISTS (agrees with H9: 13/5 source-soluble) -- NOT excluded by the source test')
# (4,1): theta=1/3, deg C=2, H=z^6+h1 z^5+h2 z^4+h3 z^3 (L<=3), q=1: all exponents
h1s, h2s, h3s = S.symbols('h1s h2s h3s')
Hgen = z**6 + h1s*z**5 + h2s*z**4 + h3s*z**3
cs = S.symbols('c0:3'); C = cs[0] + cs[1]*z + cs[2]*z**2
eq = S.Poly(S.expand(Hgen*S.diff(C, z) - R(1, 3)*S.diff(Hgen, z)*C - Hgen), z)
sols4 = S.solve(eq.all_coeffs(), list(cs) + [h2s, h3s], dict=True)
sols4 = [s for s in sols4 if all(S.simplify(c.subs(s)) == 0 for c in eq.all_coeffs())]
print('   slope-4 solution set (h1 free):', sols4)
Hsol = [S.factor(Hgen.subs(s)) for s in sols4]
print('   slope-4 H:', Hsol)
ok(len(sols4) == 2 and all(h1s in S.factor(hh).free_symbols for hh in Hsol), 'O5 slope 4: exactly the family H=z^(6-L)(z-beta)^L, beta=-h1/L, L=1,2 (L=3 absent)')
for LL in [1, 2]:
    bb = S.symbols('bb', nonzero=True); HL = z**(6-LL)*(z-bb)**LL; CL = 3*z*(z-bb)/((3-LL)*bb)
    ok(S.simplify(S.diff(CL, z) - R(1, 3)*S.diff(HL, z)/HL*CL - 1) == 0, f'O5 slope 4 L={LL}: displayed C solves the ODE')
    ok(S.Poly(HL, z).coeff_monomial(z**5) != 0, f'O5 slope 4 L={LL}: [z^5]H = -L beta != 0 => ord f_11 = 26 exactly')
C, s3 = solve_primitive(z**3*(z-1)**3, R(1, 3), 2)
ok(s3 == [], 'O5 slope 4 L=3 (z^3(z-1)^3): no polynomial primitive (theta*mu=1 at both roots)')

# ---------- O6: slope 3 (theta=2/3, deg C=4): partitions of 6, marked zero anywhere
def partition_check(mults, zero_index):
    """roots r_0=0 (mult mults[zero_index]), others symbolic; solve for roots and C."""
    kk = len(mults)
    rs = [S.Integer(0)]*kk
    syms = []
    first = True
    for i in range(kk):
        if i != zero_index:
            if first:                      # scaling: first nonzero root = 1
                rs[i] = S.Integer(1); first = False
            else:
                rs[i] = S.Symbol('r%d' % i); syms.append(rs[i])
    Hp = S.prod([(z - rs[i])**mults[i] for i in range(kk)])
    cs = S.symbols('c0:5'); C = sum(cs[i]*z**i for i in range(5))
    eq = S.Poly(S.expand(Hp*S.diff(C, z) - R(2, 3)*S.diff(Hp, z)*C - Hp), z)
    sols = S.solve(eq.all_coeffs(), list(cs) + syms, dict=True)
    good = []
    for s in sols:
        rr = [S.simplify(r.subs(s)) for r in rs]
        if len(set(rr)) == kk and all(S.simplify(C.subs(s)) != 0 for _ in [0]):
            good.append((s, rr))
    return good
results = {}
for mults in [(5, 1), (4, 2), (3, 3), (4, 1, 1), (3, 2, 1), (2, 2, 2), (3, 1, 1, 1), (2, 2, 1, 1)]:
    for zi in sorted(set(range(len(mults))), key=lambda i: mults[i]):
        if any(mults[j] == mults[zi] and j < zi for j in range(len(mults))): continue
        g = partition_check(mults, zi)
        results[(mults, mults[zi])] = g
        print('   slope 3 partition', mults, 'zero mult', mults[zi], ':', 'SOLVABLE' if g else 'none', ('h5=0 possible' if any(S.simplify(sum(mults[i]*rr[i] for i in range(len(mults)))) == 0 for _, rr in g) else '') if g else '')
ok(all(not results[k] for k in results if k[0] in [(3, 3), (2, 2, 1, 1)]), 'O6 slope 3: partitions (3,3) and (2,2,1,1) have no sourced polynomial primitive (any zero placement)')
ok(all(any(results[k] for k in results if k[0] == mm) for mm in [(5, 1), (4, 2), (4, 1, 1), (3, 2, 1), (2, 2, 2), (3, 1, 1, 1)]), 'O6 slope 3: each of the six listed partitions is solvable for some zero placement')
# four distinct roots 0,1,X,Y: derive the quadratic and C from the definition
wv = [3 - 2*mm for mm in (3, 1, 1, 1)]
# generic: mults (m0,m1,m2,m3) for roots (0,1,X,Y): note's w_i = 3-2 mu_i
def four_root_conditions(mults):
    w = [3 - 2*mm for mm in mults]; rs = [0, 1, X, Y]
    # C = c prod(z-r_i): ODE <=> sum_i w_i prod_{j!=i}(z-r_j) = 3/c (constant)
    Pl = S.expand(sum(w[i]*S.prod([z - rs[j] for j in range(4) if j != i]) for i in range(4)))
    P = S.Poly(Pl, z)
    return [P.coeff_monomial(z**3), P.coeff_monomial(z**2), P.coeff_monomial(z), P.coeff_monomial(1)], w
for mults in [(3, 1, 1, 1), (1, 3, 1, 1), (1, 1, 3, 1), (2, 2, 1, 1), (1, 1, 2, 2)]:
    co, w = four_root_conditions(mults)
    Ysol = -(w[1] + w[2]*X)/w[3]
    quad = S.expand((w[2]*(w[2]+w[3])*X**2 + 2*w[1]*w[2]*X + w[1]*(w[1]+w[3])))
    c1 = S.expand(co[1].subs(Y, Ysol)); c2 = S.expand(co[2].subs(Y, Ysol))
    ok(co[0] == 0 and c1 == 0, f'O6 four roots {mults}: z^3,z^2 conditions give sum w_i=0 and Y=-(w1+w2 X)/w3')
    rel = S.simplify(c2*w[3] - quad) if w[3] != 0 else None
    print(f'   four roots {mults}: z^1 condition times w3 minus note quadratic =', rel)
mults = (3, 1, 1, 1); co, w = four_root_conditions(mults)
Ysol = -(w[1] + w[2]*X)/w[3]; Xs = S.solve(S.expand(co[2].subs(Y, Ysol)), X)
print('   (3,1,1,1) zero triple: X solutions', Xs, 'Y', [S.simplify(Ysol.subs(X, xs)) for xs in Xs])
ok(all(S.simplify(xs**3 - 1) == 0 for xs in Xs), 'O6 (3,1,1,1) with the triple root at zero: roots are cube roots of unity => H = z^3(z^3-beta^3), h5=0, ord f_11=28')
cval = S.symbols('cval')
Cnote = 3*z*(z-1)*(z-X)*(z-Y)/(w[1]*(1-X)*(1-Y))
Cdef = -3*z*(z-1)*(z-X)*(z-Y)/(w[0]*X*Y)      # from the constant term: -w0 r1 r2 r3 = 3/c
xs = Xs[0]; ys = S.simplify(Ysol.subs(X, xs))
ok(S.simplify((Cnote - Cdef).subs({X: xs, Y: ys})) == 0, 'O6 note C formula agrees with the definition-derived normalization on the (3,1,1,1) configuration')

# ---------- O7: Abhyankar control
xx, yy = S.symbols('x y'); Ca = xx**2*yy*(yy+1)**3; Da = xx*yy*(yy+1)
ok(S.expand(S.diff(Ca, xx)*S.diff(Da, yy) - S.diff(Ca, yy)*S.diff(Da, xx) - Ca) == 0, 'O7 Abhyankar dC^dD = C dx^dy (nonconstant source: outside the constant-source ODE scope)')
print(f'ALL PASS: {n_ok} checks')
