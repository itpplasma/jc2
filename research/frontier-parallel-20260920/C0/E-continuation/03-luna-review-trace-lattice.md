# Luna review: C0/E all-order trace separation

Date: 20 September 2026. **INDEPENDENT-PASS-WITH-SCOPE.**

Reviewed inputs:

- `01-all-order-trace-separation.md`;
- `02-source-capacity-and-trace-lattice.md`;
- the inherited source-boundary and trace-image packets cited there.

## Passed mathematics

Conditional on the local source theorem

\[
T=\operatorname{Tr}_{L/K}(\mathbf C[x,y]),\qquad T/R=L(D,Y),
\]
and its analytic-to-algebraic adapter, the local numerator calculation is
correct.  If `d` has pairwise distinct local branch factors `f_i`, then

\[
(a_k)_p=\bigl(\prod_{j\ne i}f_j^k:1\le i\le r\bigr),
\qquad
\operatorname{length}\,\mathcal O_p/(a_k)_p
=k^2\sum_{i<j}I_p(f_i,f_j).
\]

The height-one pole separation, colon exact sequence, regular-sequence
length calculation, and controls (node, arbitrary tangency, unibranch cusp,
cusp-plus-branch, and triple point) are valid at their stated analytic scope.
The same-source capacity identity and the negative-Euler exclusion of a
single everywhere-unramified slice also pass under the inherited boundary
package, including its residue-degree and `b_j` corrections.

## Boundary of the result

The identification `T/R=L(D,Y)` is not independently established by these
packets.  Neither is the algebraic-to-analytic trace-image adapter.  Thus the
all-order numerator ideals and capacity lattice are conditional interfaces,
not a universal trace theorem.  Even granting them, the equality with the
pole-bounded E source space and vanishing of the velocity-weighted functional
remain open.

**First unsupported implication:**

\[
\operatorname{Tr}_{L/K}(\mathbf C[x,y])/R=L(D,Y)
\quad\text{for the actual polynomial Keller source.}
\]

No C0/E closure or JC2 conclusion follows.  The target numerator ideal must
remain distinct from the normalizer retained ideal and from E's bounded
source subspace.

