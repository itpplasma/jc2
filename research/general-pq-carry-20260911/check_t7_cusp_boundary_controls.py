#!/usr/bin/env python3
"""Independent oracle for NOTES/t7-cusp-boundary-controls-sonnet-20260914.md.

This checker is written from the definitions of the cubic chart
    r = x*y**3 - c*y,  w = 1/y   (c != 0)
and does NOT reuse max's check_cubic_x0_boundary_gcd_bridge.py: partial
derivatives of P(x,y)=F(r(x,y),w(x,y)) and Q(x,y)=G(r(x,y),w(x,y)) are
built here from the two-variable chain rule Px = Fr*r_x + Fw*w_x (etc.)
applied to the coordinate maps directly, not from any pre-asserted P1/P0'
formula; the mod-D reduction is re-derived by symbolic expansion from the
raw substitution P0' = -c*D*U + EP, Q0' = -c*D*V + EQ; and the falsifying
witness for the blacklisted transfer is a fresh, fully concrete numeric
instance, not copied from either max note.

Finite/symbolic replay is not a universal proof and writes no files.

PREDICTIONS (stated before running):

1. (x=0 boundary gcd identity, control A) The chain-rule computation of
   Px, Py, Qx, Qy for the composition through r(x,y), w(x,y), restricted
   to x=0, reproduces exactly max's closed forms
       P1 = -(y**3*P0' + SP)/c,  Q1 = -(y**3*Q0' + SQ)/c
   with SP = y*Fw(-c*y,1/y), SQ = y*Gw(-c*y,1/y); substituting them into
   the x=0 restriction of the original identity P1*Q0'-P0'*Q1=kappa gives,
   after exact algebraic cancellation of the y**3*P0'*Q0' cross terms,
       P0'*SQ - SP*Q0' = c*kappa                                    (*)
   with residual exactly 0 (SymPy expand/simplify), independent of any
   assumption on F, G beyond J_(r,w)(F,G) = -kappa*w.
2. The chart Jacobian identity Fr*Gw-Fw*Gr=-kappa*w forces
   Jxy := Px*Qy-Py*Qx to equal the coordinate Jacobian (r_x*w_y-r_y*w_x)
   times (Fr*Gw-Fw*Gr); since r_x*w_y-r_y*w_x = -y identically, Jxy=kappa
   for every (x,y), independent of x=0.
3. (blacklisted transfer, control B) Substituting the tail decomposition
   P0'=-c*D*U+EP, Q0'=-c*D*V+EQ into (*) and expanding gives the EXACT
   polynomial identity
       EP*SQ - SP*EQ = c*kappa - c*D*(V*SP - U*SQ)                  (**)
   i.e. EP*SQ-SP*EQ = c*kappa (mod D) with an explicit cofactor -- not an
   approximation. This identity forces (D,EP,EQ) to have no common
   irreducible factor (else that factor would divide the nonzero constant
   c*kappa) but does NOT force D | EP, D | EQ, nor D constant.
4. A concrete numeric witness with deg(D)=1 (D=y, a genuinely nontrivial
   candidate source-cusp factor), EP=1, EQ=2 (neither divisible by D),
   and U=1, V=y+1 will satisfy (**) exactly for a suitable choice of the
   remaining free data (SP, SQ, kappa, c fixed at c=2) -- an explicit
   falsifier of "the boundary identity forces D=1 (no cusp)".
5. (directional-ideal control) Fw*(Gr+lam*Gw) - Gw*(Fr+lam*Fw) collapses
   to -(Fr*Gw-Fw*Gr) = kappa*w for every lam, identically in Fr,Fw,Gr,Gw;
   hence w lies in the ideal (A_lam,B_lam) for every lam, and this common
   ideal membership statement is independent of the value of lam.
6. On the x=0 divisor of the original chart, r*w+c=0; setting w=0 there
   forces c=0, contradicting c!=0, so w=0 (the source-cusp divisor) and
   r*w+c=0 (the x=0 divisor) are disjoint whenever c!=0.
7. (terminal p=2,q=3 exact chart solution, sharpness of control A) For
   F=r**2+a*w, G=r**3+(3/2)*a*r*w, direct differentiation gives
   J_(r,w)(F,G)=-(3/2)*a**2*w exactly (so kappa=(3/2)*a**2, matching
   a**2=2*kappa/3). Substituting r=x*y**3-c*y, w=1/y into F gives, after
   sp.together, a nonconstant power of y (namely y**1) in the denominator
   whenever a!=0 -- i.e. P=F(r(x,y),w(x,y)) is NOT a polynomial in x,y,
   so this exact chart solution never comes from an actual original pair.
   (This is checked directly from x,y-polynomiality, not via the
   "(c+z)**ceil(n/2)" descent criterion max's note cites from elsewhere.)

All checks must print PASS. Expected running time: a few seconds.
"""
import sympy as sp

failed = []
count = 0


def check(name, condition):
    global count
    count += 1
    ok = bool(condition)
    print(("PASS" if ok else "FAIL") + ": " + name)
    if not ok:
        failed.append(name)


# ---------------------------------------------------------------------
# Control A: the x=0 boundary gcd identity, from the chain rule alone.
# ---------------------------------------------------------------------
x, y, c, kappa = sp.symbols("x y c kappa", nonzero=True)
Fr = sp.Function("Fr")
Fw = sp.Function("Fw")
Gr = sp.Function("Gr")
Gw = sp.Function("Gw")

r_expr = x * y**3 - c * y
w_expr = 1 / y
rx, ry = sp.diff(r_expr, x), sp.diff(r_expr, y)
wx, wy = sp.diff(w_expr, x), sp.diff(w_expr, y)

Px = Fr(r_expr, w_expr) * rx + Fw(r_expr, w_expr) * wx
Py = Fr(r_expr, w_expr) * ry + Fw(r_expr, w_expr) * wy
Qx = Gr(r_expr, w_expr) * rx + Gw(r_expr, w_expr) * wx
Qy = Gr(r_expr, w_expr) * ry + Gw(r_expr, w_expr) * wy

# Prediction 2: Jxy = kappa identically, using only J_rw = -kappa*w.
Jxy = sp.expand(Px * Qy - Py * Qx)
Jrw_expr = Fr(r_expr, w_expr) * Gw(r_expr, w_expr) - Fw(r_expr, w_expr) * Gr(r_expr, w_expr)
coordJ = sp.expand(rx * wy - ry * wx)
check("coordinate Jacobian r_x*w_y-r_y*w_x = -y",
      sp.expand(coordJ - (-y)) == 0)
check("Jxy = coordJ * Jrw (chain-rule composition law)",
      sp.expand(Jxy - coordJ * Jrw_expr) == 0)
Jxy_on_shell = sp.expand(Jxy.subs(Jrw_expr, -kappa * w_expr))
# substitute the hypothesis J_rw=-kappa*w symbolically via the coordJ identity
Jxy_via_hypothesis = sp.expand(coordJ * (-kappa * w_expr))
check("Jxy = kappa under J_rw=-kappa*w",
      sp.expand(Jxy_via_hypothesis - kappa) == 0)

# Restrict to x = 0.
P0prime = Py.subs(x, 0)
Q0prime = Qy.subs(x, 0)
P1 = Px.subs(x, 0)
Q1 = Qx.subs(x, 0)
r0, w0 = r_expr.subs(x, 0), w_expr.subs(x, 0)
SP = y * Fw(r0, w0)
SQ = y * Gw(r0, w0)

claimed_P1 = -(y**3 * P0prime + SP) / c
claimed_Q1 = -(y**3 * Q0prime + SQ) / c
check("chain-rule P1 matches -(y^3 P0'+SP)/c", sp.simplify(P1 - claimed_P1) == 0)
check("chain-rule Q1 matches -(y^3 Q0'+SQ)/c", sp.simplify(Q1 - claimed_Q1) == 0)

# The original Jacobian restricted at x=0 is, by definition of P1,P0',Q1,Q0',
# exactly Jxy(0,y) = kappa; substitute the closed forms for P1,Q1 into it.
lhs_direct = sp.expand(P1 * Q0prime - P0prime * Q1)
lhs_via_closed_forms = sp.expand(claimed_P1 * Q0prime - P0prime * claimed_Q1)
check("P1*Q0'-P0'*Q1 unaffected by substituting the closed forms",
      sp.simplify(lhs_direct - lhs_via_closed_forms) == 0)

identity_star_lhs = sp.expand(c * lhs_via_closed_forms)
identity_star_rhs = sp.expand(P0prime * SQ - SP * Q0prime)
check("boundary identity (*): c*(P1 Q0'-P0' Q1) = P0'*SQ-SP*Q0'",
      sp.simplify(identity_star_lhs - identity_star_rhs) == 0)

# ---------------------------------------------------------------------
# Control B: the blacklisted mod-D reduction, exact identity (**).
# ---------------------------------------------------------------------
D, U, V, EP, EQ, SPs, SQs = sp.symbols("D U V EP EQ SPs SQs")
P0p_sym = -c * D * U + EP
Q0p_sym = -c * D * V + EQ
full_star = sp.expand(P0p_sym * SQs - SPs * Q0p_sym)
rhs_reduced = sp.expand(EP * SQs - SPs * EQ)
cofactor_term = sp.expand(c * kappa - c * D * (V * SPs - U * SQs))
check("mod-D reduction (**): full identity minus reduced form vanishes",
      sp.expand((full_star - c * kappa) - (rhs_reduced - cofactor_term)) == 0)

# Concrete falsifying witness: D=y (deg 1, genuine nontrivial candidate),
# EP=1, EQ=2 (neither divisible by D), U=1, V=y+1 (gcd(U,V)=1), c=2.
c_val = sp.Integer(2)
D_w, U_w, V_w = y, sp.Integer(1), y + 1
EP_w, EQ_w = sp.Integer(1), sp.Integer(2)
P0p_w = sp.expand(-c_val * D_w * U_w + EP_w)
Q0p_w = sp.expand(-c_val * D_w * V_w + EQ_w)
check("witness gcd(U,V)=1", sp.gcd(sp.Poly(U_w, y), sp.Poly(V_w, y)).is_one)

s0, q0, q1, kap = sp.symbols("s0 q0 q1 kap")
SP_try = s0
SQ_try = q0 + q1 * y
expr = sp.expand(P0p_w * SQ_try - SP_try * Q0p_w - c_val * kap)
poly = sp.Poly(expr, y)
sol = sp.solve(poly.all_coeffs(), [s0, q0, q1, kap], dict=True)
check("witness linear system solvable", len(sol) >= 1)
sol0 = sol[0]
# fix kappa concretely (kap is a free scale left unsolved in the system)
kap_val = sp.Integer(1)
SP_w = sol0[s0].subs(kap, kap_val)
SQ_w = sol0[q0].subs(kap, kap_val) + sol0[q1].subs(kap, kap_val) * y

resid_w = sp.expand(P0p_w * SQ_w - SP_w * Q0p_w - c_val * kap_val)
check("witness satisfies (*) exactly with kappa=1, c=2", resid_w == 0)
check("witness D=y does not divide EP=1",
      not sp.rem(sp.Poly(EP_w, y), sp.Poly(D_w, y)).is_zero)
check("witness D=y does not divide EQ=2",
      not sp.rem(sp.Poly(EQ_w, y), sp.Poly(D_w, y)).is_zero)
check("witness D is genuinely nontrivial (deg D = 1)",
      sp.Poly(D_w, y).degree() == 1)

# ---------------------------------------------------------------------
# Directional-ideal control: w in (A_lam, B_lam) for every lam.
# ---------------------------------------------------------------------
lam, w = sp.symbols("lam w")
Frs, Fws, Grs, Gws = sp.symbols("Frs Fws Grs Gws")
Jrw_hyp = Frs * Gws - Fws * Grs  # stands for -kappa*w by hypothesis
A_lam = Frs + lam * Fws
B_lam = Grs + lam * Gws
combo = sp.expand(Fws * B_lam - Gws * A_lam)
check("Fw*B_lam-Gw*A_lam = -(Fr*Gw-Fw*Gr) for every lam (lam cancels)",
      sp.expand(combo + Jrw_hyp) == 0)
check("hence w = (Fw*B_lam-Gw*A_lam)/kappa lies in (A_lam,B_lam) under J_rw=-kappa*w",
      sp.expand(combo.subs(Jrw_hyp, -kappa * w) - kappa * w) == 0)

# Divisor disjointness: r*w+c=0 with w=0 forces c=0.
r_s, w_s = sp.symbols("r_s w_s")
divisor_expr = r_s * w_s + c
check("x=0 divisor meets w=0 only if c=0",
      sp.simplify(divisor_expr.subs(w_s, 0) - c) == 0)

# ---------------------------------------------------------------------
# Sharpness: terminal p=2,q=3 exact chart solution fails polynomiality.
# ---------------------------------------------------------------------
a = sp.symbols("a", nonzero=True)
r_s2, w_s2 = sp.symbols("r_s2 w_s2")
F23 = r_s2**2 + a * w_s2
G23 = r_s2**3 + sp.Rational(3, 2) * a * r_s2 * w_s2
J23 = sp.expand(sp.diff(F23, r_s2) * sp.diff(G23, w_s2)
                - sp.diff(F23, w_s2) * sp.diff(G23, r_s2))
check("terminal p=2,q=3 solution: J_rw = -(3/2)*a^2*w exactly",
      sp.expand(J23 - (-sp.Rational(3, 2) * a**2 * w_s2)) == 0)
kappa_terminal = sp.Rational(3, 2) * a**2
check("a^2 = 2*kappa/3 matches kappa=(3/2)a^2",
      sp.simplify(a**2 - sp.Rational(2, 3) * kappa_terminal) == 0)

P_terminal = sp.expand(F23.subs({r_s2: r_expr, w_s2: w_expr}))
num, den = sp.fraction(sp.together(P_terminal))
check("terminal P(x,y) has a genuine y-denominator (not a polynomial)",
      sp.degree(sp.Poly(den, y)) >= 1)

print(f"PASS: {count} checks; {len(failed)} failures")
if failed:
    raise SystemExit(1)
