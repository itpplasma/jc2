#!/usr/bin/env python3
"""Independent Opus oracle for the family-C (n = 3m-1) exclusion notes.

Computed from definitions (weights, Jacobians, Laurent expansions), not from
the notes' formulas.  SymPy only.

O1  child substitution on the secondary edge (3,5)->(2,3): Q = d^5 t^3 + eta d^3 t^2
    under d = 1/tau, t = z tau^2 becomes tau z^2 (z+eta); |det| = 1; the source
    -kappa t becomes -kappa z tau^2 (single monomial, T-degree 2 = W+1).
O2  exact finite necessary system for note 1 Theorem 1 (W=1, p=2), built from
    the weight w* = (s-1)/(s-3): the weight->=2w* part of J(F,G) must equal
    c(0) T^2.  Groebner over Q: unit ideal at (2,5), (3,8), (2,7), (3,7);
    NOT unit at (2,3) (the sharpness pair exists).  This is the load-bearing
    identity of all three notes, decided exactly at the smallest members.
O3  the joint note's residue: Res_{v=-eta} C v / A^3, A = v^2 (v+eta), by
    Laurent expansion = -15 C / eta^7 != 0; and a derivative of a rational
    function has zero residue (checked on a random rational function).
O4  exit arithmetic: (R4.8) n L - (n-m) K = 1 at (2,3) gives n = 3m-1; its
    intersections with n = 4m-1 and 2n = 5m-1 force m = 0, m = 1.
O5  the (2,3) sharpness pair F = (eta T)^2 + T, G = (eta T)^3 + 3/2 eta T^2 has
    J = -3/2 T^2 (so p = W+1 = 2 is attainable when n = m+1).
O6  Abhyankar control C = x^2 y (y+1)^3, D = x y (y+1): dC^dD = C dx^dy; the
    top forms are not A^m T^m, A^n T^n with ord A = 1 and the source has no
    constant term, so Theorem 1's hypotheses fail (not refuted, inapplicable).
"""
import sympy as sp
from math import gcd
from fractions import Fraction

PASS = 0
def ok(cond, msg):
    global PASS
    if not cond:
        raise SystemExit("FAIL: " + msg)
    PASS += 1
    print("PASS:", msg)

eta, tau, z, d, t, kappa, v, C = sp.symbols('eta tau z d t kappa v C')

# ---------------- O1: child substitution on the (3,5)->(2,3) edge ----------------
Q = d**5 * t**3 + eta * d**3 * t**2
sub = {d: 1/tau, t: z*tau**2}
Qc = sp.factor(Q.subs(sub))
ok(sp.simplify(Qc - tau*z**2*(z+eta)) == 0, "O1 edge face -> tau z^2 (z+eta)")
J = sp.Matrix([[sp.diff(1/tau, z), sp.diff(1/tau, tau)],
               [sp.diff(z*tau**2, z), sp.diff(z*tau**2, tau)]]).det()
ok(sp.simplify(J**2 - 1) == 0, "O1 |det d(d,t)/d(z,tau)| = 1")
src = (-kappa*t).subs(sub)
ok(sp.expand(src) == -kappa*z*tau**2, "O1 source -kappa t -> -kappa z tau^2 (single monomial, tau-degree 2)")
# simple root of the child face at z = -eta:
ok(sp.diff(z**2*(z+eta), z).subs(z, -eta) == eta**2 and eta != 0, "O1 z=-eta is a simple root of z^2(z+eta)")

# ---------------- O2: exact finite necessary system for W=1, p=2 ----------------
def theorem1_system(m, n):
    """Necessary finite system for F = A^m T^m + lower, G = c0 A^n T^n + lower,
    ord A = 1, J = c(eta) T^2 + lower, c(0) != 0, in C[[eta]]((T^-1)).
    Weight wt(T) = w*, wt(eta) = -1, w* = (s-1)/(s-3).  All monomials of F, G
    that can contribute to the weight >= 2w* part of J are kept; that part of
    J must equal c(0) T^2 (a derivation from definitions, see the review)."""
    s = m + n
    w = Fraction(s-1, s-3)
    wtF = m*(w-1); wtG = n*(w-1)
    Fmin = 3*w - 1 - wtG   # least F weight that can reach a J weight >= 2w
    Gmin = 3*w - 1 - wtF
    def mons(top, wmin, name):
        out = {}
        for i in range(top, -10*top-10, -1):   # T exponents downwards (negatives allowed)
            # k >= 0 with w*i - k >= wmin  ->  k <= w*i - wmin
            kmax = w*i - wmin
            if kmax < 0:
                if w*i - 0 < wmin:  # weights only decrease further
                    break
                continue
            for k in range(0, int(kmax)+1):
                out[(i, k)] = sp.Symbol(f"{name}_{i}_{k}".replace('-', 'm'))
        return out
    FM = mons(m, Fmin, 'f'); GM = mons(n, Gmin, 'g')
    F = sum(c*eta**k*t**i for (i, k), c in FM.items())
    G = sum(c*eta**k*t**j for (j, k), c in GM.items())
    Jfg = sp.expand(sp.diff(F, eta)*sp.diff(G, t) - sp.diff(F, t)*sp.diff(G, eta))
    eqs = []
    P = sp.Poly(Jfg, eta, t) if Jfg != 0 else None
    # top-coefficient constraints: [eta^k T^m]F = 0 for k<m, [eta^m T^m]F = 1; same for G with c0
    for (i, k), c in FM.items():
        if i == m:
            eqs.append(c - (1 if k == m else 0))
    c0 = sp.Symbol('c0')
    for (j, k), c in GM.items():
        if j == n:
            eqs.append(c - (c0 if k == n else 0))
    # weight >= 2w part of J equals c(0) T^2 with c(0) = 1 (scaling).
    # Coefficients are extracted by shifting t-exponents (negative powers allowed);
    # the slot (2,0) is imposed even when no product of retained monomials lands
    # on it (then the equation reads 0 = 1: the empty-slot case of the lattice
    # argument).
    coeffs = {}
    for term, coeff in sp.expand(Jfg).as_coefficients_dict().items():
        pw = sp.Poly(term*t**60, t, eta)
        (ei, ek), = pw.monoms()
        coeffs[(ei-60, ek)] = coeffs.get((ei-60, ek), 0) + coeff*pw.coeffs()[0]
    slots = set(coeffs) | {(2, 0)}
    for (i, k) in slots:
        if w*i - k >= 2*w:
            target = 1 if (i, k) == (2, 0) else 0
            eqs.append(sp.expand(coeffs.get((i, k), 0) - target))
    eqs.append(c0*sp.Symbol('u0') - 1)  # c0 != 0
    gens = sorted({s_ for e in eqs for s_ in e.free_symbols}, key=str)
    return eqs, gens

for (m, n, expect_unit) in [(2, 3, False), (2, 5, True), (3, 8, True), (2, 7, True), (3, 7, True), (3, 4, None)]:
    eqs, gens = theorem1_system(m, n)
    Gb = sp.groebner(eqs, *gens, order='grevlex', domain='QQ')
    unit = (list(Gb.exprs) == [1])
    tag = f"O2 W=1 p=2 finite necessary system at ({m},{n}): {'UNIT' if unit else 'not unit'}"
    if expect_unit is None:
        print("INFO:", tag)
    else:
        ok(unit == expect_unit, tag + (" (predicted UNIT: n != m+1)" if expect_unit else " (predicted soluble: n = m+1)"))

# ---------------- O3: the joint note's residue obstruction ----------------
A = v**2*(v+eta)
rhs = C*v/A**3
res = sp.residue(rhs, v, -eta)
ok(sp.simplify(res + 15*C/eta**7) == 0, "O3 Res_{v=-eta} C v/A^3 = -15 C/eta^7 (Laurent expansion)")
ser = sp.series(rhs.subs(v, -eta + sp.Symbol('x')), sp.Symbol('x'), 0, 1).removeO()
ok(sp.simplify(ser.coeff(sp.Symbol('x'), -1) + 15*C/eta**7) == 0, "O3 residue re-derived from series in x = v+eta")
# derivative of a rational function has zero residue at every finite pole
N = (v**3 + 2*v - 1)/(v**4*(v+eta)**5*(v-3)**2)
for pole in [0, -eta, 3]:
    ok(sp.residue(sp.diff(N/A**2, v), v, pole) == 0, f"O3 residue of (N/A^2)' at {pole} is 0")
# also: (N/A^2)' = C v/A^3  <=>  A N' - 2 A' N = C v
ok(sp.simplify(sp.diff(N/A**2, v) - (A*sp.diff(N, v) - 2*sp.diff(A, v)*N)/A**3) == 0, "O3 (N/A^2)' = (A N' - 2 A' N)/A^3")

# ---------------- O4: exit arithmetic ----------------
m_, n_ = sp.symbols('m n')
for (L, K, fam) in [((2, 3), None, n_ - (3*m_-1)), ((3, 4), None, n_ - (4*m_-1)), ((3, 5), None, 2*n_ - (5*m_-1))]:
    Lv, Kv = L
    sol = sp.solve(sp.Eq(n_*Lv - (n_-m_)*Kv, 1), n_)
    ok(sp.simplify(sol[0] - sp.solve(fam, n_)[0]) == 0, f"O4 (R4.8) at ({Lv},{Kv}) gives the family {fam} = 0")
ok(sp.solve([n_-(3*m_-1), n_-(4*m_-1)], [m_, n_]) == {m_: 0, n_: -1}, "O4 C meets A only at m=0")
ok(sp.solve([n_-(3*m_-1), 2*n_-(5*m_-1)], [m_, n_]) == {m_: 1, n_: 2}, "O4 C meets B only at m=1")
ok(sp.solve([n_-(3*m_-1), n_-(m_+1)], [m_, n_]) == {m_: 1, n_: 2}, "O4 C meets n=m+1 only at m=1")

# ---------------- O5: the (2,3) sharpness pair ----------------
T = t
F23 = (eta*T)**2 + T; G23 = (eta*T)**3 + sp.Rational(3, 2)*eta*T**2
J23 = sp.expand(sp.diff(F23, eta)*sp.diff(G23, T) - sp.diff(F23, T)*sp.diff(G23, eta))
ok(J23 == -sp.Rational(3, 2)*T**2, "O5 (2,3) pair with W=1 has source -3/2 T^2 (p = W+1 attainable at n = m+1)")

# ---------------- O6: Abhyankar control ----------------
x, y = sp.symbols('x y')
Cab = x**2*y*(y+1)**3; Dab = x*y*(y+1)
Jab = sp.expand(sp.diff(Cab, x)*sp.diff(Dab, y) - sp.diff(Cab, y)*sp.diff(Dab, x))
ok(sp.simplify(Jab - Cab) == 0, "O6 Abhyankar: J(C,D) = C")
# in the chart T = x, eta = y: top T-forms y(y+1)^3 T^2 and y(y+1) T; source C has c(0) = C|_{y=0} = 0
ok(Cab.subs(y, 0) == 0, "O6 Abhyankar source vanishes at eta = 0: Theorem 1 hypothesis c(0) != 0 fails (inapplicable, not refuted)")
ok(not sp.factor(y*(y+1)**3).equals((y*(y+1))**2), "O6 Abhyankar top forms are not A^2 T^2, A^1 T^1 of one A")

print(f"ALL {PASS} CHECKS PASS")
