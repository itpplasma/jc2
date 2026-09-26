# Polynomial degree at infinity: Keller thinness, a Zhang-type bound, and why it does not contradict (star)

22 September 2026. Base revision `aeebf746` (origin/main). HEAD at the time of
writing was `7aa88445`; that commit adds only PLAN/graph/strategy text and the
Sonnet review of `../drop-sites-target/` (INDEPENDENT-PASS-WITH-SCOPE). No
consumed proof changed. Author: Opus frontier worker (round 6,
degree-realizability). No independent review. JC2 remains **OPEN**.
Check script: `check_degree_realizability.py`. Expected last line: `ALL OK`.

## Slack test (playbook T1-T5), answered before the work

- **T1 Equivalence.** The producer is "an inequality from polynomial degrees
  that contradicts (star)/(RH-star)". An inequality is not the target restated.
  The bound proved here (Theorem 2) is a refined **Zhang-type** bound on mu.
  Makar-Limanov (arXiv:2106.06869, p. 10) quotes Y. Zhang's 1991 thesis as giving
  mu < m+n for the leading vertex (m,n) of N(f). I read that quotation only
  (secondary); Zhang's thesis is unread. So the bound is not new in kind. The
  refinement terms n and sum alpha_i zeta_i are, as far as I checked, not in the
  sources in `docs/literature.md`. Novelty is NOT claimed.
- **T2 Hypothesis audit.** The argument uses four inputs:
  (a) dx^dy = F^*(du^dv), i.e. constant Jacobian on C^2 with P^2 at infinity;
  (b) P and Q are polynomials, so their y-Taylor expansion stops at y^D with a
      nonzero constant coefficient;
  (c) the standard curvette chart of a divisorial valuation at infinity;
  (d) (star) and (RH) from the reviewed files.
  Briancon lacks (a) (no mate). The punctured-plane controls lack (a) at
  infinity (relative Jacobian m z^(m-1)), and they **violate** Theorem 2's
  conclusion for m >= 3 (script part B). The C3 control is 3-dimensional, and
  (c) plus the curve-fibre step are 2-dimensional. Orevkov's 1990 at-infinity
  example lacks (b), since its germ at L is not the standard line germ. See
  Section 8.
- **T3 Failure object.** The object a contradiction must exclude is a data
  tuple satisfying all the identities and inequalities. Such a tuple exists
  (script part C, Section 7). So these inequalities do **not** exclude it; a
  further input is needed.
- **T4 Growth.** No certificate grows. All bounds are linear in the degree D.
- **T5 Exactness.** Section 5.1 shows that the Bezout-type identities (Id1),
  (Id2), the polar count and (RH) are exact identities with no slack. The only
  non-identity content is theta_E <= 0 (Lemma 2) together with the thinness
  identities (Theorem 1).

## Evidence status

- Lemma 1 (curvette chart and thinness): AUTHOR-PROOF. It is the standard
  Favre-Jonsson computation of the thinness of a quasimonomial valuation,
  re-derived here and not quote-checked.
- Theorem 1 (Keller thinness at infinity): AUTHOR-PROOF. Its horizontal case is
  EXACT-COMPUTATION-SCOPED on four Keller automorphisms (script part A; the
  Puiseux side uses no Jacobian). The missing-curve case cannot be tested in the
  plane.
- Lemma 2 (polynomial boundedness forces theta <= 0, with the degree bound):
  AUTHOR-PROOF. It uses no mate and no Jacobian.
- Theorem 2 (G) and Corollaries 2.1-2.4: AUTHOR-PROOF. They use Theorem 1,
  Lemma 2, the reviewed (star)/(RH) (`../drop-sites-target/`, PASS-WITH-SCOPE),
  `CHAU07-LINECOMP` and `CHAU04-T1` (both QUOTED-CHECKED), and `JEL93-T15`
  (QUOTED-CHECKED) for the comparison.
- Section 7 (no contradiction): the data tuple is EXACT arithmetic (script
  part C, and checked by hand). It is **not** a realization; it only shows that
  the proved constraints are compatible.
- "mu >= 6 is known": SECONDARY, quoted by Makar-Limanov p. 10 citing
  Domrina, Domrina-Orevkov, Orevkov, Sigray and Zoladek. It is used only as a
  constraint in part C.

## 0. Summary

Setting: F=(u,v) Keller, Jac = 1, noninvertible. X, Z_i, m_i, phi_i=(U_i,V_i),
K_i, zeta_i, T_i, Sigma_0, mu_x^gen and g, n, s are as in
`../drop-sites-target/proof.md`. Source coordinates are generic linear
coordinates. Y is a resolution at infinity on which F extends to Y -> P^1 x P^1.
Every divisor E at infinity that is **dicritical** for u (u|E finite and
nonconstant) is one of two kinds. It is **missing** if v is finite on E; then
E = E_i is the divisor of some Z_i. It is **horizontal** if v = oo on E, with
pole order beta_E >= 1. Write alpha_E = -ord_E(generic linear form) >= 1, and
theta_E for the Puiseux exponent of its generic curvettes, y = phi(x) + xi x^theta.

1. **Thinness identities (Theorem 1).** On a horizontal divisor,
   beta_E = alpha_E (1 + theta_E). On a missing curve, m_i = -alpha_i (1 + theta_i),
   so theta_i < -1.
2. **Polynomiality (Lemma 2).** If a polynomial h of degree D_h is bounded on
   E, then theta_E <= 0. If moreover h|E has degree J in the chart coordinate,
   then J (1 - theta_E) <= D_h. If theta_E = 0, then J = D_h.
3. **Theorem 2 (G).** In every linear target direction, with D = deg u_l,

        mu + n + sum_i alpha_i zeta_i <= D.                               (G)

4. **Corollaries.** (G1) deg S_F <= D - mu - n; with Chau's normalization,
   deg S_F <= (b/a)(a - mu - n_P). Both sharpen Jelonek's (ab - mu)/min(a,b).
   (G2) 2g - 2 >= sum_i (m_i - 1 + alpha_i) zeta_i - D, a genus LOWER bound.
   (G3) sum m_i + sum (m_i-1) K_i - sum mu^gen <= D - 1 - n - sum alpha_i zeta_i.
   (Z) Per missing curve, zeta_i (2 alpha_i + m_i) <= n_i D with n_i <= alpha_i.
   With Chau, p_i (2 alpha_i + m_i) <= n_i K.
5. **Verdict.** None of these contradicts (star)/(RH-star). The degree
   information yields UPPER bounds on mu and m_i and a LOWER bound on g, while
   (star) gives only mu >= 1 + sum m_i. An explicit tuple with (a,b) = (72,108),
   mu = 6 and g = 2 satisfies everything (Section 7). The regime "mu small
   relative to the degrees" is exactly where (G) is slack. (G3) excludes only
   the opposite regime, with large ramification or large K_i. The first gap is
   a LOWER bound on sum m_i zeta_i or on the alpha_i in terms of D; see
   Section 9.

## 1. Setting and notation

Fix generic linear source coordinates (x,y) and a target direction l with mate
v_l; write u = u_l and D = deg u. Genericity of (x,y) means three things:
deg_y h = deg h for h = u, v, P, Q; no centre of one of the finitely many
relevant divisors is the point [0:1:0]; and x is a generic linear form. Let
Y -> P^2 be a resolution, by blow-ups at infinity only, on which
F: Y -> P^1_u x P^1_v is a morphism.

For a divisor E over a point p of the line at infinity L_oo, the generic
curvettes of E have Puiseux form

    y = phi(x) + xi x^theta,  x -> oo,                                   (1.1)

where phi is a finite sum of terms c_k x^(beta_k) with 1 >= beta_0 > beta_1 > ... > theta.
The coefficient xi runs over C and parametrizes E minus one point. Let n_E be
the common denominator of the exponents of phi, and let N be the common
denominator of those exponents together with theta. The chart
(tau, xi) -> (x,y), with x = tau^(-N), maps {tau=0} onto E minus one point,
q_E-to-1. Here q_E is the order of the rotation xi -> zeta^(N theta) xi induced
by the deck group tau -> zeta tau, zeta^(N/n_E) = 1, which fixes phi. The
coordinate on E is s = xi^(q_E), ord_tau restricted to C(x,y) equals
r ord_E with r = N/(n_E q_E), and alpha_E := -ord_E(x) = n_E q_E. Put
v_E = ord_E/alpha_E, so that v_E(x) = -1. Since v_E(generic linear) = -1, we have
theta_E <= 1, with equality only for L_oo itself.

**Log discrepancy.** Put A(E) := 1 + ord_E(dx^dy) and A(v_E) := A(E)/alpha_E.
With this convention A(L_oo) = -2, since dx^dy has a pole of order 3 along L_oo.

Dicritical kinds (Section 0): missing E_i, with u|E_i = u o phi_i of degree
zeta_i; and horizontal E, with u|E of degree delta_E and v = oo along E with
order beta_E. Since F: Y -> P^1 x P^1 is a morphism, no other dicritical of u
exists: a dicritical on which v is finite maps onto a curve of C^2, so its
centre on X lies in Z. By `CHAU07-LINECOMP` no pi(Z_i) is a line, so every
E_i is u-dicritical in every direction l.

## 2. Lemma 1 (chart thinness)

**Lemma 1.** For every divisor E at infinity, A(v_E) = -1 - theta_E.

*Proof.* In the chart, x = tau^(-N) and y = phi(tau^(-N)) + xi tau^(-N theta), so

    dx ^ dy = (-N tau^(-N-1)) (tau^(-N theta)) dtau ^ dxi,

and ord_tau of the chart Jacobian is -N - 1 - N theta. The chart is a cyclic cover
of order r branched along E, followed by a map that is etale at the generic
point of {tau=0}. So ord_tau(pi^* omega) = r ord_E(omega) + (r - 1) for every
2-form omega. Hence 1 + ord_tau(dx^dy) = r A(E), that is,
r A(E) = -N(1 + theta). Divide by r alpha_E = N. QED.

Controls: for L_oo (theta = 1) this gives -2. For the first blow-up at a point
of L_oo (parallel lines, theta = 0, alpha = 1) it gives -1 = -3 + 1 + 1. Both
are correct.

## 3. Theorem 1 (Keller thinness at infinity)

**Theorem 1.** Let (u,v) be a Keller pair.
(i) If E is horizontal, then beta_E = alpha_E (1 + theta_E). In particular
    theta_E > -1.
(ii) If E = E_i is missing, then m_i = -alpha_i (1 + theta_i). In particular
    theta_i < -1, and alpha_i theta_i is an integer.

*Proof.* dx^dy = F^*(du^dv), because Jac = 1.
(i) At a generic point of E, take target coordinates (u, w = 1/v). Then
du^dv = -w^(-2) du^dw. F^*w vanishes to order beta_E along E, and u|E has
nonzero derivative there, so F^*(du^dw) vanishes to order beta_E - 1. Hence
ord_E(dx^dy) = beta_E - 1 - 2 beta_E, so A(E) = -beta_E, and Lemma 1 gives the
claim.
(ii) Along Z_i, F^*(du^dv) vanishes to order m_i - 1 (reviewed Theorem A:
div(dx^dy) = sum (m_i - 1) Z_i on X). So A(E_i) = m_i, and Lemma 1 applies. QED.

Oracle (script part A): for four Keller automorphisms of degrees 4, 6, 6 and 8,
the P-fibre {P=c} is parametrized exactly by F^{-1}(c,t). It has one place at
infinity, with Q = t, so beta = 1, and alpha = rho = deg P. The exponent at
which c first enters the Puiseux expansion of Y in X was computed by series
reversion, without any Jacobian. In every case theta = 1/rho - 1, which is
exactly beta = alpha(1 + theta).

## 4. Lemma 2 (polynomiality forces theta <= 0)

**Lemma 2.** Let h be a polynomial of degree D_h, in generic coordinates, and
let E be a divisor at infinity on which h is finite at generic points. Then:
(i) theta_E <= 0;
(ii) if h|E is nonconstant, of degree J in xi (so J = q_E deg(h|E) with
     respect to s), then J (1 - theta_E) <= D_h;
(iii) if theta_E = 0, then J = D_h.

*Proof.* Substitute (1.1) and expand in xi:
h(x, phi + xi x^theta) = sum_{j=0}^{D_h} c_j(x) xi^j, where
c_j = (1/j!) (d_y^j h)(x, phi(x)) x^(j theta). The function h is bounded as
tau -> 0 for generic xi. Taking D_h + 1 distinct generic values of xi and
inverting the Vandermonde matrix shows that every c_j is bounded; so h is
finite on all of E minus one point, and h|E = sum_j c_j(oo) xi^j.
(i) The coefficient c_{D_h} is (d_y^{D_h} h / D_h!) x^(D_h theta), and
d_y^{D_h} h is a nonzero constant. So theta <= 0.
(ii) The limit c_J(oo) is nonzero. Since phi(x) = O(x), the polynomial
d_y^J h, of degree <= D_h - J, satisfies |d_y^J h(x, phi(x))| <= C |x|^(D_h - J).
Therefore -J theta <= D_h - J.
(iii) If theta = 0, then c_{D_h}(oo) is a nonzero constant, so J = D_h. QED.

Lemma 2 uses no mate and no Jacobian. It holds for every polynomial, Briancon's
included. Its content is the termination of the y-Taylor expansion, i.e.
polynomiality. It fails for a meromorphic function on a non-standard germ at
infinity (Section 8).

## 5. Theorem 2: the bound (G) and its corollaries

**Theorem 2.** Let (u,v) be a noninvertible Keller pair, l any linear target
direction, D = deg u_l, and let n be the number of places of the generic
u_l-fibre at which v_l = oo (the n of (RH)). Then

    mu + n + sum_i alpha_i zeta_i(l) <= D.                               (G)

*Proof.* The generic fibre of u: Y -> P^1 meets the boundary only on
dicriticals. It meets each dicritical E transversally at delta_E generic points,
and each such point is one place, with generic-linear pole order alpha_E. The
affine fibre has degree D, and v has degree mu on it; its poles are exactly the
horizontal places. Hence

    D  = sum_{E hor} delta_E alpha_E + sum_i zeta_i alpha_i,             (Id1)
    mu = sum_{E hor} delta_E beta_E.                                     (Id2)

For each horizontal E, u is bounded on E. By Lemma 2(i), theta_E <= 0, and by
Theorem 1(i), beta_E <= alpha_E. Suppose theta_E = 0. Then Lemma 2(iii) gives
q_E delta_E = D, so delta_E alpha_E = n_E D >= D. By (Id1) this forces
sum zeta_i alpha_i = 0, i.e. Z is empty, and then F is proper, hence invertible;
this is a contradiction. So theta_E < 0, and since beta_E is an integer,
beta_E <= alpha_E - 1. Summing with (Id2) and (Id1) gives
mu <= D - sum zeta_i alpha_i - sum delta_E, and sum delta_E = n. QED.

For an automorphism, (G) holds without the n term (theta = 0 is allowed; for
example, the lines x = c have theta = 0). Script part A confirms theta <= 0.

**Corollary 2.1 (non-properness degree).** deg S_F <= max(a,b) - mu - n, using a
generic l, for which D = max(a,b).
In Chau's normalization (deg P = Kd < deg Q = Ke, `CHAU04-T1`) the u = P
version gives deg S_F <= (b/a)(a - mu - n_P).
*Proof.* Each component C of S_F is the image of some phi_i. For generic l,
deg C divides zeta_i and so is at most alpha_i zeta_i. Sum over C, choosing one
i for each C, and apply (G). For the second form, deg C = p'_C e and
sum p_i alpha_i <= (a - mu - n_P)/d. Jelonek's `JEL93-T15` bound is
(ab - mu)/min(a,b) = max(a,b) - mu/min(a,b), which is weaker, since n >= 1.

**Corollary 2.2 (genus lower bound).** In any direction,
2g - 2 >= sum_i (m_i - 1 + alpha_i) zeta_i - D.
*Proof.* Substitute mu + n = sum (m_i - 1) zeta_i - (2g - 2), which is (RH), into (G).

**Corollary 2.3 ((G) against (star)).**
sum_i m_i + sum_i (m_i - 1) K_i - sum_{Sigma_0} mu_x^gen <= D - 1 - n - sum_i alpha_i zeta_i.
*Proof.* (star) and (G).

**Corollary 2.4 (per missing curve).** zeta_i (2 alpha_i + m_i) <= n_i D, where
n_i <= alpha_i. In particular m_i <= alpha_i (D/zeta_i - 2), and D > 2 zeta_i.
With Chau: p_i (2 alpha_i + m_i) <= n_i K.
*Proof.* Lemma 2(ii) with h = u gives q_i zeta_i (1 - theta_i) <= D. By
Theorem 1(ii), 1 - theta_i = 2 + m_i/alpha_i. Finally use alpha_i = n_i q_i.

### 5.1 Exactness check (T5): what is an identity and what is not

(Id1), (Id2), Bezout for {u=c} n {v=w}, the polar count
#{u=c, u_y=0} = D + sum_i m_i zeta_i - mu and (RH) are all identities; each can
be derived from the others. Two ingredients have to be added to them. The
first is the per-place relation e_gamma = rho_gamma + ord_gamma(u_y) at a
horizontal place, which is the Gelfand-Leray form of Jac = 1, i.e. Theorem 1(i).
The second is the per-place bound ord_gamma(u_y) = alpha_E theta_E < 0, which
is polynomiality, i.e. Lemma 2. Summed over places, the first ingredient again
gives an identity. Only the sign in the second one is an inequality. **All
non-identity content of this note is "theta_E < 0 on horizontal divisors" and
"J(1 - theta_E) <= deg" on each dicritical.**

## 6. Relation to known results

- `JEL93-T15` (QUOTED-CHECKED): Corollary 2.1 is strictly sharper for Keller
  pairs.
- Chau `CHAU04-C1`: the weighted leading form (A^e u^e - B^d v^d)^M of the
  resultant leading coefficient R_0. Weighted homogeneity of
  Res_y(P - u, Q - v) makes the weight-ab part x-free. This gives only
  mu < K d e (K - M), which is weaker than (G).
- Zhang 1991 via Makar-Limanov 2021, p. 10 (SECONDARY): mu < m + n, where x^m y^n
  is the leading vertex of N(f) in the trapezoid normal form. Makar-Limanov's
  own bound mu < (n - m) n b_0/(n(a_0 + b_0) - a_0) is sharper (formula read on
  p. 10; its hypotheses were not audited). (G) is of the same kind. Its extra
  content is the terms n + sum alpha_i zeta_i, which tie mu to the missing curves.
- Orevkov's Corollary 4.3 (`../global-inequality/`, QUOTED-CHECKED there) is
  mu >= 1 + sum m_i, the lower side used in Section 7.

## 7. Does anything here contradict (star)/(RH-star)? No.

**Regimes.** (star) gives the only LOWER bound on mu: mu >= 1 + sum m_i
(equality iff K_i = 0 and Sigma_0 is empty, up to the mu^gen <= kappa(m-1)
slack). Every degree-derived bound in this note is an UPPER bound on mu, on
m_i (Corollary 2.4) or on sum alpha_i zeta_i, or a LOWER bound on g
(Corollary 2.2). So:

- **mu small relative to the degrees:** (G) is slack there, and there is no
  contradiction. This is the regime a counterexample would occupy
  (the literature gives mu >= 6 against degrees >= (72,108)).
- **Large ramification or large K_i:** Corollary 2.3 excludes, for example, a
  single missing curve in the u = P coordinate (D = a, zeta_1 = deg U_1) with
  maximal K_1 = deg U_1 - 1, empty Sigma_0, q_1 = 1 and m_1 at the
  Corollary 2.4 cap alpha_1 (a/zeta_1 - 2). This is excluded as soon as
  alpha_1 >= 3: the exclusion needs (alpha_1 - 1) a > (alpha_1 + 1) zeta_1 - 2 - n_P,
  and a > 2 zeta_1. Corollary 2.4 alone allows this
  corner; (G) excludes it. This is the only genuine new exclusion.

**Explicit compatible tuple (script part C, checked by hand).** Take
(a,b) = (72,108), so K = 36, d = 2, e = 3, and one missing curve with m = 2,
alpha = n = q = 1 and theta = -3; this is the thinness identity. Take p = 3, so
deg U = 6 and deg V = 9, with K_1 = 3 and Sigma_0 empty. Then (star) gives
mu = 1 + 2 + 3 = 6.
- P-side: two horizontal divisors with (alpha, beta, delta) = (33, 3, 1). Then
  (Id1) 66 + 6 = 72 and (Id2) 3 + 3 = 6. (RH) gives 2g_P - 2 = 6 - 6 - 2, so
  g_P = 0. (G) holds: 6 + 2 + 6 <= 72.
- Q-side, which is the generic direction: one horizontal divisor with
  (99, 6, 1). Then (Id1) 99 + 9 = 108 and (Id2) 6. (RH) gives
  2g - 2 = 9 - 6 - 1, so g = 2 and n = 1. (G) holds: 6 + 1 + 9 <= 108.
- (RH-star): 2g - 1 + n + s = 5 = (m-1) T with T = 9 - 1 - 3.
- Corollary 2.4: 6 * 4 <= 72 and 9 * 4 <= 108.
- Horizontal degree bounds: (2 - 3/33) <= 72 and (2 - 6/99) <= 108.
- Jelonek: 9 <= (7776 - 6)/72.
- g = 2 and total drop >= g + 1, since the 5 tangency sites drop 1 each.

Every inequality in this note and every reviewed identity holds. The tuple is
not claimed to be realizable. It shows that realizability must be refuted by
information that these numbers do not encode.

## 8. Controls: where each step fails

- **Briancon** (degree 10 submersion, genus 1 -> 0, no mate). Lemma 2 holds, as
  it does for every polynomial. Theorem 1, and hence (G), have no content,
  because there is no v. Any use of (G) fails at "beta_E = alpha_E(1+theta_E)".
- **Punctured-plane controls** (S' = C^* x C inside C^2(z,w),
  u = z^m + w^2 + w^3, v = w). The form is m z^(m-1) dz^dw, not dz^dw, so
  Theorem 1(i) acquires the correction -ord(z^(m-1)). The generic fibre has
  gcd(m,3) places at infinity, and there mu + n <= D fails for m = 3..6
  (script part B, Newton polygon z^m + w^3). The missing curve z = 0 lies at
  finite distance (alpha = 0), so Theorem 1(ii) has no analogue. (G) is
  therefore information that these controls lack. The contradiction still has
  to come from somewhere else, because Section 7 shows the plane numbers are
  compatible.
- **C3 control** (`docs/control-normalization.md`: degrees (7,6,4), generic
  field degree 3, Jacobian -2, confirmed here by sympy). Lemma 1 (curvette chart
  on a surface), Lemma 2 (one-variable Taylor termination along a curve family)
  and (Id2) (poles of a function on a curve fibre) are 2-dimensional steps.
  Numerically, the naive analogue mu + 1 <= min deg (3 + 1 <= 4) holds anyway,
  so degree bounds of this type cannot separate C3.
- **Orevkov 1990** (`literature/orevkov-1990-example-ramanujam.pdf`, pp. 82-83,
  read here). The example is locally one-to-one, not injective, on X - L with
  L^2 = +1. If the germ (U, L) were biholomorphic to a line germ in P^2, then
  f_1 and f_2 would extend by Hartogs to polynomials and give a Keller
  counterexample. So the germ is non-standard, (x,y) do not exist, and Lemma 2's
  termination has no analogue. It is **UNTESTED** whether Orevkov's
  combinatorial data at infinity (dual graph, alpha_E, beta_E) violate the
  combinatorial form "beta_E <= alpha_E - 1 on horizontal divisors" of (G).
  See Section 9, checkpoint 1.

## 9. First gap and next checkpoints

**First gap.** A contradiction needs a LOWER bound, in terms of D and not
supplied by (star), on sum_i m_i zeta_i, on sum alpha_i zeta_i or on the K_i,
or else a combinatorial obstruction to the P- and Q-horizontal data of
Section 7. Polynomial degrees used through dicritical valuations (Lemma 2,
Theorem 1) supply only the upper bounds above.

1. **Orevkov combinatorial test (cheap, decisive for the value of Lemma 2).**
   Extract alpha_E and beta_E for the horizontal divisors, and alpha, theta and
   m for the missing divisor, from Orevkov 1990, Fig. 2 and Sections 1.3-1.5
   (mu = 36; the variant with mu = 9 and degrees (48,64) is in DO98 p. 848).
   Then test beta_E <= alpha_E - 1 and Corollary 2.4. If they are violated,
   polynomiality (Lemma 2) is a discriminating input that data at infinity
   lack, and should be combined with (star). If they hold, (G) is combinatorial
   and cannot close anything by itself. Owner: Sonnet extraction plus an
   independent recount.
2. **Newton-polygon link.** Express (alpha_i, theta_i, q_i) of a missing divisor
   through the dicritical edge of N(P) at its centre (the `CHAU07` dictionary,
   Lang similarity, the Makar-Limanov trapezoid). Test whether the GGHV-surviving
   shape (72,108) forces m_i = -alpha_i (1 + theta_i) >= 3 or alpha_i >= 2. A
   lower bound on m_i zeta_i of order D would make Corollary 2.3 bite.
   Consumer: Corollary 2.3. Owner: Opus.

## 10. Reproduction

    cd research/coord-20260922/degree-realizability && python3 check_degree_realizability.py

Needs Python 3 and sympy. Runs in about 7 s; the last line is `ALL OK`. Part A
covers Keller automorphisms of degrees 4, 6, 6 and 8, using exact series
reversion. Part B covers the punctured-plane controls for m = 2..6. Part C is
the compatible tuple. No plane noninvertible Keller pair is available, so the
missing-curve statements are not machine-tested.

No PLAN, graph, ledger or frozen-check file was edited. Nothing was committed.
JC2 remains OPEN.
