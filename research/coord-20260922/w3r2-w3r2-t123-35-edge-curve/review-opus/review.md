# Review: (3,5) cusp+A_4+node, 13 low-index actions (w3r2-t123-35-edge-curve)

| Card | |
|---|---|
| Verdict | INDEPENDENT-PASS-WITH-SCOPE, after a repair of the decisive step (C3P with Gamma=C_P(sigma) is replaced by T1 at R=Fix(sigma)). The computation is EXACT-COMPUTATION-SCOPED and reproduced by a second, independent code path. |
| Exact statement passed | If h is this curve and h is the entire nonproper set S_F of a Keller map F of degree 2<=mu<=8, contradiction. For each of the 13 index-2..8 subgroup classes of G: either Fix(sigma) is empty, or H/<<lifted sigma at every sheet of Fix(sigma)>> has nonzero abelianization. |
| Bad bridge (repaired) | Section 1 takes Gamma := Centralizer(P, sigma) in the finite image. C3P as reviewed uses the image of the peripheral subgroup (note 19 sec. 7, note 20), and note 20 proves that only for B_n. The centralizer of the image can be strictly larger, so its orbits can be too coarse and C3P can reject wrongly (this matters for action 1: |Fix|=3, b1=2). |
| Repair | T1 is monotone in R, and the actual C^2 sheets satisfy R ⊆ Fix(sigma). T1-ab already fails at R=Fix for all 4 nonempty actions, so every R fails, whatever Gamma is. |
| Novelty | NONE. This is subsumed by C_20260921_CUSP_A4_QUINTIC_EXCLUSION (IPWS, C/205 + C/206 review): the same curve is excluded for every mu>1. The present result is a redundant finite-cover corroboration for mu<=8. The "labeling blocker" in edge-scan-graph-duals is resolved by C/205 section 2. |
| Inputs frozen | proof.md 63f76221..., scan_c3p_t1.g b62f0f07..., scan_c3p_t1_out.txt d08e118d... (sha256), base e9067c9a. |
| Defects | (1) the Gamma substitution above; (2) the text says action 6 (mu=3) has F1 false, but the output and my oracle give F1 true (H_1=Z); (3) the fold-cusp control was not run (I ran it, see section 4). |
| Oracle | `sims.c` (C coset-table low-index enumerator with deduction, no GAP), `inv.py` (Fox-calculus H_1 of the cover of the presentation complex, sympy SNF), `ctrl.py` (fold-cusp control). |
| Flag | progress (the review passes); frontier value nil because of the subsumption above. |

## 1. Reproduction

I replayed the author's `scan_c3p_t1.g` in scratch (GAP, 34 s), and its output is byte-identical to `scan_c3p_t1_out.txt`.
Independent path: `./sims 8` enumerates all subgroups of index <=8 from the three relators
(r1 = cbcbc·BCBCB, r2 = CBAbcbCBabcB, r3 = CBabcBabCBAb, which I checked letter by letter against
`G_rigid_3_5_11_12_full.g`). It finds 42 subgroups: 1,1,1,1,11,25,1,1 for indices 1..8. Conjugacy
classes: 1,1,1,1,3,5,1,1, i.e. 13 of index >=2. This matches note 37's `[1,1,1,1,3,5,1,1]` and the
author's count. The index-5 counts also agree with sympy `low_index_subgroups`. `inv.py` output, per class
(mu, |P|, |Fix a|, C_P(a)-orbits on Fix, b1, torsion, H_1 of Q_{R=Fix}):

    2,2,0 | 3,3,0 | 4,4,0 | 7,7,0 | 8,8,0 | 5,5,0 | 6,6,0   (cyclic Z/mu kernels: Fix empty, H_1=Z)
    5,60,0,-,1,[3]        6,360,0,-,1,[]                     (Fix empty)
    5,60,1,[1],2,[3],(1,[3])     6,60,2,[2],3,[],(2,[])
    6,360,3,[3],2,[],(1,[])      6,60,1,[1],1,[4],(0,[4])

All b1 values, torsion flags, Fix sizes and Gamma-orbit counts agree with the author's per-action lines
(actions 3, 2, 1, 4 respectively). The last column is nonzero in all four cases.

## 2. Validity for an actual Keller pair (h = S_F complete, X = C^2 ∪ Z)

(i) G = pi_1(C^2 \ h), and F.1 is a meridian (note 37: "three meridian generators"; C/205 eq. (15)-(16)).
Since h is irreducible, all meridians are conjugate, so the choice sigma=F.1 is label-free. The
unbranched connected mu-cover over C^2\h is X\pi^{-1}(h) = C^2\F^{-1}(h), with pi_1 = H.
(ii) A C^2 point over a generic point of h is an étale point of F, so the lifted meridian closes there.
Hence C^2 sheets ⊆ Fix(sigma).
(iii) F3 holds: if F(C^2) met h in only finitely many points, F^{-1}(h) = {g∘F=0} would be finite,
hence empty, and then g∘F would be a nowhere-zero polynomial, hence constant. That contradicts dominance.
So Fix(sigma) is nonempty for an actual pair, and actions 5-13 are excluded. This is valid, and the author's
"budget" label is not needed.
(iv) T1: pi_1(C^2 \ D) modulo the meridians of the curve D = F^{-1}(h) ∩ C^2 is pi_1(C^2) = 1. Every
component of D dominates h, so it has a meridian that is H-conjugate to x·sigma·x^{-1} at some sheet in R.
Hence Q_R = 1 is necessary, and Q_R ->> Q_Fix. So H_1(Q_Fix) != 0 excludes every R. In the author's
code, the lifts x = preimage of RepresentativeAction(P,1,i) satisfy 1^{x sigma x^-1} = 1, which is correct.
(v) F1 (H_1(H) = Z^{#comp D} is torsion-free) and b1 <= |Fix| are also valid label-free tests. They
independently exclude actions 2, 3, 4 and 13. Only action 1 needs step (iv).
(vi) The author's C3P equality with Gamma = C_P(sigma) is not a proved necessary condition for this non-braid G
(see the card). The conclusion stands only through (iv).

## 3. Dependency closure

The result uses the Keller interface (X = C^2 ∪ Z, h = S_F complete and irreducible), the correctness of the SIROCCO
presentation, and the fact that F.1 is a meridian. That presentation and C/205's affine-orbit identification
are the only unreplayed inputs. Scope: only this curve, taken as the complete nonproper support, and only
mu <= 8. No rigidity exhaustion (note 37) is needed for the stated curve, but it is needed for "every
curve with this configuration". C/206 already records that caveat.

## 4. Controls

- Fold-cusp W=(z^3+wz,w) (plane present, Keller mate absent): `ctrl.py` on B_3 with a=(12), b=(23).
  H_1(H)=Z^2 (fold curve + residual). Killing only the Fix-sheet meridian leaves Z. Killing also the
  lifted sigma^2 on the 2-cycle (the true filling of C^2) gives 0. So the filter fails W exactly at step
  (ii), the étale step that a non-Keller map lacks. It is not over-strong on the plane itself.
- C* x C source (plane absent): (iii) fails because x is a unit, and (iv) fails because pi_1 = Z. Both
  steps use C^2 explicitly.
- C3 control: not applicable. The argument is a plane-curve-complement statement and no step is
  dimension-free.
- B_4 regression: not re-run here. Irrelevant to this group.

## 5. Recommendation

Record the result as a corroborating ECS computation under C_20260921_CUSP_A4_QUINTIC_EXCLUSION, with the repaired
test "F3 + T1 at R=Fix(sigma)" (Gamma-free), not as a new node. Retire the C3P-with-C_P(sigma) filter for
non-braid groups unless the peripheral image is computed. Fix the action-6 F1 misstatement.
