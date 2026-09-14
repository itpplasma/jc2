# H3: the residual theorem for a general alpha=1 corner (top form r^a w^b)

Reviewed 14 September (GPT Luna, log `controller-uniform/reviews/h3-sonnet.md`): FAIL for the terminal claim (the row-1 source is -kappa (b-2)(Mw-T0)^{b-3}/M^{b-1}, equal to -kappa/M^2 only at b=3); the single-root theorem for 1/M^2, Lemmas 2-3 (chain rule, shifted target -kappa (r+w)^{b-2}) and the row count max(m-1,b-1) accepted as proved in full. Superseded by `h3-uniform-corner-residual-opus-20260914.md`.

14 September 2026 (Sonnet worker). **CONDITIONAL, on named hypotheses below
(r-collapse deg_r F = a*m, and a=1 for the deeper reduction); the
multiplicity lemma and the residue-forcing theorem (items below labelled
(iii)) are unconditional given their own stated hypotheses. Not reviewed.
Checker `check_h3-uniform-corner-residual.py`, all SymPy, under a minute.**
JC2 remains OPEN. This note does not close H2, H3, B>20, or any status in
`PLAN.md`.

## Working packet

TERMINAL CLAIM: prove H3 items (i)-(iii) of packet `packet-h3.md` (the
s-coordinate reduction, the moment integrability, and the residue-forcing
step) for a general alpha=1 GGV corner whose shifted top form is a monomial
r^a w^b, replacing the cubic-specific `r(r-lambda w)^3` of
`s-coordinate-reduction.md` and `finite-moment-coordinates-all-m.md`.
ESTABLISHED: `s-coordinate-reduction.md` sections 1-4 (b=3, a=1),
`finite-moment-coordinates-all-m.md` sections 1-3 (stated abstractly in a
symbol the source calls "m", proved general in the degree of the
s-polynomial), `ggv-corner-tables-beyond-table-two.md` leading-form and
Jacobian tables (a=1 corners with b=3,4,5, and one a=6,b=15 corner from a
direction mismatch), `ggv-literal-chart-corner-theorem.md` (b=3 root
pattern is the triple root).
FIRST GAP (found, precise form below): (1) the linear Tschirnhausen
substitution s=Mr+T_0 that turns F into a monic degree-m polynomial in s
requires a=1; for a>1 the leading behaviour is F approx (M r^a)^m, degree a
in r, and I exhibit this concretely (Check E) by showing the naive top-row
Jacobian identity is satisfied *identically*, not just at leading order,
because F_top and G_top are then both functions of the single quantity
M(w) r^a, so no rational-in-w linear change of the single variable r
depresses F; a genuine new idea (an a-th root extension, or a different
spectral variable) is needed. (2) Even at a=1, the target Jacobian value
in s-coordinates has s-degree b-2 (Lemma 3 below), which exceeds the "high
row" boundary m-1 exactly when b>m: the m=2,b=3 exception noted in
`chart-polygon-consequences.md` section 8 (E_1=rY, not simply "W constant")
is the case b=m+1; for b>m+1 the count of exceptional rows is max(0,b-m),
not 1, and I do not resolve whether these extra rows admit a solution.
FALSIFIER: a corner where the residue-forcing theorem (iii) admits a
second root of M; the Abhyankar (1,0) control; a genuine a>1 alpha=1 corner
in the audited tables that is NOT the direction-mismatch monomial case.
FORBIDDEN INFERENCES: using r-collapse (deg_r F = a*m) as established (it
is a hypothesis, stated as such below); assuming a=1 is forced by GGV data
without checking the tables (I checked: every alpha=1 top-corner face I
found in `ggv-corner-tables-beyond-table-two.md` has a=1; the one a=6
example is a direction-mismatch monomial with no roots to collapse, a
structurally different mechanism, discussed and excluded from scope in
section 5); truncating the row system without the leading-form bound.
CHECK: `check_h3-uniform-corner-residual.py`, SymPy, independent oracle
(sympy.residue and direct partial-fraction/series extraction, not the
formulas proved below), under one minute.

## 1. Setting

Corner data: alpha=1, GGV literal chart r = x y^beta + B(y), w = 1/y
(`ggv-corner-tables-beyond-table-two.md`, "Alpha=1, ordinary degree"),
J_(r,w)(F,G) = -kappa w^(beta-2) for the actual literal transforms F,G of
an actual Keller pair, whenever the ordinary and primitive directions
coincide. Write b for beta. The audited d=4 corner has b=3. At a
"top-corner" face (ordinary direction = primitive direction) GGV's own
face tables give a leading form

    H_pre = r * prod_i (r - lambda_i w)^(e_i),   sum_i e_i = b,

(quartic b=4: `ggv-corner-tables-beyond-table-two.md` "Quartic face table";
quintic top corner b=5: "Quintic top-corner face table"), i.e. an isolated
root "r" of multiplicity a=1 plus a degree-b part. F,G have top forms
H_pre^m, H_pre^n after normalizing the corner scalar to 1
(`uniform-chart-reduction-and-n5-witness.md` section 1). This note treats
a as a free positive integer in the one lemma where it costs nothing
(section 2) and otherwise takes a=1, matching every top-corner example
found; the lower quintic corner and the (3,5) Laurent cover corner have
a != 1 by a different, non-collapsing mechanism (section 5) and are out of
scope.

**Hypothesis (r-collapse, general a).** deg_r F = a*m (generalizing
`s-coordinate-reduction.md` section 1's deg_r F = m, its a=1 case). This is
a hypothesis, proved only for a=1, m=2 (audited) and a=1, m=3 at n=4,5
(audited); it is NOT proved here for any a>1 or any other (a,m).

## 2. The multiplicity lemma is independent of a (item (i), first half)

**Lemma 1.** Under r-collapse (deg_r F=am, deg_r G=an, standard for the
same corner), gcd(m,n)=1, if the r^(am+an-1) coefficient of J(F,G) is
forced to vanish by J(F,G) having total degree less than am+an-1 (true
whenever J(F,G) is a fixed low-degree polynomial such as -kappa w^(b-2)),
then F_(am) = M(w)^m for a polynomial M of degree b, independent of a, and
G_(an) = c M(w)^n for a nonzero constant c.

*Proof.* Write F = F_(am)(w) r^(am) + ..., G = G_(an)(w) r^(an) + ....
The r^(am+an-1) coefficient of J(F,G) = F_r G_w - F_w G_r is
am F_(am) G_(an)' - an F_(am)' G_(an) (the only contributions at this
order). Setting it to 0 and dividing by F_(am) G_(an) (both nonzero, as
top-form coefficients):

    am G_(an)'/G_(an) = an F_(am)'/F_(am)   =>   n F_(am)'/F_(am) = m G_(an)'/G_(an)

after dividing the integer identity by the common factor a (ordinary
arithmetic, no hypothesis on a needed). Integrating the logarithmic
derivative identity: G_(an)^m = c' F_(am)^n for a constant c'. At a root w0
of F_(am) of multiplicity mu, matching multiplicities on both sides forces
n*mu = m*(multiplicity of w0 in G_(an)); since gcd(m,n)=1, m | mu. Hence
every root of F_(am) has multiplicity divisible by m, i.e.
F_(am) = M(w)^m for some polynomial M; comparing degrees,
deg F_(am) <= (total degree of F) - am = (bm+am) - am = bm (from the top
form H_pre^m having total degree (a+b)m and r-exponent am), so
deg M = b. Then G_(an)^m = c' M^(nm), so G_(an) = c M^n for a constant c
with c^m = c'. QED.

This is checked (Check A) by verifying the identity am F G' - an F' G = 0
for F=M^m r^(am), G=cM^n r^(an) reduces, after dividing by the common
factor a, to exactly the a=1 identity, and (Check E) that the FULL top
forms M(w)^m r^(am) and cM(w)^n r^(an), viewed as functions of the single
variable u = M(w) r^a, make J(F_top,G_top) vanish IDENTICALLY (not just at
top order) since both are functions of u alone: J(f(u),g(u)) =
f'(u)g'(u)(u_r u_w - u_w u_r) = 0. This is exactly why the naive
linearization by a in-r substitution fails for a>1: the leading term
carries no information distinguishing r and w except through u = M r^a,
and depressing F into a polynomial monic in a variable linear in r would
require an a-th root of M.

**This corrects a stated expectation of `packet-h3.md`.** The FIRST GAP
there predicts "M of degree a+b"; Lemma 1 gives deg M = b, independent of
a, matching the existing audited case exactly (`finite-moment-coordinates
-all-m.md` section 3 already has M cubic, i.e. degree b=3, not a+b=4, for
its a=1 corner). Reported as a prediction that differed from the actual
result (deliverable 4).

## 3. The residue-forcing theorem, for any degree b (item (iii))

This is the strongest result in this note: it needs only that M has
degree b, a polynomial in one variable, that a nonzero constant divided by
M^2 has a rational primitive, and nothing about a, m, n, or the chart.

**Theorem (single root forcing).** Let M in C[w] have degree b>=1 with
distinct roots alpha_1,...,alpha_D of multiplicities e_1,...,e_D
(sum e_i = b). If 1/M^2 has a rational primitive (all its residues
vanish), then D=1, i.e. M = c(w-alpha)^b for a constant c and a single
alpha.

*Proof.* Since 1/M^2 = O(w^(-2b)) at infinity and 2b>=2, any primitive S of
1/M^2 approaches a finite limit at infinity; replacing S by S minus that
limit, choose the primitive S with S -> 0 at infinity. By hypothesis S is
rational, so its only possible poles are among the alpha_i (a rational
antiderivative of a function holomorphic away from the alpha_i can only
have singularities there). At alpha_i, 1/M^2 has a pole of order exactly
2 e_i with vanishing residue (the hypothesis), so its antiderivative S has
a pole of order exactly 2 e_i - 1 there (integrating a pole of order k>=2
with no residue strictly reduces the order by 1; no log term appears).
Hence W := S * M^2 is holomorphic at every alpha_i, in fact vanishes to
order exactly (2 e_i) - (2 e_i - 1) = 1 there, for every i. Away from the
alpha_i, W is a product of two functions holomorphic there (S is
holomorphic away from its poles, all located at the alpha_i), so W is
entire on C. At infinity, S ~ C w^(1-2b) with C the nonzero leading
coefficient obtained by integrating the leading term of 1/M^2, and
M^2 ~ (lc M)^2 w^(2b), so W ~ C (lc M)^2 w^1: W grows like a nonzero
constant times w, so by Liouville's theorem for entire functions of
polynomial growth, W is a polynomial of degree exactly 1. A nonzero
degree-1 polynomial has exactly one root; since W vanishes at every
alpha_i (i=1,...,D), D<=1, and D>=1 always, so D=1. QED.

This reproduces and strengthens `finite-moment-coordinates-all-m.md`
section 3's "cubic forces a triple root" (there proved by the two special
cases "simple root" and "double root plus simple root" of a cubic only)
to every degree b and every multiplicity pattern at once, in one argument
that never inspects the individual e_i. Checked (Check B, C, D) against
sympy.residue as an independent oracle at b=4 and b=5 for every
multiplicity pattern GGV's own face tables list (quartic (3,1),(2,2),
(2,1,1); quintic (4,1),(3,2),(3,1,1),(2,2,1),(2,1,1,1)): every one of
these has a residue that is not identically zero in the free root
parameters, and the single-root case (4) or (5) has its one residue
identically zero and an explicit primitive with W = (alpha-w)/(2b-1),
confirming the degree-1 polynomial exactly.

**Consequence for the corner.** In the shifted chart (section 4), row
i=1 of the residual system forces kappa/M^2 (or a nonzero multiple) to
have a rational primitive for every b, hence (by the theorem, using
kappa != 0) M = c(w-alpha)^b: the multiple root of the corner's leading
form collapses to a single point for every alpha=1, a=1 corner, of every
degree b, not only the audited b=3. GGV's own tables (section 1) already
exclude every OTHER multiplicity pattern for b=4,5 as geometrically
possible top-corner faces once this residue obstruction is imposed with
kappa != 0: this reproduces, from the residual-row mechanism rather than
from GGV's own polygon combinatorics, exactly the row "(4)" / "(5)" of
those tables as the only one compatible with an actual Jacobian identity.

## 4. The shifted Jacobian, general b (item (i), second half)

With a=1 and lambda normalized to 1 (`uniform-chart-reduction-and-n5
-witness.md` section 1's rescaling, generalized: choose a_s,b_s with
a_s b_s = c and lambda_0 b_s/a_s = 1, an invertible diagonal
reparametrization for any b), the shift w_old = w + r turns
H_pre = r(r-w_old)^b into r(-w)^b, a monomial, since r - w_old = -w
exactly (not to leading order: an honest linear change of the second
coordinate). This is the "shift" of `packet-h3.md`.

**Lemma 2 (shear invariance of the Jacobian).** For any F,G and the linear
substitution w_old = w+r (determinant 1), J_(r,w)(F,G) = J_(r,w_old)(F,G)
evaluated at w_old=w+r.

*Proof.* Direct chain rule; checked symbolically (Check F) with an
arbitrary concrete polynomial pair, confirming the general fact that a
determinant-1 linear change of variables preserves the Jacobian bracket
exactly.

**Lemma 3.** J_(r,w)(F,G) = -kappa (r+w)^(b-2) in the shifted chart, for
every b (specializing to -kappa(r+w) at b=3, exactly
`s-coordinate-reduction.md` section 1's stated Jacobian).

*Proof.* Immediate from Lemma 2 and J_(r,w_old)(F,G) = -kappa w_old^(b-2).

For b=3 this is linear in r (degree 1). For general b it has r-degree
b-2, a NEW fact not visible in the b=3 note: the target for the residual
system is no longer degree <=1 in r/s but degree b-2. Section 5 draws the
consequence.

## 5. Row count and the b vs m boundary (item (ii))

The Tschirnhausen substitution s = Mr + T_0 (a=1; `s-coordinate-reduction
.md` section 1(b) uses only deg M=b, not b=3, so it transports verbatim:
F = s^m + sum_(j<=m-2) D_j(w) s^j with D_j in C[w,1/M]) turns Lemma 3's
target into a polynomial K(s,w) of s-degree b-2 (generically; the
substitution r=(s-T_0)/M is affine in s, so (r+w)^(b-2) has s-degree
exactly b-2 unless a coefficient cancels, not asserted here).

The "high row" boundary of `finite-moment-coordinates-all-m.md` section 2
is at s^(m-1): for a G of s-degree k, the s^(k+m-1) row of J(F,G) is
m g_k' (a fact about F,G alone, independent of any target K), and rows
i=0,...,m-2 are where an inhomogeneous target K can be matched by the
"residual" moments I_1,...,I_(m-1) of section 2 of that note WITHOUT
touching the leading coefficients c_k of G. This works exactly when
deg_s K <= m-2, i.e. **b <= m**. When b > m, K's top b-2-(m-2) = b-m
coefficients of s^(m-1),...,s^(b-2) collide with the "high" rows, and the
corresponding leading coefficients of G can no longer be taken constant:
each such row becomes an inhomogeneous first-order ODE for a non-constant
coefficient function, exactly generalizing the single exception recorded
in `chart-polygon-consequences.md` section 8 for m=2,b=3 (there
b-m=3-2=1, one such row, and indeed E_1=rY is not simply "0" but carries
one free function Y; the review correction there is precisely the b=m+1
case of this count).

**Count (not fully resolved here).** The number of top rows requiring a
non-constant leading coefficient is max(0, b-m). For b<=m the residual
system is exactly the m-1 equations of `finite-moment-coordinates-all-m
.md` equations (3)-(4), with M of degree b instead of 3 (its triangular
integrability, equation (5) there, is stated for abstract
F = s^m + sum D_i s^i and never uses b=3, so it transports unchanged: the
D_i are free coefficients, not tied to any specific degree of M, and
`check_finite_moment_coordinates.py` already verifies this for m=2,...,10
without reference to b. Check G below re-derives the triangular relation
I_j = -m t_(m-j) + polynomial(D_i,t_1,...,t_(m-j-1)) at m=4,5 directly
from F=s^m+sum D_i s^i in z=1/s, confirming no degree of M ever enters).
For b>m, an additional max(0,b-m) rows need the m=2/H_0-style non-constant
treatment; whether they admit a solution for kappa!=0, and what happens to
the pole-order cascade of section 3 (`s-coordinate-reduction.md`) with
that many extra free functions, is NOT settled here. This is the precise
form of the first gap that `packet-h3.md`'s framing ("a-1 residual moment
equations") only partially anticipated: the row count is max(m-1,b-1), not
uniformly m-1 or a-1.

## 6. What (i)-(iii) give together, and what they do not

For a=1, b<=m: sections 3-5 give exactly `s-coordinate-reduction.md`'s
picture with M of general degree b (not just 3): m-1 residual equations,
row i=1 forcing (by Theorem, section 3) M = c(w-alpha)^b, and the same
pole-order cascade structure available to attempt as in the audited
m=2,3 cases (not attempted here; that is item (iv), explicitly out of
scope by the packet).

For a=1, b>m: the row count and the extra non-constant top coefficients
are named but not resolved (section 5).

For a>1: out of scope; the obstruction is concrete (section 2, Check E)
and is a genuinely different problem, not a missing bookkeeping step.

No claim is made about which m,n this covers beyond what
`s-coordinate-reduction.md` and `finite-moment-coordinates-all-m.md`
already establish; no exclusion of any (m,n) pair is claimed for any
b != 3 here.

## First gap

Two gaps, both precisely named, replacing the vague "depends on the
cubic" of `docs/hard-blockers-20260914.md` section 2:

1. a=1 is used essentially from section 2 (Check E) on: for a>1, F_top and
   G_top are both functions of the single quantity M(w) r^a, so the
   top-row Jacobian identity holds identically rather than forcing a
   relation, and no rational-in-w linear substitution in r depresses F to
   a monic polynomial in a single new variable. The lower quintic corner
   (a=6, b=15, `ggv-corner-tables-beyond-table-two.md` "Quintic
   lower-corner face table") is the only alpha=1 example of a != 1 found,
   and it arises from a direction mismatch (no roots to collapse: the
   ordinary leading form is already the extreme monomial c r^6 w^15, not
   the shift of a form with distinct roots), a different mechanism from
   the one analyzed here.
2. Even at a=1, the residual system has b-1 or more free rows once b>m
   (section 5); the count max(0,b-m) of non-constant top coefficients is
   proved, but their solvability (an analogue of the m=2 completion
   F=s^2+D) is not addressed.

## Controls

Abhyankar (1,0) control (C = x^2 y (y+1)^3, D = xy(y+1), dC^dD = C dx^dy,
C not a monomial in new variables): does not touch this note, since no
step here concludes "a leading coefficient is forced to be a perfect
power" from anything but the explicit top-row Jacobian identity of
Lemma 1/Check A, which uses J = -kappa w^(b-2), the top forms, and
gcd(m,n)=1 by name, exactly the ingredients the control requires be used
visibly.

Completion control f+alpha*w: not invoked (nothing here claims descent).

Extreme-row / finite-row family: not invoked (no row system is truncated
here; section 5 explicitly declines to bound the row count below
max(m-1,b-1)).

The residue-forcing theorem (section 3) is stated and proved without any
reference to which alpha_i is the corner's original "isolated r-root": it
treats M's roots symmetrically, so it cannot be secretly using a
misidentified perfect-power step; Check C runs it against every
multiplicity pattern GGV's tables list as geometrically admissible, not a
cherry-picked one.
