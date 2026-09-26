# Row 8c, (N)/(1,9) leaf at j=2, mu>54: the complementary regions of the (J2) survivors are knot exteriors of the V~_1 core, and a Seifert outer piece pins o=9d (bb4, checkpoint not reached)

- CLAIM: In either surviving (J2) pattern (a=3, inner {R9,R9,M36}, outer (1,1,4) or (1,2,3)), let W_k be the region with q_k = +-6 mod 13 and W_k' the one with q_k' = 1.
  (S) W_k' is a solid torus; Z_k := S3 - int W_k is a solid torus whose core K is the core of V~_1; Q~ u inner fills u W_k' is T^2 x I (fibred by h~_2); W_k = E(K).
  (K) If K is knotted and R^+ (the lifted P_1 piece R~ at T~'_k, with its inner fills and every solid-torus region beyond its other T-lifts) is Seifert with
  incompressible boundary, then o_k = 9 d_k, d_k in {2,3}, and (Lam_k, F mu_K) is unique up to sign: d=2: Lam=<(18,0),(8,1)>, F mu_K=(16,11);
  d=3: Lam=<(9,0),(1,3)>, F mu_K=(23,15). Corollary: this sub-case is impossible for d_k in {1,4}, so in pattern (1,1,4) the +-6 region is never such a
  knot exterior. PATTERN (1,2,3) IS NOT DECIDED: the pinned d=3 (and d=2) data survive, and the unknotted and collapsed-R^+ cases are untouched.
- STATUS: (S), (K) AUTHOR-PROOF on (J2)/(L) (IPWS) + QUOTED 3-manifold facts (s.1). (K)'s arithmetic is EXACT-COMPUTATION-SCOPED by two paths: hand solution
  (s.2) and an independent brute-force lattice and slope search (check_knotslope.py/.log). No review. Row 8c and JC2 remain OPEN.
- BASE: 1e5f3526 (clean tree; only this directory written).
- CELL: FA/08 row 8c; FA/11 s.3 RED (a) (j=2 leaf, mu>54); FA/11 s.5 attack 2.
- MECHANISM: the two-level classification (U) is replaced at its first step by knot theory in the source S3. Alexander's torus theorem forces the q=1 region
  to be a solid torus, so the other region is the exterior of the V~_1 core. The Seifert fibre of the adjacent lifted P_1 piece is then the cabling slope
  pq mu + lambda, and the lattice fact |h~_1.h~_2| = 5o/d is read modulo 13.
- DEPENDS-ON: (J2) Steps 1-4 (IPWS, bb3-r8c-B-review); (L) and s.4 lattice fact d | 5o (IPWS, bb3-r8c-B-orbit-bound + review-opus); Q27 (IPWS). QUOTED:
  Alexander torus theorem; Heil (fibre-slope filling); Seifert-fibred JSJ pieces at the boundary of a knot exterior are torus-knot exteriors, cable spaces or
  composing spaces, with boundary fibre slope pq mu + lambda or mu (Budney, Enseign. Math. 2006; Jaco-Shalen, Johannson); uniqueness of Seifert fibrations.
- CONTROLS (failing line): C*xC: dW = S1xS2, so Alexander fails at (S) step 1 (tori need not bound solid tori). Danielewski A2->Y_(l+1): no plane target, so
  no P_1, h_1 or lattice, and (K) is void. Fold cusp W=(z^3+wz,w): finite map, no non-properness curve and no Keller fill menu, so the (J2) input of (S) fails.
  Briancon: no mate, no F. 3D control (docs/control-normalization.md): link S5, no JSJ tori, so (S) is void. RK maps: dW_X != S3, so (S) step 1 fails.
  Seifert counter-model S3 = V(13,2) u V(6,-1) (bb1/bb3): it has an unknotted W_3, so it lies in case (U0) below. (K) does not touch it, and it is consistent.
- FIRST GAP: three cases remain at the +-6 region: (U0) K unknotted (W_k a solid torus); (Kc) R^+ collapses (T^2 x I, or reducible through a fibre-slope fill),
  so the outer JSJ piece lies beyond a P_2-lift; (Kp) the pinned knotted data of (K) at d=2,3. For (Kp), F mu_K must be computed from the actual Q~ transport.
  Next checkpoint: enumerate the Q~ realisations of pattern (1,2,3) and test F mu_K on T~'_3 against +-(23,15).

## 0. Setting and notation (inputs only)
Coordinates of counter-model B (bb3 orbit-bound s.1): h_1=(3,2), h_2=(2,3), V_1 meridian (0,1), |det(h_1,h_2)|=5. On an outer torus T~'_k of Q~ with base degree d
(from the Q~ side), Lam_k = F_*H_1(T~'_k) has index 9d, F h~_2 = 9h_2 with h_2 of order 9, F h~_1 = o h_1 with o = o(R~) the fibre degree of the lifted P_1
piece R~ across T~'_k, and u.w = det(Fu,Fw)/9d. Then |h~_1.h~_2| = 5o/d and d | 5o (IPWS). M' = V~_1 u Q~ u inner fills is Seifert (fibre h~_2) over an annulus
with one cone 13 (the V~_1 core), boundary T~'_2 u T~'_3 (a=3). (J2): with q_k = |lambda_k.h~_2| (lambda_k generates ker H_1(T~'_k) -> H_1(W_k)), exactly one
q_k = +-6 mod 13 (so q_k >= 6), the other is 1, and no lambda_k is the fibre slope.

## 1. Lemma (S): the shape of S3 around M'
Step 1. W_k' is a solid torus. Suppose not. Then dW_k' is incompressible in W_k', so by Alexander Z_k' = S3 - int W_k' = M' u W_k is a solid torus.
pi_1(T~'_k) = Z^2 cannot inject into Z, so T~'_k compresses in Z_k'. An innermost-circle argument on the compressing disk gives a compressing disk inside M' or
inside W_k. M' is a cable space (annulus base, one cone 13 >= 2), so its boundary is incompressible. Hence T~'_k compresses in W_k, and W_k is a solid torus
(compress, then the sphere bounds a ball on the side away from T~'_k). Then Z_k' = M'(lambda_k). This is not the fibre slope (J2 Step 2), and the core order is
q_k >= 6, so Z_k' is Seifert over a disk with two exceptional fibres (13, q_k). Its pi_1 is non-abelian, so it is not a solid torus. Contradiction.
Step 2. Since W_k' is a solid torus with meridian lambda_k' and |lambda_k'.h~_2| = 1, the fibration of M' extends over it without a new cone. So
Z_k = M' u W_k' = M'(lambda_k') is Seifert over a disk with the single cone 13: a solid torus whose core K is isotopic to the 13-fibre, i.e. the core of V~_1.
Step 3. Y := Z_k - int V~_1 = Q~ u inner fills u W_k' is Seifert over an annulus without cones, i.e. T^2 x I fibred by h~_2. The meridian mu_K of Z_k on T~'_k
is therefore the transport of the V~_1 meridian mu~_V (F mu~_V = +-(3,-2), q = 13, from (L)) across Y. W_k = S3 - int N(K) = E(K), and lambda_k is the Seifert
longitude of K. In H_1(Z_k) = Z the fibre is 13 times the core, so on T~'_k
    h~_2 = beta mu_K + 13 lambda_k (signs absorbed),   |mu_K.h~_2| = 13,   q_k = |beta| = +-6 mod 13.            (1)
Remark. Step 1 also shows that in the MV/re-embedding of (J2) Step 1 the q=1 region needs no re-embedding. The +-6 region is re-embedded only when K is knotted.

## 2. Lemma (K): knotted K with a Seifert outer piece
Let R~ be the lifted P_1 piece across T~'_k (fibre h~_1). Let R^+ = R~ u (inner Keller fills) u (the regions beyond the other T-lifts of R~ that are solid tori).
Inner fills are never the fibre slope: retained m~.h~ = +-1, missing sigma~.h~ != 0 (cap sigma = -h+4m). Assume K is knotted and R^+ is Seifert (fibre h~_1)
with incompressible boundary, neither T^2 x I nor reducible. R^+ is not a solid torus, since otherwise R^+ = W_k would be a solid torus. By the characteristic
submanifold theorem R^+ lies in the JSJ piece of E(K) at dE(K), with the same fibre on dE(K) (uniqueness of Seifert fibrations off T^2xI, solid torus, KxI).
QUOTED (Budney): that piece is a torus-knot exterior or a cable space, with boundary fibre +-(pq mu_K + lambda_k) and |pq| >= 2, or a composing space with fibre mu_K.
- Composing: h~_1 = +-mu_K gives |h~_1.h~_2| = 13 by (1). But |h~_1.h~_2| = 5o/d, which divides 45. Impossible.
- Cable/torus knot: h~_1.h~_2 = +-(pq mu_K + lambda_k).(beta mu_K + 13 lambda_k) = +-(13 pq - beta), so beta = +-5o/d mod 13. By (1) beta = +-6 mod 13.
  The divisors of 45 that are +-6 mod 13 are only 45, so 5o/d = 45 and o = 9d. Hence h_1 generates Z^2/Lam_k (a cyclic group of order 9d), and the T-lift has
  base degree 1 on the R~ side. Moreover |mu_K.h~_1| = 1 and |mu_K.h~_2| = 13 give, with F mu_K = (a,b):
      |2a - 3b| = 9d/o = 1,   |3a - 2b| = 13 * 9d/9 = 13d.
  Eliminating a: 5b = +-26d -+ 3, which needs 26d = +-3 mod 5, i.e. d = 2 or 3 mod 5. So d in {1,4} has no solution. For d=2: (a,b) = +-(16,11); for d=3:
  +-(23,15). In each case Lam_k = <F mu_K, 9d h_1> is forced (it has index 9d = [Z^2:Lam_k] and lies in Lam_k), and h_2 has order exactly 9 there
  (phi(w) = det(w,F mu_K) mod 9d: phi(h_1) = +-1, phi(h_2) = -26 mod 18 resp. -39 mod 27, both of order 9).
  For every |pq| >= 2, the slope lambda_k = +-h~_1 - pq mu_K gives q_k = |13pq -+ 45|, which is +-6 mod 13. So (K) leaves exactly this pinned datum.
Cross-check (check_knotslope.log). A brute-force search, sharing no code with the hand solution, runs over all index-9d HNF lattices with h_2 of order 9. Its
counts (9 per d, o-values as in bb3 lattices.log) match the reviewed list. It checks every mu in Lam (box 6N, primitive in Lam) with |mu.h~_2| = 13 and
|mu.h~_1| <= 1, and every cable slope |pq| <= 60. Survivors: exactly (d=2, <(18,0),(8,1)>, o=18, +-(16,11)) and (d=3, <(9,0),(1,3)>, o=27, +-(23,15)).
None at d=1 or d=4, and no composing case. (A first run with a wrong HNF range, b<c, missed d=2; it was fixed and rerun. The log is the fixed run.)

## 3. What this does to the two patterns
Pattern (1,1,4). The +-6 region has d in {1,4}. By (K) it is not a knot exterior whose outer piece is the h~_1-fibred R^+. So it is (U0) a solid torus
(K unknotted), or (Kc) its R^+ collapses. The q=1 region is a solid torus by (S). The review's defect 2 still stands: neither region is a single piece.
Pattern (1,2,3). Two assignments: (I) q_3 = +-6 with W_2 a solid torus of q=1; (II) q_2 = +-6 with W_3 a solid torus of q=1. W_3 is multi-piece in both, since no
single piece has d=3. (K) leaves (Kp) in both assignments: (I) o_3 = 27, Lam_3 = <(9,0),(1,3)>, F mu_K = +-(23,15); (II) o_2 = 18, Lam_2 = <(18,0),(8,1)>,
F mu_K = +-(16,11). (U0) and (Kc) remain in both. So the checkpoint "pattern (1,2,3) decided" is NOT reached.
Unknotted case (U0), recorded for the next step. If W_k = R^+ is a solid torus fibred by h~_1 with core order alpha, then write h~_1 = alpha mu_K + b' lambda_k.
Then (1) gives |13 alpha - b' beta| = 5o/d, so b' = +-(5o/d) * 6^-1 mod 13. That is b' = +-3 (o/d = 1), +-4 (o/d = 3), +-1 (o/d = 9) mod 13. This is a lattice
condition like (L), but R~ now has unboundedly many T-lifts, so it is not yet a finite check.

## 4. Why (K) evades the counter-model, and what it does not show
The Seifert counter-model realises (J2) Steps 1-4 with W_3 = V(6,-1), a solid torus fibred by the Q~-type fibre. (K) uses information that the counter-model
lacks: W_k contains the lifted P_1 piece R~, whose fibre h~_1 meets h~_2 exactly 5o/d times (from the covering lattice). Only this ties the knot type of
K to the covering. This is the first place where the two fibrations of E((2,3)|(2,3)) interact on a single torus beyond T~. The counter-model has K
unknotted, so it lies in (U0). (K) therefore neither contradicts it nor excludes it.
Where dimension two enters: dW_X = S3 (Alexander, the knot-exterior JSJ classification). In the 3D control (link S5) and the RK maps (dW_X != S3) none of s.1 applies.

## 5. Next decisive test (first checkpoint of the next chunk)
(Kp), assignment (I): enumerate the Q~ realisations of pattern (1,2,3). These are P_2-covers of degree 54 on sheets Z^2/Lam_T u Z^2/Lam_2 u Z^2/Lam_3, with
Lam_T = {u = 3v mod 9} (V~_1), Lam_2 = <(18,0),(0,1)> (the only single-piece d=2 region, F lambda_2 = (0,1)) and Lam_3 = <(9,0),(1,3)>, plus a cube root s of h_2
(two triples of 9-cycles: 40 * 81^2 choices) with inner orbits {R9,R9,M36}. Compute ker(H_1(T~'_3) -> H_1(Z_3)) on the 2-complex with the V~_1 and W_2 fills, and
compare it with +-(23,15). If W_2 is multi-piece, lambda_2 moves by multiples of h~_2 and mu_K moves along +-(23,15) + Z(18,27). Then F mu_K must be tracked
through the Euler number of Y = T^2 x I, which the same complex computes. Assignment (II) needs lambda_3 of a multi-piece solid torus. It is a coset
problem of the same kind. (U0) and (Kc) need the genuine recursion (U) of bb3 s.5. Before a long attack, falsify cheaply by solving (U0) at the smallest R~.

## 6. Non-claims
No exclusion of either pattern, no exclusion at mu > 54, no statement for singular Y or f = 2 inner tori (the (J2)/(L) scope), no review. (S) and (K) are
AUTHOR-PROOF. The knot-theory inputs are quoted, not quote-checked. Row 8c and JC2 remain OPEN.
