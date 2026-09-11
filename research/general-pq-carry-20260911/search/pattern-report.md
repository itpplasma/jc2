# Order-pattern report (11 September 2026)

The two cluster shards completed all 1,392 manifest tasks. Every output has a
matching SHA-256 sidecar receipt and the batch controller re-verified all 1,392
as `SKIPPED_VERIFIED_COMPLETE` after the receipts were repaired. The retained
summary is [campaign-summary-20260911.json](campaign-summary-20260911.json);
raw result files remain at the two cluster run roots recorded in `launch.json`.

The campaign contains 33,408 sampled coefficient systems over the prime
1009. No sample was modularly consistent with the full effective tail
relation. Every sample had full coefficient rank (p+q-3), so the rank
defect was zero throughout the grid. These facts are finite-field search
observations, not characteristic-zero exclusions.

## A reusable valuation skeleton

For the dense samples, write (r) for an effective Magnus index and include
the fixed (r=q) column. The following candidate first-order formula matched
the modal order at every one of 14,504 tested column/settings, and was a lower
bound for all 376,320 individual dense records:

\[
\nu_r(p,q,\beta,s)=
\begin{cases}
(-r)\beta, & r<0,\\
\max\{1,(p-1-r)\beta-s\}, & 1\le r\le p-2,\\
1, & r=p-1,\\
\max\{1,(2p-2-r)\beta-2s\}, & p+1\le r\le q.
\end{cases}
\]

The effective indices omit multiples of (p), as in the compiler. The last
line includes the fixed (r=q) column. The clipping at one records the point
where the first possible order has already reached the retained tail window.
The formula was checked for the chain (p=2d,q=3d), (d=3,\ldots,8), and
the broad even grid (4\le p\le16, p<q<2p), at the manifest's beta and
remainder placements. It is a pattern extracted from modular samples; the
next proof task is to derive it from the block compiler and then compute the
associated leading determinant or syzygy symbolically.

The pattern has a useful consequence for proof mining. Away from the clipped
orders, the columns have distinct predictable leading rows. This suggests a
universal block-triangular pivot certificate. The exceptional cases are
exactly the clipped order-one columns and coefficient cancellations that can
raise an observed order; they should be isolated as algebraic strata rather
than treated as numerical survivors. The existing exact identities

\[
F_p=-\frac{L}{p}F_1,
\qquad
\frac{\partial F_k}{\partial L}=\frac{\partial F_{k+1}}{partial E}
\]

are the first two p,q-independent relations to combine with this skeleton.
The data do not establish a third identity, but they specify which block
orders a candidate relation must connect.

`pattern_check.py` replays the lower-bound and modal checks against raw output
directories. It deliberately reports a conjecture-mining result rather than
claiming a proof.
