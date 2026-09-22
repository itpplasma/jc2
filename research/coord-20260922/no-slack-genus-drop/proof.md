# No slack in the compact connection route, and the genus-drop dictionary

22 September 2026. Evidence: AUTHOR-PROOF for Theorems A, B and Corollaries
C, D; EXACT-COMPUTATION-SCOPED for the control of Section 5. No independent
review. Base revision `300393d44bb9b256b919e84f2ef10f372adfeaf0`
(origin/main at write time: `7498e0a3`, not used). Author: Opus coordinator
worker. Check script: `check_genus_drop_control.py` (this directory).

## 0. Results in one paragraph

For every polynomial u on C^2 with irreducible generic fibre, the compact
H^1 local system Lbar has no nonzero global invariants, and no nonzero
sub-local system of Lbar has trivial local monodromy at every finite
missing point (Theorem A; elementary proof, Deligne not needed). For every
finite c, dim Lbar^{T_c} = 2G_c + b_1(Gamma_c), where G_c is the sum of the
geometric genera of the affine components of u^{-1}(c). In addition
G_c + b_1 <= g, so T_c = I exactly when G_c = g (Theorem B). No reducedness,
no base change and no semistability are needed. Consequently the
Kaliman-restart positive orbit satisfies

    N_+ finite over C[u]  <=>  T_c|V = I for all finite c  <=>  V = 0,

using only the elementary direction of the compact note, not its
Dimca-Saito import (Corollary D). The finiteness producer has no slack:
proving it is proving the terminal contradiction. The "weaker
contradiction route" in section 7 of the compact note asks for an object
that exists for no polynomial. In a noninvertible Kaliman direction
(g >= 2 by the genus consumers), sum_c (g - g_c) >= g, and T_c|V != I at some
genus-drop value c (Corollaries C and D).

## 1. Setting

S=C[x,y], u in S nonconstant with irreducible generic fibre. For the JC2
application, (u,v) is the reselected Kaliman pair of
`research/autonomous-20260922/connection-kaliman-restart/proof.md`
(reviewed in `review-astra/review.md`): Jac(u,v)=1, every u^{-1}(c)
smooth and irreducible. Let pi: Xbar -> P^2 be a composite of point
blow-ups such that u extends to a morphism fbar: Xbar -> P^1. We blow up
further points until the boundary D = Xbar \ C^2 and the reduced
fibre over each chosen c have simple normal crossings. In the Kaliman
case every centre lies on the boundary, because the affine fibres are
already smooth and pairwise disjoint in C^2. For a general u, some
centres may lie at singular points of affine fibres. The fibres of fbar
are connected: the generic fibre is irreducible, so the Stein
factorization of fbar is trivial.

U subset A^1 is a nonempty Zariski open set over which fbar is smooth,
X_U = fbar^{-1}(U), and Lbar = R^1 fbar_* Q restricted to U, with fibre
H^1(X_t,Q), rank 2g. Complex sub-local systems of Lbar tensor C are
allowed throughout. For a finite c, T_c is the monodromy of a small loop
around c. It is defined up to conjugacy, and T_c = I when c lies in U.
For a fibre X_c = sum_i m_i Y_i (Y_i irreducible, m_i >= 1),
Ytilde_i is the normalization, G_c = sum_i g(Ytilde_i), and Gamma_c is the
dual graph of (X_c)_red (SNC). It is connected, since X_c is connected.

**Lemma 0 (boundary and exceptional curves are rational).** H^1(Xbar,Q)=0.
D is connected. Every component of D, and every exceptional curve
over a point of C^2, has normalization P^1. With SNC, the dual graph of D
is a tree.

Proof. Point blow-ups do not change b_1, and b_1(P^2)=0. An exceptional
curve of a point blow-up is a P^1, and its later strict transforms are
isomorphic to it. For D, use the long exact sequence
H^k_c(C^2) -> H^k(Xbar) -> H^k(D) -> H^{k+1}_c(C^2), where
H^k_c(C^2)=0 for k<4. With k=0 this shows that D is connected; with k=1,
H^1(D) = H^1(Xbar) = 0. For any compact curve, the normalization sequence
0 -> Q_D -> nu_* Q -> (skyscraper) -> 0 makes H^1(D) -> sum H^1(Dtilde_i)
surjective, so every component is rational. With SNC,
b_1(D) = sum 2g_i + b_1(graph), so the graph is a tree. QED.

Hence in any fibre X_c, all components other than the strict transforms of
affine components of u^{-1}(c) are rational. So G_c = sum of the geometric
genera of the affine components. In the Kaliman case this is g_c, the
genus of the smooth compactification of the smooth irreducible affine
curve u^{-1}(c), and the affine component has multiplicity 1 because
du != 0 on it.

## 2. Theorem A (no global invariants; no finite-trivial subsystem)

**Theorem A.** H^0(U, Lbar) = 0. Hence every complex sub-local system
L' of Lbar tensor C whose local monodromy at every point of A^1 \ U is
trivial is zero.

Proof. (a) Leray. U is a noncompact connected Riemann surface, so
H^2(U,Q)=0. In the Leray spectral sequence of the smooth proper
X_U -> U, the differential d_2: E_2^{0,1} -> E_2^{2,0} = H^2(U,Q) is zero.
So restriction H^1(X_U) -> H^0(U,Lbar) is surjective.

(b) Residues. Let Sigma = P^1 \ U (a finite set containing infinity) and
Y = fbar^{-1}(Sigma) = union of components Y_i. By excision and
Poincare-Lefschetz duality, H^2(Xbar, Xbar\Y) = H_2(Y) = sum_i Q[Y_i]. The
exact sequence of the pair (Xbar, X_U) gives

    0 = H^1(Xbar) -> H^1(X_U) --res--> sum_i Q[Y_i] --cl--> H^2(Xbar).

Here res(alpha)_i is the value of alpha on a small meridian loop of Y_i,
and cl sends [Y_i] to its Poincare-dual class.

(c) Zariski. Suppose alpha lies in H^1(X_U) with residues a_i. Then
sum a_i[Y_i] = 0 in H^2(Xbar). Intersect with a component Y_j of the
fibre over sigma in Sigma. Components of distinct fibres are disjoint,
so the vector (a_i) restricted to that fibre lies in the radical of the
fibre's intersection matrix. By Zariski's lemma (the fibre is connected)
this radical is Q (m_i). Hence a_i = lambda_sigma m_i. Then
(sum_sigma lambda_sigma)[F] = 0 with F a fibre class. [F] != 0 in H^2(Xbar)
because F meets an ample divisor positively, so sum lambda_sigma = 0.

(d) Pullback. Since the residues of lambda sum to zero, there is omega in
H^1(U,Q) = H^1(P^1 \ Sigma) with residue lambda_sigma at each sigma. A
meridian of Y_i maps to a loop winding m_i times around sigma, so fbar^*omega
has residues lambda_sigma m_i. Thus res(alpha - fbar^*omega) = 0, and by
(b), alpha - fbar^*omega lies in the image of H^1(Xbar) = 0. Therefore
alpha = fbar^*omega, which restricts to 0 on every fibre X_t. With (a),
H^0(U,Lbar) = 0.

(e) U is C minus finitely many points, so pi_1(U,t) is free on
loops around the points of A^1 \ U. Each of these loops is conjugate to a small loop. If
they all act trivially on L'_t, then L'_t is contained in
(Lbar_t tensor C)^{pi_1} = H^0(U,Lbar) tensor C = 0. QED.

Remarks. (1) The same statement is the special case H^1(Xbar)=0 of
Deligne's global invariant cycle theorem, Theorie de Hodge II, Publ.
Math. IHES 40 (1971), Thm 4.1.1 (the numbering is the one given in the
task; it was not re-read in this session). The proof above does not use
it. (2) Zariski's lemma: for a connected fibre F = sum m_i Y_i of a
fibred surface, the intersection form on the Q-span of the Y_i is negative
semidefinite with radical Q F. This is Barth-Hulek-Peters-Van de Ven,
Compact Complex Surfaces, 2nd ed., Lemma III.8.2; the numbering is from
memory and was not re-read. (3) The rationality input is essential.
Control: on E x A^1 with u = pr_2, E an elliptic curve, every T_c = I
and Lbar is a nonzero constant system. There the smooth compactification
E x P^1 has H^1 != 0, so step (b) fails.

## 3. Theorem B (local genus-drop dictionary)

Fix a finite c. Choose a small open disc Delta around c containing no
other point of A^1 \ U. Put X_Delta = fbar^{-1}(Delta),
X* = X_Delta \ X_c, and t in Delta\{c}. X_Delta is an oriented 4-manifold
without boundary. It deformation retracts onto the compact analytic set
X_c, so H^*(X_Delta) = H^*(X_c). Let s: H^1(X_Delta) -> H^1(X_t) be restriction.

**Theorem B.** (i) s is injective with image H^1(X_t)^{T_c}.
(ii) dim H^1(X_t)^{T_c} = b_1(X_c) = 2 G_c + b_1(Gamma_c).
(iii) G_c + b_1(Gamma_c) <= g.
(iv) T_c = I on Lbar  <=>  G_c = g. In that case b_1(Gamma_c)=0.
In the Kaliman setting, (iv) says that T_c = I if and only if the smooth
compactification of the affine fibre u^{-1}(c) has genus g. The loop
condition is then automatic.

Proof. (ii, second equality) The normalization sequence of the SNC curve
(X_c)_red gives
0 -> H^0(X_c) -> sum H^0(Ytilde_i) -> Q^{nodes} -> H^1(X_c) -> sum H^1(Ytilde_i) -> 0,
so b_1(X_c) = 2G_c + (#nodes - #components + 1) = 2G_c + b_1(Gamma_c).
The map r: H^1(X_c) -> sum_i H^1(Ytilde_i) is surjective.

(Dimension.) By excision and Poincare-Lefschetz duality around the compact
set X_c, H^k(X_Delta, X*) = H_{4-k}(X_c). Since X_c has real dimension 2,
H^1(X_Delta,X*) = H_3(X_c) = 0. The exact sequence of the pair gives

    0 -> H^1(X_Delta) -> H^1(X*) -> H_2(X_c) --I--> H^2(X_Delta) = H_2(X_c)^dual.

The map I is the intersection matrix (Y_i . Y_j). By Zariski's lemma its
kernel is Q (m_i), so dim H^1(X*) = dim H^1(X_Delta) + 1. X* -> Delta* is
a smooth proper fibre bundle with connected fibre, and its Wang sequence is

    0 -> H^0(X_t) -> H^1(X*) -> H^1(X_t)^{T_c} -> 0.

Its kernel line is spanned by fbar^* dtheta (winding class). Hence
dim H^1(X_t)^{T_c} = dim H^1(X*) - 1 = dim H^1(X_Delta) = b_1(X_c).

(Injectivity.) Suppose alpha in H^1(X_Delta) has s(alpha)=0. Its image in
H^1(X*) lies in the Wang kernel, so it equals lambda fbar^*dtheta. Evaluate on
a meridian of Y_i. That loop bounds a small disc in X_Delta, so alpha gives 0,
while fbar^*dtheta gives m_i != 0. Hence lambda = 0. Injectivity of
H^1(X_Delta) -> H^1(X*) then gives alpha = 0. The image lies in the invariants
because restriction from X_Delta commutes with transport in X*. By the
dimension count the image is all of H^1(X_t)^{T_c}. This proves (i) and (ii).

(iii) Cup products. In H_2(X_Delta) = sum Q[Y_i] the fibre class satisfies
[X_t] = sum_i m_i [Y_i]. To see this, pair both sides with the proper
transversal discs delta_i through smooth points of Y_i. Near such a point,
f - c = unit * z^{m_i} on delta_i, so X_t.delta_i = m_i and
Y_j.delta_i = delta_{ij}, and the Borel-Moore pairing is perfect. Thus
for alpha, beta in H^1(X_Delta),

    <s(alpha) cup s(beta), [X_t]> = sum_i m_i <r_i(alpha) cup r_i(beta), [Ytilde_i]>.   (B1)

The right side is m-weighted Poincare duality on sum H^1(Ytilde_i), pulled
back by the surjection r. Its rank is 2G_c, because the m_i are nonzero
and rational components contribute no H^1. The left side is the
nondegenerate symplectic form of X_t restricted to W = im s =
H^1(X_t)^{T_c}. Its rank is dim W - dim(W cap W^perp). Therefore
dim(W cap W^perp) = b_1(Gamma_c). Moreover
W cap W^perp is contained in W^perp, which has dimension 2g - dim W. So
b_1 <= 2g - 2G_c - b_1, which is (iii).

(iv) T_c = I iff dim W = 2g iff 2G_c + b_1 = 2g. Together with (iii), this
holds iff G_c = g and b_1 = 0. Conversely, G_c = g forces b_1 = 0 by (iii),
hence 2G_c + b_1 = 2g. QED.

Care points requested by the task. (1) Non-reduced components. The m_i
enter only through Zariski's radical Q(m_i), the meridian values m_i != 0
and (B1). No reducedness is assumed. Boundary components over c may have
m_i > 1. (2) Base change. None is used. The statement is about T_c itself,
not about T_c^N. The control in Section 5 has T_c of order 6 and no loops,
so after base change of order 6 it has good reduction: genus can be lost
with b_1(Gamma_c)=0 through a finite-order T_c. Thus "no vanishing loops"
or "unipotent part trivial" must not replace T_c = I. (3) The fibre over
infinity consists of boundary components only, so G_infinity = 0. Its dual
graph is a connected subgraph of the tree of Lemma 0, so it is a tree.
The same local argument over infinity gives dim Lbar^{T_infinity} = 0: T_infinity
has no eigenvalue 1 when g >= 1. (4) If c lies in U, then X_c is smooth
and connected, hence irreducible; it is the compactified affine fibre and
G_c = g, which is consistent. (5) For a general u (singular or reducible
fibres), (i)-(iv) hold verbatim with G_c = sum of the geometric genera of
the affine components.

Relation to standard theory. For semistable fibres, (i)-(ii) are the
Clemens-Schmid/local invariant cycle statements for curves. The proof
above avoids semistable reduction and uses only Zariski's lemma and the
Wang sequence. In Neron-model language, T_c = I is good reduction of the
Jacobian over the unramified disc, and (iv) identifies it with "the
compact special curve component carries all the genus".

## 4. Corollaries

**Corollary C (genus budget).** The intersection over c of the subspaces
ker(T_c - I) is the space of global invariants, which is 0 by Theorem A.
Codimension is subadditive, and Theorem B gives
rank(T_c - I) = 2g - 2G_c - b_1(Gamma_c). Hence

    sum_{c in A^1} [ 2(g - G_c) - b_1(Gamma_c) ] >= 2g,
    so  sum_c (g - G_c) >= g.                                  (C1)

For a sub-local system L' of rank r' with L'^{pi_1} = 0 (every nonzero L'
qualifies, by Theorem A), the same argument gives
sum_c rank((T_c - I)|L') >= r'. Only values in the genus-drop set
Gcal = {c : G_c < g} contribute. Checks: y^2 - x^3 (g=1; c=0 cusp, G_0=0,
b_1=0) gives 2 >= 2. A generic plane curve pencil of degree d
((d-1)^2 nodal fibres, each with 2(g-G_c) - b_1 = 1) gives
(d-1)^2 >= (d-1)(d-2). The control of Section 5 gives 2 >= 2.

In the Kaliman setting all fibres are smooth and irreducible. Let
p, p_c be the numbers of places at infinity. Additivity of the Euler
characteristic over the finite bifurcation set gives

    sum_c [ 2(g - g_c) + (p - p_c) ] = 1 - chi(F) = 2g + p - 1,    (C2)

and with (C1), sum_c (p_c - p) >= 1 - p + sum_c b_1(Gamma_c). (C2) is
the standard formula chi(C^2) = (1 - |B|)chi(F) + sum_{c in B} chi(F_c). It
is recorded as a derived consistency constraint and is not used below.

**Corollary D (the finiteness producer has no slack).** Work in the
compact note's setting
(`research/autonomous-20260922/connection-kaliman-restart/compact-intermediate-extension/proof.md`,
author-only). H is B-torsion-free (reviewed restart, section 2). V = K N_+
is a nabla-stable subspace of the complete-curve de Rham cohomology C_K
(reviewed residue theorem, restart section 3). Its flat sections form a
complex sub-local system L_V of Lbar tensor C on some U. This is the
standard Gauss-Manin comparison, used in the same way in the compact
note's section 4. Then

    N_+ is B-finite  <=>  T_c|L_V = I for every finite c  <=>  V = 0  <=>  N_+ = 0.

Proof. (1 => 2) If N_+ is finite, then it is finite and torsion-free, and
(N_+)_c is a free O_c-lattice of V that is stable under nabla = d/du. The
connection matrix is then holomorphic at c, so solutions are single valued
and T_c|L_V = I. This is the elementary direction (b) => (c) of the
compact note, section 5, and it uses no Dimca-Saito import. (2 => 3) is
Theorem A. (3 => 4): N_+ is contained in H, which injects into H_K
(torsion-free), with image in V = 0. (4 => 1) is trivial. QED.

Consequences for the connection lane, stated exactly.

(a) The restart's OPEN item (section 4(iii), finite-base pole bounds) and
the compact note's OPEN item (section 7, "T_c|V = I for every finite
exceptional c") are each equivalent to V = 0. Under hypothetical
noninvertibility, V != 0 (reviewed restart, section 3), so each is
equivalent to the terminal contradiction itself. Neither is a
"producer" that some structural mechanism can supply. Regular
singularity, global semisimplicity (Deligne), constant residues,
intermediate-extension minimality and torsion-freeness all hold for
nonzero compact subsystems. By Theorem A, such a subsystem always has some
T_c != I. No argument that uses only these properties can close the lane.

(b) The "weaker contradiction route" of the compact note, section 7, asks
for a nonzero compact sub-local system with trivial finite local
monodromy whose intermediate extension lies in H. By Theorem A no such
object exists for ANY polynomial u with irreducible generic fibre, whether
or not it is Keller or invertible. Producing it is therefore not weaker than
deriving a contradiction; it is the same task. The route is not
refuted, but it has no independent content.

(c) The reviewed finite-connection consumer is re-derived on this carrier
by (1 => 3). This is a consistency check and is not needed.

(d) Location of the obstruction. If V != 0, some finite c has
T_c|L_V != I, and by Theorem B(iv) every such c lies in the genus-drop
set Gcal = {c : g_c < g}. Summing over c gives
sum_{c in Gcal} rank((T_c - I)|L_V) >= dim V (Corollary C). At such a c,
the retained-cycle packet
(`connection-kaliman-restart/retained-cycle-bound/proof.md`, section 4:
full detection implies T_c|V = I) gives, by contraposition, E_c != 0.
So E_c != 0 at some genus-drop value is AUTOMATIC under V != 0 and cannot
by itself serve as a contradiction.

## 5. Exact control: a genus drop at infinity on a smooth irreducible fibre

u = x^2 y^2 + 2xy + x^3, so u + 1 = (xy+1)^2 + x^3. The script checks
C1-C6 (`python3 check_genus_drop_control.py` -> ALL_PASS):

* C1: the identity above.
* C2: the only affine critical point is (0,0), with value 0. The Groebner
  basis of (u+1, u_x, u_y) is {1}, so u^{-1}(-1) is smooth.
* C3: tau -> (-tau^2, (1-tau^3)/tau^2) is a bijection from C^* onto
  u^{-1}(-1), with inverse tau = -(xy+1)/x. This is checked by exact
  identities modulo u+1, and x=0 is not on the fibre. So u^{-1}(-1) is
  C^*: irreducible, g_{-1} = 0, two places.
* C4: for s = c+1 not in {0,1}, (x,y) -> (x, w=xy+1) is birational onto
  w^2 = s - x^3, a smooth cubic (discriminant -27 s^2). So g = 1, with
  three places (infinity and x=0, w=+-sqrt s).
* C5: an independent oracle, Singular `normal.lib` `genus()` of the
  projective closure, gives 1 at c = 17/3, -5/7, 2 and 0 at c = -1.
* C6: the scaling phi_l(x,w) = (l^2 x, l^3 w) maps E_s to E_{l^6 s} and
  pulls back dx/w to l^{-1} dx/w.

By C6, transport around s = 0 (c = -1) is (phi_zeta)_* with zeta = e^{2 pi i/6}.
The holomorphic period satisfies Pi(T gamma) = zeta^{-1} Pi(gamma), and
Pi != 0 on some cycle, so T_{-1} != I. T_{-1} has order 6, eigenvalues
zeta^{+-1} and no invariants. This prediction is independent of
Theorem B, and Theorem B agrees: G_{-1} = 0 < 1, so T_{-1} != I, and
dim invariants = b_1(Gamma_{-1}) = 0. At c = 0 the fibre is reducible,
consisting of the elliptic part and the line x=0, meeting at the critical
point. So G_0 = 1 = g, and indeed E_s is smooth at s = 1, so T_0 = I. For
Theorem A: pi_1 is generated by the loops at -1 and 0, and T_{-1} has no
invariants. For (C1): 2(1-0) - 0 = 2 >= 2. Euler check by hand, not
scripted: chi(F) = -3, chi(F_{-1}) = 0, chi(F_0) = -2, and
3 + 1 = 4 = 1 - chi(F).

Scope. This control shows that a smooth, irreducible affine fibre can
carry a compact genus drop and nontrivial finite-order compact
monodromy "at infinity". It is not a Keller component: it has a
critical point and a reducible fibre. It shows that Theorems A and B alone
cannot exclude g = 1. The genus-1 exclusion needs the mate (see Section 6).
A second scan hit, u = x^4y^2 + x^2y + y at c = -1/4, has the same shape,
(x^2y + 1/2)^2 + y; it was found by the same scan but not further certified.

## 6. Check against the repository's genus consumers

* g = 0: Lbar = 0 and everything here is vacuous. The reviewed restart
  (section 3) already excludes g = 0 on the reselected source. So do
  `docs/irreducible-fiber-genus.md` (Picard-rank argument) and
  Nemethi-Sigray, Cor. 3.1-3.2 (as recorded in `docs/literature.md`, with
  every fibre connected).
* g = 1: excluded by the curve principle in
  `docs/irreducible-fiber-genus.md`, which uses the mate through
  Omega^1 = B dQ. It is also excluded by Friedland 1999, Thm 2.11 and
  Cor. 5.2 (recorded as primary-checked in `docs/literature.md`), and by
  Nemethi-Sigray. Theorems A and B do not reprove this, and Section 5
  shows that they cannot without the Keller mate. There is no conflict.
* Chau 2012 (`docs/literature.md`): irreducible fibres of constant genus
  imply a coordinate. Theorems A and B reprove the g >= 1 part: if G_c = g
  for all c, then every T_c = I, so Lbar = 0 and g = 0. This is consistent
  and weaker than Chau; no novelty.
* Friedland 2001, Thm 1 and Cor. 2 (recorded in `docs/literature.md`):
  finite generation of the whole Hamiltonian cokernel gives trivial
  monodromy. Corollary D is the compact-summand analogue, and Theorem A
  identifies it as vacuous unless the summand is zero.
* Razar 1979: bibliographic only in the repository; nothing is used.

Net consequence for a hypothetical noninvertible Kaliman-direction pair:
g >= 2; the genus-drop set Gcal is nonempty with total drop at least g
(C1); and the marked summand V has T_c|V != I at some c in Gcal, with
sum_{c in Gcal} rank((T_c - I)|V) >= dim V.

## 7. What the connection lane now needs

The compact route's only remaining content is a Keller-specific LOCAL
statement at the finitely many genus-drop values:

    (K)  for every c in Gcal:  T_c|V = I, equivalently
         V is contained in W_c = Lbar^{T_c} = s(H^1(X_c)).

By Theorem B, W_c is the specialization of H^1 of the special fibre. Modulo
its radical (of dimension b_1(Gamma_c)), W_c is H^1(Ctilde_c) of the
genus-g_c compact affine component. So a necessary condition for (K) at c is
dim V <= 2g_c + b_1(Gamma_c). Under V != 0, (K) is false (Theorem A), so
it can only be established as a contradiction. Such a proof must use the
actual mate v and the marked residues along the vertical boundary
components of X_c that absorb the lost genus g - g_c. Theorem B shows there
are exactly two carriers of that loss: a finite-order (non-unipotent)
part of T_c, as in the Section 5 control, and vanishing loops, measured
by b_1(Gamma_c). A proof must exclude both on V. Per c, this is the same
as showing that the undetected sector E_c of the retained-cycle packet
vanishes, since full detection implies (K) at c. The recommended first
checkpoint: take c in Gcal with T_c|V != I, write the local model of fbar
near the vertical boundary components over c, and compute whether the
marked adjoints' positive orbit can have a nonzero component in the
eigenspaces of T_c with eigenvalue != 1, given the polynomial mate v with
Jac(u,v) = 1 and the reviewed constant-residue theorem. No such
computation is claimed here.

Recommendation to the coordinator: record that the finiteness/monodromy
producer of the connection route is equivalent to the terminal
contradiction, not an intermediate lemma. Any further work on this lane must be
a Keller-specific analysis at the genus-drop fibres at infinity (the
boundary components over c in Gcal), not more general D-module or
connection theory.

## 8. Evidence, provenance and non-claims

* Theorems A and B and Corollaries C and D: AUTHOR-PROOF by elementary
  topology. They use Leray, the exact sequence of a pair, excision and
  Poincare-Lefschetz duality, the Wang sequence, the normalization
  sequence of a curve and Zariski's lemma. Imported textbook facts:
  Zariski's lemma (BHPV III.8.2, numbering from memory, not re-read) and
  deformation retraction of fbar^{-1}(Delta) onto X_c. Deligne, Hodge
  II, 4.1.1 is cited only as a cross-reference; it was not re-read and is
  not load-bearing. (C2) is a derived consistency constraint.
* Corollary D uses the reviewed restart (torsion-free H, V != 0 under
  noninvertibility, V inside C_K) and only the elementary direction of the
  author-only compact note. The Dimca-Saito identification N_+ = IC_D(L_V)
  is NOT used, and the corollary survives a defect in it.
* Section 5: EXACT-COMPUTATION-SCOPED. It uses sympy identities and a
  Groebner basis, with Singular's genus as an independent oracle, and the
  exact scaling identity for the monodromy. The Euler count is by hand.
* Not claimed: any proof of JC2 or of (K); that b_1(Gamma_c) > 0 actually
  occurs in a Keller direction; the existence of a critical-point-free
  polynomial with irreducible fibres and g >= 1; the novelty of Theorems A
  and B (classical in substance). PLAN, the proof graph, the route ledger
  and other agents' files are untouched.
