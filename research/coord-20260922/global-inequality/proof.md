# Global numerics of a Kaliman-direction Keller pair collapse to one Euler identity

22 September 2026. Base revision `40603d4d` (origin/main). Author: Opus frontier
worker (global-inequality). No independent review. Everything below is written for
a hypothetical noninvertible plane Keller pair; JC2 stays **OPEN**.

Evidence status by item:

- Lemma 2.1 (corner lemma: one point over (inf,inf), sections at infinity,
  boundary = bouquet of spheres): AUTHOR-PROOF, given Theorems A, C of
  `../genus-drop-attack/proof.md` (INDEPENDENT-PASS-WITH-SCOPE) and
  `CHAU07-LINECOMP` (QUOTED-CHECKED).
- Lemma 2.2 (orthogonal splitting, H_2(X;Q) negative definite, link at infinity of
  X a rational homology sphere): AUTHOR-PROOF.
- Theorem 3.1 (collapse: every Hurwitz / adjunction / Hodge / Euler / Noether
  relation in every linear direction is local or equivalent to (B)): AUTHOR-PROOF.
- Corollary 3.2 (at least two finite genus-drop fibres): AUTHOR-PROOF.
- Proposition 4.1 (slope bound (S)): CONDITIONAL on Xiao's slope inequality,
  a standard theorem NOT read in this pass.
- Proposition 4.2 (local monodromy bound on the excess, inequality (E)) and the
  monodromy form (B*) of (B): AUTHOR-PROOF (uses the standard local
  Zariski-van Kampen generation, not re-read).
- Section 5 calibrations: mu >= 3 from (B)+(RH) without purity (AUTHOR-PROOF);
  (B*) + Lin-Zaidenberg reproves the irreducible case of Chau 2003 Cor. 3 and
  mu != 3 (AUTHOR-PROOF, CONDITIONAL on the Lin-Zaidenberg statement as recorded
  in `docs/literature.md` line 331, not read by me).
- Theorem 6.1 (explicit coarse numerical control, g = 2, mu = 3, and the family
  mu = 3..6): EXACT-COMPUTATION-SCOPED (`control_predict.py`,
  `control_oracle.sage`). Whether boundary-lattice numerics together with (B)
  can close: OPEN (Corollary 6.2, scope).
- Priority, QUOTED-CHECKED by me from the primary re-typeset PDF
  `literature/orevkov-1986-degree-2-3.pdf`, Section 4: identity (B) of
  `../genus-drop-attack/proof.md` is Orevkov's Lemma 4.2 (1986), and
  "mu >= 1 + sum m_i" is his Corollary 4.3. Orevkov 1990
  (`literature/orevkov-1990-example-ramanujam.pdf`, pp. 82-83, read by me) says
  his local-at-infinity example "is not extendible to a counterexample" as "an
  immediate consequence of Lemma 4.2".

## 0. Summary

Assigned goal: a global inequality contradicting the exact identities (B) and (D5)
of `../genus-drop-attack/proof.md` for g >= 2, or a proof that numerics alone
cannot close, with an explicit consistent numerical solution. Result: the second.

1. **Corner lemma (new structure, Lemma 2.1).** Fbar^{-1}(inf,inf) is ONE point
   P_inf of Xbar. The components of Xbar over {v = inf} are exactly n sections of
   ubar, those over {u = inf} exactly n' sections of vbar, and Xbar minus C^2 is a
   bouquet of s + n + n' two-spheres (the closures of Z_1..Z_s and these
   sections) wedged at P_inf. All data "at infinity" live in the single normal
   surface germ (Xbar, P_inf), which has a rational-homology-sphere link.
2. **Collapse (Theorem 3.1).** In every target direction w = alpha u + beta v,
   the Suzuki identity, and in every Kaliman direction the identity (D5), is
   EQUIVALENT to (B) modulo local data. Riemann-Hurwitz, adjunction for the
   fibres, Hodge index plus adjunction for Zbar_i, the invariant-cycle spanning
   bound and Noether on a resolution are either local identities or implied by
   (RH). So the only interior global numerical identity is (B), i.e.
   chi(C^2) = 1, and it is Orevkov's 1986 Lemma 4.2.
3. **Two genuinely global inequalities (Section 4)**, neither closing:
   (S) s + n + c_inf + sum_{q in Z} k_q <= 4g + 6 + t_fin from Xiao's slope
   inequality; and (E) mu - 1 <= sum_i m_i + sum_{x in Z} (sigma_x - 1)(m_x - 1)
   from local monodromy, where sigma_x is the multiplicity at pi(x) of the image
   germ pi_*(Z, x). (E) says the excess lives only over singular branches of S_F.
4. **Calibration (Section 5).** (B)+(RH) give mu >= 3 with no purity argument.
   The monodromy form (B*) of (B) with Lin-Zaidenberg excludes an irreducible
   simply connected S_F in one line, hence mu = 3, and every coarse datum with
   s = 1 and m = mu - 1. The punctured-plane and Whitney-cusp controls, whose
   chi(S') = 0, satisfy every statement; the Briancon pencil has no mate, so no
   statement applies to it; the C3 control lives in dimension three.
5. **Numerical control (Theorem 6.1).** An explicit cuspidal polynomial curve S
   and coarse Keller data with mu = 3, s = 1, m = 2, no excess, g = g' = g_w = 2
   satisfy (B), (RH), Suzuki, (D5), the Deligne spanning bound, Hodge plus
   adjunction for Zbar, (S), (E) and (B*), in the directions u, v and u + 2v; the
   same S gives solutions for mu = 4, 5, 6 with g = 4, 7, 9. Singular confirms all
   local drops on the actual curve. Hence **no coarse numerical inequality can
   prove JC2**. Only a pi_1 statement kills the control: Lin-Zaidenberg's
   identification of local and global monodromy. The control does NOT include a
   boundary tree. Whether boundary-lattice (splice-diagram) numerics plus (B) can
   close is left OPEN (Corollary 6.2, scope).
6. **First gap.** A contradiction needs pi_1 / monodromy data of C^2 minus S_F
   (or the integral vanishing lattice) beyond Euler characteristics, applied to a
   NON-simply-connected S_F. Section 7 states the exact next inequality to seek.

## 1. Setting and notation

(u,v) is a noninvertible Keller pair, Jac(u,v) = 1, u a Kaliman direction (every
affine u-fibre irreducible; reviewed restart
`../../autonomous-20260922/connection-kaliman-restart/proof.md`). As in
`../genus-drop-attack/proof.md`: X = Spec of the integral closure of C[u,v] in
C(x,y), C^2 open in X, Z = X minus C^2 = Z_1 u ... u Z_s (disjoint, unibranch,
each homeomorphic to C), pi: X -> A^2 finite of degree mu, m_i the ramification
along Z_i, d_x the local degree, excess Exc = sum_{x in Z} (d_x - m_{i(x)}), S_F =
pi(Z). Put S_j for the components of S_F; Z_i -> S_{j(i)} has degree deg_i.

Xbar is the normalization of P^1 x P^1 in C(x,y) via (u,v), Fbar: Xbar -> P^1xP^1
finite of degree mu, ubar = pr_1 o Fbar, vbar = pr_2 o Fbar. Gamma = Fbar^* f_1 and
Delta = Fbar^* f_2 (f_1, f_2 the rulings); Gamma^2 = Delta^2 = 0, Gamma.Delta = mu.
Intersection numbers on the normal surface Xbar are Mumford's rational ones.
By the argument of Theorem A1 applied to every singular point of Xbar (the
exceptional curve of each lies in D = Y minus C^2 for a resolution Y, and
H^1(D;Q) = 0), Xbar is a compact rational homology manifold; b_1 = 0 and
b^+ = 1 (b^+ of the rational resolution Y is 1 and the exceptional lattices are
negative definite).

For a direction w = alpha u + beta v, (alpha, beta) != 0: zeta_i^w = deg(w|Z_i),
g_w the genus of the smooth completion of a generic w-fibre, n_w the number of its
places at infinity that are not on Z. Write zeta_i = zeta_i^u, eta_i = zeta_i^v,
g = g_u, g' = g_v, n = n_u, n' = n_v.

(RH_w) 2 g_w - 2 = -mu - n_w + sum_i (m_i - 1) zeta_i^w. This is (RH) of the
source for w = u, with the same proof: a complementary coordinate v' is etale on
the affine w-fibre, of degree mu (Theorem C for w, see 3.1(a)), ramified m_i at
each of the zeta_i^w points on Z_i and mu - n_w at infinity. The generic w-fibre is
irreducible for every w: if w = phi(p) with deg phi >= 2, then
Jac(w, v') = phi'(p) Jac(p, v') vanishes where phi'(p) = 0.

## 2. Structure at infinity

**Lemma 2.1 (corner lemma).** In the setting of Section 1:

(a) Fbar^{-1}(C x {inf}) is a disjoint union of n smooth curves, each mapped
isomorphically onto C x {inf}; their closures B_1..B_n are all the components of
Fbar^{-1}({v = inf}), each is a section of ubar, and Fbar^* {v = inf} =
sum_k b_k B_k with sum_k b_k = mu. Symmetrically Fbar^{-1}({u = inf}) has exactly
n' components A_1..A_{n'}, sections of vbar, Fbar^* {u = inf} = sum_j a_j A_j,
sum_j a_j = mu.

(b) Fbar^{-1}(inf, inf) is a single point P_inf.

(c) B := Xbar minus C^2 = (u_i Zbar_i) u (u_j A_j) u (u_k B_k). These N_X := s + n + n'
curves are pairwise disjoint outside P_inf, each is homeomorphic to S^2, and B
is their wedge at P_inf. Hence H^1(B) = 0, chi(Xbar) = 2 + N_X and
b_2(Xbar) = N_X.

(d) P_inf has a rational-homology-sphere link. Every Zbar_i, A_j, B_k passes
through it, so A_j.Zbar_i, B_k.Zbar_i, Zbar_i.Zbar_l (i != l) are positive
rationals computed at P_inf alone.

*Proof.* (a) Theorem C (Route 2, which the review of genus-drop-attack confirms
needs only (A3) and `CHAU07-LINECOMP`) makes u|A_f proper. Fix c and a small disc
D_c. For R large, pi is an unramified covering over D_c x {R < |v| < inf},
trivial along the contractible D_c, hence the product of D_c with a covering of
the punctured disc: n pieces, of degrees b_1..b_n (the pole orders of v on the
u-fibres, independent of c by (C2)). The normalization over D_c x {|v| > R} u
{inf} adds one point to each piece over each point of D_c x {inf}, and each
closure is a smooth product disc x disc. So Fbar^{-1}(C x {inf}) -> C x {inf} is
a finite etale covering of C of degree n, hence n disjoint copies of C, each
mapped isomorphically. An irreducible curve minus finitely many points is
connected, so each component of Fbar^{-1}({v = inf}) contains exactly one copy;
its normalization is P^1 of degree one over P^1_u. The v-statements use Theorem C
for v: V_i = v o nu_i is nonconstant, because otherwise S_{j(i)} would be a
horizontal line, excluded by `CHAU07-LINECOMP`.

(b) The generic fibre of ubar is irreducible (Section 1) and Xbar is normal, so
by Stein factorization every fibre of ubar is connected; in particular
ubar^{-1}(inf) = u_j A_j is connected. Each A_j is the closure of a copy of C and
its normalization is P^1, so A_j has exactly one point over (inf, inf). The A_j
are disjoint over finite v, so connectedness forces all of them through ONE
corner point q_A. Likewise all B_k pass through one corner point q_B. Now s >= 1
(Z is nonempty for a noninvertible pair). The closure of Z_1 adds exactly one
point P_1, because Z_1 has one place at infinity, and both U_1, V_1 are
nonconstant polynomials, so P_1 lies over (inf, inf) and on both ubar^{-1}(inf)
and vbar^{-1}(inf). So P_1 = q_A = q_B. Finally every point over (inf, inf) lies
on ubar^{-1}(inf) = u_j A_j, hence equals q_A.

(c) Z_i and Z_l (i != l) are disjoint (Theorem A3); Z_i lies over the finite
plane; A_j meets B_k only over the corner. Zbar_i has one place at P_inf and is
unibranch elsewhere (A3), so it is homeomorphic to S^2; A_j, B_k are smooth
outside P_inf with one place there. A wedge of N_X spheres has H^1 = 0 and
chi = N_X + 1. Then chi(Xbar) = chi(C^2) + chi(B) = 2 + N_X, and b_1 = b_3 = 0
gives b_2 = N_X.

(d) The QHS-link statement is the Theorem A1 argument (Section 1). QED.

*Consistency check, not new information.* Integrating the fibre-cardinality
function of Fbar over the strata C^2, C x {inf}, {inf} x C, (inf,inf) gives
chi(Xbar) = chi(X) + n + n' + #Fbar^{-1}(inf,inf). With chi(X) = 1 + s (A3) and
(c) this is again #Fbar^{-1}(inf,inf) = 1.

*Controls.* For mu = 1, Xbar = P^1 x P^1 and P_inf is the smooth corner. For the
punctured-plane controls of genus-drop-attack Section 6 the argument does not
apply: there X minus S' = {z = 0} but S' = C^* x C has H^1 != 0, and nothing
forces the fibres at infinity to be sections; no claim is made there.

**Lemma 2.2 (orthogonal splitting).** H_2(X;Q) (dimension s, by Theorem A)
injects into H_2(Xbar;Q), its intersection form Q_X is NEGATIVE DEFINITE, and
H_2(Xbar;Q) = H_2(X;Q) (+) <A_1..A_{n'}, B_1..B_n>, an orthogonal sum whose second
summand has signature (1, n + n' - 1). Consequently the link at infinity M_inf of
the affine surface X (the boundary of a large compact exhaustion piece) is a
rational homology sphere.

*Proof.* A compact 2-cycle in X misses u A_j u B_k, which supports Gamma and
Delta; so H_2(X) lies in Gamma^perp n Delta^perp, which is negative definite
by the Hodge index theorem (b^+ = 1 and <Gamma, Delta> is a hyperbolic plane).
If sigma in H_2(X) dies in Xbar then sigma.Zbar_i = sigma.Z_i = 0 for all i, and
the Poincare-Lefschetz pairing of H_2(X) with the Borel-Moore classes [Z_i] is
perfect (H_2(X) = H_2(X, C^2) = sum_i H_2(N_i, N_i minus Z_i), Thom isomorphism on
the rational homology manifold X), so sigma = 0. The components span H_2(Xbar),
so <A, B> has dimension at least n + n'; it lies in H_2(X)^perp of dimension
n + n'. Signature follows from b^+(Xbar) = 1. For M_inf: H_1(X;Q) = 0 (Theorem A,
Section 3 of genus-drop-attack) and H_2(X) -> H_2(X, M_inf) = H_2(X)^* is Q_X,
invertible, so H_1(M_inf;Q) = 0. QED.

In the resolution Y of Xbar this splitting is a change of basis of the boundary
lattice Lambda_D (unimodular, tree): Q_X is determined by Lambda_D. So Lemma 2.2
is structure, not a new constraint.

## 3. The collapse theorem

**Theorem 3.1.** In the setting of Section 1, let w = alpha u + beta v be any
direction.

(a) (Theorem C for w.) w|S_j is nonconstant for every j, so w|A_f is proper and
(C1)-(C3) hold for the w-fibration: the degree of a complementary coordinate on
every finite w-fibre is mu, the places at infinity off Z are uniform, and all
changes of the fibres are local at the points of Z.

(b) (Euler form.) Put lambda_c^w = chi(F^w_c) - chi(F^w_gen) (affine fibres).
Then lambda_c^w = sum_{p in P_c^w} (e_p m_{i(p)} - d_p) (formula (D3), which does
not use irreducibility), and chi(F^w_gen) = mu - sum_i m_i zeta_i^w. The Suzuki
identity sum_c lambda_c^w = 1 - chi(F^w_gen) (Euler characteristic of C^2 along the
w-fibration) is EQUIVALENT to (B).

(c) (Genus form.) Let K_c be the number of connected components of the
normalization of the compactified fibre over c, of genera g_{c,1}..g_{c,K_c}.
Then
    2 sum_c (g_w - 1 + K_c - sum_l g_{c,l})
        = 2 g_w - 1 + s + n_w + sum_{p in Z} (r_p^w - 1),              (D5_w)
and (D5_w) is equivalent to (B) given (RH_w) and the local formula (D2). In a
Kaliman direction K_c = 1 and (D5_w) is (D5).

(d) (Invariant cycles.) In a Kaliman direction, let W_c be the image in
H_1(Fbar_gen;Q) of the local Milnor fibres M_p, p over c. The global invariant
cycle theorem gives sum_c dim W_c >= 2g. By (D5) the left side equals
2g - 1 + s + n + sum_p (c_p - 1), c_p = number of components of M_p, so the bound
holds with slack s + n - 1 + sum_p (c_p - 1) >= 1 and carries no information
beyond (B).

(e) (Hodge index plus adjunction for Zbar_i.) For every i,
    Zbar_i^2 <= 2 zeta_i eta_i / mu,                                   (H)
    m_i Zbar_i^2 >= 2 zeta_i + 2 eta_i - 2 - R'_i.Zbar_i,               (Ad)
where R'_i = sum_{l != i} (m_l - 1) Zbar_l + sum_j (a_j - 1) A_j
+ sum_k (b_k - 1) B_k. If s = 1, then R'_1.Zbar_1 < zeta_1 + eta_1, and the
condition that (H) and (Ad) be compatible is mu (zeta + eta - 2) < 2 m zeta eta,
which (RH_u) and (RH_v) imply. For s >= 2 the extra positive terms only weaken (Ad).

(f) (Noether, Hodge and adjunction on a resolution.) Let Y -> Xbar be a
resolution with SNC boundary D, N_Y components. The identities
K_Y^2 = 10 - N_Y, K_Y.E + E^2 = -2 for E in D, unimodularity of the boundary
lattice and its signature (1, N_Y - 1) hold for every tree obtained from a line
in P^2 by blow-ups; they are identities in the boundary lattice and hold on any
Orevkov-type germ (a neighbourhood of such a tree with a locally injective map on
the complement, Orevkov 1990, Proposition 0.1). Only b_2(Y) = N_Y, equivalently
chi(C^2) = 1, uses the interior, and through Riemann-Hurwitz for Fbar it is (B)
(Orevkov 1986, Lemma 4.2; Lemma 2.1 above).

Consequently each relation (a)-(f) among the invariants
(mu, s, m_i, d_x, e_p, r_p, zeta_i^w, n_w, g_w, g_{c,l}, Zbar_i^2, a_j, b_k) is
either local (it involves only data at infinity or at points of Z), or equivalent
to (B), or implied by (RH). This is a statement about these relations, not a
theorem about every conceivable use of Hodge theory: Section 4 shows that the slope
inequality, a finer Hodge-theoretic input, does give something new.

*Proof.* (a) If w were constant on S_j, S_j would lie in a line, hence be a line,
excluded by `CHAU07-LINECOMP` (the Jacobian has no zero). Then the Route 2 proof
of Theorem C applies verbatim with (u,v) replaced by (w, v').

(b) (D3) is the local cut-and-paste of Euler characteristics in Theorem D; it uses
only (a), (A3) and the local structure at points of Z. For generic t the affine
fibre F^w_t is the smooth completion minus n_w + sum_i zeta_i^w points, so
chi(F^w_t) = 2 - 2g_w - n_w - sum_i zeta_i^w, and (RH_w) turns this into
mu - sum_i m_i zeta_i^w. Now
sum_p (e_p m_i - d_p) over all p (only finitely many nonzero) equals
sum_i m_i sum_{p in Z_i} (e_p - 1) - Exc = sum_i m_i (zeta_i^w - 1) - Exc, since
w o nu_i is a polynomial of degree zeta_i^w. So Suzuki reads
sum_i m_i zeta_i^w - sum_i m_i - Exc = 1 - mu + sum_i m_i zeta_i^w, i.e.
mu - 1 = sum_i m_i + Exc, which is (B).

(c) The proof of (D2) gives chi(Fbar_t) = chi(Fbar_c^nu) - sum r_p + sum chi(M_p),
where Fbar_c^nu is the normalization of the compactified fibre; connectivity was
used only to write chi(Fbar_c^nu) = 2 - 2g_c. In general
chi(Fbar_c^nu) = sum_l (2 - 2g_{c,l}), so
2(g_w - 1 + K_c - sum_l g_{c,l}) = sum_{p over c} G_p. Summing and substituting
exactly as in the proof of (D5) (the substitution uses (B) for the d-terms and
(RH_w)) gives (D5_w). Every step is an equality, so reading it backwards,
(D5_w) together with (RH_w) and (D2) returns (B).

(d) The local monodromy T_c is supported on the disjoint subsurfaces M_p, p over
c, of a smooth fibre. If a class a is orthogonal to W_c, its restriction to each
M_p pairs to zero with H_1(M_p), so the variation vanishes and T_c a = a. The
invariant cycle theorem (as used in `../no-slack-genus-drop/proof.md`) gives
intersection over c of H^{T_c} = 0, hence the W_c span, so
sum_c dim W_c >= 2g. For the dimension: M_c = u_p M_p has complement in the
fibre equal to the partial normalization of the irreducible Fbar_c, which is
connected. For a compact subsurface M of a closed surface with connected
complement, Mayer-Vietoris shows H_1(M) -> H_1(Fbar) is injective (the only
boundary relation from the complement is the total boundary, already zero in
H_1(M)). So dim W_c = sum_p rank H_1(M_p) = sum_p (G_p - r_p + c_p), using
G_p = sum over components (2 gamma + 2 b - 2) and r_p = sum b. Summing and using (D5)
gives 2g - 1 + s + n + sum_p (c_p - 1).

(e) (H): write Zbar_i = alpha Gamma + beta Delta + W with W orthogonal to both; W^2 <= 0
because Gamma^perp n Delta^perp is negative definite. (Ad): Hurwitz for the
finite map Fbar gives K_Xbar = Fbar^* K + R, R = sum over curves (e_C - 1) C,
with Fbar^* K = -2 Fbar^*{u = inf} - 2 Fbar^*{v = inf}, numerically -2 Gamma - 2 Delta.
On the minimal resolution pi_0: Y_0 -> Xbar, write
pi_0^*(K_Xbar + Zbar_i) = K_{Y_0} + Z'_i + sum_E c_E E. Since K_{Y_0} is pi_0-nef,
the vector (c_E) satisfies M c <= 0 for the negative definite exceptional matrix
M with nonnegative off-diagonal entries, so c_E >= 0 and
(K_Xbar + Zbar_i).Zbar_i >= (K_{Y_0} + Z'_i).Z'_i = 2 p_a(Z'_i) - 2 >= -2. Expand
K_Xbar.Zbar_i = -2 zeta_i - 2 eta_i + (m_i - 1) Zbar_i^2 + R'_i.Zbar_i to get (Ad).
For s = 1: Gamma is numerically sum_j a_j A_j, so
sum_j (a_j - 1) A_j.Zbar_1 = zeta_1 - sum_j A_j.Zbar_1 < zeta_1, because
A_j.Zbar_1 > 0 at P_inf (Lemma 2.1(d)); likewise for B, so
R'_1.Zbar_1 < zeta + eta and (Ad) gives m Zbar^2 > zeta + eta - 2. With (H), a value
of Zbar^2 can exist only if mu(zeta + eta - 2) < 2 m zeta eta. By (RH_u), (RH_v) and
n, n' >= 1, g, g' >= 0: mu <= (m - 1) min(zeta, eta) + 1. If zeta <= eta then
mu (zeta + eta - 2) <= ((m - 1) zeta + 1)(2 eta - 2) < 2 eta ((m - 1) zeta + 1)
<= 2 m zeta eta.

(f) Each blow-up raises N by one and lowers K^2 by one, starting from (P^2, line)
with K^2 = 9, N = 1, and preserves |det| = 1 and b^+ = 1; adjunction on a smooth
rational boundary curve is K.E + E^2 = -2. These are statements about the weighted
tree. The only use of the interior is e(Y) = 2 + b_2(Y) = 2 + N_Y, i.e.
e(C^2) = e(Y) - e(D) = 1 (since e(D) = N_Y + 1 for a tree of rational curves).
Riemann-Hurwitz for Fbar (Orevkov's Lemma 4.1, a constructible-function
integration) turns chi(C^2) = 1 into Lemma 4.2 = (B). QED.

**Corollary 3.2.** In a Kaliman direction of a noninvertible Keller pair, at
least two finite values c have g_c < g.

*Proof.* Each fibre drops by at most g, while sum_c (g - g_c) >= g + 1 by (D5)
(Corollary D2 of genus-drop-attack). QED.

*Remark.* Corollary 3.2 is compatible with every control: Briancon (no mate) has
a drop but no (D5); the punctured-plane controls have drops at two values
(0 and 4/27), as they must, since their (D5) analogue has the same shape.

## 4. Two global inequalities that go beyond Euler characteristics

**Proposition 4.1 (slope bound; CONDITIONAL on Xiao's slope inequality).**
Assume g >= 2. Let Y_0 -> Xbar be the minimal resolution, f_0 = ubar composed with
it, and Y a relatively minimal model obtained by t = t_inf + t_fin contractions of
(-1)-curves in fibres (t_inf in the fibre over inf). Let k_q be the number of
exceptional curves of Y_0 over a singular point q of Xbar and c_inf >= 1 the
number of components of the fibre of Y over inf. Then

    s + n + c_inf + sum_{q in Z} k_q <= 4g + 6 + t_fin,                     (S)

and t_fin = 0 when every finite fibre has g_c >= 1.

*Proof.* Xiao's inequality for a relatively minimal, not locally trivial genus-g
fibration over P^1 (ours has singular fibres, Corollary 3.2) reads
K_{Y/P^1}^2 >= (4(g-1)/g) chi_f, with K_{Y/P^1}^2 = K_Y^2 + 8(g-1) and
chi_f = chi(O_Y) + (g-1) = g. So K_Y^2 >= -4(g-1). Y is rational, so
K_Y^2 = 10 - rho(Y) and rho(Y) <= 4g + 6. By Lemma 2.1(c) and the QHS links,
rho(Y_0) = s + n + n' + sum_{q in Z} k_q + k_{P_inf}, and the exceptional curves
over P_inf lie over u = inf, so the fibre of Y_0 over inf has n' + k_{P_inf}
components, and c_inf = n' + k_{P_inf} - t_inf. Finite fibres of Xbar are
irreducible (Kaliman), and the exceptional curves over points of Z have
K.E >= 0 on the minimal resolution; so the first contraction in a finite fibre
must be its main component, which needs g_c = 0. QED.

*Content.* Since e(Y) = 2 + rho(Y) = 4 - 4g + sum_c eps_c, where
eps_c = e(fibre) - (2 - 2g) >= 0, (S) is the upper bound sum_c eps_c <= 8g + 4 on
the Euler defects of ALL fibres of Y. For a finite c with t_fin = 0,
eps_c = sum_{p over c} (G_p - r_p + 1 + k_p) (cut and paste: the cone at p is
replaced by M_p in a nearby fibre and by the exceptional tree in Y_0). This is
an upper bound on the total drop of the kind Section 7 of genus-drop-attack asked
for.
It does not contradict (D5): the control of Section 6 has s = n = 1,
sum k_q = 2, g = 2, so (S) only demands c_inf <= 10, and a genus-2 fibre with
7 rational components exists numerically (2C_0 + C_1 + ... + C_6, C_0^2 = -3,
C_l^2 = -2, C_0.C_l = 1: F.C = 0 for all components and K.F = 2).

**Proposition 4.2 (local monodromy bound on the excess).** Let x in Z_i, y = pi(x),
b the branch of S_F at y that is the image of the germ (Z_i, x), nu_x = mult_y(b),
delta_x the degree of (Z_i, x) -> (b, y), and sigma_x = nu_x delta_x the multiplicity
at y of the image cycle pi_*(Z_i, x). Then

    d_x <= 1 + sigma_x (m_i - 1),   i.e.   d_x - m_i <= (sigma_x - 1)(m_i - 1),

and d_x = m_i whenever b is smooth. Summing with (B):

    mu - 1 <= sum_i m_i + sum_{x in Z} (sigma_x - 1)(m_{i(x)} - 1).          (E)

*Proof.* Let V_x be the component of pi^{-1}(B_y) through x for a small ball B_y,
and O_x its sheets over a base point; the local group G_y acts transitively on
O_x, |O_x| = d_x (X normal). By (A3), V_x n Z is the single germ (Z_i, x), which
lies over b. So over a smooth point of any other branch b' every sheet of V_x is
unramified and every meridian of b' acts trivially on O_x; the action factors
through pi_1(B_y minus b). That group is generated by the nu_x meridians at the
points of a generic transversal line section near y (local Zariski-van Kampen:
the base loop of the projection lifts into a disc {v' = eps} missing b). Near each
of these points, V_x contains delta_x points of Z_i, each a general point with the
cyclic model of ramification m_i, and otherwise unramified sheets. So each
generator is a product of delta_x disjoint m_i-cycles. A transitive group
generated by permutations whose nontrivial cycles are nu_x delta_x cycles of
length m_i has at most 1 + nu_x delta_x (m_i - 1) points (the cycles must connect
the orbit). If b is smooth, pi_1(B_y minus b) = Z, the orbit is one cycle of the
generator, so delta_x = 1 and d_x = m_i. (E) follows from (B) by summing. QED.

*Content.* (E) is a genuine interior inequality: it combines chi(C^2) = 1 with
local pi_1. It says the excess lives only over singular branches of S_F. If all
branches of S_F are smooth (S_F has only multibranch singularities such as nodes),
then Exc = 0 and mu = 1 + sum m_i, the equality case of Orevkov's Corollary 4.3.
Calibration: for the Whitney control (Section 5) sigma = 2, m = 2 and
d = 3 = 1 + 2 * 1, so (E) is sharp there. (E) does not close: the control of
Section 6 satisfies it with Exc = 0.

**The monodromy form (B*) of (B).** Let Sigma be the finite set of points where
S_F is not a smooth curve germ, G_y the local monodromy group at y,
ind(G) = mu - #orbits(G), and nu_j = ind of a meridian of S_j at a smooth point.
Then

    sum_j nu_j chi(S_j minus Sigma) + sum_{y in Sigma} ind(G_y) = mu - 1 - s.   (B*)

*Proof.* chi(X) = int #pi^{-1}(y) dchi(y) and #pi^{-1}(y) = #orbits(G_y) because X
is normal (each V_x minus pi^{-1}(S_F) is connected). With chi(X) = 1 + s (A3). QED.
For a surface S' in place of C^2 the right side is mu - chi(S') - s.

## 5. Calibration

**Proposition 5.1 (mu >= 3 without purity).** Some m_i >= 2: otherwise (RH_u)
gives 2g - 2 = -mu - n <= -mu - 1, so g < 0 for mu >= 2. Then (B) gives
mu >= 1 + sum m_i >= 3. The m = 2 punctured-plane control has mu = 2; it
satisfies the same (RH) but its (B)-analogue is shifted by chi(S') = 0.

**Proposition 5.2 (Chau 2003 Cor. 3, irreducible case, reproved; CONDITIONAL on
Lin-Zaidenberg).** S_F is not irreducible and simply connected.

*Proof.* Otherwise, after a target automorphism (which preserves the Keller
property, X, mu and s), S_F = {u^p = v^q}, gcd(p,q) = 1 (Lin-Zaidenberg, as
recorded in `docs/literature.md`). If min(p,q) = 1, S_F is isomorphic to C,
excluded by `CHAU07-LINECOMP`. Otherwise Sigma = {0}, S_F minus 0 = C^*, and the
weighted C^*-action contracts C^2 minus S_F into B_0 minus S_F, so G_0 is the
global monodromy group, transitive because C^2 minus F^{-1}(S_F) is connected.
(B*) becomes 0 + (mu - 1) = mu - 1 - s, so s = 0, contradicting s >= 1. QED.

**Corollary 5.3 (mu != 3; more generally s = 1, m = mu - 1 is impossible).** If
s = 1, m = mu - 1 and mu >= 3, then (B) forces Exc = 0, (B3) gives deg = 1 and
f = 1, and each fibre of Z over S_F has at most one point (two points would need
2m <= mu, false for m = mu - 1 >= 2). So Z -> S_F is a bijective finite map, a homeomorphism, and S_F is
irreducible and simply connected, contradicting 5.2. For mu = 3, (B2) gives
exactly this case. This recovers Orevkov's 1986 mu != 3 (priority his) from (B)
plus Lin-Zaidenberg; Orevkov's own proof is group-theoretic (Section 5 of his
paper, not reproduced here).

*Controls.*
- Whitney cusp, S' = C^2 minus {3z^2 + w = 0}, pi = (z^3 + wz, w), chi(S') = 0:
  S_F is the cusp, G_0 = S_3, and (B*) with chi(S') = 0 reads 0 + 2 = 3 - 0 - 1.
  With chi(S') = 1 it would fail. That is exactly where Proposition 5.2 uses the
  plane, and why the control (which exists) is not contradicted.
- Punctured-plane family pi = (z^m + w^2 + w^3, w) on C^* x C: S_F = {u = v^2 + v^3}
  is smooth, Sigma is empty, the meridian is an m-cycle, and (B*) with
  chi(S') = 0 reads (m - 1) * 1 = m - 0 - 1; with chi(S') = 1 it would fail.
  Corollary 3.2 holds there (drops at 0 and 4/27).
- Briancon pencil (`../../autonomous-20260922/briancon-volume-low/`): no mate, so
  none of (B), (RH), (D5), Lemma 2.1, (S), (E) applies to it; nothing here says
  a mate-free pencil cannot drop genus.
- C3 control (`docs/control-normalization.md`, a three-variable map with
  Jacobian -2 and field degree 3; I re-verified the Jacobian and the three
  common-image points with sympy): mu = 3 occurs in dimension three. Corollary
  5.3 uses the plane through Theorem A (missing curves homeomorphic to C), (B) and
  Lin-Zaidenberg, none of which has a three-dimensional analogue here.

## 6. The numerical control

**The curve.** S is the image of nu(s) = (U(s), V(s)),

    U = s^6 + 2 s^5 + s^4 + s^2,     V = U + s^3 + s^2,

obtained from the cusp (s^2, s^3) by the target automorphisms (u, v + u),
(u + v^2, v), (u, v + u). So S is a polynomial curve homeomorphic to C with one
singular point, an A_2 cusp at the origin, and implicit equation h of degree 6.

**The coarse Keller data.** Fix m in {2, 3, 4, 5}; mu = m + 1, s = 1, Z = A^1 -> S
the normalization, ramification m, Exc = 0, one proper sheet (f = 1). The local
model of X at every point of Z is the cyclic cover w^m = h: smooth over smooth
points of S; at the cusp it is w^m = x^2 + y^3, i.e. A_2, D_4, E_6, E_8 for
m = 2..5, all with rational-homology-sphere links, with k_cusp = 2, 4, 6, 8
exceptional curves. The pole counts n_w are chosen minimal with (RH_w) integral.

**Theorem 6.1 (EXACT-COMPUTATION-SCOPED).** For each m in {2,3,4,5} and each of the
directions u, v, w = u + 2v (degrees zeta^w = 6), the data satisfy:

- (B): mu - 1 = m + 0;
- (RH_w) with (n_w, g_w) = (1, 2), (2, 4), (1, 7), (2, 9) for m = 2, 3, 4, 5;
- the special values of w o nu are c = 0 (the cusp; e = 2, transverse to the cusp
  tangent) and the four roots of an irreducible quartic, each a simple tangency
  (e = 2); each carries exactly one special point, with local drop
  G/2 = 1, 1, 2, 2 for m = 2..5, so every g_c >= 1 and there are 5 drop fibres;
- Suzuki_w, (D5_w) (total drop 5, 5, 10, 10), the Deligne spanning bound with
  slack s + n - 1 >= 1, Hodge plus adjunction (H), (Ad) for Zbar
  (mu (zeta + eta - 2) < 2 m zeta eta), the slope bound (S) for any
  c_inf <= 10, 15, 26, 31, the excess bound (E) trivially (Exc = 0), and even the
  monodromy form (B*): nu = m - 1, chi(S minus 0) = 0, ind(G_0) = mu - 2 = m - 1
  (two orbits over the cusp: the point of Z and the proper sheet), so
  0 + (m - 1) = mu - 1 - s.

For m = 2 this is a coarse datum with mu = 3 and g = g' = g_w = 2.

*Computation.* `control_predict.py` evaluates every relation from the
parametrization (critical points of w o nu, e = 1 + order of the root of (w o nu)',
r = gcd(m, e), G = r - d + e(m - 1)) and prints `ALL OK`. The independent
`control_oracle.sage` never uses these formulas: Singular elimination gives h;
the singular locus of {h = 0} is the origin with Milnor number 2 (an A_2 cusp);
the surfaces w^m = h have Milnor numbers 2, 4, 6, 8 at the origin; the divided
differences of nu vanish only at s = t = 0 (injectivity); for each direction the
discriminant of h along the line family is const * c^3 * (irreducible quartic),
whose quartic equals the critical-value polynomial of the parametrization (and
c^3 is Teissier's 2 + 2 - 1 for the line through the cusp); Singular genus() of
the model curves w^m = h|_{L_c} gives the drop at c = 0 over Q, and at the
F_p-roots of the quartic for two primes of good reduction p in [1009, 1021]
(corroboration by reduction mod p, not a characteristic-zero computation at
those values). 81 checks, `ALL OK`.

**Corollary 6.2 (coarse numerics cannot close).** Call COARSE the relations
listed in Theorem 6.1: (B), (RH_w), Suzuki_w, (D5_w), 3.1(d), (H), (Ad), (S), (E),
(B*) and the local drop formulas for germs that actually occur. Any contradiction
derived only from coarse relations would exclude these data. Hence no coarse
argument proves JC2, or even mu != 3.

*Scope: the boundary lattice is NOT realized.* The data do not include a weighted
boundary tree or a corner germ (Xbar, P_inf) realizing them, so the lattice
relations of Theorem 3.1(f) and the QHS condition at P_inf are not tested. They
are strictly stronger. Domrina-Orevkov 1998 remark that examples "of this kind"
(local at infinity, one dicritical component) have topological degree at least 9
(their p. 848, translated in `research/literature/dicritical-divisors-keller-dossier.md`;
I did not read the Russian original). If so, no boundary tree realizes the s = 1,
mu <= 6 data above. Whether some boundary-lattice datum satisfies (B) is the
remaining purely numerical question. By Theorem 3.1(f) it is exactly: does some
Orevkov-type germ satisfy Orevkov's Lemma 4.2? Orevkov's own 1990 germ does not.
This is OPEN.

The data are excluded, but only through Corollary 5.3. G_0 must equal the
global monodromy group (the Lin-Zaidenberg retraction of C^2 minus S onto a ball),
which is transitive, while the data have two orbits over the cusp. That is a pi_1
statement about the target complement, not a numerical one. Every coarse datum
with s = 1 and m = mu - 1 dies the same way. A control not killed so cheaply needs
a non-simply-connected S_F. For such S_F, (E) and (B*) are the only constraints
found here, and both are satisfiable (for example, S_F with only nodes forces
Exc = 0 and mu = 1 + sum m_i, which (B*) then reduces to a monodromy count).

## 7. First gap and next steps

**First gap.** Theorem 3.1 shows that Hurwitz, adjunction, Hodge index, Noether
and Euler characteristics, in every direction, give local identities plus the
single identity (B). Section 4 adds two real inequalities, (S) and (E). Section 6
satisfies all of them with g >= 2, but without a boundary tree. So there are
two remaining inputs. One is numerical but local at infinity: a splice-diagram
datum (equivalently a corner germ, Lemma 2.1) that also satisfies Orevkov's
Lemma 4.2. The other is non-numerical: the
permutation representation of pi_1(C^2 minus S_F) in S_mu, with its local groups
G_y, must satisfy (B*). Proposition 5.2 is the prototype: there the target
topology identifies G_y with the global group and (B*) fails by exactly s.

**Next steps, ranked.**

1. *Monodromy squeeze for non-simply-connected S_F.* Implication: for each
   combinatorial type of S_F (components A^1-parametrized, singular points with
   local groups generated by generic-line meridians), (B*) is a linear equation
   in ind(G_y). With the Keller cycle types (a meridian of S_j is a product of
   deg_i disjoint m_i-cycles for each Z_i over S_j, plus fixed points), the bound
   (E), and transitivity, decide whether (B*) is solvable. Carrier: the target
   complement and the sheet representation. Beyond the control: it uses pi_1, not
   chi. First checkpoint: the smallest types with b_1(S_F) >= 1 (a nodal cubic-like
   polynomial curve; two lines replaced by two cuspidal A^1-curves meeting twice),
   mu <= 6, exhaustive over transitive representations. Oracle: GAP enumeration
   against a hand-listed case. This overlaps the torsion/monodromy lane and
   `UNBLOCK_20260920_MONODROMY_NECESSARY_CONDITIONS`; that lane should own it.
2. *The corner germ.* By Lemma 2.1 all data at infinity form one finite germ
   (Xbar, P_inf) -> (C^2, 0) of degree mu, branched along the two axes and one
   branch of each S_j, with TRANSITIVE local monodromy (one point over the corner)
   and a rational-homology-sphere link. The link is the mu-fold branched cover of
   S^3 along a (2 + #components of S_F)-component iterated torus link. QHS is an
   Alexander-type condition, computable from the monodromy. It is a new, checkable
   constraint on the coarse data. Orevkov-type germs satisfy it, so it cannot close
   alone, but it prunes step 1.
3. *Do not* spend further effort on Hodge index, Noether, adjunction or
   Euler-characteristic bookkeeping in new directions or on new compactifications.
   By Theorem 3.1 they return (B).

## 8. Reproduction and non-claims

    cd research/coord-20260922/global-inequality
    python3 control_predict.py control_predict.json   # ALL OK
    sage control_oracle.sage                          # 81 checks, ALL OK (about 2 min)

Sympy 1.14, Sage 10.9 with Singular (normal.lib, sing.lib, elim.lib). The saved
oracle log is `oracle_out.txt`.

Non-claims: no plane Keller counterexample and no realization of the control by a
surface is claimed. By Corollary 5.3 no triple cover of C^2 with these data
exists. The Xiao import (Proposition 4.1) and the Lin-Zaidenberg import
(Proposition 5.2) were not read in this pass. The C3 control's status as a
three-dimensional Keller map is the repository's (`docs/control-normalization.md`);
I only re-checked its Jacobian and the three common-image points. No PLAN, graph,
ledger or frozen-check file was edited. JC2 remains OPEN.
