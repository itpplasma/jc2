# Endpoint equations do not yet bound the primitive eliminant

26 September 2026. **SCOPED NARROWING; endpoint task remains open.** This
re-examination uses only the actual m=9 source and the primitive
source-coordinate eliminant. It finds no uniform support or degree bridge from
the endpoint equations to an upper bound conflicting with
\(\ell g_0^3g_1^3\mid E_0\).

## Exact endpoint identities

Write \(p(x)=P(x,0)\), \(q(x)=Q(x,0)\), and
\(E(U,V,z)=\sum_j E_j(U,V)z^j\), with
\(E(P,Q,y)=0\). The source endpoint gives
\[
 E_0(p,q)=0,
\]
so the irreducible equation \(\ell\) of the line image divides \(E_0\).
The exact Keller identity and differentiation of the eliminant give
\[
 E_U(P,Q,y)=Q_xE_z(P,Q,y),\qquad
 E_V(P,Q,y)=-P_xE_z(P,Q,y).
\]
Differentiating the eliminant in \(y\) and substituting these identities
reduces to
\[
 E_z(P,Q,y)(Q_xP_y-P_xQ_y+1)=0,
\]
which is identically zero by \(P_xQ_y-P_yQ_x=1\). Thus this endpoint
derivative equation supplies no further restriction. Restricting the two
displayed gradient identities to \(y=0\) only differentiates
\(E_0(p,q)=0\) along the endpoint curve; it yields no bound on the remaining
coefficients or their target degrees.

At the two actual marked missing primes, the reviewed source orders are
\(v_{M_i}(y)=3\), with residue degree one, and their images are the distinct
cubics \(g_i=0\). The complete finite-prime coefficient formula therefore
forces
\[
 E_0\doteq \ell g_0^3g_1^3\cdot R,
 \qquad R\in\mathbb C[U,V],
\]
where \(R\) records all other positive-y-order finite primes and any
coincident factors add multiplicity. Since \(\deg E_0\le d\), this proves
\(d\ge d_0+18\). It gives no upper bound for \(d\), \(\deg E_0\), or the
degree/support of \(R\). The source endpoint contributes \(\ell\); it does
not cancel the two missing-prime factors.

## Why the uniform bridge is still missing

For each fixed source pair the Laurent coefficient convolution is exactly
\(J(P,Q)=1\), while the source-cone inequalities characterize that pair's
finite support. Neither statement bounds supports uniformly across different
pairs. The reviewed finite-order lifts give a different source-polynomial
pair at each order and have no common support cap, so they cannot supply one
eliminant with controlled tail. Boundary restriction from the embedded source
intersection is itself surjective onto both boundary polynomial rings; the
seven boundary maps alone therefore do not impose the needed restriction.

The forced factor and the endpoint equations are compatible with the known
identities. A contradiction would need an additional theorem controlling the
residual factor \(R\), the other finite primes, or the complete eliminant
support for one exact source pair. No such uniform bridge is established here.
In particular, a low-degree eliminant found in a chosen ansatz is not a bound
for the actual source. The m=9 endpoint task remains open; this result makes
no m=7 or JC2 claim.

## Inputs checked

- Capsule eliminant result and its frozen formulas (26 September 2026).
- Reviewed m=9 source-divisor order at the two actual missing primes.
- Reviewed common-ring and embedded source-intersection results, including
  the finite-order construction and boundary-surjectivity result.
- Reviewed all-layer Laurent convolution and its independent Luna audit.
- Shortlist-08 corrigendum, which rules out using the earlier scalar
  projection as a uniform higher-layer constraint.
