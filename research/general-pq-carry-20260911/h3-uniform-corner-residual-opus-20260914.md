# H3, Opus escalation: the residual theorem for an alpha=1 corner with top form r w^b

14 September 2026 (Opus worker, after the Sonnet attempt
`h3-uniform-corner-residual-sonnet-20260914.md` and its GPT Luna review).
**CONDITIONAL** for items (i)-(iii) below, on the named hypotheses H1 (descent:
F, G in C[r,w]), H2 (r-collapse deg_r F = m) and H3 (the degree inequality
b <= m+n, automatic for b <= 5); the terminal emptiness claim of H3 is
**OPEN**, first gap = the per-corner pole-order cascade (item (iv), not
attempted). Reviewed 14 September (GPT Luna, max effort, own oracle: the
moment identity from the definitions at m=2, b=4 and the top source
-kappa/M^3 at b=4 by independent extraction; log
`controller-uniform/reviews/h3-opus.md`): CONDITIONAL-PASS for R5(i)-(iii)
under H1, H2, H3, a=1, b>=3, gcd(m,n)=1, kappa != 0, with three textual
repairs applied at integration (Theorem C's q deg M = 1 case split off;
section 6's ceil corrected to floor; the Sonnet note's review status now
verifiable through `controller-uniform/reviews/h3-sonnet.md`). Status after
review: PROVED HERE at that scope; emptiness and the per-corner cascade
OPEN. Checker `check_h3_uniform_corner_residual_opus.py`
(105 checks, SymPy from the definitions, 11 s). JC2 remains OPEN; nothing
here changes a status in `PLAN.md`.

## Working packet

TERMINAL CLAIM: Theorem R5(corner) of section 7: for every GGV starting
corner with alpha=1 whose shifted top form is r w^b (a=1), under H1-H3, the
residual system is the explicit system of section 4 with max(m-1,b-1) rows,
and the row of highest s-degree forces the shifted coefficient polynomial M
(deg M = b) to have a single root, for every b >= 3 and every m >= 2. The
emptiness of the residual system (kappa != 0 impossible) is NOT claimed;
it is item (iv), per corner.
ESTABLISHED: `finite-moment-coordinates-all-m.md` (1)-(2) (the moment
identity, any rational exponent), (3) and (5) (moment equivalence for a
target of s-degree <= m-2, triangular tail relation); `s-coordinate-
reduction.md` section 1(b) (Tschirnhausen form under r-collapse) and
section 2 (high-row lemma for a homogeneous top); the review-accepted parts
of the Sonnet note: its single-root theorem for 1/M^2, Lemmas 2-3 (shear
invariance, J = -kappa (r+w)^{b-2}), Lemma 1 under explicit hypotheses;
`ggv-corner-tables-beyond-table-two.md` ("Alpha=1, ordinary degree",
the quartic and quintic top-corner face tables, J = -kappa w^{beta-2}).
FIRST GAP (of the Sonnet note, closed here): the row s^1 source is
-kappa (b-2)(Mw-T_0)^{b-3}/M^{b-1}, not kappa/M^2, so the single-root
theorem for 1/M^2 does not apply at b > 3. Replacement (section 5): the
moment A_{b-1} = Res_r(G F_r F^{-(b-1)/m}) is a rational function of w with
A_{b-1}' = -kappa/M^{b-1}, in both regimes b <= m and b > m; the single-root
theorem for 1/M^q, q = b-1, then forces M = c (w-alpha)^b.
FALSIFIER: a value of (m,b) at which A_{b-1}' computed from the definition
is not -kappa/M^{b-1} (checker P2, P3); a multi-root M of degree 4 or 5 whose
residues of 1/M^{b-1} all vanish (checker P4); the hostile controls
(section "Controls").
FORBIDDEN INFERENCES: kappa/M^2 as the row-1 source for b != 3; the cubic
row structure at general b; identifying the roots of M with the source-face
roots of the GGV tables (no bridge exists, section 6); r-collapse or descent
used as facts; a > 1 handled by the a = 1 substitution; finite pattern
checks promoted to the theorem.
CHECK: `check_h3_uniform_corner_residual_opus.py`, predictions P1-P9 in its
header, all from definitions (binomial series for F^{-j/m}, coefficient
extraction, sympy.residue, sympy.integrate, direct Jacobians), under a
minute.

## 1. Setting and hypotheses

Corner data (alpha = 1). Chart r = x y^b + B(y), w = 1/y, b = beta >= 3,
B in C[y]; ordinary direction = primitive direction (h = 1, rho = b+1);
starting corner A_0' = (1,0), so the face is R = x p(T), T = x y^{b+1},
deg p = b, and the ordinary chart leading form is
H = r prod_i (r - lambda_i w)^{e_i}, sum e_i = b
(`ggv-corner-tables-beyond-table-two.md`, "Alpha=1, ordinary degree" and
the face tables). Weights: total degrees (b+1)m, (b+1)n, n > m >= 2,
gcd(m,n) = 1. Jacobian: J_{r,w}(F,G) = -kappa w^{b-2}, kappa != 0
(same note; dx/dr = w^b, dy/dw = -w^{-2}). At b = 3 this is the audited d=4
chart; b = 4 is the (1,4) corner at d = 5; b = 5 the (1,5) top corner at
d = 6.

Single-root face and the shift. The packet's phrase "shifted top form
r^a w^b" with a = 1 means the face pattern (b): H = r (r - lambda w)^b. After
the diagonal scaling of `uniform-chart-reduction-and-n5-witness.md`
section 1 (lambda = 1, corner scalar 1) and the shear w_old = w + r,
H = r (-w)^b exactly and (Sonnet, Lemmas 2-3, review-accepted)

    J_{r,w}(F,G) = -kappa (r + w)^{b-2}.                                   (1)

For the other face patterns no linear change makes H a monomial;
section 6 says what the same machinery gives there.

Hypotheses, stated as such (none is proved here):
H1 (descent) F, G in C[r,w] with top forms ((-1)^b r w^b)^m, ((-1)^b r w^b)^n.
H2 (r-collapse) deg_r F = m in the shifted chart. Proved in the repository
   only for b = 3, m = 2 (audited) and b = 3, (m,n) = (3,4), (3,5) (audited).
H3 (degree inequality) b <= m + n. Automatic for b <= 5 (m+n >= 5).

## 2. Lemma 1 with its hypotheses made explicit (item (i), first half)

**Lemma 1.** Under H1, H2, H3 and gcd(m,n) = 1: deg_r G = n,
F_m = M(w)^m and G_n = c M(w)^n with c != 0, deg M = b, lc(M)^m = (-1)^{bm}.

*Proof.* Write F = sum_{k<=m} F_k r^k, G = sum_{k<=q} G_k r^k, q = deg_r G.
deg F_m = bm exactly (top form). Let g = deg G_q <= (b+1)n - q (total
degree). The coefficient of r^{m+q-1} in J_{r,w}(F,G) = F_r G_w - F_w G_r is
m F_m G_q' - q F_m' G_q, whose leading coefficient is (mg - qbm) lc(F_m)
lc(G_q) at w-degree bm + g - 1. The same coefficient of the right side (1) is
zero if m+q-1 > b-2 and otherwise -kappa binom(b-2, m+q-1) w^{b-1-m-q}, of
degree < b - 2 < bm - 1 <= bm + g - 1. So if g != bq the left side has
degree bm + g - 1 and cannot match: g = bq. Then bq <= (b+1)n - q gives
q <= n; the top form gives q >= n; so q = n, deg G_n = bn. Now m+n-1 > b-2
by H3, so the row r^{m+n-1} is homogeneous: m F_m G_n' = n F_m' G_n, i.e.
(G_n^m / F_m^n)' = 0, G_n^m = c' F_m^n. At a root of F_m of multiplicity mu
the multiplicity nu in G_n satisfies m nu = n mu, so m | mu by
gcd(m,n) = 1: F_m = M^m, and G_n = c M^n. deg M = bm/m = b. QED.

Where each hypothesis is used: H1 for the total-degree bounds and for F_m,
G_n to be polynomials; H3 for the top row to be homogeneous; the top forms
for deg F_m = bm and q >= n; gcd(m,n) = 1 for m | mu; (1) for the r-degree
b-2 of the target. Without H3 the top row reads m F_m G_n' - n F_m' G_n =
-kappa binom(b-2, m+n-1) w^{b-m-n-1} and no perfect-power conclusion is
drawn (this is the Abhyankar situation, see Controls).

## 3. The s-coordinate reduction and the target K (item (i), second half)

With M from Lemma 1 put T_0 = F_{m-1}/(m M^{m-1}) and s = M r + T_0. Then
(`s-coordinate-reduction.md` 1(b), which uses only deg_r F = m and
F_m = M^m, not b = 3)

    F = s^m + sum_{i=0}^{m-2} D_i(w) s^i,  D_i in C[w, 1/M],  G in C(w)[s], deg_s G = n.

Since ds/dr = M, J_{r,w} = M J_{s,w} and, substituting r = (s - T_0)/M in (1),

    K := J_{s,w}(F,G) = -kappa (s + c)^{b-2} / M^{b-1},   c := M w - T_0,     (2)
    [s^i] K = -kappa binom(b-2,i) c^{b-2-i} / M^{b-1},   0 <= i <= b-2.

So deg_s K = b-2 exactly, [s^{b-2}] K = -kappa/M^{b-1}, and
[s^1] K = -kappa (b-2) c^{b-3}/M^{b-1}: -kappa/M^2 at b = 3, -2 kappa c/M^3
at b = 4, -3 kappa c^2/M^4 at b = 5 (checker P1; the reviewer's values).
This is where the Sonnet note went wrong: the row s^1 carries kappa/M^2
only at b = 3.

What needs a = 1: the substitution s = M r + T_0 is linear in r because
F^{1/m} = M r (1 + O(1/r)); for a top form r^a w^gamma with a > 1,
F^{1/m} = M r^a (1 + O(1/r)) and no substitution rational in w depresses F
to a monic polynomial in a variable linear in r (Sonnet's Check E, accepted).
Section 5 shows that the residue step does not need s at all; section 6
says what survives for a > 1.

## 4. The moment sources for general b and the two regimes (item (ii))

**Moments.** For j >= 1 define, in the shifted chart, with
F^{-j/m} := M^{-j} r^{-j} (F/(M^m r^m))^{-j/m} in C(w)((r^{-1})) (binomial
series of the unit),

    A_j := Res_r ( G F_r F^{-j/m} ),   Res_r = coefficient of r^{-1}.

A_j lies in C(w) (all coefficients do), for every j, including j >= m.
The identity (2) of `finite-moment-coordinates-all-m.md` holds for every
rational exponent and every G in C(w)[r] (its proof is the product rule
plus Res_r d_r = 0; it uses d(F^q) = q F^q dF/F, valid for the series just
defined), so

    A_j' = Res_r ( F^{-j/m} J_{r,w}(F,G) ) = -kappa Res_r ( F^{-j/m} (r+w)^{b-2} ).   (3)

The s-moments I_j = Res_s(G F_s F^{-j/m}) of that note equal A_j (residues
of a differential are invariant under s = M r + T_0: F_s ds = F_r dr), so
everything below is also the statement for the s-rows.

**Theorem A (sources).** Write (F/(M^m r^m))^{-j/m} = sum_{l>=0} u^{(j)}_l r^{-l},
u_0 = 1, u_1 = -j T_0/M. Then, for every m >= 2, b >= 3, j >= 1,

    A_j' = -kappa M^{-j} sum_{i=j-1}^{b-2} binom(b-2,i) w^{b-2-i} u^{(j)}_{i+1-j}.      (4)

In particular
    A_j'     = 0                                    for j >= b,
    A_{b-1}' = -kappa / M^{b-1},
    A_{b-2}' = -kappa (b-2) (M w - T_0) / M^{b-1},
and A_j' for j <= b-3 involves u_2, u_3, ..., i.e. D_{m-2}, D_{m-3}, ....
*Proof.* Coefficient extraction in (3): r^{-j-l} r^i = r^{-1} iff
l = i+1-j >= 0. For j = b-1 only i = b-2, l = 0 contributes; for j >= b the
sum is empty. QED. Explicitly (checker P2, from the definitions, m = 2, 3, 4):

    b = 3: A_1' = -kappa c/M^2,                          A_2' = -kappa/M^2,               A_3' = 0;
    b = 4: A_1' = -kappa (c^2 - D_{m-2}/m)/M^3,          A_2' = -2 kappa c/M^3,           A_3' = -kappa/M^3, A_4' = 0;
    b = 5: A_1' = -kappa (c^3 - 3c D_{m-2}/m - D_{m-3}/m)/M^4,
           A_2' = -kappa (3c^2 - 2 D_{m-2}/m)/M^4,       A_3' = -3 kappa c/M^4,           A_4' = -kappa/M^4, A_5' = 0.

b = 3 reproduces (6) of the finite-moment note (a = -kappa, b = -kappa w)
and, for m = 2, the H_0 row of the audited (2,n) proof.

**Theorem B (rows).** Let F be in Tschirnhausen form, G in C(w)[s] of
degree n, K as in (2), and assume H3. Put P_k = [F^{k/m}]_+ (polynomial part
in s), T_k = F^{k/m} - P_k. Then J_{s,w}(F,G) = K is equivalent to the
following system of max(m-1, b-1) scalar equations over C(w).

Regime b <= m (then m >= 3). G = sum_{k=0}^n c_k P_k with constants c_k
(the rows s^i, i >= m-1, of J(F,G) are homogeneous because deg_s K = b-2
<= m-2; the descent of (a) below, run down to k = 0, is the high-row lemma
of `s-coordinate-reduction.md` section 2 for general b), and the m-1
residual rows are I_j' = A_j' for j = 1..m-1 with the sources (4) (the
moment equivalence (c) below, valid because deg_s(J(F,G) - K) <= m-2).
Row by row: I_j' = 0 for b <= j <= m-1 (m-b rows,
I_j constant), I_{b-1}' = -kappa/M^{b-1}, I_{b-2}' = -kappa (b-2) c/M^{b-1},
and I_j' for j <= b-3 as in (4). Here I_j = -m t_{m-j} + poly(D_i, t_1..t_{m-j-1})
(finite-moment (5)), so these are m-1 first-order equations for the tail
coefficients t_1..t_{m-1}, polynomials in the D_i and the c_k. At b = 3 this
is exactly the system of `s-coordinate-reduction.md` section 2.

Regime b > m. (a) For k >= b-m the row s^{k+m-1} of J(F,G) has s-degree
> b-2 and equals m g_k' + (terms in g_l, g_l', l >= k+2) (direct expansion,
checker P6): descending from k = n (n+m-1 > b-2 by H3) and subtracting
c_k P_k, whose bracket J(F,P_k) = -J(F,T_k) has s-degree <= m-2, gives

    G = sum_{k=b-m}^{n} c_k P_k + G_low,  c_k constants,  deg_s G_low <= b-m-1.

(b) The b-m rows s^i, m-1 <= i <= b-2, of J(F,G) = K are the rows of
J(F, G_low) = K + sum c_k J(F,T_k) at those indices, and J(F,T_k) does not
reach them; so they are first-order linear ODEs for the b-m rational
coefficients g_0..g_{b-m-1} of G_low, triangular from the top:

    m g_{b-m-1}' = [s^{b-2}] K = -kappa / M^{b-1},                                (5)
    m g_k' + sum_{i<=m-2, l=k+m-i<=b-m-1} ( i D_i g_l' - l D_i' g_l ) = [s^{k+m-1}] K,  0 <= k < b-m-1.

(c) After (b), deg_s(J(F,G) - K) <= m-2 and the remaining m-1 rows are
I_j' = A_j' (j = 1..m-1), all inhomogeneous now (j <= m-1 <= b-2), with
I_j = -m t_{m-j} + poly + sum_{k<=b-m-1} g_k Lambda_{jk}(D), Lambda_{jk} =
Res_s(s^k F_s F^{-j/m}) polynomial in the D_i. Total (b-m) + (m-1) = b-1.
*Proof of (a)-(c).* (a) and (b): the coefficient of s^{k+m-1} in
F_s G_w - F_w G_s with F_s = m s^{m-1} + sum i D_i s^{i-1}, F_w = sum D_i' s^i
is m g_k' + sum_i ( i D_i g'_{k+m-i} - (k+m-i) D_i' g_{k+m-i} ), and
k+m-i >= k+2. (c): the pairing Q -> (Res_s F^{-j/m} Q)_{j=1..m-1} on
polynomials of s-degree <= m-2 is unit triangular (F^{-j/m} = s^{-j}(1 + O(s^{-2}))),
as in the finite-moment note, for every m >= 2. QED.

At (m,b) = (2,3), (5) is 2 g_0' = -kappa/M^2, the H_0 row of the audited
(2,n) proof; the generalized "m = 2 exception" is the b-m rows (5). The
reviewer's remark "if b > m this row is above the residual boundary" is
answered by (5): the same rational-primitive statement for 1/M^{b-1} holds
there, now for a coefficient of G rather than for a tail moment; and (3)
gives it in both regimes at once, without using the normal form.

## 5. The residue step for every b (item (iii))

**Theorem C (single root).** Let M in C[w] be nonconstant with distinct
roots alpha_1..alpha_D of multiplicities e_1..e_D, and let q >= 1 be an
integer. If 1/M^q has a rational primitive, then D = 1.

*Proof.* Let S be a rational primitive. The case q deg M = 1 (q = 1, M
linear) is settled separately (repair from the review): 1/M has a simple
pole with nonzero residue, so it has no rational primitive at all and the
statement is vacuous there; assume q deg M >= 2 from now on. Then S' = 1/M^q
= O(w^{-2}) at infinity, S is finite at infinity; subtract that value, so
S -> 0 and
S = lc(M)^{-q} w^{1-q deg M}/(1 - q deg M) + O(w^{-q deg M}). At alpha_i the
function 1/M^q has a pole of order q e_i with zero residue (S is rational).
If q e_i = 1 the residue is the leading Laurent coefficient, nonzero; so
q e_i >= 2, and the antiderivative of a pole of order k >= 2 without residue
has a pole of order exactly k-1: S has a pole of order q e_i - 1 at alpha_i.
S has no other poles (S' is holomorphic elsewhere, and a pole of S would be
a pole of S'). Hence W := S M^q is rational without poles, i.e. a
polynomial, of order 1 at every alpha_i, and W ~ w/(1 - q deg M) at
infinity. A polynomial of degree exactly 1 vanishing at D distinct points
forces D <= 1. QED. (q = 2 is the Sonnet theorem, accepted by the review;
checker P4 runs q = b-1 = 3, 4 against sympy.residue for every multi-root
pattern of the quartic and quintic tables and confirms that the residues
cannot vanish simultaneously with distinct roots, and that the single root
gives W = (alpha - w)/(q b - 1).)

**Corollary D (the residue forcing at every b).** Under H1-H3 and
gcd(m,n) = 1, for every b >= 3 and every m >= 2: M = c (w - alpha)^b.
*Proof.* A_{b-1} in C(w) (section 4) and A_{b-1}' = -kappa/M^{b-1}
(Theorem A). kappa != 0, so 1/M^{b-1} has the rational primitive
-A_{b-1}/kappa; Theorem C with q = b-1 >= 2 gives one root. QED.

So the single-root conclusion of the cubic (`finite-moment-coordinates-all-
m.md` section 3, `s-coordinate-reduction.md` section 3) survives at every
b, from the top moment j = b-1 rather than from j = 2: the invariant is
"1/M^{b-1} has a rational primitive". At b = 4 the source is -kappa/M^3
(moment A_3), at b = 5 it is -kappa/M^4 (moment A_4). The moment j = 2,
which the Sonnet note used, has source -2 kappa c/M^3 (b = 4) and
-kappa(3c^2 - 2D_{m-2}/m)/M^4 (b = 5) and is not usable for this step.

**The next moment gives no residue condition.** With M = c (w-alpha)^b,
v = w - alpha: A_{b-2}' = -kappa (b-2) (w/M^{b-2} - T_0/M^{b-1}). The first
term has pole order b(b-2) >= 3 with no residue (exponents 1-b(b-2) and
-b(b-2) are never -1). The second is F_{m-1}/(m c^{m+b-2} v^{b(m+b-2)}) with
deg F_{m-1} <= (b+1)m - (m-1) = bm+1 < b(m+b-2) - 1 for b >= 3, so no v^{-1}
term (checker P9). This is the "deg F_2 <= 8, so no logarithm" of the cubic
(`s-coordinate-reduction.md` section 6), now for every b. The rational
primitives of the lower sources A_j', j <= b-3, and the pole-order
comparison are item (iv).

## 6. a > 1, the multi-root face patterns, and the missing bridge

The GGV tables (`ggv-corner-tables-beyond-table-two.md`) list, next to the
single-root row (b), the patterns (3,1), (2,2), (2,1,1) at b = 4 and (4,1),
(3,2), (3,1,1), (2,2,1), (2,1,1,1) at b = 5. Let gamma be the maximal
multiplicity, root lambda_1 = 1 after scaling, and shear w_old = w + r. Then

    H = r (-w)^gamma prod_{i>=2} ((1 - lambda_i) r - lambda_i w)^{e_i},

not a monomial: deg_r H = A := 1 + b - gamma > 1, and [r^A] H is a constant
times w^gamma (checker P8). The analogue of H2 is deg_r F = A m; Lemma 1 goes
through verbatim with (m, n) replaced by (Am, An) in the row index and gives
F_{Am} = M^m, deg M = gamma (the a-general Lemma 1 of the Sonnet note, with
H3 replaced by A(m+n) >= b); the moments A_j = Res_r(G F_r F^{-j/m}) with
F^{-j/m} = M^{-j} r^{-Aj}(unit)^{-j/m} lie in C(w) and (4) becomes

    A_j' = -kappa M^{-j} sum_{i=Aj-1}^{b-2} binom(b-2,i) w^{b-2-i} u^{(j)}_{i+1-Aj}.

A clean source -kappa/M^j therefore exists iff A j = b-1 for some j, i.e.
A | (b-1), and then Theorem C (q = (b-1)/A >= 1) forces M = c (w-alpha)^gamma.
Table (checker P8): b = 4: (3,1) has A = 2, no clean source; (2,2), (2,1,1)
have A = 3, q = 1. b = 5: (4,1) has A = 2, q = 2; (3,2), (3,1,1) have
A = 3, no clean source; (2,2,1), (2,1,1,1) have A = 4, q = 1. Where no clean
source exists, the largest moment with a nonempty source, j = floor((b-1)/A)
(corrected from ceil at integration, from the review: for b = 4, A = 2 or
b = 5, A = 3 the ceiling index has A j > b-1 and an empty sum), has the source
-kappa M^{-j} (binom(b-2,Aj-1) w^{b-1-Aj} + ... u_1 ...) with
u_1 = -j F_{Am-1}/(m M^m), an integrability condition entangled with the
sub-leading coefficient of F; that is the replacement invariant, and no
root pattern of M is forced by it here. All of this is conditional on a
collapse hypothesis deg_r F = Am that the repository has never formulated
for A > 1; it is recorded as the shape of the problem, not as a result. A
corner with a = r_0 > 1 and a single root (A_0' = (r_0, s_0), r_0 > 1) has
the same shape with A = r_0; none occurs in the audited alpha = 1 tables,
and whether GGV's corner conditions force r_0 = 1 is not decided here.

The bridge. The roots of M are roots of the r^m-coefficient of F in the
shifted chart, fixed by the sub-leading part of F (in the audited m = 2
case alpha is the free shift parameter); the roots lambda_i of the tables
are source-face roots. They are different covers (AGENTS.md: keep them
distinct) and nothing relates alpha to lambda. The only bridge is that the
hypothesis "shifted top form r w^b" of Theorem R5(corner) is equivalent to
the row (b) of each table; Corollary D is a statement about M alone and
does not reproduce, exclude, or select any row of the tables. The Sonnet
note's sentence that the residue step "reproduces exactly the row (4)/(5)"
is withdrawn.

## 7. Theorem R5(corner) and what remains per corner (item (iv))

**Theorem R5(corner), conditional.** Let a GGV starting corner with alpha = 1
have chart exponent b >= 3, corner A_0' = (1,0), face pattern (b), and let
F, G be the literal transforms of a Keller pair with degrees (b+1)m, (b+1)n,
gcd(m,n) = 1, n > m >= 2. Assume H1 (F, G in C[r,w]), H2 (deg_r F = m in the
shifted chart) and H3 (b <= m+n). Then:
(i) F_m = M^m, G_n = c M^n, deg M = b, deg_r G = n (Lemma 1); s = Mr + T_0
    gives F = s^m + sum_{i<=m-2} D_i s^i, G in C(w)[s], and
    J_{s,w}(F,G) = -kappa (s + Mw - T_0)^{b-2}/M^{b-1} of s-degree b-2 (section 3);
(ii) the Jacobian identity is equivalent to the system of Theorem B:
    m-1 tail-moment rows for b <= m; b-m coefficient ODEs (5) plus m-1
    moment rows for b > m; sources given by (4);
(iii) M = c (w - alpha)^b (Corollary D), for every b and m, and the moment
    A_{b-2} has a rational primitive automatically at that root.
No solution set is computed; kappa != 0 is not excluded.

Remaining per corner, not attempted here:
1. H2 for the corner (the face-absorption induction of H2(i); the cuts and
   the Lemma-T weights depend on the polygon of the corner).
2. H1, i.e. T3/H4 for the corner.
3. The cascade: with v = w - alpha the rows of Theorem B are Laurent
   identities in v; the pole-order comparison of `s-coordinate-reduction.md`
   sections 4, 6 and the T9 cascade must be redone with the sources (4)
   (poles of order b(b-1) at v = 0 in the top source instead of 6) and, for
   b > m, with the b-m extra rational unknowns g_k of (5).
4. The lower moments j <= b-3, whose sources contain D_{m-2}, D_{m-3}, ...
   (b = 5 already has A_1' with D_{m-3}): their integrability is a
   condition on the D_i, not on M alone.
5. The multi-root rows of the tables and any corner with r_0 > 1: section 6.

## First gap

For the terminal emptiness claim: item (iv).1 (r-collapse for the corner)
and (iv).3 (the cascade with the sources (4)), in that order; (i)-(iii) are
complete under H1-H3. Within (i)-(iii) no unsupported inference remains
that I can name; the a > 1 material of section 6 is descriptive and carries
no claim beyond the displayed formulas.

## Controls

Abhyankar weight-(1,0): C = x^2 y (y+1)^3, D = x y (y+1), J(C,D) = C
(checker P7). Its top x-row 2 C_2 D_1' - C_2' D_1 equals C_2 = y(y+1)^3,
nonzero: the row is inhomogeneous because the Jacobian J = C has x-degree
2 = m+n-1 (m = 2, n = 1), exactly the failure of H3 in Lemma 1. Lemma 1
draws the perfect-power conclusion only from a homogeneous top row, which
exists because the target (1) has r-degree b-2 < m+n-1 (H3), with the top
forms fixing deg F_m and gcd(m,n) = 1 giving m | mu. Corollary D uses
F_m = M^m (an m-th power, so A_{b-1} is rational) and the exact target (1)
(the coefficient 1 of r^{b-2} makes the j = b-1 source -kappa/M^{b-1}, and
the r-degree exactly b-2 makes every j >= b source vanish). The control
satisfies none of these and refutes nothing here; y(y+1)^3 is not a square,
as it must not be forced to be.

Completion control f + alpha w (everything but descent): H1 is a hypothesis
of every statement; Lemma 1 uses polynomiality through the total-degree
bounds. The moment identity (3) and Theorem C only need F, G in C(w)[r], so
the residue step survives Laurent coefficients in w (the shape needed for
H5), but it is stated here for polynomial F, G only.

Max's finite-row family (violates the leading form): the top forms are
hypotheses; no row is truncated: the moments A_j exist for all j and (4)
says which vanish, and Theorem B counts max(m-1, b-1) rows from the
s-degrees of K and G, not from an assumed bound.

(32,48) near-Keller (J_11 = 486 r^4 != 0) and the extreme-row control (fails
row 2): the target (1) is a hypothesis; the extreme-row control is a
non-solution of a system whose necessary conditions are all that is
claimed here.

Jacobian-zero compositions (kappa = 0): Corollary D uses kappa != 0
explicitly; at kappa = 0 the moment A_{b-1} is constant and nothing is
forced.

Automorphisms P = x + y^k, Q = y: Jacobian 1, no GGV corner; used as the
Keller-shaped control for the chain of Jacobian identities (checker P5:
-w^{b-2} in the chart, -(r+w)^{b-2} after the shear, -(r+w)^{b-2}/M after
s = Mr + T_0, b = 3, 4, 5), where they are Laurent in w and fail H1, as they
must.
