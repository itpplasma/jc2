# The actual m=9 double-root branch has cusp conductor length one

**Disposition: narrowed.** Under the reviewed literal m=9 split-chart and all-root hypotheses, the double root gives an actual retained unibranch cusp in the finite normalizer. Its completed local ring is analytically the ordinary cusp
\[
 A=\mathbb C[[s^2,s^3]]\subset \bar A=\mathbb C[[s]].
\]
Its conductor is \(\mathfrak c=s^2\bar A=(s^2,s^3)A\); the conductor exponent on the normalization is 2, while both \(\ell_A(A/\mathfrak c)\) and the normalization defect \(\ell_A(\bar A/A)\) are 1. This is a source-branch calculation. It neither transfers the m=7 two-output correction nor alters the separate zero conductor correction on the smooth marked target branches.

## Source-centre and local-ring hypotheses

Use the same actual m=9 Keller pair and finite normalizer throughout. The source-centre criterion for a generic prime \(B\) over \(\Gamma_3\) is the original-coordinate valuation pair: \(B\) is retained exactly when \((v_B(x),v_B(y))\in\mathbb Z_{\ge0}^2\), and is missing otherwise. At each of the seven root incidences, the reviewed source chart proves the component is retained with generic coefficient one; the double root has one local branch, intersection \(I(B,M_0)=2\), and residue ramification index \(e(q_B)=3\). The chart proof gives source coordinate orders \((\operatorname{ord}(t),\operatorname{ord}(u-u_0))=(2,3)\). Here \(t=0\) is the boundary curve \(M_0\), and \(u\) is a parameter along the smooth target curve \(\Gamma_0\).

These orders determine the primitive plane-branch semigroup \(\langle2,3\rangle\). Equivalently, after analytic coordinate changes its equation is \(v^2-u^3=0\), parametrized by \((u,v)=(s^2,s^3)\). The conductor ideal consists of all series of order at least 2 in \(\bar A\), hence \(s^2\bar A\); the only normalization class missing from \(A\) is the class of \(s\). Thus the conductor quotient and normalization quotient each have length one, with no use of the nodal factor \(z^2+1\).

The transfer to any m=7 assertion would require an actual m=7 marked prime with this local analytic type (or its separately computed type), its source-centre valuation pair, and the actual two-output ideal \(J=(\Delta,R(Q))\) in that local ring, together with the conductor/trace embedding and the two correction lengths
\[
 \ell((J\bar A\cap A)/J),\qquad \ell(\bar A/(A+J\bar A))=\ell(C/JC).
\]
The m=7 duality result supplies only the general defect identity and explicitly leaves these Tor/conductor corrections undetermined. The formal cusp used there is an algebra control, not evidence that an m=7 Keller source has this marked branch or this ideal position. Even in one shared normalizer, the source-centre rule classifies an existing prime; it does not identify the m=9 cusp prime with an m=7 singular marked prime, or identify their completed local rings. Such transfer needs an explicit same-prime/point identification or a proved local-ring map preserving the marked ideal and conductor data.

## Scope distinction and limits

The m=9 marked-conductor-zero result concerns the conductor of the *target curve* \(\Gamma_3\), whose node preimages are \(z=\pm i\), and proves those points are away from the selected simple marked roots and infinity. Its smooth-branch polar correction is zero there. The double-root result above concerns instead the conductor of the *actual source branch* \(B\) at a different marked incidence; that branch is singular and has conductor exponent 2. No substitution of \(z^2+1\) computes this cusp conductor.

The local cusp calculation alone does not evaluate a two-output quotient on \(B\), sign its contribution to \(T_{iB}\), determine the grouping or full residue maps of all seven marked branches, or bound \(\mu\). It yields no m=7, m=9, row-8c, or JC2 exclusion. The seven-root source calculation is author-proof with fresh independent review pending; the earlier simple-mark conductor calculation has independent pass with scope.

**Next falsifier:** on the same actual normalizer, exhibit or rule out an identification of the m=9 cusp point with the m=7 marked prime; at that m=7 point give the local parametrization, valuation pair, and two-output ideal, then compute both correction lengths above. A mismatch with the claimed local ring/conductor or with the exact normalization-length identity would falsify the proposed transfer. Until then, the precise conclusion is only that the m=9 double-root source branch has conductor exponent 2 and conductor/normalization defect length 1.
