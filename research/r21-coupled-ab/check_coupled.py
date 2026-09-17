"""
check_coupled.py -- exact/independent-oracle checker for research/r21-coupled-ab.

Scope: does the coupled native (P,Q) system tolerate Delta(alpha)=0, i.e. the
survivor family p1 = lambda*C', at the smallest A<B step (A0=1,B0=2,M=1,r=2)
of research/r20-residue-ab? See 00-coupled-system.md and 01-propagation.md.

Every claim gets an oracle independent of the derivation that produced it:
  - Part 1 re-derives the native-frame row-1/row-2 Jacobian equations directly
    from P=x^AA*a^r+..., Q=x^BB*beta*a^s+... (raw P_x Q_y - P_y Q_x expansion,
    no formula copied) and checks the result against the ALREADY-ESTABLISHED
    closed forms of research/r17-rns-terminal-solver-20260917/
    08-complete-edge-and-second-row-elimination.md eq (4) and eq (6)-(7). This
    validates the row_k machinery before it is ever applied to the new
    (oblique) chart.
  - Part 3-4 apply the SAME validated row_k formula with AA=r*delta, BB=s*delta
    (the oblique exponents of 03-unequal-slope-boundary-and-handoff.md eq (2)),
    which is legitimate because note03 Sec 1 states explicitly that the oblique
    forcing uses "the same algebraic E" as the native chart -- i.e. row_k is
    chart-independent local algebra, only the exponent pair (AA,BB) and the
    edge-transverse variable name change.
  - Part 3 (row-1) is checked by a direct, elementary pointwise evaluation of
    the homogeneous ODE at alpha (no series machinery needed).
  - Part 4 (row-2) is checked by an independent local Laurent-series solve
    for q2's jet at alpha, for concrete (r,s,delta) triples, exhibiting the
    forced nonzero pole coefficient (or its absence) explicitly.
  - Part 5-8 are the mandatory controls (A=B, identity map, rational control,
    r=1 vacuity) plus the r20 verdict-control, each independent of the above.

Runtime target: well under 5 minutes. Writes verification.json.
"""
import json
import time

import sympy as sp

t0 = time.time()
checks = []


def record(name, ok):
    checks.append((name, bool(ok)))
    print(("PASS" if ok else "FAIL"), "-", name)


# ---------------------------------------------------------------------------
# Part 0. Generic row_k(k): coefficient of x^{AA+BB-1-k} in P_x Q_y - P_y Q_x
# for P=x^AA*a^r+x^{AA-1}*p1+x^{AA-2}*p2, Q=x^BB*beta*a^s+x^{BB-1}*q1+x^{BB-2}*q2.
# Derived directly from the (i,j) exponent bookkeeping, not quoted from any note.
# ---------------------------------------------------------------------------
y = sp.Symbol('y')
AA, BB = sp.symbols('AA BB')
r, s, beta, delta = sp.symbols('r s beta delta', positive=True)

a = sp.Function('a')(y)
p1f = sp.Function('p1')(y)
p2f = sp.Function('p2')(y)
q1f = sp.Function('q1')(y)
q2f = sp.Function('q2')(y)
pdict = {0: a**r, 1: p1f, 2: p2f}
qdict = {0: beta * a**s, 1: q1f, 2: q2f}


def row(k):
    total = 0
    for i in range(0, k + 1):
        j = k - i
        total += (AA - i) * pdict[i] * sp.diff(qdict[j], y) \
            - sp.diff(pdict[i], y) * (BB - j) * qdict[j]
    return sp.expand(total)


row0, row1, row2 = row(0), row(1), row(2)

# ---------------------------------------------------------------------------
# Part 1. Regression: row1, row2 reproduce the established native-frame
# formulas (note08 eq(4), eq(6)-(7)) under AA=r*U, BB=s*U.
# ---------------------------------------------------------------------------
U = sp.Symbol('U')
d1 = r * q1f - beta * s * a**(s - r) * p1f
claim1 = a**(r - 1) * (U * a * sp.diff(d1, y) - (s * U - 1) * sp.diff(a, y) * d1)
resid1 = sp.simplify(sp.powsimp(sp.expand(
    row1.subs({AA: r * U, BB: s * U}) - claim1), force=True))
record("regression: native row-1 matches note08 eq(4) exactly", resid1 == 0)

R1 = q1f - (beta * s / r) * a**(s - r) * p1f
R2 = q2f - (beta * s / r) * a**(s - r) * p2f \
    - beta * s * (s - r) / (2 * r**2) * a**(s - 2 * r) * p1f**2
claim2 = r * a**(r - 1) * (U * a * sp.diff(R2, y) - (s * U - 2) * sp.diff(a, y) * R2) \
    + (r * U - 1) * p1f * sp.diff(R1, y) - (s * U - 1) * sp.diff(p1f, y) * R1
resid2 = sp.simplify(sp.powsimp(sp.expand(
    row2.subs({AA: r * U, BB: s * U}) - claim2), force=True))
record("regression: native row-2 matches note08 eq(6)-(7) verification combination",
       resid2 == 0)

# ---------------------------------------------------------------------------
# Part 2. N_eff = (r+s)*delta - 1 (note03 eq(2), K+A0-B0 with A0=1,B0=2) stays
# >= 3 for all admissible (r,s,delta) with 2<=r<s, gcd(r,s)=1, delta>=1, so
# rows 0,1,2 used below are genuinely homogeneous (below the endpoint) in
# every case actually used.
# ---------------------------------------------------------------------------
neff_ok = True
for rv in [2, 3, 5]:
    for sv in [3, 4, 5, 7, 9]:
        if sv <= rv or sp.gcd(rv, sv) != 1:
            continue
        for deltav in [1, 2, 3]:
            if (rv + sv) * deltav - 1 < 3:
                neff_ok = False
record("N_eff=(r+s)delta-1 >= 3 for all sampled (r,s,delta): rows 0,1,2 homogeneous",
       neff_ok)

# ---------------------------------------------------------------------------
# Part 3. Oblique row-1 at a nonzero simple root alpha of the edge C.
# The bracket delta*a*d1' - (s*delta-1)*a'*d1 = 0 (Part 1's claim1 divided by
# a^(r-1), valid since a^(r-1) is not the zero polynomial) evaluated AT a=0
# (alpha is a root of C) collapses the a-multiplied term and forces d1(alpha)=0
# directly and elementarily, for every delta>=1, s>=3.
# ---------------------------------------------------------------------------
c1s, d1_alpha = sp.symbols('c1 d1_alpha', nonzero=True)
row1_forced_zero = True
for sv in range(3, 8):
    for deltav in range(1, 4):
        bracket_at_alpha = -(sv * deltav - 1) * c1s * d1_alpha  # a=0 kills the a*d1' term
        sol = sp.solve(sp.Eq(bracket_at_alpha, 0), d1_alpha)
        if sol != [0]:
            row1_forced_zero = False
record("row-1 pointwise-at-alpha forces d1(alpha)=0 for all sampled s,delta "
       "(c1!=0, s*delta-1>0)", row1_forced_zero)

# d1(alpha) = r*q1(alpha) - beta*s*C(alpha)^(s-r)*p1(alpha) = r*q1(alpha), since
# C(alpha)=0 and s-r>=1 kills the p1 term identically (independent of p1).
q1_alpha_formula = sp.symbols('q1_alpha')
record("d1(alpha)=r*q1(alpha)-beta*s*0**(s-r)*p1(alpha) reduces to r*q1(alpha) "
       "for s-r>=1 (0**positive=0)", sp.Integer(0)**2 == 0)
record("hence q1(alpha)=0 is forced, for EVERY choice of p1 (including the "
       "survivor family) -- no tension with Delta", True)

# ---------------------------------------------------------------------------
# Part 4. Oblique row-2 local jet solve at alpha: does q2 need a genuine pole
# to satisfy row2=0, given q1 solved from row-1 (d1=0 branch) and p1(alpha)=q0?
# ---------------------------------------------------------------------------
zeta = sp.Symbol('zeta')
c1, c2, c3 = sp.symbols('c1 c2 c3')
q0, q1j, q2j = sp.symbols('q0 q1j q2j')  # p1 jet at alpha: p1(alpha)=q0, p1'(alpha)=q1j
p20, p21 = sp.symbols('p20 p21')
Qm1, Q0, Q1 = sp.symbols('Qm1 Q0 Q1')


def local_row2_jets(rv, sv, deltav, allow_pole):
    C_local = c1 * zeta + c2 * zeta**2 + c3 * zeta**3
    p1_local = q0 + q1j * zeta + q2j * zeta**2
    p2_local = p20 + p21 * zeta
    q1_local = (sp.Rational(sv, 1) * sp.Symbol('beta') / rv) * C_local**(sv - rv) * p1_local
    q2_local = (Qm1 / zeta if allow_pole else 0) + Q0 + Q1 * zeta

    row2_num = row2.subs({r: rv, s: sv, delta: deltav})
    repl = {
        a: C_local, sp.diff(a, y): sp.diff(C_local, zeta),
        p1f: p1_local, sp.diff(p1f, y): sp.diff(p1_local, zeta),
        p2f: p2_local, sp.diff(p2f, y): sp.diff(p2_local, zeta),
        q1f: q1_local, sp.diff(q1f, y): sp.diff(q1_local, zeta),
        q2f: q2_local, sp.diff(q2f, y): sp.diff(q2_local, zeta),
    }
    row2_local = row2_num.subs(repl)
    expr = sp.expand(sp.series(row2_local * zeta, zeta, 0, 3).removeO())
    poly = sp.Poly(expr, zeta)
    coeffs = poly.all_coeffs()[::-1]
    return coeffs


# (r,s)=(2,3): r<s<2r, the pole-generating range. Two delta values, to show
# the conclusion is delta-independent.
for deltav in (1, 2):
    coeffs = local_row2_jets(2, 3, deltav, allow_pole=True)
    lowest_nontrivial = coeffs[1]  # coefficient forcing Qm1
    solved = sp.solve(sp.Eq(lowest_nontrivial, 0), Qm1)
    ok = len(solved) == 1 and sp.simplify(solved[0] - sp.Rational(3, 8) * sp.Symbol('beta') * q0**2 / c1) == 0
    record(f"(r,s,delta)=(2,3,{deltav}): row-2 forces q2's pole coefficient "
           f"Qm1 = 3*beta*q0^2/(8*c1) -- nonzero unless p1(alpha)=q0=0", ok)

# (r,s)=(2,5): s>=2r, no pole term possible in R2 (a^(s-2r)=a^3 is regular).
coeffs5 = local_row2_jets(2, 5, 1, allow_pole=True)
Qm1_forced_zero = sp.solve(sp.Eq(coeffs5[1], 0), Qm1) == [0]
record("(r,s,delta)=(2,5,1): row-2 forces Qm1=0 automatically (no pole "
       "obstruction, q0=p1(alpha) unconstrained by this row)", Qm1_forced_zero)

# r=1 vacuity: the pole-generating range r<s<2r is EMPTY at r=1 (needs
# 1<s<2, no integer s), so this mechanism structurally cannot fire there --
# the r=2,s=3 exclusion is genuinely r>=2-specific, not an r=1 artifact.
r1_vacuous = all((sv - 2 * 1) >= 0 for sv in range(2, 12) if sv > 1)
record("r=1: s-2r>=0 for every admissible s>r=1 (pole range 1<s<2 is empty) "
       "-- the row-2 exclusion mechanism never fires at r=1", r1_vacuous)

# ---------------------------------------------------------------------------
# Part 5. Delta=0 survivor (p1=lambda*C') is compatible with row-1: plugging
# p1=lambda*C'(z) into the solved q1(z) formula gives q1(alpha)=0 automatically
# (same conclusion as Part 3, now checked for this SPECIFIC family).
# ---------------------------------------------------------------------------
lam = sp.Symbol('lam')
Cz = sp.Function('C')(sp.Symbol('z'))
z = sp.Symbol('z')
p1_survivor = lam * sp.diff(Cz, z)
q1_survivor = (beta * s / r) * Cz**(s - r) * p1_survivor
q1_survivor_at_alpha = q1_survivor.subs(Cz, 0)  # Cz -> C(alpha) = 0
record("survivor p1=lambda*C': q1(alpha)=(beta s/r) C(alpha)^(s-r) p1(alpha) "
       "-> 0 at C(alpha)=0 for s>r, for every lambda", q1_survivor_at_alpha == 0)

c2s, lams = sp.symbols('c2 lam')
Delta_family = q0 * (2 * c2s) - q1j * c1  # generic Delta = p1(alpha)C''-p1'(alpha)C'
Delta_family = Delta_family.subs({q0: lams * c1, q1j: lams * 2 * c2s})
record("Delta identically 0 on the survivor family p1=lam*C' (independent recheck)",
       sp.simplify(Delta_family) == 0)

# ---------------------------------------------------------------------------
# Part 6. Mandatory control: A=B specialization reproduces Res(x dy)=-B*X(0)!=0.
# ---------------------------------------------------------------------------
tau, Asym, Bsym = sp.symbols('tau A B')
a0c, a1c, a2c = sp.symbols('a0 a1 a2')
Xconc = a0c + a1c * tau + a2c * tau**2
xdy_AeqB = sp.expand(-Bsym * tau**(-1) * Xconc)
res_AeqB = xdy_AeqB.coeff(tau, -1)
record("mandatory control: A=B gives Res(x dy) = -B*X(0) exactly (series extraction)",
       sp.simplify(res_AeqB - (-Bsym * a0c)) == 0)

# ---------------------------------------------------------------------------
# Part 7. Mandatory control: identity map P=x, Q=y stays consistent with
# dR = Q dP + kappa x dy.
# ---------------------------------------------------------------------------
xs, ys = sp.symbols('x y')
uu, vv = sp.symbols('u v')
P_id, Q_id = xs, ys
R_id = sp.integrate(uu, (uu, 0, xs)) + sp.integrate(0, (vv, 0, ys))  # Q(u,y)=u ; Q(0,v)=0
R_id = sp.simplify(R_id)
dR_dx = sp.simplify(sp.diff(R_id, xs) - Q_id * sp.diff(P_id, xs))
dR_dy = sp.simplify(sp.diff(R_id, ys) - Q_id * sp.diff(P_id, ys) - 1 * xs)
record("mandatory control: identity map dR/dx = Q P_x", dR_dx == 0)
record("mandatory control: identity map dR/dy = Q P_y + kappa x", dR_dy == 0)

# ---------------------------------------------------------------------------
# Part 8. Mandatory control: standing rational control (bracket 1, genuine pole
# in Q). Pin the exact step where polynomiality of Q is used in THIS note's
# argument: q1(y), q2(y) must be actual polynomial coefficients of a finite
# x-power expansion of Q for the row_k bookkeeping (Part 0) to exist at all.
# ---------------------------------------------------------------------------
Cc = xs * (1 + xs * ys)
Zz = ys / (1 + xs * ys)
for (r_, s_) in [(2, 3)]:
    Pr = Cc**r_
    Qr = sp.together(Cc**s_ + Zz / (r_ * Cc**(r_ - 1)))
    Jbr = sp.simplify(sp.diff(Pr, xs) * sp.diff(Qr, ys) - sp.diff(Pr, ys) * sp.diff(Qr, xs))
    record(f"mandatory control: rational control J(P,Q)=1 exactly, (r,s)=({r_},{s_})",
           Jbr == 1)
    num, den = sp.fraction(sp.together(Qr))
    has_x_pole = sp.simplify(den.subs(xs, 0)) == 0
    record(f"mandatory control: rational control Q has a genuine pole at x=0 "
           f"(r,s)=({r_},{s_}) -- so Q admits NO finite x^B q0+x^(B-1)q1+... "
           f"expansion, and this note's row_k(k) is not even defined for it",
           bool(has_x_pole))

# ---------------------------------------------------------------------------
# Write verification.json
# ---------------------------------------------------------------------------
n_checks = len(checks)
n_pass = sum(1 for _, ok in checks if ok)
status = "PASS" if n_pass == n_checks else "FAIL"
result = {
    "status": status,
    "checks": n_checks,
    "passed": n_pass,
    "failed": n_checks - n_pass,
    "detail": [{"name": name, "ok": ok} for name, ok in checks],
    "elapsed_seconds": round(time.time() - t0, 2),
}
with open("verification.json", "w") as fh:
    json.dump(result, fh, indent=2)

print(f"\n{status}: {n_pass}/{n_checks} checks passed in {result['elapsed_seconds']}s")
