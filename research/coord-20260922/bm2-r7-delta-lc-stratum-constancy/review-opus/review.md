# Review (fresh, Opus): Theorem N3-Delta, Lemma LC along the three genuine nodal III* Delta components

| Card | |
|---|---|
| VERDICT | INDEPENDENT-PASS-WITH-SCOPE |
| SCOPE | Nodal III* pair C1, C2 (N3 normal form), (b,e0) on MT, N1 or N2 minus the 34-point E of s.3: pi_1(C^2-C1uC2)=Z^2, and N3's consumer (Lemma N at a free self-node) excludes ramified part exactly C1uC2 (or an affine image) at every mu, excess and Y. 30 points of E stay open (4 on b=-2/3 closed by Thm M*). The anchor value rests on computation (sirocco plus this review's own float oracle), not on an interval-free analytic proof. |
| FIRST BAD BRIDGE | None. Two text slips, no effect: s.2 says MT has "19 roots" (it has 17, matching eset.log); "D = 16 t^12 * x ..." writes the x-leading coefficient 16t^12 as a prefactor, while D has no t-content on MT. |
| DEPENDENCIES | Lemma LC: bb5 AUTHOR-PROOF with an independent Opus pass (bb5 review-opus s.1), reconstructed again here. Lemma N + [TA] + [S6]: N3, Luna IPWS. bb6 III* normal form: IPWS. Thm M*: IPWS (used only for the 4 points on b=-2/3). Affine ZvK for monic-in-y curves: classical. |
| ORACLES | (1) SymPy Res_y(F,F_y) and factor_list (disc_sympy.log), with no Singular or PARI: the same linear x-factors, multiplicities and t-content, and the exceptional t-factors derived from pairwise root differences, lc and content equal the author's lists on all three components. (2) My own numerical braid monodromy (bm_own.py, numpy tracking plus Hurwitz moves, GAP; no sirocco or Sage): Z^2 at the 3 anchors and at 3 new points of S; controls behave as expected. |
| CONTROLS | b=-2/3 (Thm M): my oracle gives the nonabelian group <f1,f2,f4 | [f1,f2],[f1,f4], f2f4f2=f4f2f4> (Z x B_3); the point lies in E through a root collision. Cusp y^2=x^3 gives B_3. External controls fail at the consumer ([TA] for C*xC and RK, target for Danielewski, no plane complement in 3D). |
| NOVELTY | Registry line 415: N3 covers U5 u U7 only and lists nodal Delta as OPEN. No prior Delta-constancy claim. |
| NEXT | 30 residual points of E: the order-4 point, MTnN1, MTnN2, N1nN2=(0,0) with C1=C2, and meetings with the artefact loci. |

## 1. Reconstruction of the decisive steps
**Parametrizations.** Substituting gives MT: 3b+4=-3t^2 and 108e0^2=27t^6; N1: b^2(b+1)=-t^2(1+t^2)^2=-4e0^2;
N2: b^2(b+2)=-8t^2(1+t^2)^2=-8e0^2. Each map is onto its cubic, since t^2 is fixed by b and the sign
flip t->-t flips e0. It is injective except at the node (0,0) of N1 and N2 (t=+-i, both in E_t).
Hence C_t minus E_t (connected) maps onto Gamma\E.
**Lemma LC.** Take F in Q[t][x,y], monic of degree 4 in y. If D(t,.) has fixed degree 12 and exactly
k distinct roots on S, the roots form a k-sheeted covering over S, with no escape to infinity
because lc_x never vanishes. F_t is reduced because D is not identically 0. Monic in y means no
vertical asymptotes, so affine ZvK gives <g_i | g_i = beta_j(g_i)> for any generating set of loops.
Locally in t the loops can be kept fixed away from the moving roots, so the braids are locally
constant, and constancy holds on connected S. Fixed degree and fixed count also fix the
multiplicities locally. The lemma is valid, and it needs no genericity of the projection. This
agrees with bb5 review-opus s.1.
**Hypotheses on S.** D is a product of linear x-factors (MT: x, x+1, 3x+3t^2+4, 6x-3t^2+2,
9t^2x-4, 144t^2x-81t^4+72t^2-16; N1 and N2 as in the logs, with t-content (t^2+1)^4). So D(t0,.)
has degree 12 and k distinct roots unless t0 kills a leading coefficient, the content, or a
difference of two roots. My SymPy derivation of that set equals the author's (MT 10 factors, 17
roots; N1 and N2 8 factors, 13 roots each). eset.sage's 17+12+12-7=34 matches: the only
meetings are MTnN1 at b=-8/9 (Res = 16(9b+8)^4), MTnN2 at b=-8/3 and b=-2/3
(Res = 16(3b+2)^2(3b+8)^4), and N1nN2 at (0,0) only (Res = 16b^6), see inter.log.
**Anchor.** t=1, 2, 2 lie in S. Sirocco gives Z^2 in two projections (the author's logs). My oracle
gives <f1,f2|[f1,f2]> with low-index profile [1,4,8,15,21] (cumulative, as for Z^2) at
(-7/3,1/2), (-5,-5), (-10,-10), and also at new points of S: MT t=-1/2 (-19/12,-1/16), MT t=3
(-31/3,27/2), N1 t=1/2 (-5/4,-5/16), N2 t=1/2 (-5/2,-5/8). Every run agrees with constancy.
H_1 = Z^2 for two irreducible curves, so "abelian" is equivalent to "Z^2".
**Consumer.** n1=(-1,0) lies on C2 exactly on N1, and n2=(-1-b/2,e0) lies on C1 exactly on N2
(direct substitution). n2 is an ordinary node of C2 when c1 != 0, i.e. b != -2/3. MT meets N1 and
N2 only in E points, and N1 meets N2 only at (0,0), which is in E. So on Gamma\E a free transverse
self-node exists (n1 and n2 on MT, n2 on N1, n1 on N2). With pi_1 abelian, the two branch
meridians there are equal, and Lemma N makes that component unramified. This contradicts
"ramified part exactly C1uC2". The consumer is pointwise and does not depend on the U5/U7 stratum.

## 2. Applicability, dimension two, controls
Actual Keller pair: the input is a plane Keller source whose ramified part is the given pair
(bb6 normal form, IPWS). The plane enters twice: through ZvK for a plane-curve complement, and
through [TA] at a transverse self-node of a source C^2. Each external control fails where the
author says: C*xC and RK at [TA], Danielewski at [S6]/ZvK (the target is not C^2), and the 3D
control at the plane complement. The internal control is decisive. At b=-2/3 the group really is
nonabelian (my run), and LC does not carry Z^2 into that point, because the factors x-b and
x+1+b/2 collide there and the point is placed in E automatically. The order-4 point is flagged
by the degree drop at t=0. My tracker cannot run at e0=0 (the y->-y symmetry makes swaps
simultaneous), so the group there was not computed. It is not claimed.

## 3. Scope limits (not defects)
- The anchors are computational. Sirocco is certified path tracking. My oracle is a guarded
  floating-point computation (steps with displacement <= 0.2 * root separation) and is a
  corroboration, not a certificate. The pass is scoped to EXACT-COMPUTATION-SCOPED anchors.
- Nothing is claimed at the 30 points, on the artefact components generically, for nodal (2,4)/(3,4),
  or with extra ramified components. This is not JC2.
Files (sha256/12): bm_own.py 4de062fd7022, disc_sympy.py b7cb0a16ab36, run.sh f2a26f1aa9e0;
logs: *.log in this directory (cusp, ctl_b23, mt_t1, n1_t2, n2_t2, mt_tm12, mt_t3, n1_t12,
n2_t12, disc_sympy, inter). Base befbc3aa; no git writes.
