# Same-source coefficient bridge audit

26 September 2026. **PRECISE BLOCK.** This continuation checks the strongest available
same-source chart/Jacobian input against the (L=V(x)) gradient ideal. It adds no
universal root restriction.

Fix one actual polynomial pair and write its complete finite coefficient tables as
\[
P=\sum_{i,j\ge0}a_{ij}x^iy^j=\sum_{i\ge0}p_i(y)x^i,
\qquad
Q=\sum_{i,j\ge0}b_{ij}x^iy^j=\sum_{i\ge0}q_i(y)x^i.
\]
The tested ideal on (L) uses the two coefficient rows
\[
p_1(y)=\sum_j a_{1j}y^j,\qquad p_0'(y)=\sum_{j\ge1}j a_{0j}y^{j-1}.
\]
For exact (J(P,Q)=\kappa\ne0), the same table necessarily satisfies, for every
(n\ge0),
\[
\sum_{i+j=n+1}(i p_iq_j'-j p_i'q_j)=\begin{cases}\kappa&n=0,\\0&n>0.\end{cases}
\]
The (n=0) row is (p_1q_0'-p_0'q_1=\kappa); it proves
\((p_1,p_0')=\mathbb C[y]). Thus an exact mate cannot have a finite critical point
on (L), independent of the chart assumptions.

The actual chart support conditions, in the frozen coordinates
(t=xy,D=x^3y^2), instead test the same finite table through
(x^iy^j=t^{3j-2i}D^{i-j}), with cancellation grouped at each (t)-power,
then (D=D_0=1+t^2w_0) or (D=D_1=1+t+t^2w_1). The restriction theorem
proves that all pairs of polynomial boundary restrictions are attained by elements
of (A\cap\mathbb C[x,y]), and the common-ring/Jacobian continuation proves the
prescribed boundary maps and chart Jacobian can be matched to every finite order
(and formally to all chart orders). Its explicit boundary coefficient functionals
are combinations across these (t,D) diagonals. Neither result gives an identity
reducing those functionals, or the complete support inequalities, to the two
(x)-coefficient rows (a_{1j},a_{0j}) above while retaining an exact global
polynomial Jacobian.

This distinction is the obstruction to the requested bridge. The formal chart pair
need not be one finite polynomial pair; the interpolating polynomial pair need not
satisfy the exact full Jacobian tower. Combining those two statements would silently
replace the required common coefficient table. No coefficient relation beyond the
full Jacobian tower and the separate chart restrictions has been established here.
In particular, the universal common-root claim is contradicted by the exact-J row if
it is asserted of an actual mate, and no such mate (or nonconstant-J counter-control)
is constructed.

**Disposition.** Scoped precise block: to advance this divisor route one needs an
identity or inequality, for one finite common pair, coupling its complete chart
restriction/support table to (p_1,p_0') (or to the full (n=0) Bezout row),
while imposing all Jacobian coefficient equations. The reviewed boundary surjectivity
and finite/formal chart correction do not provide it. This does not exclude the m=9
source or JC2 and does not prove the bridge impossible. The unbounded-tail control
remains ansatz-specific.

## Provenance

Task base: `ed9230009c89fd517192009ba057ac9b87f4ecdd`. The only new artifact is this
file under the assigned job subtree; no shared state or other job was changed. The
reviewed inputs are the task's existing `result.md`, shortlist-07 result and review,
the source-intersection continuation, and the common-ring formal-Jacobian result
with its independent audit. Patch digest is recorded in the accompanying
`freeze.json`.
