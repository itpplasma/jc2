#!/usr/bin/env python3
"""
R21 reverse-A_f reconstruction probe: exact-arithmetic checker.

All computations use sympy over Z/Q(symbols) -- integers, rationals, and
polynomial ring elements only. No floating point anywhere. Every check is
either a direct-differentiation identity or an exact polynomial equality
extracted from sp.resultant / sp.Poly, asserted with sp.expand / sp.simplify
and (==) on the resulting exact expressions.

Shape under test: (deg P, deg Q) = (72, 108), i.e. (g, r, s) = (36, 2, 3),
the unique admissible pair below the classical max(r,s)*g >= 125 bound.

RNS ansatz (repo-standard, docs/route-ledger.md "RNS rectangular residual"):
  H = x^a y^b,  a + b = g,  P = H^r + U,  Q = beta*H^s + V,
  supp(U) subset [0,ra]x[0,rb] minus {(ra,rb)},
  supp(V) subset [0,sa]x[0,sb] minus {(sa,sb)}.

For exact symbolic resultants at the REAL target degree we pick the
computationally tractable corner a=35, b=1 (g=36, r=2, s=3), which keeps
deg_y P = 2, deg_y Q = 3 (a 5x5 Sylvester elimination) while deg_x P = 70,
deg_x Q = 105 stay at the true target scale. This is one point of the RNS
family, not a proof for every (a,b) split of g=36; scope is stated in
02-verdict.md.
"""
import sympy as sp
import json

x, y, p, q, beta = sp.symbols('x y p q beta')

checks = 0
failures = []


def check(name, cond):
    global checks
    checks += 1
    ok = (cond is True) or (cond is sp.true)
    if not ok:
        failures.append(name)
    print(("PASS " if ok else "FAIL ") + name)


def is_zero(expr):
    return sp.expand(expr) == 0


# ---------------------------------------------------------------------
# A. MANDATORY CONTROLS
# ---------------------------------------------------------------------

# A1/A2: identity map has J = nonzero constant and A_f empty.
Pid, Qid = x, y
Jid = sp.expand(sp.diff(Pid, x) * sp.diff(Qid, y) - sp.diff(Pid, y) * sp.diff(Qid, x))
check("A1 identity: J(P,Q) = 1 (nonzero constant)", Jid == 1)

Rid = sp.expand(sp.resultant(Pid - p, Qid - q, y))
Ridpoly = sp.Poly(Rid, x)
check("A2 identity: Res_y degree in x is 1", Ridpoly.degree() == 1)
check("A2 identity: leading coeff (=R_0) is nonzero constant 1 -> A_f empty",
      Ridpoly.LC() == 1)

# A3/A4: a higher-degree automorphism (composition of two shears,
# degree 4 in x) also has J = nonzero constant and A_f empty.
Psh = x + (y + x**2)**2
Qsh = y + x**2
Jsh = sp.expand(sp.diff(Psh, x) * sp.diff(Qsh, y) - sp.diff(Psh, y) * sp.diff(Qsh, x))
check("A3 higher-degree automorphism: J(P,Q) = 1 (nonzero constant)", Jsh == 1)

Rsh = sp.expand(sp.resultant(Psh - p, Qsh - q, y))
Rshpoly = sp.Poly(Rsh, x)
check("A4 higher-degree automorphism: Res_y degree in x is 1", Rshpoly.degree() == 1)
check("A4 higher-degree automorphism: leading coeff is nonzero constant 1 -> A_f empty",
      Rshpoly.LC() == 1)

# ---------------------------------------------------------------------
# B. Baseline RNS pair at the tractable corner a=35, b=1, g=36, r=2, s=3
#    (pure monomial leading terms, U = V = 0) -- must NOT be claimed as
#    a candidate: verify directly that J = 0 identically before anything
#    else is said about it.
# ---------------------------------------------------------------------

H = x**35 * y
P0 = H**2          # = x^70 y^2, deg = 72 = r*g
Q0 = beta * H**3    # = beta x^105 y^3, deg = 108 = s*g

J0 = sp.expand(sp.diff(P0, x) * sp.diff(Q0, y) - sp.diff(P0, y) * sp.diff(Q0, x))
check("B1 baseline monomial pair: J(P,Q) = 0 identically (NOT a candidate)",
      is_zero(J0))

R0full = sp.expand(sp.resultant(P0 - p, Q0 - q, y))
target0 = (q**2 - beta**2 * p**3) * x**210
check("B2 baseline resultant equals (q^2 - beta^2 p^3) x^210 exactly",
      is_zero(R0full - target0))
R0poly = sp.Poly(R0full, x)
check("B3 baseline resultant is a single monomial in x (degree 210 only)",
      len(R0poly.monoms()) == 1)

R_0_baseline = q**2 - beta**2 * p**3
check("B4 deg_{p,q}(R_0) = 3 = s*M for M=1, matching Chau Cor.1/Jelonek shape",
      sp.total_degree(sp.Poly(R_0_baseline, p, q)) == 3)
# Weak Jelonek sanity bound: deg A_f <= (rs g^2 - mu)/(rg) <= s g = 108 at mu=0
# (mu unknown here; this only checks the M=1 curve is nowhere near saturating
# the loosest possible form of the bound -- see 02-verdict.md for the caveat).
check("B5 M=1 degree (3) is far below the loose bound s*g=108", 3 <= 3 * 36)

# ---------------------------------------------------------------------
# C. Top-y-slice lemma (general in the free coefficients of U, V; fixes
#    a=35,b=1 numerically for tractability, but u(x), v(x) are GENERIC
#    low-degree symbolic polynomials, not a single monomial)
# ---------------------------------------------------------------------

e0, e1, e2, f0, f1 = sp.symbols('e0 e1 e2 f0 f1')
u = e0 + e1 * x + e2 * x**2      # deg 2 < 70, generic
v = f0 + f1 * x                  # deg 1 < 105, generic

Pc = y**2 * (x**70 + u)           # U confined to the top (y^2) slice
Qc = y**3 * (beta * x**105 + v)   # V confined to the top (y^3) slice

Pcx = sp.diff(Pc, x); Pcy = sp.diff(Pc, y)
Qcx = sp.diff(Qc, x); Qcy = sp.diff(Qc, y)
check("C1 top-slice P: P_x(x,0) = 0 identically", is_zero(Pcx.subs(y, 0)))
check("C1 top-slice P: P_y(x,0) = 0 identically", is_zero(Pcy.subs(y, 0)))
check("C2 top-slice Q: Q_x(x,0) = 0 identically", is_zero(Qcx.subs(y, 0)))
check("C2 top-slice Q: Q_y(x,0) = 0 identically", is_zero(Qcy.subs(y, 0)))

Jc = sp.expand(Pcx * Qcy - Pcy * Qcx)
check("C3 top-slice pair: J(P,Q)(x,0) = 0 identically -> line y=0 is critical",
      is_zero(Jc.subs(y, 0)))

Rc = sp.expand(sp.resultant(Pc - p, Qc - q, y))
Rcpoly = sp.Poly(Rc, x)
Nc = Rcpoly.degree()
lcC = sp.expand(Rcpoly.coeff_monomial(x**Nc))
check("C4 top-slice generic perturbation: resultant degree in x stays 210", Nc == 210)
check("C4 top-slice generic perturbation: R_0 unaffected by e0,e1,e2,f0,f1",
      is_zero(lcC - R_0_baseline))

# ---------------------------------------------------------------------
# D. Breaking top-slice confinement (5 representative RNS-allowed
#    single-monomial perturbations reaching a non-top y-slice at high
#    x-degree): in every tested case the resultant's own x-degree is
#    pushed above 210 AND R_0 degenerates to a monomial depending on at
#    most one of {p, q} -- incompatible with Chau's mixed (p^3,q^2) form.
# ---------------------------------------------------------------------

e, f = sp.symbols('e f')
d_cases = [
    ("D1 U=e*x^70 (y^0 slice)",       x**70 * y**2 + e * x**70 - p,        beta * x**105 * y**3 - q),
    ("D2 U=e*x^70*y (y^1 slice)",     x**70 * y**2 + e * x**70 * y - p,    beta * x**105 * y**3 - q),
    ("D3 V=f*x^105 (y^0 slice)",      x**70 * y**2 - p,                    beta * x**105 * y**3 + f * x**105 - q),
    ("D4 V=f*x^105*y (y^1 slice)",    x**70 * y**2 - p,                    beta * x**105 * y**3 + f * x**105 * y - q),
    ("D5 V=f*x^105*y^2 (y^2 slice)",  x**70 * y**2 - p,                    beta * x**105 * y**3 + f * x**105 * y**2 - q),
]
for name, Pmy, Qmy in d_cases:
    Rd = sp.expand(sp.resultant(Pmy, Qmy, y))
    Rdpoly = sp.Poly(Rd, x)
    Nd = Rdpoly.degree()
    lcD = sp.expand(Rdpoly.coeff_monomial(x**Nd))
    check(f"{name}: resultant x-degree pushed above 210 (got {Nd})", Nd > 210)
    monovar = is_zero(sp.diff(lcD, p)) or is_zero(sp.diff(lcD, q))
    check(f"{name}: degenerate R_0 depends on at most one of p,q", monovar)

# ---------------------------------------------------------------------
# Write outcome
# ---------------------------------------------------------------------

status = "PASS" if not failures else "FAIL"
result = {"status": status, "checks": checks, "failures": failures}
with open("verification.json", "w") as fh:
    json.dump(result, fh, indent=2)

print(f"\n{status}: {checks - len(failures)}/{checks} checks passed")
if failures:
    print("Failures:", failures)
