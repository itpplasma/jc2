# The pi_1 covering formulation: topological falsifier, exact mu=3, and an algebraic end restriction

22 September 2026. Base revision `aeebf746` (assignment); the coordinator
update `4f3e39b7` (checkpoint 0) and `origin/main` = `b74c230c` were fetched
and read. Author: Opus frontier worker. **No independent review.** Writes only
in this directory.

| Item | Status |
|---|---|
| Checkpoint 0 computation (cusp mu<=8, two-cusp pair mu<=7) | EXACT-COMPUTATION-SCOPED (two independent methods agree) |
| Theorem 0 (quasi-homogeneous curves admit no topological realization, all mu) | AUTHOR-PROOF |
| Theorem 1 (failure object and dictionary) | AUTHOR-PROOF; its part (F5) is the reviewed `UNBLOCK_20260920_MONODROMY_BASIC_CONDITIONS` |
| Theorem 2 (local orbit bound) | AUTHOR-PROOF, given genus-drop Theorem A and identity (B) (author level) |
| Theorem 3 (mu=2 and mu=3 in normalizer language) | CONDITIONAL on Lin-Zaidenberg as quoted in the repository (not re-read here) |
| Theorem 4 (full end Sigma is a rational homology sphere; negative definite core) | AUTHOR-PROOF |
| Corollary 4.2 (torus-knot ends: planar base, no framing hypothesis) | AUTHOR-PROOF |
| B_4 full-end computation | EXACT-COMPUTATION-SCOPED (see Section 6) |
| Unrestricted JC2 | OPEN |

## 0. Slack test (playbook T1-T5), answered first

- **T1 Equivalence.** The covering formulation (transitive rho with Keller
  meridian types and simply connected retained filling, S^3 at infinity) is
  *equivalent* to JC2. It is the repository's existing terminal formulation:
  torsion note 11 (tests T1-T3, Ramanujam), the reviewed
  `UNBLOCK_20260920_MONODROMY_BASIC_CONDITIONS`, the cusp packet
  `unblock-round-20260920/packets/P-S03-monodromy-cusp.md`, and the C lane.
  Funding "prove the failure object cannot exist" is funding JC2 itself. This
  packet therefore only claims items that add information: Theorem 0 (all mu,
  topological), Theorem 3 (exact mu=3 without Abhyankar-Moh), and Theorem 4 (a
  restriction that comes from Hodge index, not from a multiplicity budget).
- **T2 Hypothesis audit.** Theorem 0 uses only quasi-homogeneity of the branch
  curve. Theorem 2 uses chi(C^2)=1 through (B); the punctured-plane controls
  C^* x C violate its conclusion, exactly at that line (Section 7). Theorem 4
  uses a projective rational compactification and Hodge index; the controls
  satisfy its conclusion (there X = C^2 and Sigma = S^3), so Theorem 4 is a
  necessary condition, not yet an obstruction.
- **T3 Failure object in controls.** The triple (Gamma, rho, Z) occurs in the
  punctured-plane controls and in the Whitney cusp map, with X \ Z = C^* x C
  instead of C^2. So an exclusion must consume chi(X \ Z)=1 or H_2(X \ Z)=0,
  not local shape. Theorem 0 is purely topological, but only for conical
  curves; checkpoint 0 found no topological realization on the test curves.
  For non-algebraic branch sets such realizations exist (Vitushkin's
  three-sheeted example, as quoted in
  `../orevkov-chau-calibration/audit.md`), so a universal argument must use
  algebraicity of S_F.
- **T4 Growth.** The finite tests are per (Gamma, rho). The number of rho and
  curves is unbounded. No quantity here grows with a precision parameter.
- **T5 Exactness.** Theorem 2 is (B) rewritten in orbit language and adds no
  information beyond (B). Theorem 4 is not a rewriting of (B), Riemann-Hurwitz
  or Euler: it is a sign statement (negative definiteness) from Hodge index.

## 1. Checkpoint 0: the topological falsifier

**Question (coordinator, `4f3e39b7`).** For small polynomial curves S, do
transitive rho: pi_1(C^2 \ S) -> S_mu exist whose meridians fix a sheet
(retained sheet; reviewed necessary condition) and whose retained filling is
simply connected? If yes, topology alone cannot finish and the route must name
its algebraic input.

**Test.** For each transitive rho, let H = rho^{-1}(Stab 1) and fill *every*
fixed sheet of every component meridian: Q = H / << g m g^{-1} >>, over all
component meridians m and all g with rho(g m g^{-1}) fixing 1. This is the
maximal retained set, so Q != 1 excludes every retained choice R, before the
S^3-at-infinity condition is even needed.

**Curves.** (a) The cusp y^2 = x^3, G = B_3 = <x0,x1 | x1 x0 x1 = x0 x1 x0>.
(b) The pair {y^2 = x^3} u {x^2 = y^3} (two cusps through 0 with different
weights, not quasi-homogeneous as a union). Its presentation and the meridians
of each component come from Sage 10.9 `fundamental_group_arrangement`
(sirocco); both components are monic in y, so the vertical projection has no
vertical asymptote. G^ab = Z^2 was checked.

**Result (EXACT-COMPUTATION-SCOPED).**

| curve | range | transitive rho | a retained sheet on every component | filled group trivial |
|---|---|---|---|---|
| cusp | mu <= 8 | 33 | 8 | 0 (each has H_1 containing Z) |
| pair | mu <= 7 (GAP); mu <= 6 cross-checked | 93 (73 up to mu=6) | 12 (8 up to mu=6) | 0 |

In the pair, every rho that passes the retained-sheet condition acts trivially
on one of the two components, so it is really a cusp cover; no rho branched
along both components has a fixed sheet on both, up to mu=7. The cusp rows
agree with P-S03 where they overlap (mu=6 type (5,1): H_1 has Z/2; mu=8 type
(7,1): Z/3; mu=8 type (3,3,1,1): H_1 of the filled group Z).

Method A: `cp0_gap.g` (GAP LowIndexSubgroupsFpGroup, Reidemeister-Schreier,
AbelianInvariants). Method B: `cp0_fox.py` (backtracking enumeration of
homomorphisms, canonical BFS labelling, Fox calculus on the covering 2-complex,
integer Smith normal form in sympy). They share no code. The multisets
(mu, meridian cycle types, retained test, H_1 of the filled group) agree line
by line; the script exits 0 only on agreement.

**Answer to the checkpoint.** On these curves no topological realization
exists, even before the condition at infinity. For the cusp this is not an
accident of small mu:

**Theorem 0 (conical curves, all mu; AUTHOR-PROOF).** Let Gamma in C^2 be a
nonempty reduced curve invariant under a weighted action
t.(u,v) = (t^a u, t^b v), a,b >= 1. Let rho: pi_1(C^2 \ Gamma) -> S_mu be
transitive with mu >= 2, let U~ be the connected cover and X_top its
Fox completion over C^2. Let R be any union of connected components of the
unramified part of the preimage of Gamma \ {0}. Then X_R := U~ u R has
H_1(X_R; Q) != 0. In particular X_R is not simply connected and is not C^2.

*Proof.* Put ||(u,v)|| = |u|^{1/a} + |v|^{1/b}; then ||t.p|| = t ||p|| for
real t > 0, and S = {||p|| = 1} is a topological 3-sphere meeting every
R_{>0}-orbit of C^2 \ {0} once. Hence C^2 \ {0} = S x R_{>0} with
Gamma \ {0} = L x R_{>0}, L = Gamma n S, and
C^2 \ Gamma = (S \ L) x R_{>0}. The cover U~ is V~ x R_{>0} for the cover
V~ -> S \ L with the same monodromy, and its Fox completion over C^2 \ {0} is
Sigma x R_{>0}, where Sigma is the closed, connected (rho transitive),
orientable branched cover of S along L. The local group at 0 is the whole
group, so the fibre over 0 is one point o, of local degree mu; it is not a
local homeomorphism point, so o is not in X_R. The components of the
preimage of Gamma \ {0} are (circle) x R_{>0}. So X_R = (Sigma \ K') x R_{>0},
where K' is the union of the preimage circles over L not in R. Some meridian
acts nontrivially (G is normally generated by meridians because C^2 is simply
connected, and rho is nontrivial), and its non-fixed sheets give a ramified
circle, which lies in K'. So K' is a nonempty link in the closed orientable
3-manifold Sigma. For N = Sigma minus an open tubular neighbourhood of K',
half of H_1(dN; Q) = Q^{2|K'|} dies in H_1(N; Q) (half-lives-half-dies), so
b_1(N) >= |K'| >= 1, and X_R is homotopy equivalent to N. QED.

This proves, for every mu, the pattern that P-S03 observed for the cusp with
mu <= 9 and left as a conjecture beyond. It uses no Keller data at all, only
the conical structure of the branch curve. The known Keller statement
(Chau 2003 Cor. 3, since conical curves are contractible; route ledger l.5224)
is therefore recovered in a purely topological form.

**Consequence for the route.** Theorem 0 is special to conical curves, and
Vitushkin's non-algebraic example shows that topological covering data alone
can be realized. Every general step below therefore names its algebraic input:
the normalizer (Zariski main theorem) and chi(C^2)=1 in (B), Lin-Zaidenberg
for image curves, and Hodge index on a projective compactification.

## 2. The failure object (Theorem 1)

Notation of `../genus-drop-attack/proof.md`: (u,v) = F is a noninvertible
Keller map, mu = [C(x,y) : C(u,v)] >= 2, pi: X -> A^2 the finite normalizer
with C^2 open in X, Z = X \ C^2 = Z_1 u ... u Z_s, m_i the ramification index
along Z_i, d_x the local degree. Gamma := pi(Z). Theorem A there gives: the Z_i
are disjoint, unibranch, homeomorphic to C, and X is a rational homology
manifold.

**Theorem 1.** (F1) Gamma is the non-proper set S_F; each component Gamma_j
is the image of a nonconstant polynomial map A^1 -> A^2 (so it has one place
at infinity), and F restricts to a connected finite etale cover
C^2 \ F^{-1}(Gamma) -> C^2 \ Gamma of degree mu, with transitive monodromy
rho: G = pi_1(C^2 \ Gamma) -> S_mu.

(F2) X is the normal completion of this cover over A^2 (for the cover of the
complement of a curve, the normal finite completion is unique:
Grauert-Remmert, algebraic by Riemann existence as in
`research/frontier-global-20260920/C/03-normalization-filled-end.md`).

(F3) Local dictionary. For P in A^2 let W be a small conic neighbourhood of P
for Gamma and G_P the image of pi_1(W \ Gamma) in S_mu. Then the points x of
pi^{-1}(P) correspond bijectively to the G_P-orbits, and d_x is the orbit
length.

(F4) Meridian types. Over a general point of Gamma_j the fibre consists of the
points of Z_i over it (each of local degree m_i, deg(Z_i -> Gamma_j) of them,
for every Z_i with pi(Z_i) = Gamma_j) and of points of C^2 (degree one). So
rho(meridian_j) has cycle type 1^{f_j} * prod_i m_i^{deg(Z_i -> Gamma_j)},
where f_j >= 1 counts retained sheets plus unramified missing sheets
(m_i = 1). At a singular point P of Gamma the orbit lengths of G_P are the
d_x.

(F5) Filling. H = rho^{-1}(Stab 1) is normally generated by the lifts of
meridians at retained sheets (reviewed `UNBLOCK_20260920_MONODROMY_BASIC_CONDITIONS`).
Conversely, a transitive rho with completion X_rho and a closed curve
Z subset pi^{-1}(Gamma) that contains every component along which pi
ramifies, with X_rho \ Z isomorphic to A^2, gives a Keller map
pi|: A^2 -> A^2 of degree mu (an etale polynomial map has constant Jacobian).

(F6) Infinity. The image of pi_1((C^2 \ B_R) \ Gamma) in S_mu is the whole
image of rho; in particular the end restriction rho_infty is transitive.

*Proof.* (F1): pi is finite, so F is finite over A^2 \ pi(Z) and not proper
at points of pi(Z); pi is etale on C^2 (Jacobian a unit), so F is etale; the
source complement is connected. Each Z_i has normalization A^1 and
pi|Z_i is finite onto Gamma_j. (F3): pi is finite, so for W small
pi^{-1}(W) is a disjoint union of connected neighbourhoods V_x, one per fibre
point. X is normal, hence locally irreducible, so V_x \ pi^{-1}(Gamma) is
connected (complement of a nowhere dense analytic set in an irreducible
space). It is a connected covering of W \ Gamma of degree d_x, hence one
G_P-orbit of length d_x. (F4) is (F3) at a general point, with the local model
(z,w) -> (z^m, w) at a general point of Z_i. (F5) converse: on X_rho \ Z the map is
quasi-finite and unramified in codimension one, so by Zariski-Nagata purity
(normal source, regular target) it is etale everywhere, including over the
singular points of Gamma. (F6): let l_infty
be the line at infinity of P^2 and T a tubular neighbourhood of it with
T n A^2 = A^2 \ B_R. A line l' close to l_infty is contained in T and is
generic for the curve closure(Gamma) u l_infty, so by the Zariski-Lefschetz
theorem pi_1(l' \ (Gamma u l_infty)) surjects onto pi_1(P^2 \ (Gamma u
l_infty)) = G. QED.

(F1)-(F6) are standard and mostly in the repository already; they are stated
here to fix the language. The *algebraic* content is in (F1) (polynomial
parametrization of each Gamma_j, one place at infinity) and in the
normalizer's Theorem A.

## 3. The local orbit bound (Theorem 2): identity (B) in orbit language

**Theorem 2.** For every P in Gamma and every G_P-orbit O:
|O| = 1 if O corresponds to a point of C^2, and
|O| <= mu - 1 - sum_{j != i} m_j if O corresponds to a point of Z_i.
In particular no local monodromy group G_P (P in A^2) is transitive, so
#pi^{-1}(P) >= 2 for every P.

*Proof.* (B) says mu - 1 = sum_j m_j + sum_{x in Z} (d_x - m_{i(x)}) with all
excess terms >= 0. For x in Z_i, d_x - m_i <= mu - 1 - sum_j m_j. Use (F3). QED.

T5: this adds nothing to (B); it is the form in which (B) is used below. Its
input is chi(C^2)=1 and chi(Z_i)=1. For the punctured-plane controls the
budget is mu - chi(S') - sum m_i chi(Z_i) with chi(S') = 0, and the orbit bound
becomes |O| <= mu - sum_{j != i} m_j, which permits transitive local groups
(Section 7).

**Corollary 2.1.** If for some P in Gamma the map pi_1(W \ Gamma) -> G is
surjective, then there is no Keller map with non-proper set Gamma. This holds
for every conical Gamma at its vertex (proof of Theorem 0), which reproves
Chau 2003 Cor. 3 for conical curves by the budget; Theorem 0 proves more.

## 4. Exact mu = 2 and mu = 3 in normalizer language (Theorem 3)

**Theorem 3.** A Keller map has mu != 2 and mu != 3.

*Proof of mu = 2 (no global import).* If every m_i = 1, pi is unramified in
codimension one over the regular A^2, hence etale by Zariski-Nagata purity,
hence an isomorphism because A^2 is simply connected and X is connected. So
some m_i >= 2, and (B) gives mu - 1 >= 2.

*Proof of mu = 3.* Step 1 (budget). (B) reads 2 = sum m_i + excess with some
m_i >= 2. Hence s = 1, m_1 = 2, and the excess is zero: d_x = 2 for every
x in Z = Z_1.

Step 2 (Gamma is homeomorphic to C). Gamma = pi(Z_1) is irreducible. Over
P in Gamma the local degrees add to 3, the points of Z have degree 2 and the
points of C^2 degree 1, and at least one point of Z lies over P. Hence exactly
one point of Z and one point of C^2 lie over P. So pi|Z: Z -> Gamma is a
continuous bijection; it is finite, hence closed, hence a homeomorphism. By
Theorem A, Z is homeomorphic to C. So Gamma is an irreducible affine plane
curve homeomorphic to C, in particular simply connected. (This is Orevkov's
Lemma 5.3 transplanted, `../orevkov-chau-calibration/audit.md` Section 2.3
item 3, now written in the normalizer setting. Nothing about smoothness of
Gamma is claimed: Theorem A is about Z inside X, not about Gamma inside A^2,
so item 2 of that audit, which reads nonsingularity of pi(Z) off Theorem A,
is not supported and is not used here.)

Step 3 (global fact). Two independent closings:

(a) Chau 2003 Corollary 3 (QUOTED-CHECKED in the calibration audit): the
non-proper set of a Keller map is not a simply connected curve. Step 2
contradicts it.

(b) Lin-Zaidenberg (statement as recorded in `docs/literature.md` and
`research/general-pq-carry-20260911/nonproper-curve-singularities-20260913.md`,
not re-read here): an irreducible simply connected affine plane curve is
equivalent under a polynomial automorphism alpha to {u^a = v^b} with
gcd(a,b) = 1 (a = 1 allowed). Replace F by alpha o F; X and Z do not change.
Gamma is now conical, so by the proof of Theorem 0 the local group at the
vertex 0 is the whole image of rho, which is transitive. By (F3) the fibre over
0 is a single point of local degree 3. This contradicts Step 2 (two points over
every point of Gamma), or Theorem 2 directly. QED.

Named global facts: route (a) uses Chau's corollary; route (b) uses
Lin-Zaidenberg (image topology, not injectivity) and the conical structure.
Neither uses Abhyankar-Moh, and neither needs Gamma to be smooth. Orevkov's
route needs Lemmas 5.1-5.2 (smoothness of the branch) before Abhyankar-Moh can
be applied; the covering language removes that step, because a conical
singular point is already fatal through the local-global surjection.

*Controls for the proof.* The Whitney map (z,w) -> (z^3 + wz, w) on
S' = C^2 \ {3z^2 + w = 0} has mu = 3, one missing curve with m = 2, and a
cuspidal branch curve. Step 1 fails there: the budget mu - chi(S') - m = 1
allows excess 1, and the cusp point has one preimage of degree 3 (the
transitive local group of Step 3(b) is realized). The punctured-plane control
(z^3 + w^2 + w^3, w) has d = m = 3 = mu along Z and fails Step 2 for the same
reason (budget 0 with chi(S') = 0 forces d = m = mu).

## 5. New restrictions at the end (Theorems 4 and 5)

Let B_R be a large ball, X_core = pi^{-1}(B_R), Sigma = pi^{-1}(S^3_R) its
boundary (the *full end*: all sheets filled, missing curves included). Sigma
is the rho_infty-branched cover of S^3_R along the link at infinity L_infty of
Gamma, so it is determined by rho alone: no retained labels and no framings
(contrast torsion note 17 Section 9, where the missing-filling slopes of the
retained end Z_can are not determined by rho). Let Y be a smooth projective
compactification of a resolution X~ of X, isomorphic over X_reg, with SNC
boundary; D = Y \ C^2 = D_inf u Z~ u Exc, where D_inf = Y \ X~ and Exc lies
over the singular points of X. Theorem A's proof gives H^1(D; Q) = 0 and all
components rational.

**Theorem 4 (AUTHOR-PROOF).** (a) H_2(X~; Z) = D_inf^perp in H_2(Y; Z), of
rank s + #Exc, and its intersection form is negative definite. (b) X~ is simply
connected. (c) Sigma is connected and a rational homology sphere, and
H_1(Sigma; Z) = coker(M), M the Gram matrix of H_2(X~; Z).

*Proof.* (a) H_2(D; Z) = H_2(Y; Z) because H_*(Y, D) = H^{4-*}(C^2); so the
components of D form a Z-basis of H_2(Y). D_inf is a tree of rational curves
(subcurve of D, H^1 = 0 by the argument of Theorem A (A1)), so Lefschetz
duality gives H_2(X~) = H^2(Y, D_inf) = ker(H^2(Y) -> H^2(D_inf)) =
D_inf^perp. The composite Y -> Xbar -> P^2 (Xbar the normalization of P^2 in
C(x,y)) is generically finite of degree mu and D_inf is the support of the
pullback of the line at infinity; that pullback has self-intersection mu > 0.
By Hodge index its orthogonal complement, which contains D_inf^perp, is
negative definite. Rank: #D - #D_inf. (b) C^2 is dense in X~ with complement
a curve, so pi_1(C^2) = 1 surjects onto pi_1(X~). (c) D_inf supports the
pullback of an ample divisor under a finite map to the normal Xbar, then a
total transform under a birational morphism with connected fibres, so it is
connected (Hartshorne III.7.9 and Zariski's main theorem): X has one end.
H_1(X~) = 0 and H_2 is free, so the pair sequence gives
H_1(Sigma) = coker(H_2(X~) -> Hom(H_2(X~), Z)) = coker M, finite by (a). QED.

**Corollary 4.1.** For a curve Gamma whose link at infinity is a torus knot
(or a Seifert link), Sigma is Seifert fibred and b_1(Sigma) >= 2 g(base), so
the base of the filled end has genus 0 (the planar-dessin condition of torsion
notes 17-18). This is the part of note 17 that survived audit C/58 (its item
(ii)), now proved without the hypothesis that no missing filling runs along
the fibre slope: in Sigma every torus is filled along a lifted meridian.

Theorem 4 uses algebraicity (a projective compactification, Hodge index).
It is not a multiplicity budget. On the 28 B_4 covers of index <= 10 with a
fixed sheet it excludes nothing (Section 6): all have Sigma a rational
homology sphere, in agreement with the genus-0 column of note 17's log. The
integral refinement has teeth:

**Theorem 5 (p-rank inequality; AUTHOR-PROOF).** For every prime p,

    d_p H_1(Sigma; Z)  <=  s + sum_x d_p H_1(L_x; Z),

where d_p(A) = dim_{F_p}(A (x) F_p), the sum runs over the points x of X over
the singular points of Gamma, and L_x is the link of X at x, i.e. the branched
cover of the local link of Gamma at pi(x) with the monodromy of the G_P-orbit
of x. Moreover s <= min(#peripheral orbits at infinity,
s_0 + mu - 1 - sum_{e_O >= 2} e_O), where the peripheral orbits are the
orbits of the peripheral groups of the components of L_infty, e_O is the
meridian cycle length on O, and s_0 = #{O : e_O >= 2}.

*Proof.* X is smooth over the smooth points of Gamma (local model
(z,w) -> (z^m, w)), and over C^2. So Exc lies over the singular points of
Gamma, and each Exc_x is a tree of rational curves whose Gram matrix
Lambda_x presents H_1(L_x) (plumbing; its neighbourhood is simply connected).
The Exc components are members of the Z-basis of H_2(Y), so
Lambda_E = (+)_x Lambda_x is a primitive sublattice of H_2(X~) = D_inf^perp,
of corank s. In a basis extending one of Lambda_E, the Gram matrix M has the
block-diagonal M_E as a principal submatrix. Hence
d_p coker M = r - rank_p M <= r - rank_p M_E = s + sum_x d_p coker Lambda_x.
Apply Theorem 4(c). For the bound on s: Z_i is homeomorphic to C (Theorem A),
so it meets Sigma in exactly one circle, one peripheral orbit O with
e_O = m_i; distinct Z_i give distinct orbits, and every orbit with e_O >= 2 is
ramified, hence missing. Then (B) gives sum m_i <= mu - 1. QED.

Every quantity except s is computable from rho (Sigma from rho_infty, L_x from
the local groups). Nothing here is a multiplicity count: the inequality comes
from the integral lattice of the resolved core, which is where algebraicity
(the compactification Y, primitivity of Exc) enters. For the punctured-plane
controls X = C^2 and Sigma = S^3, so they satisfy it trivially; it is a
necessary condition with independent discriminating power, not yet an
obstruction.

## 6. Exact computations on the B_4 family

Curve: the swallowtail section h = {disc_t(t^4 + t^2 + a t + b) = 0}, whose
complement group is used as B_4 in the torsion lane (notes 13, 14, 17, 19).
`check_swallowtail.sage` verifies: three singular points, two with a double
tangent line (the triple-root points (t-r)^3 (t+3r), classical A_2 cusps) and
one node (two double roots); weighted leading form 256 b^3 - 27 a^4, so the
link at infinity is T(3,4). The braid data used below are the classical
root-braid identifications recorded in those notes (author level there, not
re-derived here): meridian s1; local group at each cusp conjugate to
<s1, s2>; at the node conjugate to <s1, s3>; at infinity x = s1 s2 s3 s1,
y = s1 s2 s3, meridian y^{-1} x = s1, fibre class y^4. The results below are
EXACT-COMPUTATION-SCOPED and CONDITIONAL on these identifications.

Enumeration: all 28 transitive B_4-actions of index <= 10 in which s1 fixes a
sheet (GAP LowIndexSubgroupsFpGroup; the same 28 as note 17's log).

| test | method | result |
|---|---|---|
| H_1(Sigma), full end | A: GAP Reidemeister-Schreier (`full_end_gap.g`); B: Fox calculus + SNF (`full_end_fox.py`); C: Seifert base genus from orbit counts | all three agree on all 28; every Sigma is a rational homology sphere (torsion only), base genus 0 |
| controls for A and B | double covers of Hopf link and 2-unlink, 2- and 3-fold covers of the trefoil | Z/2, Z, Z/3, 0 (RP^3, S^1 x S^2, L(3,1), S^3), as classical |
| Theorem 4 | | excludes 0 of 28 |
| Theorem 5 (`prank_test.py`) | local links by the same Fox code on each local orbit | **excludes 13 of 28**, all at p = 2 |

Examples of Theorem 5 exclusions: cover 13 (mu = 7, s1 of type (6,1)): H_1(Sigma)
= (Z/2)^3 + Z/7, s = 1 (one peripheral orbit with e = 6 exhausts the budget),
local links: Z/7 over each cusp, Z/2 + Z/3 over the node; 3 > 1 + 0 + 1.
Cover 15 (mu = 10, type (9,1)): H_1(Sigma) has 2-rank 5, s = 1, local 2-ranks
1 + 1 + 0; 5 > 3. The 15 survivors include cover 14 (mu = 9, type (8,1)) with
2-rank 5 <= 1 + 2*2 + 1.

Scope: these 28 covers were already excluded by T1 (torsion note 19: no cover
of index <= 13 passes T1). The point of the computation is independence: the
p-rank inequality uses neither the retained labels, nor normal generation,
nor the framings, and it is not a multiplicity budget (T5). The base-genus
condition of note 17, also computable from rho alone, excluded none of these
covers; the p-rank inequality excludes covers that pass both it and the
budget.

## 7. Controls: where each step fails

- **Punctured-plane controls** (S' = C^* x C, pi(z,w) = (z^m + w^2 + w^3, w),
  and the Whitney map). Theorem 0 is consistent with them: for the Whitney
  map (conical cusp, rho onto S_3) the retained filling is S' = C x C^*, with
  H_1 = Z, exactly as Theorem 0 predicts; for the smooth branch curve
  {u = v^2 + v^3} Theorem 0 does not apply. Theorem 2 fails at its first line: the budget is
  mu - chi(S') - sum m_i with chi(S') = 0, so transitive local groups occur
  (d = m = mu along Z; d = 3 at the Whitney cusp). Theorem 3 fails at Step 1
  and Step 2 for the same reason. Theorems 4-5 hold there trivially (X = C^2).
- **Briancon.** A single polynomial with nowhere vanishing gradient has no
  mate, so there is no finite map, no rho and no normalizer. Every statement
  here consumes the mate through pi. Nothing is claimed about Briancon.
- **C3 control** (`docs/control-normalization.md`: a map C^3 -> C^3 with
  constant Jacobian -2, degree 3 and a collision). Theorem 1 holds verbatim
  (a transitive rho exists). Theorem 2 fails because (B) needs
  chi(Z_i) = 1, which is Theorem A (A3); in dimension three H^1_c(Z) = 0 does
  not force the missing surface to be a union of disjoint contractible pieces,
  and chi(Z) is unconstrained. Theorem 4 fails at Hodge index (b^+ = 1 is a
  surface statement), and Theorem 0's half-lives-half-dies step has no
  analogue for codimension-two links in a 5-manifold end.

## 8. First gap and next step

**What is proved.** Theorem 0 (topological, all mu, conical curves); exact
mu = 3 without Abhyankar-Moh and without smoothness of the branch curve; the
full end Sigma is a rational homology sphere bounding a simply connected
negative definite core; and the framing-free p-rank inequality, which has
exclusion power beyond the budget on the B_4 family.

**First gap.** No restriction here is known to exclude *every* rho for a
general polynomial curve. Theorem 5 is a finite test per (Gamma, rho), and
survivors exist in the B_4 family at index <= 10 (15 of 28, all killed by T1
separately). A universal argument must bound the right side, i.e. show that
the local links L_x over Sing(Gamma) and the number s of missing curves cannot
supply the torsion that the end Sigma carries. No such bound is known. The
unknown framing matrix of the missing curves (an s x s negative definite
block, Theorem 4(a)) is the only free datum; Theorem 5 is what survives after
maximizing over it.

**Next step (smallest decisive one).** Use the full discriminant form, not
only p-ranks: the linking form of Sigma must be the discriminant form of a
negative definite lattice containing (+)_x Lambda_x primitively with corank
s. For s = 1 (the budget-saturated types (mu-1, 1)) this is an explicit
one-parameter family of rank-one extensions, decidable for each cover. Run it
on the 15 survivors and on the index <= 13 list; if the Burau degree-342 cover
(which passes T1) can be reached, test it there. Owner: Opus author, with an
independent Sonnet recomputation of Section 6 and a review of Theorems 4-5.

## 9. Reproduction

All files are in this directory. GAP 4 and Sage 10.9 (sirocco) as installed;
Python 3 with sympy.

    gap -q cp0_gap.g < /dev/null        # checkpoint 0, method A -> cp0_gap.out
    python3 cp0_fox.py                  # method B, compares; exit 0 on agreement
    gap -q full_end_gap.g < /dev/null   # full end, method A -> full_end_gap.out, full_end_perms.txt
    python3 full_end_fox.py             # methods B and C plus controls; exit 0 on agreement
    python3 prank_test.py               # Theorem 5 on the 28 B_4 covers
    sage check_swallowtail.sage         # singular points and weighted top form of h
    sage cp0_groups.sage                # regenerates the two presentations (sirocco)

Expected: `cp0_fox.py` prints `agree_with_GAP=True` for cusp and pair;
`full_end_fox.py` ends `B4 covers: 28, Sigma QHS: 28, all methods agree: True`;
`prank_test.py` ends `covers 28; excluded by Theorem 5 or budget: 13`.

Novelty: Theorem 0, Theorem 4 and Theorem 5 were not found in
`docs/literature.md`, the route ledger or the torsion-lane notes; no outside
literature search was made, so novelty is unassessed. Theorem 3 is Orevkov's
result (mu = 3) with a different closing step.
