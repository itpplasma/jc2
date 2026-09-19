"""Independent Sonnet review script for R27_Q3_DIAGONAL_NORMALIZATION_BRIDGE
(notes 20/21, research/r24-common-prefix/).

Two independent parts, both by methods different from the note's own hand
algebra:

Part A: mechanized (sympy series expansion, not hand algebra) replay of the
diagonal lemma's three headline formulas -- Ctilde(z)^2=z^-4(z-1)^2,
A(W)=W^2, and the leakage-scalar transformation law -- for the exact
stated hypotheses (h(t) already constant = alpha).

Part B (the substantive independent finding): the note's own hypothesis 3
assumes the *direct* terminal chart Z=alpha+T^4 W with NO lower common
prefix. Note 02 (`02-terminal-newton-and-controls.md`) establishes that the
general RNS passport source instead has Z=h(T)+T^4 W with h a genuine
degree <= delta-1 = 3 polynomial (h(0)=alpha, h_1,h_2,h_3 otherwise
unconstrained by the cited general theory). This part symbolically derives,
independently of notes 20/21's own text, exactly how the diagonal 2-scalar
family (a,b) acts on h_1,h_2,h_3, and shows algebraically that no choice of
(a,b) can zero out a nonzero h_1, h_2 or h_3: the bridge is reachable if
and only if the source already has h_1=h_2=h_3=0, i.e. an already-direct
m=1 row. This exactly identifies the excluded sources.
"""
import sympy as sp

# ---------------------------------------------------------------------
# Part A: mechanized replay of the diagonal lemma at h(t)=alpha (constant)
# ---------------------------------------------------------------------
alpha, a, b, t, T, w, lam = sp.symbols('alpha a b t T w lambda', positive=False)
W = sp.symbols('W')

sigma = a**2 * b
mu = a**-4 * b**-6

def Cfun(Z):
    return (Z - alpha) / Z**2  # so C(Z)^2 = (Z-alpha)^2/Z^4, matching note's C(Z)^2

# old face: C(Z)^2 with Z = alpha (constant prefix) + T^4 * W_alpha
Z_old_expr = alpha + T**4 * sp.Symbol('W_alpha')
Csq_old = sp.expand(Cfun(Z_old_expr)**2)

# diagonal map: sigma = alpha (normalizing choice), T = t/(a*b)
z = sp.Symbol('z')
Ctilde_sq = sp.simplify((sigma * Cfun(sigma * z))**2)
Ctilde_sq_at_target = sp.simplify(Ctilde_sq.subs(sigma, alpha))
predicted = z**-4 * (z - 1)**2
diff = sp.simplify(Ctilde_sq_at_target - predicted)
print("Part A.1: Ctilde(z)^2 - z^-4(z-1)^2 =", diff, " (must be 0)")
assert diff == 0

# A(W)=W^2: substitute z = 1 + t**4 * W and extract the t^0 coefficient of
# Ctilde(z)^2 / t^0 ... actually Ctilde(z)^2 itself, expanded as a Laurent
# series in t with W held fixed, after multiplying by z^4 the singularity
# at z=0 is not approached since z->1; check the value AT t=0 equals W^2.
zt = 1 + t**4 * W
val_at_t0 = sp.limit(Ctilde_sq_at_target.subs(z, zt) / t**8, t, 0)
print("Part A.2: lim_{t->0} t^-8 Ctilde(z(t))^2 with z=1+t^4 W  =", val_at_t0, " (must be W^2)")
assert sp.simplify(val_at_t0 - W**2) == 0

# leakage scalar: build an explicit OLD raw terminal expansion
# P_old = A_alpha(W_alpha) + lambda*T + O(T^2), A_alpha(W_alpha)=alpha^-4*W_alpha^2
Walpha = sp.Symbol('W_alpha')
P_old = alpha**-4 * Walpha**2 + lam * T
nu_jac = (mu * a * b)**-1  # Jacobian-only nu = a^3 b^5
Ptilde = sp.expand(mu * P_old.subs(T, t / (a * b)))
# coordinate relation (3): W_alpha = alpha*(a*b)**4*W
Ptilde_inW = sp.expand(Ptilde.subs(Walpha, alpha * (a * b)**4 * W))
# IMPOSE the defining diagonal constraint sigma = a^2*b = alpha (this is the
# normalizing CHOICE of (a,b), not a free identity -- b is solved in terms
# of a and alpha):
Ptilde_inW = sp.simplify(Ptilde_inW.subs(b, alpha / a**2))
Ptilde_series = sp.series(Ptilde_inW, t, 0, 2).removeO()
coeff_t0 = Ptilde_series.coeff(t, 0)
coeff_t1 = Ptilde_series.coeff(t, 1)
print("Part A.3: [t^0] Ptilde =", sp.simplify(coeff_t0), " (must be W^2)")
assert sp.simplify(coeff_t0 - W**2) == 0
predicted_lambda_tilde = sp.simplify((a**-5 * b**-7 * lam).subs(b, alpha / a**2))
print("Part A.3: [t^1] Ptilde =", sp.simplify(coeff_t1),
      " vs predicted a^-5 b^-7 lambda =", sp.simplify(predicted_lambda_tilde))
assert sp.simplify(coeff_t1 - predicted_lambda_tilde) == 0
print("Part A: ALL THREE HEADLINE FORMULAS MECHANICALLY CONFIRMED\n")

# ---------------------------------------------------------------------
# Part B: the excluded-sources characterization (general h(t))
# ---------------------------------------------------------------------
h1, h2, h3 = sp.symbols('h1 h2 h3')
h_of_T = alpha + h1 * T + h2 * T**2 + h3 * T**3  # note 02: deg h <= delta-1 = 3

# new prefix under the SAME diagonal map: z-side prefix = (old prefix)/sigma
# with T = t/(a*b), sigma = alpha (the only sigma that fixes the leading term)
h_of_t_new = sp.expand(h_of_T.subs(T, t / (a * b)) / alpha)
h_tilde_series = sp.Poly(sp.expand(h_of_t_new * 1), t) if False else None
# extract coefficients of t^0..t^3 directly
poly_in_t = sp.Poly(sp.together(h_of_t_new).as_numer_denom()[0], t) \
    if False else None
# simplest: just substitute and collect
expr = sp.expand(h_of_t_new)
c0 = expr.coeff(t, 0)
c1 = expr.coeff(t, 1)
c2 = expr.coeff(t, 2)
c3 = expr.coeff(t, 3)
print("Part B: new prefix h~(t) = alpha_new + c1 t + c2 t^2 + c3 t^3, with")
print("  alpha_new =", sp.simplify(c0), " (must be 1, confirming the alpha-part of the bridge)")
print("  c1 =", sp.simplify(c1), " = h1/(alpha*(a*b))")
print("  c2 =", sp.simplify(c2), " = h2/(alpha*(a*b)^2)")
print("  c3 =", sp.simplify(c3), " = h3/(alpha*(a*b)^3)")
assert sp.simplify(c0 - 1) == 0
assert sp.simplify(c1 - h1 / (alpha * a * b)) == 0
assert sp.simplify(c2 - h2 / (alpha * (a * b)**2)) == 0
assert sp.simplify(c3 - h3 / (alpha * (a * b)**3)) == 0

print("\nPart B conclusion: for ANY nonzero (a,b) and nonzero alpha, c_k=0 if")
print("and only if h_k=0 (k=1,2,3), since 1/(alpha*(a*b)^k) is never zero or")
print("infinite for finite nonzero a,b,alpha. The 2-parameter diagonal family")
print("can rescale a nonconstant common prefix's coefficients but can NEVER")
print("annihilate a nonzero one. EXCLUDED SOURCES = every (u,v;r)=(2,3;2)")
print("RNS passport source whose common prefix h(T) has h1!=0 or h2!=0 or")
print("h3!=0, i.e. every source without an already-direct (q=3,ell=0,m=1)")
print("row at the raw (unscaled) level. This matches, and sharpens with an")
print("explicit transformation law, the qualitative gap notes 20/21 already")
print("name ('a diagonal scaling changes the coefficients of h but does not")
print("remove a nonconstant prefix').")
print("\nALL CHECKS PASS")
