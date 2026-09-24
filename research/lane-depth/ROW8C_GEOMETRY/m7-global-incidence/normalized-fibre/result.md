# Normalized fibre to B-line schemes: overlap audit

**Disposition: NARROWED / DUPLICATE at the reviewed formal level.** On the
frozen m=7 carrier, the existing reviewed branch-correspondence result already
constructs the maps from every affine-fibre component to finite-valued points
of the actual normalizer, records common-resolution incidence with every
actual B-line point, and gives the local multiplicities. A scheme-theoretic
incidence object can package those same data, but it does not evaluate the
unknown actual incidence table. No new source restriction follows.

## Exact comparison with the reviewed result

Fix the actual finite normalizer \(\pi:Y\to\mathbb A^2_{P,Q}\), retained open
source \(X=\mathbb A^2_{x,y}\subset Y\), the smooth fibre \(P=x_*\), and an
actual prime \(B\to\Gamma_3\). Write \(C_j\) for every irreducible component
of \(P^{-1}(x_*)\cap X\), and \(\bar C_j\) for its smooth projective
completion. The reviewed branch correspondence already proves:

1. \(Q_j=Q|_{C_j}\) is nonconstant and étale; it extends to a finite map
   \(\bar Q_j:\bar C_j\to\mathbb P^1\).
2. For every boundary point \(\gamma\) with finite value
   \(\bar Q_j(\gamma)=\omega\), the same source branch extends through the
   finite normalizer to a point \(y_{j,\gamma}\in Y\) over \((x_*,\omega)\).
3. On a common resolution, a B-line point \(b\) is labelled by exactly those
   \((j,\gamma)\) whose strict transform passes through the same lifted
   normalizer point. This is a relation, not a bijection; it may be empty.
4. If \(e_{j,\gamma}=\operatorname{ord}_\gamma(\bar Q_j-\omega)\) and
   \(\mu_\omega=\operatorname{ord}_\omega R\), the fibre-side cubic
   multiplicity is \(\mu_\omega e_{j,\gamma}\). It equals one root
   multiplicity times the fibre-map ramification, not the B/fibre contact.
5. At each point \(b\) of the normalized B-line divisor, the complete line
   multiplicity is the sum of all labelled fibre-branch intersections and
   the vertical-missing and exceptional corrections. Both cubic ledgers retain
   their other terms separately.

These are the claims in `branch-correspondence/continuation-20260924.md`
and its independent `PASS-WITH-SCOPE` review. The review's exact remaining
input is the evaluated, source-specific incidence table, including every
vertical and exceptional term.

## Scheme-level packaging and its limit

Let \(\widehat B\) and \(\widehat C_{j,\gamma}\) be the strict transforms in
the same resolution, chosen so the relevant curves are resolved. The
zero-dimensional intersection scheme
\[
Z_{B,j,\gamma}:=\widehat B\times_{\mathcal X}\widehat C_{j,\gamma}
\]
has a natural finite map to \(\widehat B\simeq\widetilde B\). Since
\(P-x_*\) vanishes on \(\widehat C_{j,\gamma}\), this map factors through
the actual B-line zero scheme
\[
D_{B,*}:=V\bigl((P-x_*)|_{\widetilde B}\bigr).
\]
Its local scheme length at \(b\) is
\(\operatorname{length}_b Z_{B,j,\gamma}
=I_b(\widehat B,\widehat C_{j,\gamma})\). Define the analogous intersection
schemes for each vertical missing component \(V\) and each exceptional
component \(E\). The full divisor equality is
\[
\operatorname{ord}_b(P_B-x_*)=
 \sum_{j,\gamma}\operatorname{length}_b Z_{B,j,\gamma}
 +\sum_V\nu_V\operatorname{length}_b(\widehat B\cap\widehat V)
 +\sum_E\epsilon_E\operatorname{length}_b(\widehat B\cap E).
\]
This is the scheme-theoretic encoding of the already reviewed branch formula:
its supports and lengths are precisely the branch relation and its local
intersection multiplicities. On an SNC resolution, individual intersections
are transverse; the missing and exceptional terms still carry their actual
coefficients.

There is no morphism from the whole one-dimensional \(\bar C_j\) onto a
zero-dimensional B-line scheme that encodes all its boundary incidences. The
correct object is the finite incidence scheme above, which may be empty at a
given B-line point. A claim that these incidence schemes exhaust \(D_{B,*}\)
would require every vertical and exceptional correction to vanish. The
reviewed hypotheses do not establish that. The equation-level fibre controls
are not actual Keller sources and cannot refute that stronger source theorem.

## Exact residual, consumer, and next test

**Consumer:** `ROW8C_GEOM_CONSUMPTION`, through the complete m=7 line/cubic
incidence and residual ledgers.

**Information beyond the closest control:** none at the level of supports,
lengths, or source constraints. The scheme notation makes the already reviewed
maps and intersection multiplicities explicit but is equivalent to the
reviewed common-resolution relation and divisor formula.

**Still open:** for every actual \(B\), evaluate which \(Z_{B,j,\gamma}\) are
nonempty and their lengths, and compute every vertical-missing and exceptional
intersection/coefficient. Then bound the full cubic residual, including zeros
away from \(P=x_*\), while retaining all signs of \(a_B\).

**Decisive next test:** produce one actual common-resolution incidence table
for every point of \(D_{B,*}\), listing all fibre branches, vertical components,
exceptionals, coefficients, and local lengths. A point with empty fibre
incidence and positive vertical/exceptional correction defeats any automatic
surjectivity claim; it does not by itself defeat a theorem using additional
whole-source Keller data.

**Scope boundary:** this is an overlap audit and formal scheme packaging, not a
new actual incidence table, a bound for \(T_{iB}\), a row-8c exclusion, or a
JC2 result. No source-valid counterexample to the full Keller-source adapter
is known from this packet.

## Frozen inputs

The exact base and input digests are recorded in the adjacent
`freeze-20260924.json`. The branch-correspondence result and review are cited
as the authoritative prior theorem; this packet does not reopen them.
