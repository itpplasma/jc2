# Fresh independent review: bb5 end check, SP applied to S4 (Opus, reviewer is not the author)

CARD
- VERDICT: INDEPENDENT-PASS-WITH-SCOPE for (d): S3 has shared end [0:1:0]; S4 has separated ends [1:0:0] and [0:1:0];
  Theorem SP (IPWS) then excludes S4 as the exact two-component ramified part of the branch locus of any Keller map, all mu.
- SCOPE: an immediate instance of SP with the separated-end hypothesis verified exactly. It is not a new mechanism and has no
  bearing on S3 or any other shared-end pair. It covers every polynomial-automorphism image of S4, because composing F with an
  automorphism preserves the Keller property.
- (a)-(c) (no forcing of end pattern by the row-8c identity systems): accepted as a NO-STATUS reading observation, with two corrections (s.3).
- Defect, non-load-bearing: S4-B = (t^2, t^4-t^2) is a 2:1 parametrization of the smooth PARABOLA y = x^2 - x (degree 2).
  The author's "implicit deg=4, X^4" is the non-reduced resultant (x^2-x-y)^2. The end [0:1:0] is unchanged.
- Inputs: Theorem SP (bb4-cex-realize-survivors, Opus IPWS as stated), Theorem A IPWS, Oka-Sakamoto QC. No unreviewed lemma is load-bearing.
- Frozen: base 3a5be80d, uncommitted directory; sha256 prefixes proof.md 2b9e47ee, ends_check.py 012a830c, ends_check2.py efad4b74.

## 1. Reconstruction of (d)
Oracle: `oracle.py` / `oracle.log`. It uses plain Python with Fraction arithmetic and no sympy resultant, so its code path differs from both author scripts.
I derived the reduced implicit equations by hand, checked each parametrization against its equation by exact substitution,
and read the point at infinity from the top-degree form:
- S3-A (t^2,t^3+t): y^2 = x(x+1)^2, top form x^3, so the end is [0:1:0]. S3-B (t^2+t,t^3): x^3-3xy-y^2-y, top form x^3, so the end is [0:1:0]. SHARED.
- S4-A (t^3-t,t^2): x^2 = y(y-1)^2 (nodal cubic, node (0,1)), top form y^3, so the end is [1:0:0].
- S4-B (t^2,t^4-t^2): y = x^2-x, top form x^2, so the end is [0:1:0]. SEPARATED.
Bezout cross-check, independent of the top forms. Substituting the birational S4-A parametrization into the S4-B equation gives a sextic in t with leading
coefficient -1, so all 3*2 = 6 intersections are affine. That is exactly what separated ends predict. For S3 the substitution has degree 5 < 9, so
4 units of intersection lie at the common infinite point, which confirms that the S3 ends are shared. Both author scripts rerun and match their logs exactly.
Both components are images of polynomial maps, hence irreducible, and they meet in C^2 (6 points). This satisfies SP step 4
(one normally generating meridian per component, and an actual mutual point).

## 2. Application of SP (validity, actual-source applicability, dependency closure)
SP applies to an actual Keller F: C^2 -> A^2 with Y the normalisation, Z = Y - X disjoint A1 curves (Theorem A), and the ramified part of D equal to
C_1 u C_2 with no common point on L_inf. It places no hypothesis on mu, i_p, singularities, Y or the missing curves. I reread the SP proof
(translation to transverse position, Oka-Sakamoto product, transport of rho, the local factorisation (F), and Lemma U') together with its IPWS review.
The S4 instance changes nothing in that proof: it only instantiates C_1 = nodal cubic and C_2 = parabola, and the one extra fact needed is
separated ends, verified above. So "no Keller map has ramified branch part exactly S4" holds with the scope of SP.
The dependency chain is closed on reviewed inputs: SP (IPWS), Theorem A (IPWS), and Oka-Sakamoto (QC; its hypothesis of d1*d2 distinct affine points
is reached by a generic translate, which the separated ends allow).
Novelty: the registry has no S4 entry. FA/12 s.3 R7(i) already records "SP applies to S4 directly (coordinator reading, unreviewed)".
This review supplies that missing review. The "NEW exclusion" is therefore a recorded instance, not a new theorem.

## 3. Findings on (a)-(c) (no status; corrections)
- Correct core: no cited file derives the position of the C_i on L_inf. The SP review already recorded that it had not checked
  whether the row-8c leaves are separated. The leaves therefore split into a separated sub-case, closed by SP, and a shared sub-case, which is OPEN.
- Correction 1: w11r2 (I1') step (a), "L = sum i_p = lk(K_1,K_2), every point affine (R large)", is NOT the separated-ends hypothesis.
  That identity holds for any two affine curves, whether their ends are shared or not. Separatedness enters w11r2 through its claim header,
  "k=2 separated components", and through the INPUT L = 9 = 3*3 = full Bezout for two cubics (w11r2 s.3 line 54). A shared-end cubic pair has
  L < 9, so the w11r2 enumeration would have to be redone at L < 9. This agrees with SP's s.6 and strengthens the author's conclusion.
- Correction 2: "(degrees (2,3), not the leaf's real (24,9))" conflates two things. d=(24,9) are the sheet degrees (F^_* cl(A_i) = d_i C_i).
  The leaf's target curves are cubics, and the check_D toy (two cubics, L = 9) sits exactly at the leaf's target numerology.
  The conclusion that the toy shows consistency, not forcing, still stands.

## 4. Controls
- (x^2,y^2): C^2 -> C^2 has a plane target, source C^2, separated ramified axes, and a transitive Klein-4 action. SP fails only at (F): the sheet over the origin is moved by
  both meridians because ramification lies in X (J is not constant). This is the "mate/Keller" line, so the S4 instance cannot hold for non-Keller covers.
- (z^2,w^2) on C*xC*, Danielewski, fold cusp, Briancon, RK and the 3D control fail exactly where SP's reviewed control table says they fail:
  Theorem A for (z^2,w^2) and RK, the plane product theorem for Danielewski and 3D, and the component count for the fold cusp and Briancon.
  The author's control lines agree with that table. None of these controls is an S3/S4 instance.

## 5. Adjacent, non-blocking (report only)
- Because S4-B is 2:1 onto a parabola, the bb2/bb3 "S4_deg3_deg4" common-fibre tests compose the coordinate with t -> t^2. So they test f(t^2),
  not the restriction of the coordinate to the reduced curve. Their S4 verdicts should be rechecked on the reduced parametrization (t, t^2-t). This does
  not affect the present exclusion.
- Cheap follow-up for R7(i): the exclusion is invariant under Aut(C^2). A shared-end pair such as S3 that is Aut-equivalent to a separated pair would
  also fall to SP. Linear and one-step triangular maps keep S3 shared (both ends have leading terms (t^2, t^3)), so the question is open.
- Status wording: the proof's DEPENDS-ON line calls SP "AUTHOR-PROOF unreviewed + IPWS on Lemma U'". The bb4 review is IPWS for Theorem SP as stated.
