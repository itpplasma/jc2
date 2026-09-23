# bl3-review-thm-d-72-108: fresh Opus review of Thm D / Cor D (the (72,108) chart cell)

- CLAIM: Thm D (bl2-r8c-72-108-leading-form) is valid at chart scope. Cor D is CONDITIONAL on (G1') and (G3).
  (G3), new and exact: GGV17 Cor 5.21(4) for the chart pair <=> beta_4=0 and [f^2]b_17=0.
- STATUS: review verdict Thm D INDEPENDENT-PASS-WITH-SCOPE. (G3) equivalence is AUTHOR-PROOF (this reviewer) plus
  EXACT-COMPUTATION-SCOPED (PARI/gp symbolic). [5] quotes QUOTED-CHECKED by this reader.
- BASE: 6f745727 (origin/main). Inputs frozen by sha256 in review.md.
- CELL: FA/08 row 8c (b2), d=18, (72,108) under (H5) (FA/17 s.1, s.3).
- MECHANISM: E1-chart weight bookkeeping gives the GGV17 corner data in the frame x=u, y=f. A0=(1/m)en_10(P)=(9,27).
- DEPENDS-ON: TD(iv) (IPWS); transfer eq. (3); GGV17 Def 4.3, Notation 1.6, Rem 1.8, Prop 5.20; [5] Thm 2.20, p.17, s.6 table;
  GGHV22 table p.3, Prop 4.1, Thm 5.1, Cor 5.7 (quoted).
- CONTROLS: Morrow g^2,g^3 fails Def 4.3 clause [P,Q] in K^x (J=0). C x C* (u^2, u^3+lam f/u) lies in L(1) and fails
  v_{1,-1}(en_10)<0. Punctured-plane pairs fail at the same line. Danielewski and fold cusp fail [P,Q] in K^x. Briancon has no Q.
  The 3D control and RK maps have no plane polygon (chart eq. (3) line 1).
- FIRST GAP: transfer of GGHV22 Prop 4.1's upper corners (0,9)/(1,0) to a non-minimal standard pair. It needs the Succ window (G3).
- NON-CLAIMS: no exclusion, no JC2, no status change.

Full review, oracle and card: review.md, oracle_leading.gp, oracle_leading.log, sources/arXiv-1708.07936.pdf.
Retires: the framing "G1 = minimality in [5]'s tables". [5]'s chain theorem (Thm 2.20) and admissibility (p.17) are stated
for every standard (m,n)-pair. What remains open is the upper-edge hypothesis, reduced to two chart coefficients.
Next decisive test: decide whether a Keller chart pair forces beta_4=0 and [f^2]b_17=0 (the -1,1 line), e.g. via
l_{-1,1}(P)^3 ~ l_{-1,1}(Q)^2 and GGV Cor 7.4 at direction (-1,1). Alternatively, locate GGHV22's source for the (0,9) corner.
