# Review: R6(a') I=2, E-stratum id-12 (node at infinity), pi_1=Z

    VERDICT   INDEPENDENT-PASS-WITH-SCOPE (author claim: pi_1(A^2\C)=Z at (s,m,k)=(1,1,12), (2,-1,36))
    SCOPE     pi_1=Z at both samples, re-derived by an own-oracle braid monodromy that does not use F,
              sirocco or Sage ZvK. The author's CONDITIONAL extension (FIRST GAP) is settled by a
              reviewer computation (s.3): on id-12 the pattern (deg_x D=13; 1+2+3 roots) holds off 9
              explicit curves, so with Lemma LC pi_1=Z on U12. That extension is reviewer-authored
              (EXACT-COMPUTATION-SCOPED, two elimination routes agree) and still needs a fresh check.
    DEFECTS   (i) the shear y->y+cx keeps the x-projection, so "Engine B" is not a different projection;
              (ii) proof.md s.2 gives c=7/3 for point A, but the successful run used c=3/2 (step4c). The
              c=7/3 run was an x-shear that aborted and is not reported. (iii) only 4 of 12 E-factors evaluated.
    BASE      0e45682c; reviewer files in review-opus/ only

## 1. What was checked independently

* Family and the id-12 identification. I did not reuse the author's F. I substituted
  k=6s(s^2+m) *before* elimination, eliminated t with a Groebner basis (`sym_id12.sage`), and got F
  monic of degree 4 in y and degree 6 in x (hence birational, deg_y F = deg p). Then
  D = disc_y F = -84934656 s^4 m^8 (x+s^4+2s^2m) quad(x)^3 cub(x)^2, with deg_x D=13 and the cubic's
  leading coefficient 9. This agrees exactly, coefficient by coefficient, with the
  author's resultant route restricted to id-12 (`xcheck.sage`: True), and at A and B it gives the
  author's factorizations. Also, lc(f4)=1296*id12^2 is consistent with the drop from 15 to 13.
* pi_1 at the samples, different code path (`run_own12.sage`, which calls `bm_own.py` from the
  reviewed bb5-r6c review oracle, copied unchanged). The fibre over x is {q(t): p(t)=x}, taken
  from the parametrization, so F is not used; loops go around the exact roots of rad(D), braids
  are tracked numerically (Hurwitz action) and passed to GAP. Local controls: y^2=x^3 -> B_3,
  y^2=x^2 -> Z^2, y^3=x^2 -> B_3 (`own_controls.log`). Results:

  | (s,m) | c=m/s^2 | #disc pts | relators | AbelianInvariants | [G:<g1>] (Todd-Coxeter) | epi S3 |
  |---|---|---|---|---|---|---|
  | (1,1)  A | 1    | 6 | 17 | [0] | 1 | 0 |
  | (2,-1) B | -1/4 | 6 | 16 | [0] | 1 | 0 |
  | (3,-2) extra | -2/9 | 6 | 16 | [0] | 1 | 0 |

  [G:<g1>]=1 makes G cyclic; abelianization Z gives G=Z, agreeing with the author's `< x0 | >`.

## 2. The projection cross-check (defect i, not fatal)

(x,y)->(x,y+cx) maps each line x=x0 to itself: same x-discriminant, braids differ by a common
translation, identical monodromy. The author's 4 "independent runs" are two computations repeated.
Not fatal: for F monic in y, affine Zariski-van Kampen needs no projection genericity (stated in
Lemma LC's reviewed proof), and the reviewer oracle is a genuinely separate code path confirming Z.
So the bl1 lesson is met by the reviewer oracle, not by the author's shear.

## 3. Lemma LC and the first gap (settled by the reviewer)

On id-12 the pattern's bad set is cut out by lc_x D = s^4 m^8; disc quad = s^2(s^2-4m)^3;
disc cub ~ s^4 m^7 (81m-8s^2)^3; res(lin,quad) ~ m(2s^2+m)^3; res(lin,cub) ~ m^3(3m-4s^2)(32s^2+m)^2;
res(quad,cub) ~ s^4 m^3 (3s^2+4m)(12s^2+m)(81m-8s^2)^2(s^2-4m)^3 (`sym_id12.log`).
Let U12 be the complement of these curves in the (s,m)-plane, with k=6s(s^2+m). U12 is
connected, being the complement of a curve in C^2. On U12, F is monic, deg_x D=13 and there are
exactly 6 roots, so Lemma LC (IPWS, bb5 review) gives constant pi_1. A and B both lie in U12
(the extra factors at A: 73, -1, 33, 7, 13; at B: -113, -19, 127, 8, 47). Hence pi_1=Z on U12.
Weighted scaling (s,m,k)->(ls,l^2m,l^3k) preserves id-12 and the isomorphism type. So id-12 is,
up to isomorphism, the c=m/s^2 line plus s=0. The residue on id-12 is 8 single curves:
c in {0, -2, 8/81, 4/3, -32, -3/4, -12} and s=0 (m!=0); c=1/4 (t1=t2) is outside the cell.
Each needs one run; I did not run them.

## 4. Applicability, dependencies, controls

* Actual pair. The only Keller input is the reviewed abelian consumer
  (UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM, IPWS). If C is the complete nonproper
  divisor of a plane Keller map of degree mu, the cover X\F^-1(C) -> A^2\C is connected and
  finite etale. With pi_1=Z, the transitive action is free, while the meridian fixes a retained
  sheet, so mu=1. Nothing uses the geometry at infinity, so the absorbed node is harmless; id-12
  lies in the bb6 s.1 (IPWS) family, hence in the cell.
* Dependencies: Lemma LC (bb5, Opus IPWS); family and E (bb6, Opus IPWS); consumer (IPWS).
  New here: the two samples (now IPWS) and U12 (reviewer computation).
* Controls. The 7 controls of bb6 s.4 fail at the same lines: C*xC and RK at the retained sheet
  (source not A^2); Danielewski at the plane input (target not A^2); the fold cusp at etaleness
  (no mate); Briancon (no mate); the 3D control at the plane ZvK; SI, which has no global cover.
  Restricting to id-12 adds no hypothesis a control could satisfy; no control is proved invertible.

## 5. Consequence and next step

The mu=9 R6(a') I=2 survivor, and every mu>1, is excluded at A and B (IPWS) and on U12
(reviewer computation, pending a fresh check). Remaining on id-12: the 8 curves of s.3, each one
run with this oracle. Ids 7 and 8 and the other genuine E-strata are untouched.
Files: sym_id12.sage/.log, D_id12.sobj, xcheck.sage/.log, run_own12.sage, bm_own.py (copy),
own_controls.log, own_AB.log, own_C.log.
