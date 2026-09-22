# Genus-drop sites in the target plane: exact criterion, local formulas, and why tangency sites cannot be excluded

22 September 2026. Base revision `40603d4d` (origin/main). Author: Opus
frontier worker (round-5 task 1). No independent review.
Check script: `check_drop_sites.py` (this directory). Expected last line: `ALL OK`.

Evidence status by item:

- Theorem 1 (exact special-line criterion): AUTHOR-PROOF. It uses the
  reviewed Theorems A, C and D of `../genus-drop-attack/proof.md`
  (INDEPENDENT-PASS-WITH-SCOPE, `review-sonnet/`, `review-theoremA-sonnet/`),
  `CHAU07-LINECOMP` (QUOTED-CHECKED by a parallel reader), Zariski-Nagata
  purity, and Milnor's formula mu = 2 delta - r + 1 for plane curve germs.
  One implication, "X singular at x implies a drop at x" when the embedding
  dimension of X at x is at least 4, is CONDITIONAL on Buchweitz-Greuel
  (Invent. Math. 58 (1980)). That paper was not re-read, and none of the
  consequences below uses this implication.
- Theorem 2 (local drop and lambda formulas): AUTHOR-PROOF, with an
  EXACT-COMPUTATION-SCOPED oracle on 38 local germs (Section 3).
- Theorem 3 (drop sites in a generic direction, and the forcing of
  tangency sites): AUTHOR-PROOF.
- Theorem 4 (the global identities (star) and (RH-star)): AUTHOR-PROOF,
  given (B) and (RH) of the reviewed file. EXACT-COMPUTATION-SCOPED on
  six finite non-plane controls.
- Exclusion of the site types (Section 6): tangency sites are REFUTED as an
  exclusion target. They exist in every generic direction of every
  noninvertible Keller map, so excluding them is equivalent to JC2. JC2
  itself remains OPEN.

## 0. Summary

Setting: F=(u,v) Keller, Jac=1, noninvertible. pi: X -> A^2 is the finite
normalizer, Z = X \ C^2 = Z_1 u ... u Z_s, the Z_i are disjoint unibranch
A^1-curves, m_i is the ramification index, and S_F = pi(Z) (reviewed
Theorem A). Work in any linear target direction l. The lines are
L_c = {u_l = c}, and Chat_c = pi^{-1}(L_c) in X.

1. **Exact criterion (Theorem 1).** The Euler jump of the normalized compact
   fibre at c is 2 sum_x delta(Chat_c, x), summed over x in Z n Chat_c. When
   the fibres are irreducible (Kaliman), this equals 2(g - g_c). Put
   Sigma_0 = {x in Z : X singular at x, or d pi(x) = 0}, a finite set. Then
   delta(Chat_c,x) > 0 exactly when
   (i) x lies in Sigma_0 (a drop in EVERY direction), or
   (ii) m_{i(x)} >= 2, x is not in Sigma_0, and L_c is THE tangent line at
   q = pi(x) of the irreducible germ C_x = pi(Z_{i(x)}, x).
   Nothing happens at infinity for finite c, in any direction.
   Missing curves with m_i = 1 never contribute. A crossing of S_F adds
   nothing by itself; only tangency to one of its branches counts. Rank-one cusps of S_F (Whitney) contribute only in their
   tangent-cone direction. So the naive statement "L_c tangent to S_F or
   through Sing S_F" is necessary but not sufficient.
2. **Local formulas (Theorem 2).** At every x:
   2 delta = r - d + e(m-1), mu_x = (e-1)(m-1) - (d-m) and
   lambda_x = (e-1) + mu_x. Over a smooth branch with contact a,
   2 delta = gcd(m,a) - 1 + (m-1)(a-1). At a simple tangency this gives
   delta = floor(m/2) and lambda = m per ramified sheet, and delta = 0,
   lambda = 1 per unramified missing sheet.
3. **Generic direction (Theorem 3).** Outside finitely many directions, the
   drop sites are exactly:
   (T) simple tangencies with smooth ramified branches. There are
   T_i = zeta_i - 1 - K_i of them on Z_i, where K_i = deg gcd(U_i', V_i') for
   pi o nu_i = (U_i, V_i).
   (S) the fixed lines through pi(Sigma_0).
   Because S_F has no line component (`CHAU07-LINECOMP`), T_i >= 1 for every
   Z_i with m_i >= 2. **Tangency drops are forced.**
4. **Global identities (Theorem 4).**
       mu - 1 = sum_i m_i + sum_i (m_i-1) K_i - sum_{x in Sigma_0} mu_x^gen,     (star)
       2g - 1 + n + s = sum_i (m_i-1) T_i + sum_{x in Sigma_0} mu_x^gen.        (RH-star)
   Here mu_x^gen >= 1 on Sigma_0.
5. **Verdict on the exclusion programme.** Tangency sites cannot be
   excluded by the mate or by any local datum. They are present in the
   punctured-plane controls with a mate, and in every noninvertible Keller
   map. Excluding them is equivalent to W = pi(ramified Z_i) being empty,
   which is JC2 (Jelonek's form). Sigma_0 may be empty; the non-plane
   controls G1 and G3 have Sigma_0 empty. The analysis in the target plane
   leaves exactly two global identities, (star) and (RH-star). The first gap
   is a global inequality that contradicts one of them.

## 1. Setting and notation

S = C[x,y], (u,v) with Jac(u,v)=1, noninvertible, mu = [C(x,y):C(u,v)] >= 3.
The objects X, Z_i, m_i, d_x, e, r follow `../genus-drop-attack/proof.md`,
Section 1. Additional notation:

- A *direction* l is a linear form on the target, and u_l = l(u,v). Every
  linear change keeps Jac constant, X, Z and S_F.
- W = union of pi(Z_i) with m_i >= 2 (the branch curve), contained in S_F.
- For x in Z_i with q = pi(x), C_x = pi(Z_i n V_x) is an irreducible plane
  curve germ at q. The map Z_i n V_x -> C_x has local degree k_x.
- nu_i: A^1 -> Z_i is the normalization (a homeomorphism by Theorem A), and
  phi_i = pi o nu_i = (U_i, V_i) is a polynomial map A^1 -> A^2. At
  x = nu_i(s), kappa_x = ord_s phi_i' = min(ord U_i', ord V_i'), and
  K_i = sum_s kappa = deg gcd(U_i', V_i').
- zeta_i(l) = deg(u_l o phi_i). For generic l, zeta_i = max(deg U_i, deg V_i).
- Sigma_0 = {x in Z : X is singular at x, or X is smooth at x and
  d pi(x) = 0}.

**Lemma 1.1 (the local cover sees one branch).** For x in Z_i, let V_x be
the component of pi^{-1}(B_q) through x, where B_q is a small ball. Then
V_x -> B_q is finite of degree d_x and etale outside the single irreducible
germ C_x. So V_x is the normalization of B_q in the connected covering of
B_q \ C_x defined by the local monodromy.

*Proof.* The components of Z are disjoint (Theorem A3), so V_x n Z equals
Z_i n V_x, a single unibranch germ, and its image is irreducible. pi is
etale on C^2. V_x is normal, so V_x minus a curve is connected. QED.

**Lemma 1.2 (unramified missing curves are invisible).** If m_i = 1, then
d_x = 1 for every x in Z_i. V_x is isomorphic to B_q, and C_x is a smooth
germ.

*Proof.* V_x -> B_q is finite with normal source and regular base. By
Lemma 1.1 and m_i = 1 it is unramified in codimension one, so by
Zariski-Nagata purity it is etale. A connected etale cover of a ball has
degree 1. QED.

**Lemma 1.3 (smooth branches are cyclic).** Suppose m_i >= 2 and C_x is
smooth. Then V_x = {z^{m_i} = h} with h a local equation of C_x, so V_x is
smooth, d_x = m_i, k_x = 1, rank d pi(x) = 1, and x is not in Sigma_0.
Consequently m_i >= 2 and x in Sigma_0 imply that C_x is singular, and in
particular kappa_x >= 1.

*Proof.* pi_1(B_q \ C_x) = Z. A connected cover of degree d is the
normalization of z^d = h, which is smooth, with the preimage of C_x equal
to {z=0}. That preimage is ramified with index d, so it is Z_i n V_x and
d = m_i. If kappa_x = 0, then phi_i is an immersion at s and C_x is
smooth. QED.

**Lemma 1.4 (no events at infinity, in every direction).** For every
direction l, u_l restricted to S_F is proper. Over K x {|v_l| >= R}, pi is an
unramified mu-sheeted covering for each compact K, where v_l is a
complementary linear coordinate. The pole data of v_l on the fibres do
not depend on c.

*Proof.* Every component of S_F is pi(Z_i), the image of the polynomial map
phi_i. It is not a line, because `CHAU07-LINECOMP` excludes components
isomorphic to C. So u_l o phi_i is a nonconstant polynomial. The rest is
Theorem C (route 2) of the reviewed file, applied to the Keller pair
(u_l, v_l). QED.

Control for Lemma 1.4: on S' = C^* x C with pi = (z^m, w), S_F = {u=0} is
a line. For l = u, the whole line L_0 lies in S_F, and properness fails in
that direction. The plane input `CHAU07-LINECOMP` is exactly what excludes
this.

## 2. Theorem 1: the exact special-line criterion

**Theorem 1.** Fix a direction l and c in C. Let Fhat_c be the normalization
of the projective closure of F_c = u_l^{-1}(c), and Fhat_t the same for a
general t.

(1a) chi(Fhat_c) - chi(Fhat_t) = sum_{x in Z, u_l(pi(x)) = c} 2 delta(Chat_c, x).
     When every fibre of u_l is irreducible (a Kaliman direction), the left
     side is 2(g - g_c). All terms vanish except at finitely many x.
(1b) delta(Chat_c, x) = 0 if and only if Chat_c is smooth at x, if and only
     if X is smooth at x and d(u_l o pi)(x) != 0.
(1c) For x in Z_i, delta(Chat_c, x) > 0 holds exactly when either
     - x is in Sigma_0. Then the drop occurs for EVERY direction, on the
       line through q = pi(x). Or
     - m_i >= 2, x is not in Sigma_0, and L_c is the tangent line of the
       irreducible germ C_x at q. For each such x this is one direction.
     If m_i = 1, then delta(Chat_c, x) = 0 always.
(1d) In target language: L_c carries a drop only if it passes through
     pi(Sigma_0), or is tangent at some q to a branch C_x of W with x not
     in Sigma_0. This requires I_q(L_c, W) >= 2. The converse fails in two
     ways. A line through a crossing of W that is transversal to every
     branch carries no drop. A line through a rank-one cusp of W (x not in
     Sigma_0, C_x singular) carries a drop only in the tangent-cone
     direction. No drop comes from infinity (Lemma 1.4).

*Proof.* (1a) The reviewed (D2) argument works verbatim in direction l,
using Lemma 1.4 in place of Theorem C. Without the connectivity step it
gives the Euler form

    chi(Fhat_c) - chi(Fhat_t) = sum_x G_x,   G_x = r_x - chi(M_x),

where M_x = V_x n {u_l = t} is the local Milnor fibre. Connectivity (the
Kaliman case) turns the left side into 2(g - g_c). Now identify G_x with
2 delta. The germ (Chat_c, x) is a Cartier divisor on the normal (hence
Cohen-Macaulay) surface germ (X,x). It is generically reduced: away from x
it is smooth, as in (D1). A Cohen-Macaulay, generically reduced curve is
reduced. So u_l: (X,x) -> (C,c) is a flat smoothing of the reduced curve
germ (Chat_c, x).

Call x *planar for l* if X is smooth at x, or if (X,x) is a hypersurface
germ in (C^3,0) and u_l o pi has nonzero image in m_x/m_x^2. In the
planar case, u_l o pi extends to a coordinate of C^3 (or of C^2). The
fibres then lie in the smooth level sets of that coordinate, so they are
plane curves, and M_x is a smoothing of a plane curve germ.
Every smoothing of a reduced plane curve germ has the Milnor fibre as
its general fibre, because the complement of the discriminant in the
semi-universal base is connected. Milnor's formula then gives
1 - chi(M_x) = mu_x = 2 delta - r + 1, that is, G_x = 2 delta. In the
non-planar case the same identity is the Buchweitz-Greuel theorem
(CONDITIONAL). Every later statement uses only the planar case (X smooth),
or the topological quantities G_x and mu_x := 1 - chi(M_x) themselves.

(1b) A curve germ has delta = 0 exactly when it is smooth. A smooth Cartier
divisor forces the ambient germ to be regular. On regular X, the curve
{u_l o pi = c} is smooth at x exactly when the differential is nonzero.

(1c) If x is in Sigma_0, (1b) fails in every direction. If m_i = 1,
Lemma 1.2 gives d pi(x) invertible, so d(u_l o pi)(x) != 0. Now let
m_i >= 2 with x not in Sigma_0. Then X is smooth at x and d pi(x) has rank
exactly 1. Its rank is at least 1 since x is not in Sigma_0, and at most 1
since the Jacobian vanishes on Z_i. So d(u_l o pi)(x) = 0 exactly when
Im d pi(x) lies in ker(dl), that is, when the lines L_c are parallel to the
line I_x = Im d pi(x).

It remains to show that q + I_x is the tangent line of C_x. We use the
local identity (2b) of Theorem 2 below, which is proved independently:
mu_x(l) = (e_x(l) - 1)(m_i - 1) - (d_x - m_i). Here
e_x(l) = k_x I_q(L_l, C_x) is the local degree of u_l on Z_i at x. For
l != I_x the fibre is smooth, so mu_x(l) = 0 and e_x(l) takes one constant
value. For l = I_x, mu_x(l) >= 1, so I_q(L_l, C_x) is strictly larger. An
irreducible germ has exactly one line with larger intersection
multiplicity than a general line, namely its tangent line. (1d) follows.
Transversal lines through a crossing: each x over q sees only its own
branch (Lemma 1.1), and each branch is met non-tangentially. QED.

*Controls.*
- Rank-one cusp. Whitney map pi = (w, z^3+wz), models B and G1 in the
  script. The line through the cusp of W carries no drop for u = P and
  u = P+2Q (delta = 0, and c = 0 is not a critical value in G1). It
  carries delta = 1 for the tangent-cone direction u = Q (models B and G1').
- Sigma_0 point with X smooth. pi = (z^2+w^3, zw), model C: d pi(0) = 0,
  and delta = 1 in all three tested directions.
- Sigma_0 point with X singular. X = {z^m = y^2 - x^3}, model D, m = 2..5:
  delta > 0 in the generic and tangent directions.
- Mate-free control (Briancon, `../../autonomous-20260922/briancon-volume-low/`).
  It has a genus drop but no pi, W or Sigma_0, so Theorem 1 does not apply.
  Every statement above uses the mate through pi. The Briancon drop shows
  that a drop needs no S_F-mechanism when no mate exists.

## 3. Theorem 2: local drop and lambda formulas

**Theorem 2.** Let x be in Z_i, m = m_i, d = d_x, r = r_x, and
e = e_x(l) = k_x I_q(L_c, C_x), the local degree of u_l on Z_i at x. Put
mu_x(l) := 1 - chi(M_x) and lambda_x := e m - d, the local contribution to
lambda_c = chi(F_c) - chi(F_gen) from (D3).

(2a) G_x = r - d + e(m-1). In the planar case G_x = 2 delta(Chat_c, x).
(2b) mu_x(l) = (e - 1)(m - 1) - (d - m). Equivalently,
     d_x - m = (e_x(l) - 1)(m - 1) - mu_x(l).
(2c) lambda_x = (e - 1) + mu_x(l) = (e - r) + G_x. The first term is the
     number of punctures lost, and G_x is twice the genus drop.
(2d) Cyclic sheet over a smooth branch (Lemma 1.3), with contact
     a = I_q(L_c, C_x). The fibre germ is analytically z^m + y^a, so
     mu = (m-1)(a-1), r = gcd(m,a), 2 delta = gcd(m,a) - 1 + (m-1)(a-1) and
     lambda = m(a-1). For a simple tangency (a = 2):
     delta = floor(m/2) and lambda = m. For an unramified missing sheet
     (m = 1): delta = 0 and lambda = a - 1.
(2e) Cyclic sheet over a singular branch: V_x = {z^m = h} with h the
     equation of C_x, so X is singular at x and x is in Sigma_0. The fibre
     germ is z^m = y^I (times a unit) with I = I_q(L_c, C_x) >= mult_q C_x >= 2.
     Hence 2 delta = gcd(m,I) - 1 + (m-1)(I-1) >= 1 in EVERY direction. In a
     generic direction, a cyclic sheet over a cusp (I = 2) has exactly the
     local invariants of a simple tangency.
(2f) Rank-one x with a singular branch (x not in Sigma_0, kappa_x >= 1, for
     example the Whitney cusp): delta = 0 for every l except the tangent
     line of C_x. For generic l, d_x - m = kappa_x (m - 1), so the excess
     in (B) at x is exactly kappa_x (m-1).

*Proof.* (2a)-(2c) are (D1)-(D3) of the reviewed file together with
chi(M) = 1 - mu. For (2d), choose target coordinates (h, y) with
C_x = {h = 0}, where y restricts to a coordinate on C_x. Then
u_l - c = y^a B(y) + h A(h,y) with B(0) != 0, and A(0,0) != 0 once a >= 2,
since d u_l != 0 and d u_l annihilates the tangent of C_x. On
V_x = {(z,y)}, h = z^m, and the substitutions z' = z A(z^m,y)^{1/m},
y' = y B(y)^{1/a} bring u_l o pi - c to z'^m + y'^a. For a = 1 the germ is
smooth. The invariants of z^m + y^a are classical, and (2a) re-derives
them. For (2e), u_l is a coordinate, so x is planar and the fibre is
{z^m = h restricted to L_c}. For (2f), (1c) gives the first claim; with
mu_x = 0 and e_x = 1 + kappa_x for generic l (the generic order of
(u_l o phi_i)'), the second claim follows from (2b). QED.

*Oracle (EXACT-COMPUTATION-SCOPED; `check_drop_sites.py`, parts A-D).*
Each germ is computed with four independent Singular routines:
d = vdim of the local algebra of pi^*(m_q) in ds ordering; e = vdim of
(Z_i, u_l) in ds ordering; r = branch count from Hamburger-Noether
expansions (`hnexpansion`); delta from the normalization algorithm
(`normal`, "withDelta") after a check that the origin is the only
singular point of the affine fibre; and mu from `milnor`. The script
checks (2a), (2b) with Milnor's formula, (2c), and the closed forms.

| model | germ | directions | result |
|---|---|---|---|
| A | pi = (z^m + w^a, w), m = 1..6, a = 1..4 | contact a | d = m, e = a, r = gcd, 2 delta = gcd-1+(m-1)(a-1), all 24 cases |
| B | Whitney (w, z^3+wz), rank 1 | P+2Q, P, Q | delta = 0, 0, 1; the site switches on only in the tangent-cone direction Q |
| C | (z^2+w^3, zw), rank 0, d = 5 | P+2Q, Q, P | delta = 1, 1, 1; a Sigma_0 site in every direction; mu^gen = 1 |
| D | X = {z^m = y^2 - x^3}, m = 2..5 | x+2y, y | delta >= 1 in both directions; (2e) with I = 2, 3 |

All 38 germs satisfy every identity. The tables in the script output list
(m, d, e, r, mu, delta) for each germ. These are local models only; the
Keller hypothesis is not local and cannot be tested on them.

## 4. Theorem 3: drop sites in a generic direction, and forcing

**Theorem 3.** There is a finite set E of directions such that for every
l outside E:

(3a) Every drop site of u_l is of exactly one of two types.
     (T) A simple tangency of L_c with W at a point q. Every ramified x
     over q that is involved has x not in Sigma_0, C_x smooth, contact 2,
     and contributes delta = floor(m_i/2). Any m = 1 sheets over the same
     branch contribute only lambda = 1.
     (S) A line through q = pi(x) with x in Sigma_0, contributing
     delta_x^gen >= 1. This is a fixed finite set of lines, one through
     each point of pi(Sigma_0).
     A given line L_c carries at most one (T) event, and a (T) line
     contains no point of pi(Sigma_0).
(3b) On Z_i (m_i >= 2) the number of tangency parameters is
     T_i = zeta_i - 1 - K_i, a constant for l outside E.
(3c) If pi(Z_i) is not a line, then T_i >= 1. By `CHAU07-LINECOMP`, every
     Z_i satisfies this. By (B1) of the reviewed file, some m_i >= 2. So
     for every noninvertible Keller pair and every l outside E, there is at
     least one simple-tangency drop site. The total Euler jump satisfies
     sum_c [chi(Fhat_c) - chi(Fhat_t)] >= 2 sum_i T_i floor(m_i/2) >= 2.

*Proof.* E consists of the following directions:
(1) the tangent lines of C_x for the finitely many x with kappa_x >= 1
(this contains Sigma_0 by Lemma 1.3);
(2) directions l for which some Z_i has a multiple zero of
(u_l o phi_i)' at a point where phi_i' != 0. A multiple zero at s forces
U_i'V_i'' - V_i'U_i'' = 0 at s. This is a nonzero polynomial because
pi(Z_i) is not a line, so only finitely many s and finitely many l occur;
(3) directions of bitangents, of common tangents of two branches, and of
tangents from the finite set pi(Sigma_0) to W. Each set is finite by
duality, since no component is a line;
(4) directions through two points of pi(Sigma_0).

For l outside E, write (u_l o phi_i)' = alpha U_i' + beta V_i'. It has
degree zeta_i - 1. Its zeros at the common zeros s of (U_i', V_i') have
exact order kappa(s) (a generic combination), which accounts for K_i
zeros. The remaining zeros are simple, at points with phi_i' != 0, and by
(1) they avoid every point with kappa >= 1. This gives (3b).

At such a zero, C_x is smooth (Lemma 1.3), x is not in Sigma_0, and the
contact is 2. Theorem 2d gives the contribution. By Theorem 1, every other
x contributes only if it lies in Sigma_0, and (1) excludes the tangent
lines of rank-one cusps. The separation statements are (3) and (4).

(3c): if T_i = 0, then deg gcd(U_i', V_i') = zeta_i - 1. After a linear
change making deg V_i < deg U_i = zeta_i, the gcd divides V_i', of degree
deg V_i - 1 <= zeta_i - 2, unless V_i' = 0. That is a contradiction unless
V_i is constant, in which case pi(Z_i) is a line. QED.

*Controls (EXACT-COMPUTATION-SCOPED; script part G).* These are finite
polynomial maps pi: X -> C^2 with S' = X \ Z, which are not planes. For
each, the script computes: the set of drop values (elimination of the
singular locus of the fibre family); the total affine delta at each value
(normalization); genus() of the projective closures of generic and special
fibres, where the fibres are irreducible, to test the claim that nothing
happens at infinity; and zeta, K from the parametrization.

| control | Sigma_0 | predicted sites (u = P + 2Q) | oracle |
|---|---|---|---|
| G1 Whitney (w, z^3+wz) | empty | one (T) at c = -1/4; the cusp line c = 0 is NOT a site | T = 3-1-1 = 1; c = 0 not critical; delta = 1 (reducible fibre, Euler form) |
| G1' same map, u = Q | empty | cusp line is a site (non-generic l) | delta(c=0) = 1 |
| G2 (z^2+w^3, zw) | {0}, mu^gen = 1 | (S) at c = 0, (T) at c = -4/27 | delta = 1, 1; genus 1 -> 0 at both |
| G3 (z^3+w^2, w) | empty | (T) at c = -1, m = 3 | delta = 1 = floor(3/2); genus 1 -> 0 |
| G4 X = {z^m = y^2-x^3}, m = 2,3,4 | {0}, singular X | (S) at c = 0, (T) at c = 1/27 | delta = (m-1+gcd(m,2)-1)/2 and floor(m/2); genus drop = delta |

Line-component control (no computation needed). On C^* x C with
pi = (z^m, w), W is the line {u=0}. The fibres of u + beta v are graphs
w = (c - z^m)/beta, of genus 0, so there is no tangency and no drop.
(3c) genuinely needs the plane input that no component of W is a line.

## 5. Theorem 4: the global identities in target language

For generic l put mu_x^gen := 1 - chi(M_x), the Milnor fibre Euler number of
a generic line through pi(x). It is zero off Sigma_0 (Theorem 1). It is at
least 1 on Sigma_0 at points where X is smooth or planar, by Milnor's
theorem; at non-planar singular points this needs Buchweitz-Greuel.

**Theorem 4.** For every noninvertible Keller pair and every direction l
outside E, with g the genus of the generic u_l-fibre (irreducible by
Bertini, since P and Q are algebraically independent) and n the number of
places at infinity of that fibre:

    mu - 1 = sum_i m_i + sum_i (m_i - 1) K_i - sum_{x in Sigma_0} mu_x^gen        (star)
    2g - 1 + n + s = sum_i (m_i - 1) T_i + sum_{x in Sigma_0} mu_x^gen          (RH-star)

Moreover 0 <= mu_x^gen <= kappa_x (m - 1) at every x, since d_x >= m.
Consequently mu - 1 <= sum_i [m_i + (m_i-1) K_i], with equality exactly
when Sigma_0 is empty (X smooth, and pi of corank at most 1 along Z).

*Proof.* (B) says mu - 1 = sum m_i + sum_x (d_x - m_i). Evaluate (2b) at
every x with the fixed generic l. At a non-tangency x,
e_x = 1 + kappa_x. At a tangency x, kappa_x = 0, e_x = 2 and
mu_x = m - 1. Both cases give d_x - m_i = kappa_x (m_i - 1) - mu_x^gen,
which is (star). For (RH-star), substitute (star) into
(RH) 2g - 2 = -mu - n + sum_i (m_i - 1) zeta_i, which is Riemann-Hurwitz
for v_l on the generic fibre with Lemma 1.4. Then use
zeta_i - K_i = T_i + 1. QED.

Consistency: summing Theorem 3 gives
2 sum_c (g - g_c) = sum_i T_i (m_i - 1 + gcd(m_i,2) - 1) + sum_{Sigma_0} (mu_x + r_x - 1).
By (RH-star) this equals the reviewed (D5),
2g - 1 + s + n + sum (r - 1). So (D5) carries no information beyond
(star) and (RH-star).

*Controls.* On a non-plane S' the identities shift by chi(S'). The
general forms are

    mu - chi(S') - sum m_i chi(Z_i) = sum (m_i-1) K_i - sum mu_x^gen

and 2g - 2 + chi(S') + n + s = sum (m_i-1) T_i + sum mu^gen when
chi(Z_i) = 1. The script checks the first identity on all six controls
G1-G4, with chi(S') = 0 and chi(Z) = 1 as inputs (Z is an injectively
parametrized curve, and chi(X) = 1 in every case). For example, G2 gives
5 - 0 - 2 = 1*4 - 1. The second identity was checked by hand, using the
places at infinity read off the leading forms. These values of n were not
computed by the script:

- G2: g = 1, n = 1, s = 1, so 2 = 1*1 + 1.
- G3: g = 1, n = 1, so 2 = 2*1 + 0.
- G4 with m = 2, 3, 4: (g, n) = (1,1), (1,3), (3,1), and
  2 = 1 + 1, 4 = 2 + 2, 6 = 3 + 3.

The plane enters only through chi(C^2) = 1 in (B), the value -1 in
(RH-star) where the controls have -2, and through T_i >= 1.

## 6. Attempted exclusion of each site type, and what remains

**6.1 Tangency sites cannot be excluded.** By (3c), every noninvertible
Keller pair has a simple-tangency site in every direction outside E, and
each such site gives a positive Euler jump. So "exclude tangency sites"
implies that W is empty. By (B1) and purity, W empty means pi is etale, so
F is invertible. The converse is trivial. **Excluding tangency sites is
equivalent to JC2**, not a step towards it.

The local model is the cyclic sheet z^m = h over a smooth branch. It
satisfies every local Keller datum: pi is etale off Z,
div(dx ^ dy) = sum (m_i - 1) Z_i, and there is no excess. It appears
globally, with a mate, in the punctured-plane controls
(`../genus-drop-attack/`, Theorem E) and in G3. The mate v_l enters only
through pi, and the tangency site depends only on the cyclic local cover.
So no local or fibrewise argument can exclude it. This refutes the plan
"exclude simple tangencies by the mate and see what remains".

**6.2 Sigma_0 sites are not forced.** The plane forces W to have singular
components (`CHAU07-LINECOMP`). But a singular point of W can be a crossing
of branches from distinct missing points, or a rank-one cusp. Both carry
no drop in a generic direction (Theorem 1; the G1 control has a cusp and
Sigma_0 empty). No available input forces Sigma_0 to be nonempty. If it is
empty, then X is smooth, and the identities read

    mu - 1 = sum_i [m_i + (m_i - 1) K_i],   2g - 1 + n + s = sum_i (m_i - 1) T_i.

**6.3 The moving/fixed dichotomy gives nothing.** Outside E, the tangency
count T_i, the fixed contributions mu_x^gen, delta_x^gen, and g, n are all
constant (Theorem 3b, Theorem 4). Moving the direction inside the generic
set changes which lines carry drops, but no number in any identity. Special
directions merge sites and change only sum (r - 1), consistently with
(D5). Shears w = u + v^k, the round-5 count, are nonlinear. Their fibres are
the preimages of the curves {w = c}, and the same per-branch analysis
applies with tangency to curves instead of lines. The count stays
consistent.

**6.4 Premise check: Kaliman directions.** The task assumes that Kaliman
directions form a Zariski-open set of LINEAR directions. The repository
does not establish this. `KAL93-T1` and the reviewed restart (Section 1)
provide a polynomial target automorphism, possibly nonlinear. Whether a
generic linear direction has all fibres irreducible is OPEN here. For this
reason Theorems 1-4 are stated in Euler form for every linear direction.
Theorem 1 applies exactly in the (possibly special) Kaliman target
coordinates, where S_F is again a union of singular polynomial curves.

**What remains (the first gap).** In target language, the genus-drop
problem is: W is nonempty, and the finite data (m_i, K_i, T_i, Sigma_0,
mu_x^gen, g, n, s, mu) satisfy (star) and (RH-star), together with
T_i >= 1 and mu_x^gen >= 1 on Sigma_0. The first gap is a global
INEQUALITY that contradicts these identities. Examples would be a lower
bound on mu, or on 2g - 1 + n + s, that exceeds the right-hand sides, in
terms of the degrees of the polynomial parametrizations phi_i
(`CHAU04-T1` fixes their degree ratio). Every constraint used here is local
or an identity, and non-plane controls satisfy all of them. Candidate
levers, none of them tested: (a) `CHAU04-T1` gives
K_i <= min(deg U_i, deg V_i) - 1 and fixes the ratio of the two degrees,
so (star) yields mu - 1 <= sum m_i + sum (m_i - 1)(min deg phi_i - 1) - |Sigma_0|,
and this would need a matching lower bound on mu; (b) the intersection
theory on the compactified X (item 2 of Section 7 of the reviewed file),
where K_X = sum (m_i - 1) Z_i on X.

## 7. Corrections to the round-5 translation

- The round-5 "special-line lemma" (L_c tangent to S_F or through
  Sing S_F) is a correct NECESSARY condition. The exact criterion is
  Theorem 1: per branch, only for m >= 2, and at singular points only for
  Sigma_0 or the tangent cone of a rank-one cusp. Crossings never count.
- The tangency formula is confirmed exactly by (2d). The pieces are cyclic,
  with l_E = m_i and one piece per Z-sheet (k_i per Z_i over each branch
  point), and ord_E(dx^dy) = m_i - 1. The drop is floor(l/2) per piece
  (equality in the Kaliman case), and lambda = sum l_E + #(unramified
  missing sheets).
- The remark that "the supply of tangency drops grows as fast as the
  genus" is made exact by (RH-star): 2g - 1 + n + s = sum (m_i-1) T_i
  + sum mu^gen.

## 8. Reproduction

    cd research/coord-20260922/drop-sites-target && python3 check_drop_sites.py

This needs Singular 4 (tested with the Singular shipped with Sage 10.9) and
Python 3. It runs in about 3 s, and the expected final line is `ALL OK`.
Parts A-D check 38 local germs; part G checks six finite non-plane
controls. No plane Keller counterexample is available, so nothing tests
the plane case, and the script cannot test it.

No PLAN, graph, ledger or frozen-check file was edited. JC2 remains OPEN.
