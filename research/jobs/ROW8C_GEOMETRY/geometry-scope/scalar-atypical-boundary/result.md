# Exact-Jacobian test for finite scalar limits over target infinity

25 September 2026. **NARROWING; no boundary classification or exclusion claimed.**

## Frozen source hypotheses

Keep the same hypothetical Keller source and scalar map as in the reviewed
infinity-atypical reduction: (F=(P,Q):\mathbb A^2\to\mathbb A^2),
\(J(P,Q)=1\), in its fixed (d=0) frame, and
\[
 H=g(P,Q),\quad s=P-\beta,\quad V=Q-\theta P-\zeta,\quad
 g=V^2-\lambda^2s(s+\rho)^2,
 \qquad \lambda\rho\ne0.
\]
The two marked missing primes over (g=0), the no-finite-contact branch,
and its forced active image (g=\kappa) remain assumptions. This note does
not replace (F) by another polynomial map.

## Necessary condition at a divisorial source end

Let (E) be any prime divisor on a smooth compactification of this same
source, and suppose its generic point is an end over target infinity with
\(s,V\) both having poles while (H\) extends finitely across (E).
For the divisorial valuation \(\nu_E\), the leading pole terms in
\(V^2-\lambda^2s(s+\rho)^2\) must cancel. Therefore
\[
 2\nu_E(V)=3\nu_E(s)<0.
\]
As valuations are integral, write \(\nu_E(s)=-2r\) and
\(\nu_E(V)=-3r\) for some integer \(r\ge1\). In local coordinates
\((t,z)\) with (E=(t=0)), the leading coefficients satisfy
\[
 s=a(z)t^{-2r}+\cdots,\qquad V=b(z)t^{-3r}+\cdots,
 \qquad b(z)^2=\lambda^2a(z)^3.
\]
This is a necessary cancellation condition, not a construction of an end.

There is also an exact source identity. The linear change ((P,Q)\mapsto
(s,V)) has determinant one, so (J(s,V)=1), and hence
\[
 J(s,H)=2V,\qquad ds\wedge dH=2V\,dx\wedge dy.
\]
Write \(dx\wedge dy=u(t,z)t^kdt\wedge dz\), where (u) is a unit and
\(k=\operatorname{ord}_E(dx\wedge dy)\) is the source-volume discrepancy
for this valuation. If the boundary restriction is horizontal,
\(H|_E=h(z)\) with (h'\not\equiv0\), comparison at a generic point gives
\[
 k=r-1,\qquad -2r a(z)h'(z)=2b(z)u(0,z).
\]
If instead (H|_E=c) is constant and generically
\(H-c=t^m\phi(z)+O(t^{m+1})\), the coefficient at order
\(t^{m-2r-1}dt\wedge dz\) in \(ds\wedge dH\) is
\(-(2r a\phi'+m a'\phi)\).
When this combined coefficient is nonzero generically, comparison gives
(m=k-r+1) and
\(-(2r a\phi'+m a'\phi)=2b u(0,z)\). If it cancels identically,
the first nonzero coefficient of the full expansions must be compared instead;
no order formula follows from \(\phi'\not\equiv0\) alone. The exact-J
identity still supplies that comparison, but does not constrain the constant
(c) or the horizontal map's critical values without further source data.

## What remains open

The frozen finite-normalizer ledger gives no values for the valuation data
\((r,k,a,b,u)\) at ends with \((P,Q)\to\infty\). Even when the generic
identity forces (k=r-1), it leaves (h(z)) undetermined. Its finite
critical values require examining the points where the leading expansion
changes or (h'(z)=0). Every such point, every crossing of boundary curves,
and every resolved indeterminacy point must still be included in the
stratified-boundary check. A constant restriction likewise needs its next
nonzero transverse coefficient and the associated point strata checked.

Thus the first unsupported bridge remains: the existing data do not supply
the source-specific boundary valuations and coefficient expansions needed
to determine (or bound by \(\{0,\kappa\}\)) finite values of (H) over target
infinity. The exact-J identity gives a concrete test for any proposed
resolution, but does not prove (S_H\subseteq\{0,\kappa\}). No arbitrary
polynomial-map control is used, and no claim about the same hypothetical
source's existence or nonexistence follows.

## Inputs

This continuation uses only the live capsule
`ROW8C_GEOMETRY/geometry-scope/scalar-atypical-boundary` and the reviewed
source reduction `research/lane-depth/ROW8C_GEOMETRY/strategy-refresh-20260925/children/shortlist-15-infinity-atypical/`.
The reduction's independent review passed with scope and explicitly leaves
ends over target infinity unresolved. At authoring, the source reduction SHA-256
was `1d3382c086432f9b6b5d3efbfa86332c732b940bb4bedc9ef3713da8c0724318`,
and its review SHA-256 was
`163083ca27d244ca623778c112c8e15eef753dbdd45e2b32c9987634f49c3bb3`.
