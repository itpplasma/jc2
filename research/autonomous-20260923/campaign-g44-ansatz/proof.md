# G44 support ansatz audit

23 September 2026. AUTHOR-PROOF; independent review has not been requested.
Work is confined to this campaign directory. Frozen base checkout:
`8c98d2f031d285936dbcc16b82a3e6c203a1c6b1`.

## Result and scope

The proposed GGV-motivated subfamily E2 in `research/coord-20260922/cex-shape-search/target.py`
sets all coefficients on shape-search layers (L=1,2) to zero. At the exact G44 common-chart
carrier, the already reviewed original-frame upper-edge theorem forces nonzero coefficients on
both layers. More generally it forces one nonzero monomial on every layer (L=0,1,\ldots,22).
Thus E2 is incompatible with the exact G44 edge data. This is a support-model correction only;
the separate actual-E1 pole-return theorem already excludes that admitted G44 cell, and is not
reopened here.

This does not refute a possible E2-like assertion for some other carrier, nor does it transfer to
the open d=24 cells. The rational examples below are controls, not GGV standard pairs or Keller
sources satisfying both G44 edges.

## Exact original-frame implication

Use the reviewed G44 edge packet in its polynomial frame (U=u,;V=f+\lambda):

\[
 \ell_{-2,1}(P)=e\,[V(V^2U-\beta)]^{22},\qquad e\beta\ne0.
\]

This is the upper edge in `row8c-g44-original-frame-low/proof.md`, reviewed at IPWS scope in its
Luna report. Expanding with (L=22-j) gives

\[
 \ell_{-2,1}(P)
   =e\sum_{L=0}^{22}\binom{22}{L}(-\beta)^L
       U^{22-L}V^{66-2L}.
\]

For the shape-search convention (L_{sh}=44-(b-a)), the monomial at index (L) has
\[
44-((66-2L)-(22-L))=L_{sh}=L.
\]
Its coefficient (e\binom{22}{L}(-\beta)^L) is nonzero in characteristic zero. In particular,
the ((a,b)=(21,64)) coefficient on layer 1 is (-22e\beta\), and the ((20,62)) coefficient
on layer 2 is (231e\beta^2\). Neither can be canceled by terms outside this face: they are the
maximal ((-2,1))-weight monomial in their respective (U)-columns. A constant (V)-translation
also cannot remove them, since a term of larger (V)-exponent in either column would have larger
\((-2,1)\)-weight than the stated face.

All these forced monomials lie in the full cell88 support superset: (a=22-L\in[0,22]),
\(b=66-2L\le44+a\), and the top term is ((22,66)\). They do not include ((22,65)\). The
upper edge therefore fits the original envelope and its normalization while directly contradicting
E2. The vanishing of the line (b-a=44) away from the top, supplied by the slope-one exclusion,
does not imply that the next two lines are empty.

## Where the proposed inference fails

The GGHV17 section 6 row records the chain (A_0=(11,33)\to A_1=(19/4,8)). In Theorem 2.20(8),
the successor (A_1) belongs to the transformed pair after adjoining (x^{1/4}) and applying the
root shift; it is not an original-lattice support point of (P). The exact G44 edge theorem
recovers original support by a separate auxiliary and Corollary 7.4 argument. Its upper edge has
slope 2 and supplies the terms on layers 1 and 2 that the proposed slope-4-only reading omits.

The transferable conclusion for this exact carrier is the complete support strip above, not a
gap modulo 3. The underlying edge theorem is scoped to the d=22,G44 chart and does not prove an
analogous upper face for d=24. The d=24 cell dossier identifies the first missing steps: C42 and
C48 chains have length at least two, while C45 does not have the unique E1 top vertex used by the
G44 propagation. No larger G44-shaped ansatz is being transferred.

## Exact rational and Jacobian-zero controls

Set (G=V(V^2U-1)=UV^3-V), (F=G^{11}), and (P=F^2=G^{22}). Then
\[
P=V^{22}(V^2U-1)^{22}
\]
is the exact ℚ-control for the upper-edge expansion: it lies in the full cell88 envelope and
has nonzero coefficients on every layer (L=0,\ldots,22). It is a square, and with the
polynomial (Q_0=F^3=G^{33}),
\[
[P,Q_0]=[G^{22},G^{33}]=0.
\]
In the Lemma-S cascade its formal root is (S=G), so (T=S^{33}=Q_0) has no negative support.
It therefore satisfies the no-negative-coefficient equations at every layer while lying on
the (J=0) locus. A nonempty cascade variety, or one carrying line-1/2 coefficients, is not a
nonzero-Jacobian point.

For the same (P), there is also the cheap rational-mate control
\[
Q_{rat}=-\frac{1}{44V^2G^{21}},\qquad [P,Q_{rat}]=1,
\]
because ([G,-1/(2V^2)]=1). This mate has poles and is not a polynomial. It shows over
\(\mathbb Q(U,V)\) that the support and a rational constant-bracket mate do not give the
polynomial-mate hypothesis needed for a Keller pair. The exact rational computation is in
`check.py`.

For the E2 scan, the immediate repair is to retain the whole original support superset and impose
the actual upper-edge coefficient conditions when their source hypotheses hold. Any nonzero-J
emptiness computation must also separate the exact square/J=0 locus, for example by adjoining a
Rabinowitsch equation (wJ-1=0) before testing whether the ideal is the unit ideal.

## Pinned inputs

- Claude's G44 shape-search baseline: commit `074c19167d450cd768108b2b6c9b96eec5ab729c`.
- Exact G44 original edges: `research/autonomous-20260923/row8c-g44-original-frame-low/proof.md` and
  `review-luna/review.md` (existing IPWS; only the stated upper-edge result is used).
- The separate actual-E1 exclusion is acknowledged as existing evidence, not used or rechecked.
- d=24 scope boundary: `research/coord-20260922/bn1-chart-d24-cell-list-pole-return/proof.md`,
  section 4; no d=24 claim is made.
- Exact control: `python3 research/autonomous-20260923/campaign-g44-ansatz/check.py`.

This note is a first-bad-bridge / support correction for G44. It is not a new G44 exclusion,
a d=24 theorem, or a statement about unrestricted JC2.
