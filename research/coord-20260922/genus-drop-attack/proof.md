# Genus drop in a Kaliman direction: localization at missing points and an exact budget

22 September 2026. Base revision `300393d44bb9b256b919e84f2ef10f372adfeaf0`.
Author: Opus frontier worker (genus-drop attack). No independent review.

Evidence status by item:

- Theorem A (missing-curve structure): AUTHOR-PROOF. It uses standard
  topology (Poincare duality for rational homology manifolds, Hamm/Artin
  vanishing) that was not re-read in this pass.
- Theorem B (degree-ramification identity): AUTHOR-PROOF, given Theorem A.
- Theorem C (uniform behaviour at infinity): CONDITIONAL on the quoted
  `CHAU04-T1` or `CHAU07-LINECOMP` (both QUOTED-CHECKED in
  `docs/literature-statements.yaml`).
- Theorem D (local and total genus-drop formulas): AUTHOR-PROOF, given
  Theorems A-C.
- Theorem E (no obstruction from the local data): AUTHOR-PROOF, with an
  EXACT-COMPUTATION-SCOPED check (`check_genus_drop_budget.sage`).
- The assigned goal, "no genus drop at any finite c": OPEN. Corollary D3
  shows it is EQUIVALENT to invertibility of the pair, so it is JC2
  itself in this direction and not a reduction.

## 0. Summary

Let (u,v) be a noninvertible Keller pair with Jac(u,v)=1. Assume every affine
fibre of u is irreducible (the reviewed Kaliman reselection,
`research/autonomous-20260922/connection-kaliman-restart/proof.md`, Section 1).
Let pi: X -> C^2 be the finite normalizer, with C^2 open in X, and put
Z = X \ C^2.

1. (A) Z is a disjoint union of unibranch curves Z_1..Z_s, each with affine
   normalization A^1. X is a rational homology manifold. The repository
   had the first half only under full-SNC boundary-homology hypotheses
   (`C_20260921_MISSING_BRANCH_SEPARATION`). Here it holds unconditionally
   for every open embedding of C^2 into a normal affine surface.
2. (B) mu - 1 = sum_i m_i + sum_{x in Z} (d_x - m_{i(x)}). Here m_i is the
   generic ramification index along Z_i and d_x >= m_i is the local degree
   of pi. All terms are nonnegative, so mu >= 1 + sum_i m_i.
3. (C) The degree of v on u^{-1}(c) is mu for every c. The number n of poles
   and their orders do not depend on c. Genus can therefore drop only at the
   finitely many missing points over the line u=c.
4. (D) Exact local genus-drop formula at a missing point p over u=c:
       2(g-g_c) = sum_p G_p,   G_p = r_p - d_p + e_p (m_i - 1) >= 0,
   where e_p is the local degree of u on Z_i at p and r_p is the number of
   branches of {u=c} at p. Genus drops only where X is singular or u is
   critical on X. Summing over all c gives the exact total
       2 sum_c (g - g_c) = 2g - 1 + s + n + sum_p (r_p - 1),
   where s is the number of components of Z. Consequently g >= 1: the
   genus-zero consumer is reproved independently. Moreover
   sum_c (g-g_c) >= g+1 > 0, which is stronger than the invariant-cycle
   lower bound g.
5. (E) The A_{m-1} vertical-tangency germ satisfies all the local data in
   (A)-(D) and gives a positive genus drop. Global controls on the punctured
   plane C^* x C satisfy every local and fibrewise property. They realize
   exactly the predicted drops. What separates them from the plane is only
   global: chi(S)=0 instead of 1, and pi(Z) is a copy of C (excluded in the
   plane by `CHAU07-LINECOMP`).

The first gap is therefore global. The local analysis produces exact
identities, (B) and (D5), but no inequality that contradicts them. Section 7
lists the remaining global levers.

## 1. Setting

S = C[x,y]. (u,v) satisfies Jac(u,v)=1, and every u^{-1}(c) is irreducible;
each fibre is smooth since du is nowhere zero. The pair is noninvertible.
Then the nonproper set A_f is nonempty (`CHAU07-EQ`), and the field degree
mu = [C(x,y):C(u,v)] is at least 2.

Let N be the integral closure of C[u,v] in C(x,y). An element of C(x,y)
integral over C[u,v] is integral over the normal ring S, hence lies in S.
Thus N is contained in S. By Zariski's main theorem for the quasi-finite map
C^2 -> A^2, C^2 = Spec S is an open subscheme of X = Spec N, and
pi: X -> A^2 is finite of degree mu. This X is the repository's "literal
finite normalizer".

Z := X \ C^2 with its reduced structure has pure dimension one. Suppose q were
an isolated point of Z. Then the regular functions x,y on C^2 extend over q,
because X is normal (S2). The morphism (x,y) composed with the inclusion into
C^2 u {q} agrees with the identity on the dense open C^2. By separatedness it
equals the identity, so q would lie in C^2, a contradiction.

Write Z = Z_1 u ... u Z_s. Z is nonempty; otherwise pi would be finite and
etale, hence an isomorphism. Let m_i >= 1 be the local degree of pi at a
general point of Z_i (its ramification index). For x in X let d_x be the
local topological degree of pi at x; d_x = 1 on C^2. For a finite map of a
normal surface onto a smooth one, sum_{x over y} d_x = mu for every y.
The curve A_f = pi(Z).

Controls use a surface S' in place of C^2: an open set of a normal affine X
that is finite over C^2 and etale on S'. Theorems A-B use S' = C^2
essentially, through chi and compactly supported cohomology.

## 2. Theorem A: structure of the missing curve

**Theorem A.** Let X be a normal affine surface containing C^2 as an open
subset, and let Z = X \ C^2. Then:

(A1) every singular point of X has a rational-homology-sphere link, so X is a
rational homology 4-manifold;
(A2) H^1_c(Z;Q) = 0;
(A3) the components Z_i of Z are pairwise disjoint and analytically
unibranch at every point. Each has normalization isomorphic to A^1, so each
is homeomorphic to C, and chi(X) = 1 + s.

*Proof.* (A1) Let Xbar be a normal projective compactification of X, and let
rho: Y -> Xbar be a resolution that is an isomorphism over the smooth open set
C^2. Then Y is a smooth projective rational surface, so H^1(Y;Q)=0. Let
D = Y \ C^2. The sequence H^1(Y) -> H^1(D) -> H^2_c(C^2) = 0 gives
H^1(D;Q) = 0.

Take a singular point q of X. It lies in Z, so its exceptional fibre E_q is a
closed subcurve of D. In the sequence H^1(D) -> H^1(E_q) -> H^2_c(D \ E_q)
-> H^2(D), the last map is injective: it sends the fundamental classes of the
components of D outside E_q to independent classes. Hence
H^1(E_q;Q) = 0.

Let T be a tubular neighbourhood of E_q, with boundary the link L. The
intersection form on H_2(T) is negative definite. Hence H_2(T) -> H_2(T,L)
is a rational isomorphism, and H_1(L;Q) = H_1(T;Q) = H_1(E_q;Q) = 0. A normal
surface point with a QHS link has the local rational homology of a smooth
point.

(A2) By (A1), Poincare duality gives H^1_c(X;Q) = H_3(X;Q). The latter is 0
because an affine (Stein) surface has the homotopy type of a CW complex of
real dimension at most 2. Hamm 1983 proves this; alternatively, Artin
vanishing for the perverse sheaf Q_X[2] gives the same. Now use the sequence
H^1_c(C^2) -> H^1_c(X) -> H^1_c(Z) -> H^2_c(C^2). Its two outer groups
vanish, so H^1_c(Z;Q) = H^1_c(X;Q) = 0.

(A3) Let nu: Zt -> Z be the normalization and r_z the number of branches at
z. The sheaf sequence 0 -> Q_Z -> nu_*Q_Zt -> (sum_z Q^{r_z-1})_z -> 0 gives

    0 = H^0_c(Zt) -> sum_z Q^{r_z - 1} -> H^1_c(Z) -> H^1_c(Zt) -> 0.

The first term vanishes because Z is affine, so it has no compact
components. By (A2), every r_z is 1 and H^1_c(Zt) = 0.

A point where two components meet has r_z >= 2, so the components are
disjoint. Each component of Zt is a smooth
affine curve with H^1_c = 0, hence has genus 0 and one puncture, and is A^1.
(Its rationality also follows from D being a union of rational curves.) nu is
a bijective finite map, hence a homeomorphism, and chi(Z) = s. Finally
chi(X) = chi(C^2) + chi(Z) = 1 + s. QED.

*Scope and controls.* The theorem needs H^*_c of the open set to be that of
C^2. Control: S' = C^* x C^* inside X = C^2 has Z equal to the two axes. They
meet at the origin, so the conclusion fails, as it must: H^2_c(S') is not 0.
No Keller hypothesis is used. Only (A3) consumers need the map pi.

## 3. Theorem B: the degree-ramification identity

**Theorem B.** In the setting of Section 1,

    mu - 1 = sum_{i=1}^s m_i + sum_{x in Z} (d_x - m_{i(x)}).        (B)

Every summand d_x - m_i is a nonnegative integer, and only finitely many are
nonzero. In particular mu >= 1 + sum_i m_i.

*Proof.* The finite map pi has finite fibres. Integrating the constructible
function y -> #pi^{-1}(y) against the Euler characteristic gives

    chi(X) = mu chi(C^2) - int_X (d_x - 1) dchi(x),

since #pi^{-1}(y) = mu - sum_{x over y}(d_x - 1). The integrand vanishes on
C^2, where pi is etale. On Z_i it equals m_i - 1 outside a finite set P_i.
Since chi(Z_i) = 1 (A3),

    int_{Z_i} (d-1) dchi = (m_i - 1) + sum_{x in P_i} (d_x - m_i).

Now substitute chi(X) = 1 + s from (A3) and chi(C^2) = 1.

Nonnegativity: take x in Z_i and y' a general point of pi(Z_i) near pi(x).
Some point of Z_i near x lies over y' and has local degree m_i. The local
degrees near x over y' add up to d_x, so d_x >= m_i. QED.

*Corollaries.*

- (B1) Some m_i >= 2. Otherwise pi would be unramified in codimension one over
  the smooth A^2. By Zariski-Nagata purity pi would then be etale, hence
  trivial, since pi_1(C^2) = 1. Therefore mu >= 3; mu = 2 is recovered.
- (B2) If mu = 3, then Z is a single A^1-curve with m = 2, and d_x = 2 at
  every x in Z.
- (B3) Over a general point of a component Gamma_j of A_f, mu equals
  f_j + sum_{Z_i -> Gamma_j} m_i deg(Z_i -> Gamma_j). Here f_j >= 0 counts
  the points of C^2 over that point. If A_f is irreducible, (B) becomes

      f + sum_i m_i (deg(Z_i -> Gamma) - 1) - 1 = total excess >= 0.

  So there is either a proper sheet over A_f or some missing curve maps
  non-birationally to A_f.

*Control.* On S' = C^2 \ {3z^2 + w = 0}, take pi(z,w) = (z^3 + wz, w). The
general form of (B) is sum (d-m) = mu - chi(S') - sum m_i chi(Z_i), which
here predicts 3 - 0 - 2 = 1. The Whitney cusp at the origin has d = 3 and
m = 2, which accounts for the full excess. The script verifies the local
degrees by exact factorization, including the symbolic identity
T^3 - 3 z0^2 T + 2 z0^3 = (T - z0)^2 (T + 2 z0).

## 4. Theorem C: nothing happens at v = infinity

**Theorem C** (conditional on `CHAU04-T1`, or on (A3) plus `CHAU07-LINECOMP`).
The projection A_f -> C, (u,v) -> u, is finite. Consequently, for every
compact K in C there is R with A_f disjoint from K x {|v| >= R}. Over that set
pi is an unramified mu-sheeted covering. Hence:

(C1) deg(v|u^{-1}(c)) = mu for every c, including atypical c;
(C2) the number n of poles of v on the compactified fibre Fbar_c, and the
     multiset of their orders, is independent of c;
(C3) u: X -> C is topologically trivial near infinity over every compact
     K. All changes of the fibres Chat_c = pi^{-1}({c} x C) are local
     at the finitely many points of Z over u = c.

*Proof.* Route 1. A generic linear change of the SOURCE coordinates arranges
deg u = deg_y u and deg v = deg_y v. It changes neither X, A_f nor the
u-fibres. `CHAU04-T1` then parametrizes each component of A_f as
s -> (A s^{md} + ..., B s^{me} + ...) with md >= 1. Route 2. By (A3) each
Z_i has normalization A^1, so pi(Z_i) is the image of s -> (U(s), V(s)) with
U, V polynomials. If U were constant, pi(Z_i) would be a vertical affine line,
excluded by `CHAU07-LINECOMP`. Either way u restricted to A_f is proper.

Over K x {|v| >= R}, pi is a finite etale covering of a product of K with an
annulus-exterior, trivial along K. This gives (C3). The fibre of v on
Chat_c over a general w in {|v| > R} has mu points, and the loop |v| = R has
conjugate monodromy for all c in K, which gives (C1) and (C2). QED.

(C1)-(C2) answer the coordinator's tool (a): at genus drop, neither the
degree of v nor the pole structure changes. Only the finite punctures change.

## 5. Theorem D: the exact genus-drop formulas

Fix c. Let P_c be the finite set of points of Z with u = c; it is finite
because u|Z_i is nonconstant by Theorem C. For p in P_c, lying on Z_i,
choose the following data. Let b = v(p) and choose a polydisc
U = {|u-c| < delta, |v-b| < eps}. Let V be the connected component of
pi^{-1}(U) containing p; take eps small and delta << eps so that pi^{-1}(p)
meets V only in p and A_f misses {|u-c| <= delta, |v-b| = eps}. Put:

- d = d_p = deg(pi|V);
- e = e_p = the local degree of u on the unibranch germ (Z_i, p);
- r = r_p = the number of branches at p of the reduced curve
  Chat_c = {u = c};
- M = M_t = V n {u = t} for 0 < |t - c| < delta.

**Theorem D.** Under Section 1 and Theorems A and C:

(D1) chi(M) = d - e(m_i - 1), and M is a compact surface with exactly r
     boundary circles;
(D2) 2(g - g_c) = sum_{p in P_c} G_p with G_p = r - d + e(m_i - 1) >= 0.
     G_p = 0 if X is smooth at p and d(u|X)(p) != 0, so genus can drop only
     at singular points of X on Z or at critical points of u|X_reg on Z;
(D3) lambda_c := chi(F_c) - chi(F_gen) = sum_{p in P_c} (e_p m_i - d_p).
     The punctures change by k - k_c = sum (e_p - r_p);
(D4) with d_p = m_i and r_p = 1, G_p = (e_p - 1)(m_i - 1). A critical
     point of u|Z_i on a ramified curve with no excess always drops genus;
(D5) summing over all c,
         2 sum_c (g - g_c) = 2g - 1 + s + n + sum_{p in Z} (r_p - 1).

*Proof.* (D1) M -> D_t := U n {u=t} is a finite branched covering of degree
d. It is etale off Z. By (A3), V n Z = V n Z_i, and Z_i n M consists of e
points. For t != c they are general points of Z_i, where pi is the standard
cyclic cover (z,w) -> (z^{m_i}, w) over a smooth branch transverse to
{u = t}. The transversality holds because u o nu has nonzero derivative there.
Each such point is therefore ramified of index m_i on M. Riemann-Hurwitz over
a disc gives chi(M) = d - e(m_i - 1).

The boundary covering of the circle |v-b| = eps is unbranched for all
|t - c| <= delta. So it is the same covering as over D_c. Over D_c the only
branch value is p and its only preimage in V is p. Hence V n Chat_c is a
cone, r discs glued at p, with r boundary circles.

(D2) By (C3) and the choice of polydiscs, u is trivial on the complement of
the sets V near u = c. There the points of pi^{-1}(U) in C^2 lie on proper
sheets, which are copies of U. Cut and paste gives
chi(Fbar_t) = chi(Fbar_c) - sum r_p + sum chi(M_p). The Kaliman hypothesis
makes both compact curves connected, so

    2(g - g_c) = sum (r_p - chi(M_p)) = sum G_p.

Every component of M maps onto D_t and so has b >= 1 boundary circles;
r - chi(M) = sum over components of (2 gamma + 2b - 2) >= 0. If X is smooth
at p and u is a local coordinate, then M is a disc, r = 1 and G = 0.

(D3) Locally, F_c contributes r punctured discs (chi 0) and F_t contributes
M minus e points. Hence lambda_c = sum (e - chi(M)) = sum (e m_i - d).
(D4) is immediate.

(D5) Sum G_p over all p. Only finitely many terms are nonzero, since
general points have (d,e,r) = (m_i,1,1). Then

    sum_p G_p = sum_p (r_p - 1) + sum_i [ -sum_{P_i} (d - m_i)
                + (m_i - 1) sum_{P_i} (e - 1) ].

Z_i is unibranch with normalization A^1, so u o nu is a polynomial of degree
zeta_i := deg(u|Z_i), and sum_{P_i} (e - 1) = zeta_i - 1. Use (B) for the
d-terms. Riemann-Hurwitz for v on a general Fbar_t, together with (C), gives

    2g - 2 = -mu - n + sum_i (m_i - 1) zeta_i,                   (RH)

because the finite punctures are the points of Z n Chat_t, ramified m_i.
Substituting both yields (D5). QED.

**Corollary D1 (genus zero, reproved).** A noninvertible Kaliman direction has
g >= 1. If g = 0, the left side of (D5) is 0, since g_c <= g by
(D2). The right side is at least -1 + 1 + 1 = 1, because s >= 1 and
n >= 1 (v is nonconstant on F_t, so it has a pole). This recovers the
Razar/Nemethi-Sigray genus-zero consumer by an independent route, which
uses `CHAU04-T1`.

**Corollary D2.** sum_c (g - g_c) >= g + 1 (integrality). This strengthens
the invariant-cycle bound sum (g - g_c) >= g of
`research/coord-20260922/no-slack-genus-drop/proof.md`, Corollary C. That
file is another worker's and has not been reviewed.

**Corollary D3 (equivalence).** For a Keller pair in a Kaliman direction,
"no finite c has g_c < g" holds iff the pair is invertible. An automorphism's
first coordinate has fibres C. Conversely, noninvertibility forces a drop by
D2. So the assigned goal is JC2 itself in this direction.

## 6. Theorem E: the local data impose no obstruction

**Theorem E.** Fix m >= 2. On the germ V = (C^2,0) with coordinates (z,w),
let Z = {z = 0} and

    pi(z,w) = (u,v) = (c + z^m + w^2, b + w).

Then pi is finite of degree d = m, etale off Z, and ramified with index m
along the smooth, unibranch curve Z. The germ X = V is smooth, so it has a
QHS link, and d = m, so there is no excess in (B). The form
pi^*(du ^ dv) = m z^{m-1} dz ^ dw vanishes to order m-1 along Z. That is the
order of dx ^ dy along a boundary curve obtained after m+2 successive free
blow-ups of P^2 at infinity, so the 2-form order gives no obstruction either.
The branch curve {u - c = (v - b)^2} is tangent to the vertical line u = c.
Here e = 2 and r = gcd(m,2), so

    G = gcd(m,2) + m - 2 >= 1,

and the germ produces a genuine genus drop. Every hypothesis used in
Theorems A-D is satisfied. A contradiction must therefore come from global
data.

*Global punctured-plane controls* (`check_genus_drop_budget.sage`, output
`ALL OK`). Take S' = C^* x C, X = C^2 and pi(z,w) = (z^m + w^2 + w^3, w) for
m = 2..6. Every u-fibre is smooth and irreducible in S'. v is etale on the
fibres, since u, v have constant Jacobian relative to the nowhere-zero form
m z^{m-1} dz ^ dw on S'. deg v = m on every fibre, and the poles are
constant. u|Z = w^2 + w^3 has critical values 0 and 4/27.

The oracle is Singular `genus()` on projective closures, plus a local
Milnor number in `ds` ordering. For each m, the genus drops at both values by
exactly G/2, with G from (D2), and the local Milnor number equals
1 - d + e(m-1) = 2 gamma + r - 1 (D1). Hand check of the (D5) analogue,
2 sum (g-g_c) = sum (r-1) + chi(S') + s - 2 + 2g + n with chi(S') = 0 and
n = gcd(m,3): it holds for m = 2..6. For example, m = 4 gives g = 3,
g_c = 1, 1 and 8 = 2 + 0 + 1 - 2 + 6 + 1.

The only differences from a plane Keller pair are these: chi(S') = 0,
which shifts (B) and (D5) by -1, and pi(Z) = {u = v^2 + v^3}, which is a
copy of C, so the control's non-proper set has an affine-line component. For
plane Keller maps `CHAU07-LINECOMP` excludes such a component. Hence (B) and
(D5), which use chi(C^2) = 1 and Theorem A, are exactly where the plane
enters. So far they are identities, not contradictions.

## 7. First gap and the remaining global levers

The first gap: no available inequality bounds the total drop
sum_c (g - g_c) from above, or bounds sum_p (r_p - 1) or the excess in (B),
in a way incompatible with (D5) and (B). Every relation derived here is an
exact identity satisfied by some hypothetical local data. The coordinator's
tools (a)-(d) all reduce to them: (a) is (C1)-(C2) plus (D3); (b), the escape
of vanishing cycles, is M_p collapsing onto p in Z; (c), the boundary
over c, consists of the exceptional trees of the QHS points of X in Chat_c;
(d), the joint map, is exactly pi with (B).

The most decisive next tasks:

1. Upper bound per point. Prove for Keller data that at every p in Z,
   G_p <= (something forcing sum_p G_p < 2g - 1 + s + n + sum (r-1)), or that
   the excess in (B) is bounded below by the local drops. One candidate
   compares the Milnor fibre M_p with the vanishing of dx ^ dy along the
   exceptional tree of p (order >= 1 on contracted curves, m_i - 1 on Z_i).
2. Intersection theory on the compact rational homology manifold Xbar, the
   normalization of P^1 x P^1 in C(x,y). By the argument of (A1), all its
   singularities have QHS links. b_2(Xbar) equals the number of curves in
   Xbar \ C^2, and b^+ = 1. The fibre classes F, G satisfy F^2 = G^2 = 0 and
   F.G = mu, and K = -2F - 2G + R with R = sum (m_i - 1) Zbar_i plus terms at
   infinity. The Hodge index theorem gives Zbar_i^2 <= 2 zeta_i eta_i / mu,
   where eta_i = deg(v|Z_i). Equality holds only if Zbar_i is numerically a
   combination of F and G. A Noether-type formula on the resolution with the (B) budget is an
   untested lever.
3. (B3) at mu = 3. Orevkov's classical mu = 3 theorem should follow from
   (B2) plus one more global fact. Checking this would calibrate the method.
   It needs the actual Orevkov statement, which is not imported here.

Novelty: Theorem A is classical in spirit (compare Borisov's separation
statement cited in
`research/frontier-parallel-20260921/T123/higher-singularities/01-local-branch-budget.md`).
The identity (B) and the formulas (D2)-(D5) were not found in
`docs/literature.md`. No literature search beyond the repository was made,
so novelty is unassessed.

## 8. Reproduction

    cd research/coord-20260922/genus-drop-attack && sage check_genus_drop_budget.sage

Sage 10.9 with Singular (`normal.lib`, `sing.lib`). Expected final line:
`ALL OK`. The script checks (D2) and the local Milnor identity for
m = 2..6, and (B) with an excess point, on non-plane controls only. It does
not and cannot test a plane Keller counterexample.
