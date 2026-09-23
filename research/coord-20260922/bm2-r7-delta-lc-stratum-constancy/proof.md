# Nodal III* Delta off b=-2/3: Lemma LC gives constant pi_1 = Z^2 on each genuine component minus 34 listed points

| Card | |
|---|---|
| CLAIM | **Theorem N3-Delta.** C1: y^2=x(x+1)^2; C2: (y-e0)^2=(x-b)(x+1+b/2)^2 (N3 normal form, c1=1+3b/2). Let Gamma be one of the genuine components of Delta: MT (3b+4)^3+108e0^2=0, N1 b^3+b^2+4e0^2=0, N2 b^3+2b^2+8e0^2=0, and let E be the 34-point set of s.3 (17 on MT, 12 on N1, 12 on N2, 7 shared). For every (b,e0) in Gamma\E, pi_1(C^2 - C1uC2) = Z^2. With N3's consumer (Lemma N at a free self-node, s.4): no Keller map C^2->C^2 of any degree mu>=2, any excess and any Y has ramified part exactly C1uC2 (or an affine image) at such a point. |
| STATUS | Lemma LC transfer: AUTHOR-PROOF. The discriminant pattern and E: EXACT-COMPUTATION-SCOPED, two independent engines (Sage/Singular factorization in Q[t,x]; PARI/gp radical by gcd, no factorization, plus a pointwise distinct-root oracle). The anchor pi_1 = Z^2 at one rational point per component: EXACT-COMPUTATION-SCOPED (Sage/sirocco in two projections, x and X=x-y/7), and bm1's two algebraic samples per component also lie in Gamma\E. Consumer step: N3 (Luna IPWS), reused unchanged. Unreviewed. |
| BASE | befbc3aa (git fetch run first; no git writes; only this directory written). |
| CELL | FA/08 R7(i) shared ends = row 8c (a), nodal III* cubic pairs; the Delta residual of FA/19 (loop B1) "3 genuine comps sampled Z^2". |
| MECHANISM | Claude's deck-lemma route: Lemma LC (bb5 s.1) on the stratum, the same connectivity argument as N3 s.3, applied along a rational parametrization of each component. This is not the connector's fixed-core route. F is monic in y as it stands (no linear change needed); the x-discriminant factors into linear factors over Q[t] with constant multiplicities, and the roots collide only on E. |
| DEPENDS | Lemma LC (bb5-r6c-class-statement s.1, AUTHOR-PROOF; the same argument is N3 s.3's constancy, inside N3's Luna IPWS). N3 consumer: Lemma N + [TA] Theorem A + [S6] (IPWS). bb6 III* normal form (IPWS). Affine ZvK for curves monic in y (classical). Thm M/M* only to mark the b=-2/3 points already closed (not re-derived). |
| CONTROLS | (i) b=-2/3 (group Z x B_3, Thm M): flagged automatically, because the factors x-b and x+1+b/2 coincide there. MT hits it at 27e0^2=-2, N2 at -2 and N1 at -1 (s.3, eset.log); constancy is never certified through it. (ii) Order-4 point (-4/3,0) (bm1 outlier): t=0 on MT, where deg_x D drops to 6, so it is flagged. (iii) C*xC and RK maps: [TA] fails, so the proof fails at s.4 line "(*) at n_i". (iv) Danielewski A^2->Y_(l+1) (review-luna): the target is not C^2, so [S6]/plane ZvK fails at s.2 line "affine ZvK". (v) Fold cusp W=(z^3+wz,w): irreducible, no self-node and not etale, so s.4 has no input. (vi) Briancon: no mate, no rho, so s.4 has no input. (vii) 3D control (docs/control-normalization.md): the branch locus is a surface and there is no plane complement, so it fails at s.2 "monic-in-y ZvK". |
| FIRST GAP | (a) The 30 points of E not on b=-2/3 (the 4 on b=-2/3 are closed by Thm M*) are the new residual. They include the order-4 point, the pairwise meetings MTnN1 (b=-8/9, 2 pts), MTnN2 (b=-8/3, 2 pts) and N1nN2 (0,0) (C1=C2 there, non-reduced), and the meetings with the artefact loci b=0,-1,-2 and C2/C1 through v1/v2. (b) The anchors are sirocco computations (certified path tracking) and are not replaced analytically as N3's anchors were in n3-certified-topology. (c) The theorem is unreviewed. |

## 1. Setup and parametrizations (exact)
F = F1*F2 with F1 = y^2 - x(x+1)^2 and F2 = (y-e0)^2 - (x-b)(x-b+c1)^2 is monic of degree 4 in y. Every component is a rational cubic:
- MT: b = -t^2 - 4/3, e0 = t^3/2. The map is bijective from C onto MT (t^2 = -(b+4/3), t = 2e0/t^2 for t != 0); t=0 goes to the cusp (-4/3,0).
- N1: b = -1 - t^2, e0 = -t(1+t^2)/2. It is bijective except that t = +-i both go to the node (0,0).
- N2: b = -2 - 2t^2, e0 = -t(1+t^2). It is bijective except that t = +-i both go to the node (0,0).
lc_sage.sage checks each parametrization against its component equation.

## 2. Constancy via Lemma LC
D(t,x) := disc_y F(b(t),e0(t),x,y) in Q[t,x]. Engine 1 (lc_sage_*.log) factors D, and every x-factor is linear:
- MT: D = 16 t^12 * x (x+1)^2 (3x+3t^2+4) (6x-3t^2+2)^2 (9t^2x-4)^4 (144t^2x-81t^4+72t^2-16)^2 (up to a unit). deg_x D = 12 and k = 6 distinct roots. The factor of multiplicity 4 is the mutual tangency (Res_y(F1,F2) has a double root there).
- N1: deg_x D = 12, k = 5, t-content (t^2+1)^4, and the node x=-1 has multiplicity 6 (C2 passes through n1).
- N2: deg_x D = 12, k = 5, t-content (t^2+1)^4, and x=t^2 (the node of C2) has multiplicity 6.
Let Q be the product of the distinct x-factors. At t0, D(t0,.) has degree 12 and exactly k distinct roots whenever lc_x D(t0) * lc_x Q(t0) * disc_x Q(t0) * content(t0) != 0: the linear factors specialize to k pairwise distinct linear polynomials. The exceptional t-polynomials are:
- MT: t, 3t+-2, 3t^2-4, 3t^2-2, 3t^2+1, 3t^2+2, 3t^2+4, 9t^2+4, 15t^2+4 (19 roots).
- N1: t, t+-1, t^2+1, 3t^2-1, 3t^2+1, 5t^2+1, 9t^2+1 (13 roots).
- N2: t, t+-1, t^2+1, 2t^2+1, 3t^2-1, 3t^2+1, 3t^2+2 (13 roots).
Engine 2 (lc_gp.log) is independent. It forms the radical as D / gcd(D, dD/dx) without factoring and takes the exceptional polynomial from lc, disc_x and content. The factor lists are identical. As a behavioral oracle, 25 random rationals t0 per component all give deg 12 and exactly k distinct roots (by degree minus deg gcd(D0,D0')), and every exceptional root shows a strict drop: in lc_gp.log, MT drops 6 -> 4 or 5 (degree 6 at t=0), N1/N2 drop 5 -> 4 or 3, and D vanishes identically at t = +-i.
Lemma LC applies with S = C_t \ E_t, a connected Riemann surface: F is monic in y, D(t,.) has fixed degree 12 and exactly k distinct roots on S, and D(t,.) is nonzero (so F_t is reduced). Hence pi_1(C^2 - {F_t=0}) is constant on S. The parametrization maps S onto Gamma \ E, so pi_1 is constant on Gamma \ E. LC uses no genericity of the projection, so the artefact components need no shear here.

## 3. Exceptional set E in the (b,e0) plane (eset.log)
Each exceptional t-factor is even in t except t = +-2/3 on MT, so E is described by b-values, with the two points +-e0 on Gamma unless e0 = 0:
- MT (17): b = -4/3 (e0=0, the order-4 point); b = -16/9 (C2 through v1); b = -2, -1, 0 (artefacts); b = -16/15 (C1 through v2); b = -8/3 (MT n N2); b = -8/9 (MT n N1); b = -2/3 (27e0^2 = -2, also on N2 and C1 through v2).
- N1 (12): b = -2 (2 pts); b = -1 (e0=0); (0,0) (node, C1=C2); b = -4/3 (C2 through v1); b = -4/5 (C1 through v2); b = -8/9 (MT); b = -2/3 (27e0^2 = -1).
- N2 (12): b = -4 (C2 through v1); b = -2 (e0=0); (0,0); b = -1; b = -8/3 (MT); b = -4/3 (C1 through v2, e0 != 0); b = -2/3 (27e0^2 = -2).
The union has 34 points. The 4 points on b=-2/3 are closed by Thm M* (27e0^2 in {-1,-2}). The points with e0 = 0 are outside N3's U5 by definition. **New residual: the 30 remaining points.**
Control check: every point where the group is known to change (b=-2/3, where it is Z x B_3, and the order-4 point) lies in E. The criterion flags them structurally (a root collision, or a degree drop); they were not added by hand.

## 4. Anchors and consumer
Anchors (zvk_q.sage, off E: t=1 on MT, t=2 on N1, t=2 on N2; rational points):
| Component | (b,e0) | x-projection | X=x-y/7 |
|---|---|---|---|
| MT | (-7/3, 1/2) | <x0,x1 \| x1 x0 x1^-1 x0^-1> | <x0,x1 \| x0^-1 x1 x0 x1^-1> |
| N1 | (-5, -5) | Z^2 | Z^2 |
| N2 | (-10, -10) | Z^2 | Z^2 |
(logs zvk_{mt_t1,n1_t2,n2_t2}{,_shear}.log: abelian invariants (0,0); simplified to 2 generators with 1 commutator relator.) The bm1 samples also lie in Gamma\E: MT t^2 = 8/3 and -7/3; N1 t = 2i, 3i; N2 t = 2i, -sqrt2. All of them give Z^2, which is consistent with constancy.
Consumer (N3 s.1, unchanged): pi_1 is abelian, so the two branch meridians at a self-node, which are conjugate, are equal, and Lemma N forces that component to be unramified. A free transverse self-node exists on Gamma\E. On MT both n1 = (-1,0) and n2 = (-1-b/2,e0) are ordinary nodes (c1 != 0 since b != -2/3), and neither lies on the other curve, since that happens only on N1 or N2 and those meetings are in E. On N1, n2 is free. On N2, n1 is free. So one of C1, C2 is unramified, which contradicts "ramified part exactly C1uC2". N3's alternative consumer (F1) needs no node.

## 5. Why dimension two, and what this retires
The decisive inputs are plane ZvK for a monic-in-y plane curve (so the complement group is determined by the x-discriminant braid data) and [TA] at a plane self-node. The 3D control has neither. The step is the same parameter-constancy step as N3 s.3, now run on the three curves where N3 stopped. It retires the "pointwise ZvK without constancy" gap for these three components (route-ledger 7338-7742, where two samples per component were insufficient), except at the 30 listed points.
Novelty: the registry has no Delta-constancy claim. N3 (C_20260923_R7_NODAL_III_STAR_U5_U7_EXCLUSION) covers U5 u U7 only, and bm1-r7-iii-star-delta-zvk is sample-only.

## 6. Non-claims
Not JC2. Nothing is claimed at the 30 residual points, on the artefact components (b=0,-1,-2, C2 through v1, C1 through v2) generically, for nodal (2,4)/(3,4), or for extra ramified components. The anchors rest on sirocco and are not interval-free analytic proofs.
sha256(12): lc_sage.sage 469eac012501, lc_gp.gp e591c998f7ad, zvk_q.sage c27f3fd2b2d1, eset.sage ceee294774ad.
