# Fresh independent review: Lemma LAT, Lemma CONN, application EX (R7(v) sole-active A_6, d=10 and d=20)

## Card
- VERDICT: INDEPENDENT-PASS-WITH-SCOPE for LAT (general), CONN (case (i) at every d) and EX (the whole datum at reduced d=10 and d=20).
- Scope: an actual plane Keller map in the bb7 SA3 datum pinned by Thm PIN (r=3, mu=6, image A_6), where d is the y-degree on W after triangular moves (3 does not divide d, 5 divides d). PIN, SA3/MG and Thm A are all IPWS, so there is no condition beyond PIN's reviewed scope. RF (unreviewed) carries no load.
- Local groups: H_1(link) = Z/(2n/3), finite, for every transitive 3-cycle rep of T(2,n) on 4 points, n = 3 mod 6, 3 <= n <= 39. This is now confirmed by a third engine on a different code path (covering 2-complex plus a hand-written Smith form, calibrated on three known manifolds). Status: EXACT-COMPUTATION-SCOPED.
- Plane-specific input: (U), the unimodular boundary lattice of C^2 (Ramanujam), plus PIN's plane cusp monodromy. The controls fail exactly there.
- No bad bridge found. Minor notes are in s.4. None of them changes the verdict.
- Reviewer extension (single engine, evidence only, not promoted): Z/(2n/3) holds for every n = 3 mod 6 up to 201, which covers every admissible cusp for reduced d <= 102.
- FIRST GAP (unchanged): an all-n proof of "H_1 finite of even order". A repair route is in s.4.
- R7(v) stays OPEN for reduced d >= 25. Novelty: the registry grep finds no prior LAT/EX record. Not certified.
- Base 6f745727. sha256/16: proof e237a2011a6a6cbe, link_h1.g 93b70b6b518663a2, link_h1_more.g 547acf2fb598bb4c, link_h1_rs.py 136e38f48318c7a9, cusp_local_rep.py 2774f08f4a24a180.
- Reviewer files: review-opus/cover_chain_oracle.py(.log) and ext_run.py(.log), each under 2 s.

## 1. LAT, reconstructed
Y is normal and contains X = C^2 with Y \ X = Z irreducible. Take a resolution Y~ that is an isomorphism over Sing(Y)^c, and a smooth
projective V that contains Y~ as an open set. Put D = V \ C^2, a compact curve of pure dimension 1. Lefschetz duality gives
H_k(V,D) = H^{4-k}(C^2) = 0 for k = 2, 3. So H_2(D) = Z^{#comp} maps isomorphically onto H_2(V), which is therefore free.
Poincare duality then makes the Gram matrix G of the D-components unimodular. That is (U).
The components of D are: the closure of Zb, the curves of each Gamma_i, and the curves inside V \ Y~. The last kind are disjoint from Gamma_i,
because Gamma_i is contained in Y~. The Gamma_i are pairwise disjoint.
Take lambda = sum_i lambda_i with lambda_i in L_i (x) Q and lambda_i.L_i in Z. Then lambda pairs integrally with every Gamma-curve and
pairs to 0 with every curve at infinity. If in addition lambda.Zb is in Z, then lambda is in N^* = N. Since lambda is supported on the
Gamma-curves, its coefficients are integers. So (+)_i L_i^*/L_i -> Q/Z, lambda |-> lambda.Zb, is injective. PASS.
The argument also works for any subset of the singular points, so EX needs no census of the other singular points of Y.
Also: A(z) = coker G_Gamma, and it equals H_1(link) when H_1(link) is finite, from 0 -> coker G -> H_1(link) -> H_1(Gamma) -> 0.
Sanity check: on P(1,a,b) \ {x=0}, the lemma forces gcd(a,b) = 1, which is well-formedness.

## 2. EX, reconstructed
PIN (P2) gives u = 0, and SA3 gives f = 1, so Y \ X = Z. By purity, the branch locus of the degree-6 map Y -> A^2 is W. At the two
critical places t = +-1, the curve W is a unibranch A_2m cusp with n = 2m+1 = 3 mod 6. No other branch passes through it (PIN (P2)(b);
PIN review, Correction 1). The germ (Y, z_+-) is the normal branched cover over the ball, cut out by the orbit O with |O| = 4.
The local image is A_4, and the meridians act as 3-cycles. So the link is the 4-fold branched cover of S^3 along T(2,n), and every such
rep is enumerated. The germ z_+- is not in X (it is ramified), so it lies on Z. z_+ and z_- lie over x = 2 and x = -2, so they are distinct.
Cusp range, checked. The single place at infinity is (s^{d-3} unit, s^d unit) at [0:1:0]. Because 3 does not divide d, it has one
characteristic pair and delta = (d-4)(d-1)/2. Genus 0 then gives affine delta = d-1, so m_+ + m_- <= d-1 and n <= 2d-3.
(The collision forced by [T3] sharpens this to n <= 2d-5, but that is not needed.) At d=10, n is in {3,9,15}. At d=20, n <= 33.
A(z_+) + A(z_-) contains (Z/2)^2, which contradicts LAT. PASS at d = 10 and d = 20. EX never uses RF's dichotomy.

## 3. Computation: independent oracle
cover_chain_oracle.py does not use GAP, sympy or Schreier generators. It builds the covering 2-complex directly: vertices are sheets,
edges are e_{x,s}, and the 2-cells are lifts of w1 w2^{-1}. It adds one meridian 1-cycle per <a>-orbit and per <b>-orbit, and computes
H_1 = coker(d2') minus the free summand Z^{N-1}. Calibration: 2-fold cover of T(2,5) -> Z/5 (L(5,1)); 3-fold dihedral cover of the
trefoil -> 0 (S^3); 3-fold cyclic cover of the trefoil -> (Z/2)^2. All three are correct.
Results: 24 transitive reps for each n = 3 mod 6, none for the other odd n up to 51. H_1 = Z/2, Z/6, Z/10, ..., Z/26 for n = 3, ..., 39,
with free rank 0. This agrees with link_h1_more.log and link_h1_rs.log. ext_run.py finds Z/(2n/3) for all n = 57, ..., 201.
Section 3's (L) uniqueness argument is not load-bearing, because the engines enumerate every rep. Its case split (ab of order
1, 2 or 3 in A_4) is correct.

## 4. Notes (non-blocking)
(a) CONN, reconstructed. Y' is the normalization of F_1 in C(X). The strict transform of W meets E only at q_oo (the tangent at
[0:1:0] is the line at infinity), so over a finite q_c the branch locus is E alone. By Abhyankar, the germs of Y' over q_c are smooth,
and each carries one irreducible fibre germ. The generic Y_c is connected (PIN (P0), IPWS). Zariski/Stein then makes every Y_c connected.
A fibre component with F|C1 proper onto L_c is closed and open in Y_c: it is disjoint from Z, and the fibres of P are smooth. PASS.
CONN is self-contained. It excludes RF's case (i) configuration without using RF's proof.
(b) The status line "CONDITIONAL on PIN at its reviewed scope" should read: scoped to PIN's IPWS datum. PIN is reviewed, so no open
condition remains.
(c) Repair route for FIRST GAP. The relator columns of the covering complex are affine in q = (n-3)/6, because (ab)^3 lifts to
closed loops. A Smith form over Z[q] with care at special q, or the Seifert invariants of the branched cover, would give all n and hence
every d. The k-fold pullback sketch in s.3 is unreviewed and was not used.
(d) Controls. For C x C*, H^1 != 0 makes H_3(V,D) nonzero and G degenerate, so it fails at (U). For the fold, the monodromy is S_3 by
transpositions, so it fails at (L). The Danielewski and Briancon controls have no pencil or no Y. For the 3D control, the normalization
is smooth (control-normalization.md), there are no singular points and no curve lattice, so EX is vacuous. The argument does not prove
any control invertible.
