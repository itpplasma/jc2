# Row-8c finite-normalizer divisor representation

24 September 2026. **NARROWED.** A canonical same-source map exists on the
reviewed finite normalization, but its projection formula is tautological and
does not give the source-side upper bound needed to consume the third-component
contact inequality. The remaining checkpoint is now a primewise boundary-zero
estimate from actual source differential/pole data.

## Carrier and exact checkpoint

Fix one hypothetical polynomial Keller pair in the reviewed split first-free
row-8c carrier and its one common ordered target frame ((P,Q)). Retain the
complete nonproper-value divisor and every actual missing prime. Let

\[
 R=\mathbb C[P,Q]\subset S=\mathbb C[x,y],\quad
 L=\operatorname{Frac}(S),\quad A=\overline R^{\,L},\quad
 Y=\operatorname{Spec}(A),\quad \pi:Y\to\mathbb A^2_{P,Q}.
\]

Use the reviewed actual-source interface $X=\operatorname{Spec}(S)\hookrightarrow
Y$; set $M=Y\setminus X$, the union of all missing prime divisors. Let
\(\Gamma_0,\Gamma_1\) be the actual split cubics and let \(\Gamma_3\) be a
distinct actual active image component of this same pair. In the fixed frame,
Chau gives its birational normalization
\(\nu_3:\mathbb A^1_s\to\Gamma_3,
\nu_3(s)=(p(s),q(s))\), with \(\deg p=2n,\deg q=3n\) and the same invariant
\(\operatorname{lc}(q)^2/\operatorname{lc}(p)^3=\lambda^2\) fixed by the split
cubics. For their actual equations $g_i(P,Q)$, put
\(h_i(s)=g_i(p(s),q(s))\). These are nonzero, and
\(d_i=\deg\operatorname{div}_0(h_i)=\deg h_i\) is the finite
\(\Gamma_3\cap\Gamma_i\) divisor degree. Under $c_0\ne c_1$, the reviewed
contact result gives
\(\max_i d_i=\max(5n,\deg(q^2-\lambda^2p^3))\).

**Checkpoint tested:** can the same actual finite normalizer turn $d_i$ into
a divisor count on its marked missing primes that the reviewed all-prime
source ledger bounds from above?

## Exact finite-normalizer representation

Let \(G_3=0\) be a reduced equation for \(\Gamma_3\). Every irreducible
component \(D_\alpha\) of the scheme-theoretic pullback
\(\operatorname{div}_Y(G_3(P,Q))\) maps finitely and surjectively to
\(\Gamma_3\). Its normalization \(\widetilde D_\alpha\) therefore has a
finite map
\[
 \phi_\alpha:\widetilde D_\alpha\longrightarrow\Gamma_3^\nu\simeq\mathbb A^1_s,
 \qquad f_\alpha=\deg\phi_\alpha.
\]
This is a map from the finite normalization of the **same** source field
\(L=\mathbb C(x,y)\), not an abstract parametrized curve. The new input beyond the closest audit
is the actual finite preimage of Gamma_3 in Y and its componentwise
factorization, with missing and retained components distinguished by the actual
open immersion. It includes every component over \(\Gamma_3\), whether its generic point lies in the actual
source $X$ or in the omitted set $M$. If
\(a_\alpha=\operatorname{ord}_{D_\alpha}(G_3(P,Q))\), the usual DVR degree
identity for the finite extension $R\subset A$ gives
\[
 \sum_\alpha a_\alpha f_\alpha=\mu=[L:\mathbb C(P,Q)].
\tag{10}
\]

On every \(\widetilde D_\alpha\), the functions $P,Q$ are exactly
\(p\circ\phi_\alpha,q\circ\phi_\alpha\). Hence
\[
 g_i(P,Q)|_{\widetilde D_\alpha}=h_i\circ\phi_\alpha,
 \qquad
 \deg\operatorname{div}_0(g_i(P,Q)|_{\widetilde D_\alpha})=f_\alpha d_i.
\tag{11}
\]
The second equality is the degree formula for pullback of the finite zero
divisor on \(\mathbb A^1\); it counts multiplicity and remains valid at
ramified points. Combining (10)–(11), without discarding any prime or retained
component, gives
\[
 \sum_\alpha a_\alpha\,
 \deg\operatorname{div}_0(g_i(P,Q)|_{\widetilde D_\alpha})
 =\mu d_i.
\tag{12}
\]
In particular, the sum over the actual missing components over \(\Gamma_3\)
is \(b_3d_i\), where
\(b_3=\sum_{D_\alpha\subset M}a_\alpha f_\alpha\); all other components
contribute \((\mu-b_3)d_i\). This is the explicit source-to-divisor map
missing from the earlier affine-source pullback argument.

## Scope, falsifier, and first gap

Equations (10)–(12) supply a representation, not an upper budget. The left side
of (12) already contains the unknown $d_i$; the ordinary DVR data
\((a_\alpha,f_\alpha)\), and hence the generic different/discriminant
coefficient along \(\Gamma_3\), carry no new dependence on which split cubic
\(\Gamma_i\) is used. The identity only repartitions the tautological total
\(\mu d_i\) among all prime components. It does not imply $d_i<5n$, constrain
the equal-coefficient $m=9$ endpoint, or supply a value at a point lacking an
affine preimage.

A gradient/Milnor-number variant also does not fill this slot. For
$H_i=g_i(P,Q)$, the exact identity $\nabla H_i=DF^T(\nabla g_i)\circ F$ and
$\det DF=J\ne0$ shows that affine singular germs of $H_i=0$ are precisely
etale pullbacks of singular germs of $\Gamma_i$. The divisor $d_i$, however,
counts all $\Gamma_3\cap\Gamma_i$ points, including smooth target
intersections; their $H_i$ pullbacks are smooth. Thus Milnor numbers do not
represent the smooth intersection contribution, and a global polar or
vanishing-cycle formula would still need the same boundary transfer.

The cheapest falsifier for any strengthening that uses only the common Chau
ray, shared invariant, and curve contact data is the already reviewed
\(n=1\) curve control
\(p=v^2, q=\lambda v^3+2v^2\), with \(\beta_i=\delta_i=\epsilon_i=0\),
\(c_0=0,c_1=1\): it has $d_0=d_1=5=5n$. It is not a Keller source, so it
does not falsify a new source-specific estimate involving the different or
the poles of $x,y$ on the actual boundary primes.

The first unsupported bridge is now precise: derive a primewise inequality for
\(\deg\operatorname{div}_0(g_i(P,Q)|_{\widetilde D_\alpha})\), on the
components \(D_\alpha\subset M\) over \(\Gamma_3\), from actual
\(x,y\)-pole orders and the Keller differential identity
\(dP\wedge dQ=J\,dx\wedge dy\), with all other primes and components kept.
Generic ramification indices or the current CAP weights alone do not provide
that inequality. A polar/Fitting/conductor version is a possible producer, but
would need a closed-point defect formula in addition to generic different
orders. The result consumer would compare that new upper estimate with
\(\max_i d_i\ge5n\); equal coefficients still need a separate exclusion or
an estimate that covers $m=9$.

The closest hostile control is the reviewed row-8c intersection-budget audit:
it shows that affine $g_i(P,Q)$ counts, the CAP ledger, and G17 lack this
divisor map. Equations (10)–(12) add the finite-normalizer factorization, while
also explaining why the map by itself does not repair that audit. This is a
strict narrowing, not a no-go theorem for all source-specific intersection
estimates. It does not overlap the live multichart-based gluing package: this
argument supplies no link, based meridian, connector word, or chart transport.

## Inputs and provenance

Pinned checkout: `67437d63ddfd2cb5b5b9182b9365fee6d95db0a8`. Relevant source
hashes at inspection:

- `row8c-third-component-geometry/result.md`:
  `73759b9fce18d08fe8323535364bd4360ba3afc312473b03803626825785e364`;
- its reviewed scope:
  `0cd88995106692784482d23efaad7dba5d1efd8684bbda6bc20a1b64b9fe6af7`;
- `row8c-intersection-budget/result.md`:
  `32a57d8e69e2dbb60f8a9f7f18ed26911e65fee8f2c7a1cc0a51bfe18e7205d0`;
- its reviewed scope:
  `a8893a7c58969df4852a6c88ad44853c1ad416a5ebdb5fbced13da2e952ef116`;
- reviewed actual-source interface C/201–202:
  `1894446186b2eb2de07599a12f03140c36812f53e221f84ab314a8a125e409be`
  and `ae6dd997fc7d5bbb31089c180ebe8ea44fa075c15ccb6de70f799d93dafb7236`;
- canonical Chau PDF `literature/chau-2004.pdf`:
  `68b968f0fd7e69946a10e1dfb5033e56a89e38f9e6eaba9861de0ef7fe9150af`.

No new literature was needed: the exact Chau theorem is already source-pinned
and reviewed. No computation, authority-file edit, status promotion, commit, or
push was made.
