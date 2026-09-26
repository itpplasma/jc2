# Actual normalized local ring at an m=7 marked point

**Disposition: precise source-adapter block.** The dispatched m=7 evidence does
not identify a concrete singular marked point together with its original source
chart. Therefore it cannot derive that point's completed local ring
\(A=\mathcal O_{B,y}\), its semilocal normalization \(\bar A_y\), or its
conductor. No formal cusp is substituted for this missing source calculation.

## What the current source identities do determine

For each already-admitted actual prime \(B\mid\Gamma_3\), the reviewed
actual-prime identity restricts the marked ideal to
\[
 J A=(\Delta_B,R(Q_B))A,
 \qquad J\bar A_y=(\Delta_B,R(Q_B))\bar A_y.
\]
On the normalization, retaining every branch \(b\mapsto y\), this gives
\[
 \bar A_y\simeq\prod_{b\mapsto y}\mathbb C[[t_b]],\qquad
 \ell(\bar A_y/J\bar A_y)=
 \sum_{b\mapsto y}\min\{\operatorname{ord}_b\Delta_B,
                             \operatorname{ord}_bR(Q_B)\}.
\]
This is conditional on the branch restrictions and their orders being supplied.
The census records their general formula using the two roots of \(R\), but
does not enumerate the points or branch orders for a concrete source.

For the unknown actual local subring \(A\subset\bar A_y\), put
\(C=\bar A_y/A\) and \(\mathfrak c=(A:\bar A_y)=\operatorname{Ann}_A C\).
The exact normalization sequence yields
\[
 \ell(A/J)-\ell(\bar A_y/J\bar A_y)
 =\ell((J\bar A_y\cap A)/J)-\ell(C/JC).
\]
Neither term on the right is fixed by the normalized branch orders or the
dualizing-module defect length. In particular, the formal calculation for
\(\mathbb C[[t^2,t^3]]\) remains only a control and supplies no actual m=7
local-ring type or conductor.

## Exact missing adapter

To derive the requested objects at one point, the input packet must provide a
single frozen literal m=7 Keller pair \((P(x,y),Q(x,y))\), its split-chart
source coordinate maps and finite-normalizer map, and an actual prime
\(B\mid\Gamma_3\) with a specified marked point \(y\). On that same chart it
must identify the local equation/ideal of \(B\) and give the restrictions of
the original local coordinates to every normalization branch over \(y\),
including branch parameters and the expansions of \(\Delta=P-x_*\) and
\(R(Q_B)\). These data determine the completed image subring
\[
 A=\operatorname{im}\bigl(\widehat{\mathcal O}_{S,y}
       \longrightarrow\prod_{b\mapsto y}\mathbb C[[t_b]]\bigr),
\]
from which one can compute \(C\), \(\mathfrak c\), and the two correction
lengths while retaining all analytic branches. A valuation sum or a target
curve equation alone does not determine this image subring.

The current census explicitly says the m=7 packet has no selected concrete
Keller pair, no source-coordinate formulas for all generic \(B\), and no
branch-by-branch solution of the common marked ideal. The dualizing-embedding
calculation likewise states that no presentation of \(\mathcal O_{B,y}\) in
its branch DVRs (value semigroup, branch gluing, or module type) is supplied.
Thus the requested source chart is absent in the dispatched inputs; this is a
block in data, not evidence that a singular marked point exists or that the
desired local type is impossible.

## Status and next falsifier

The upstream identities used above have scoped reviews recorded in the m=7
source packet and the dualizing/conductor results. This capsule has no
independent review, and no capsule-specific verifier is registered or run.
The displayed normalization-sequence formula is an exact conditional identity;
it is not a source-derived conductor or sign result.

**Next falsifier:** supply one frozen actual m=7 source and a singular marked
\((B,y)\); construct its completed image ring from all branch expansions,
compute its normalization quotient and conductor, then evaluate
\((J\bar A_y\cap A)/J\) and \(C/JC\) for the actual two-output ideal. An
omitted branch or a mismatch in the normalization-sequence length identity
falsifies that computation. **Consumer:** `NORMALIZER_DIVISOR_BRIDGE`; local
m=7 scope only.

## Capsule edge and first missing implication

**Actual-source hypothesis:** the claim sought here is conditional on one
literal split-chart Keller pair \(F=(P(x,y),Q(x,y))\) with \(J(F)=1\), its
actual finite normalizer, an actual prime \(B\mid\Gamma_3\), and a specified
singular marked point \(y\in B\) satisfying
\(\Delta_B(y)=R(Q_B)(y)=0\). No such tuple with original-coordinate branch
expansions is present in the frozen inputs. The universal actual-prime ideal
identity is not that tuple.

**Proof-graph status:** no graph edge is closed. This is a narrowing within
`NORMALIZER_DIVISOR_BRIDGE`, not a completed edge: the global route advances
only after a downstream source-specific consumer receives the actual local
ring and full divisor data. The capsule sharpens the first open step to the
local-source adapter: from original-coordinate expansions on every branch over \(y\), form
the actual image subring \(A\subset\prod_{b\mapsto y}\mathbb C[[t_b]]\), then
derive its normalization quotient and conductor. Existing branch-order
identities advance only the normalized quotient; they do not identify \(A\).

**Hostile falsifier:** if a purported source result sets
\(A=\mathbb C[[t^2,t^3]]\), or assigns its conductor \(t^2\mathbb C[[t]]\),
without obtaining that subring from all original-coordinate branch
expansions of the same actual source, it fails the capsule's source-witness
criterion. Likewise, omitting one branch in constructing the image subring
invalidates the claimed local ring and conductor. The cusp calculation above
is only a control for this falsifier, not evidence that the hostile local type
occurs.

**Global path boundary:** the controller-path map identifies actual-source
joint geometry as a global backup. This local ring criterion supplies neither
a same-source chart/marked-ring adapter nor the complete component and
infinity ledger needed downstream. The first missing implication is from the
original-coordinate source chart to the actual completed image subring on all
branches of a marked point; the separate downstream intersection bound also
remains open.
