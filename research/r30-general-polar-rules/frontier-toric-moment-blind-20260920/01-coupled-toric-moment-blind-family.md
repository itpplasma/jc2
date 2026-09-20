# Coupled toric moments have an all-order blind family

**Status:** `INDEPENDENT-PASS-WITH-SCOPE`; countercontrol only.  Base
`origin/main@50cd171e`.  No Keller pair is constructed.

For (H=x^uy^v), (r=2,s=3,\beta=1), set
\[
 U=x+y^v,\quad T=y+x^2+y^{2v},\quad V=\tfrac32HU+T,
 \quad P=H^2+U,\quad Q=H^3+V.
\]
Then the exact coupled residual is (W=2V-3HU=2T), and (U,V) lie in the
literal RNS rectangles for every (v\ge2).  The direct determinant is
\[
\begin{aligned}
J(P,Q)=1&+2vy^{2v-1}-2vxy^{v-1}+\tfrac{3v}{2}x^2y^{v-1}
 -\tfrac{3v}{2}y^{3v-1}\\
&+2xy^{2v}-4vx^3y^{2v-1}+4vxy^{4v-1},
\end{aligned}
\]
so this is explicitly non-Keller (and (P) has critical points).

In toric coordinates (M=H,z=y),
\[
 U=Mz^{-v}+z^v,\qquad W=2(z+U^2-2M).
\]
For the proposed coupled moments
\[
 \mathcal A_n(M)=\operatorname{Res}_{z=0}(WU^n,d_zU),
\]
the exact hierarchy is
\[
 \mathcal A_n'+2nM\mathcal A_{n-1}=-2[U^n]_{v-1}
\]
when (J(P,Q)=1), with (D=J(P,Q)) replacing (1) for a general pair.
For this family, every moment and every right-hand coefficient vanishes for
all (n\): the (U^2-2M) term has an explicit primitive, while all remaining
exponents are multiples of (v).  Thus the complete moment hierarchy reads
\(0=0\) despite the nonconstant determinant.

**Reviewed conclusion.** The implication
\[
\text{all coupled toric moments vanish}
 \Longrightarrow \text{the full residual defect vanishes or leaves the rectangles}
\]
is false.  The moments annihilate zero-weight central rows and miss the
transverse term (z=y).  The first unsupported bridge is completeness of the
residue projection; a stronger invariant may still use the discarded angular
coefficients or a source-uniform submersion condition.  This control does not
refute a Keller-specific theorem.

## Luna replay

Fresh Luna review passes the toric-coordinate identities, coupled residual,
rectangle supports and all-order residue blindness, with the sign convention
\(J(H,F)=x^{u-1}y^{v-1}(uy\partial_y-vx\partial_x)F\).  Preserve the full
RNS problem as open; do not promote moment completeness.
