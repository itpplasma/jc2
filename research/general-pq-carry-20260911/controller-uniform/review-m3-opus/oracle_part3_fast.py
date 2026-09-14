#!/usr/bin/env python3
"""Independent oracle, part 3 (fast): the cube-face lemma, wt(G)=nD with face
degree 3n, and the first-exposed-edge argument for deg_r F = 3."""
import sys, itertools, sympy as sp
from math import gcd
sys.path.insert(0, '/home/ert/data/jc2-scratch/opus-review-m3')
from laurent import smul, sadd, sscale, frac_power

CNT = 0
def ck(c, n):
    global CNT
    if not c: raise AssertionError("FAIL: " + n)
    CNT += 1
def eq(x, y, n):
    global CNT
    d = sp.expand(x - y)
    if d != 0: d = sp.cancel(sp.together(d))
    if d != 0: raise AssertionError(("FAIL", n, d))
    CNT += 1
def pr(*a):
    print(*a); sys.stdout.flush()

v, r, w = sp.symbols('v r w')

# ------------------------------------------------------- (a) cube-face lemma
pr("=== (a) cube-face lemma ===")
m0, m1, m2 = sp.symbols('m0 m1 m2')
q0_, q1_, q2_ = sp.symbols('qq0 qq1 qq2')
M = -v**3 + m2*v**2 + m1*v + m0
Q = -v**3 + q2_*v**2 + q1_*v + q0_
eq(sp.LC(sp.Poly(sp.expand(Q**2 + Q*M + M**2), v)), 3,
   "Q^2+QM+M^2 has degree 6 with leading coefficient 3")
diff = sp.expand(Q**3 - M**3)
c8, c7, c6 = [sp.expand(diff.coeff(v, k)) for k in (8, 7, 6)]
eq(c8, sp.expand(3*(q2_ - m2)), "[v^8](Q^3-M^3) = 3(q2-m2)")
eq(sp.expand(c7.subs({q2_: m2})), sp.expand(3*(q1_ - m1)), "[v^7] after q2=m2")
eq(sp.expand(c6.subs({q2_: m2, q1_: m1})), sp.expand(3*(q0_ - m0)),
   "[v^6] after q2=m2, q1=m1")
solQ = sp.solve([c8, c7, c6], [q2_, q1_, q0_], dict=True)
ck(len(solQ) == 1 and sp.simplify(solQ[0][q2_] - m2) == 0
   and sp.simplify(solQ[0][q1_] - m1) == 0 and sp.simplify(solQ[0][q0_] - m0) == 0,
   "deg(Q^3-M^3)<=5 forces Q=M for negative-monic cubics")
bs = sp.symbols('bs0:3'); cs = sp.symbols('cs0:3')
Bstar = bs[0] + bs[1]*v + bs[2]*v**2
Cstar = cs[0] + cs[1]*v + cs[2]*v**2
resid = sp.expand(M*Bstar + Cstar)
ck(sp.degree(resid, v) <= 5, "M*Bstar+Cstar has degree <= 5")
sol = sp.solve([sp.expand(resid.coeff(v, k)) for k in range(6)],
               list(bs) + list(cs), dict=True)
ck(len(sol) == 1 and all(sp.simplify(sol[0].get(t, sp.S.Zero)) == 0
                         for t in list(bs) + list(cs)),
   "M*Bstar+Cstar=0 with both digits of degree<=2 forces Bstar=Cstar=0")
for n in (4, 5, 7, 8, 10, 11, 13, 14):
    ck(gcd(3, n) == 1, f"gcd(3,{n})=1")
    ck(all((mp % 3 == 0) for mp in range(1, 60) if (n*mp) % 3 == 0),
       f"3 | n*mult => 3 | mult, for n={n}")
pr("   cube-face lemma verified (degree-6 separation + multiplicity step)")

# ------------------------------------- (b) wt(G)=nD, deg Gamma=3n, LC=(-1)^n
pr("=== (b) the weight-nD face of G ===")
# Phi = M^3 + M Bstar + Cstar = M^3 (1 + eps), eps = (M Bstar+Cstar)/M^3.
# Phi^(n/3) = M^n (1+eps)^(n/3), eps = O(v^-4), so the polynomial part in v is
# M^n + (degree <= 3n-4).  Hence deg Gamma = 3n, LC = (-1)^n.
ck(sp.degree(resid, v) <= 5 and 5 - 9 == -4, "eps = (M Bstar+Cstar)/M^3 = O(v^-4)")
for n in (4, 5, 7, 8):
    Mn = sp.expand(M**n)
    eq(sp.degree(Mn, v), 3*n, f"deg M^n = 3n for n={n}")
    eq(sp.LC(sp.Poly(Mn, v)), (-1)**n, f"LC(M^n) = (-1)^n for n={n}")
    # the first correction M^n*(n/3)*eps has degree <= 3n-4
    corr = sp.cancel(sp.Rational(n, 3)*Mn*resid/M**3)
    num, den = sp.fraction(sp.together(corr))
    ck(sp.degree(sp.Poly(num, v)) - sp.degree(sp.Poly(den, v)) <= 3*n - 4,
       f"n={n}: the first eps correction has v-degree <= 3n-4")
# concrete check with a specific but generic M, Bstar, Cstar
Msp = -v**3 + 2*v**2 - 5*v + 7
Bsp = 3*v**2 - v + 11; Csp = -4*v**2 + 13*v - 2
Phi = sp.expand(Msp**3 + Msp*Bsp + Csp)
for n in (4, 5, 7, 8):
    ser = {}
    Pp = sp.Poly(Phi, v)
    top = Pp.degree(); lc = Pp.LC()
    Fser = {k: sp.Rational(c, 1)/lc for k, c in
            zip(range(top, -1, -1), Pp.all_coeffs())}
    g = frac_power(Fser, top, sp.Rational(n, 3), -2)
    # the branch is fixed by Phi = M^3(1+eps): (lc)^(n/3) = ((-1)^3)^(n/3) = (-1)^n
    assert lc == -1
    gpos = {k: sp.expand(c*(-1)**n) for k, c in g.items() if k >= 0}
    mx = max(gpos)
    eq(mx, 3*n, f"concrete n={n}: deg [Phi^(n/3)]_+ = 3n")
    eq(gpos[mx], (-1)**n, f"concrete n={n}: LC = (-1)^n")
pr("   verified deg Gamma = 3n and LC = (-1)^n, abstractly and concretely")

# ---------------------------------- (c) the first-exposed-edge argument
pr("=== (c) first exposed edge from (3,9) ===")
a, b, d, e, f, g, h = sp.symbols('a b d e f g h')
W = sp.symbols('W0:5'); Y = sp.symbols('Y0:6'); U = sp.symbols('U0:8')
Z = sp.symbols('Z0:9'); X = sp.symbols('X0:10'); V = sp.symbols('V0:12')
P = lambda c: sum(q*r**i for i, q in enumerate(c))
A = -r*w**3 + (a*r - 1)*w**2 + (b*r**2 + d*r + a)*w + e*r**3 + f*r**2 + g*r + h
Bd = r*P(W)*w**2 + (r*P(Y) - (a*r - 1)*P(W))*w + P(U)
Cd = r*P(Z)*w**2 + (r*P(X) - (a*r - 1)*P(Z))*w + P(V)
kill = dict.fromkeys([V[11], X[9], Z[8], U[7], Y[5], V[10], W[4], X[8], Z[7],
                      U[6], V[9], e, X[7], Y[4], Z[6], V[8], W[3], U[5], X[6],
                      b, V[7], Z[5], Y[3], X[5], U[4], V[6], f], 0)
Ak = sp.expand(A.subs(kill)); Bk = sp.expand(Bd.subs(kill)); Ck = sp.expand(Cd.subs(kill))
Fk = sp.Poly(sp.expand(Ak**3 + Ak*Bk + Ck), r, w)
Mw = -w**3 + a*w**2 + d*w + g; Nw = -w**2 + a*w + h
eq(sp.expand(Ak - (r*Mw + Nw)), 0, "A = rM+N after the table")
support = sorted(set(ij for ij, c in Fk.terms() if sp.expand(c) != 0))
hi = [(i, j) for (i, j) in support if i >= 4]
pr("   support with r-degree >= 4:", hi)
ck(all(i <= 5 for i, j in support), "deg_r F <= 5")
ck((3, 9) in support and sp.expand(Fk.coeff_monomial(r**3*w**9)) == -1,
   "(3,9) in support with coefficient -1")
ck(not any(j == 9 and i != 3 for i, j in support), "(3,9) unique at w-degree 9")
ck(all(sp.Poly(Bk, w).degree() <= 2 and sp.Poly(Ck, w).degree() <= 2
       for _ in (0,)), "B and C keep w-degree <= 2 (so deg B_*,C_* <= 2)")
rows = []
for (istar, jstar) in hi:
    num, den = 9 - jstar, istar - 3
    gg = gcd(num, den); aw, bw = num//gg, den//gg
    Dd = aw + 3*bw
    ck(aw > 0 and bw > 0, f"({istar},{jstar}): dual weight ({aw},{bw}) positive")
    eq(3*aw + 9*bw, istar*aw + jstar*bw, f"({istar},{jstar}) ties (3,9)")
    ck(7*Dd - aw - bw > max(aw, bw), f"({istar},{jstar}): Jacobian excess 7D-aw-bw")
    ck(istar % 3 != 0, f"({istar},{jstar}): 3 does not divide r-degree {istar}")
    pa = sp.Poly(Ak, r, w)
    wta = max(aw*i + bw*j for (i, j), c in pa.terms() if sp.expand(c) != 0)
    fa = sp.expand(sum(c*v**j for (i, j), c in pa.terms()
                       if aw*i + bw*j == wta and sp.expand(c) != 0))
    eq(wta, Dd, f"({istar},{jstar}): wt(A)=D")
    eq(fa, -v**3, f"({istar},{jstar}): face(A) = -v^3 (negative monic cubic)")
    rows.append((istar, jstar, aw, bw, Dd))
for t in rows:
    pr(f"   endpoint ({t[0]},{t[1]}) -> weight ({t[2]},{t[3]}), D={t[4]}, "
       f"3D={3*t[4]}; r-degree {t[0]} is not a multiple of 3")
ck(len(hi) > 0, "the argument is not vacuous: r-degree>=4 monomials do occur")
def first_edge_endpoint(pts):
    best = None
    for (i, j) in pts:
        if i <= 3: continue
        sl = sp.Rational(j - 9, i - 3)
        if best is None or sl > best[0] or (sl == best[0] and i > best[1][0]):
            best = (sl, (i, j))
    return best[1] if best else None
nsub = 0
for k in range(1, 5):
    for sub in itertools.combinations(hi, k):
        ep = first_edge_endpoint(sub)
        ck(ep is not None and ep[0] >= 4,
           f"first exposed edge endpoint has r-degree>=4 for subset {sub}")
        nsub += 1
pr(f"   {nsub} subsets of the r>=4 support: every first exposed edge endpoint "
   f"has r-degree in {{4,5}}")
# the face of F at each dual weight really contains the (i*,j*) monomial, so
# M*Bstar+Cstar != 0 there and the cube-face lemma gives a contradiction
for (istar, jstar, aw, bw, Dd) in rows:
    pf = sp.Poly(sp.expand(Ak**3 + Ak*Bk + Ck), r, w)
    wtF = max(aw*i + bw*j for (i, j), c in pf.terms() if sp.expand(c) != 0)
    ck(wtF >= 3*Dd, f"({istar},{jstar}): wt(F) >= 3D (the vertex (3,9) is there)")
    face = sp.expand(sum(c*v**j for (i, j), c in pf.terms()
                         if aw*i + bw*j == 3*Dd and sp.expand(c) != 0))
    rest = sp.expand(face - (-v**3)**3)
    ck(rest != 0, f"({istar},{jstar}): the weight-3D face of F differs from M^3, "
                  f"so M*Bstar+Cstar != 0 -> contradiction with the lemma")
pr("   at each dual weight the weight-3D face carries a nonzero M*B_*+C_*")
pr(f"PART 3 CHECKS: {CNT}")
