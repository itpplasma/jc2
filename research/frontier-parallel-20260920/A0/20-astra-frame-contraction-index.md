# A0-20 Astra frame-contraction index control

20 September 2026. **AUTHOR-DERIVATION; fresh Luna review required.**
No JC2 closure or counterexample is claimed.

Let (K\subset L) be the fixed source extension of degree (mu>1), and
let (g_i,h_i\in B) be a trace-dual frame:

\[
\operatorname{Tr}_{L/K}(g_i h_j)=\delta_{ij},\qquad
\sum_i g_i h_i=1.
\]

Contract only the polynomial sections by (g_i(\tau)=g_i(\tau x,\tau y)),
and write (g(\tau)=gM(\tau)) in the original (K)-basis, with
(M(1)=I). At (	au=0) the sections are constants, so
(\operatorname{rank}_K M(0)=1): at least one is nonzero by the displayed
dual-frame identity, while constants span one dimension. Therefore

\[
m:=\operatorname{ord}_{\tau=0}\det M(\tau)\ge \mu-1.
\tag{1}
\]

The unique restored dual frame is (\widehat h(\tau)=M(\tau)^{-1}h). Its
parameter connection satisfies

\[
\operatorname{Tr}_{L/K}\!\left(\sum_i\widehat h_i(\tau)
\partial_\tau g_i(\tau)\,d\tau\right)
=\operatorname{tr}(M^{-1}M')d\tau
=d_\tau\log\det M,
\]

so its residue at (	au=0) is the integer (m\gemu-1). Thus source
contractibility does not deform a finite trace frame to an integrally dual
frame: restoring duality necessarily introduces a reciprocal parameter
sector. A local model (z^e=h), with sections (1,	au z,ldots,	au z^{e-1}),
realizes equality (m=e-1); the localized quadratic Keller model has the same
(d\tau/\tau) term. Polynomial automorphisms have (mu=1), so no defect.

This falsifies the proposed adapter “contract polynomial sections, restore
duality, and transfer the zero curvature of the collapsed frame to the full
frame.” The parameter residue is not identified with the target residue of the
canonical A0 curvature class, and target denominators may remain.

**First unsupported implication.** The full frame admits a deformation whose
determinant index is zero and whose curvature transgression lies in the
(H^{\rm sat}_0)-valued bracket/boundary span. No source-contractibility
argument proves this; the direct contraction has the positive index (1).

**Controls.** Non-Keller finite extensions satisfy the same index identity, so
the index alone is not a Keller contradiction. The cyclic and localized
quadratic examples are controls, not (\mathbf A^2) Keller counterexamples.

**Finite review tasks.** Recheck the rank-one specialization, the
(\operatorname{tr}(M^{-1}M')) identity, and the two local frame examples;
do not infer a target-residue obstruction from the parameter residue.
