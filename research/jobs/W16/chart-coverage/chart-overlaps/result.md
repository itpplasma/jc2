# W16: exact overlap criterion for admitted charts

25 September 2026. Conditional chart-algebra result; no graph, queue, or
promotion change. This packet computes the common-source overlap for two
actually admitted q=1 charts and isolates the data missing for a global
multi-chart gluing. It does not assert that any hypothetical Keller source
exists or that a selected W16 chart is universally admitted.

## Setup and same-field q=1 transition

Fix one hypothetical source (X=\operatorname{Spec}S\), (S=\mathbb C[x,y]),
inside its actual normalizer (Y). Let two actual boundary primes (M_i,M_j)
have admitted q=1 chart witnesses. Use their actual polynomial source frames
\((s_i,t_i)\), \((s_j,t_j)\); hence

```text
s_j = X_ij(s_i,t_i),     t_j = Y_ij(s_i,t_i),
```

where \((X_{ij},Y_{ij})\) is a polynomial automorphism of the source plane.
For chart \(a\in\{i,j\}\), retain its own \(e_a\),
\(n_a=1+e_a\), \(\beta_a\in s\mathbb C[s]\), and coordinates

```text
u_a = 1/s_a,     c_a = s_a^(n_a)*t_a + beta_a(s_a),
T_a = C[u_a,c_a],     K_a = C(s_a,t_a) = K_source.
```

The chart-i expression of the source frame j is the following exact
rational transition, with no denominator suppressed:

```text
t_i(u_i,c_i) = u_i^(n_i)*(c_i-beta_i(1/u_i)),
X_i = X_ij(1/u_i, t_i(u_i,c_i)),
Y_i = Y_ij(1/u_i, t_i(u_i,c_i)),
u_j = 1/X_i,
c_j = X_i^(n_j)*Y_i + beta_j(X_i).
```

Here \(X_i,Y_i\in\mathbb C[u_i,u_i^{-1},c_i]\). The canonical common-source
patch is \(D_S(s_i s_j)\). Its chart-i coordinate ring is exactly

```text
T_i[u_i^(-1), X_i^(-1)]
  = C[u_i,u_i^(-1),c_i,X_i^(-1)]
  ~= S[s_i^(-1), X_ij(s_i,t_i)^(-1)].                 (1)
```

Thus both denominators are required: \(u_i\ne0\) removes the retained
source line for chart i, and \(X_i\ne0\) removes the retained source line
for chart j. Formula (1), together with the displayed transition and its
inverse obtained from \((X_{ij},Y_{ij})^{-1}\), is an exact isomorphism of
the two chart restrictions on this patch. A common \(q=1\) chart type
\((e,\beta)\) alone does not determine \(X_{ij}\), and therefore does not
determine this overlap localization.

If \(A_i,B_i\in T_i\) and \(A_j,B_j\in T_j\) are proposed chart functions,
they glue as the restrictions of one pair of source polynomials precisely
when, after this substitution, both equalities

```text
A_i(u_i,c_i) = A_j(1/X_i, X_i^(n_j)*Y_i+beta_j(X_i)),
B_i(u_i,c_i) = B_j(1/X_i, X_i^(n_j)*Y_i+beta_j(X_i))
```

hold in the localized ring (1), and the resulting functions lie in the
literal source ring \(S\). For an actual common Keller pair the equalities
hold by pullback from \(P,Q\in S\); they are not an additional theorem
about arbitrary independent chart candidates.

## What this does and does not say about the actual overlap

Equation (1) is the overlap forced by the common source open. It is not a
claim that this is the whole intersection of the two chart domains in the
normalizer. To extend the gluing across boundary points one must know the
actual open \(U_{ij}\subset Y\), its omitted singular points, and the local
rings at any boundary strata belonging to both partial opens. The one-prime
admission theorem gives each chart separately; it does not identify these
pairwise boundary intersections or a simultaneous frame. In particular, a
singular point omitted from one \(V_i\) is not restored by the dense-open
transition above. Gluing over such a point requires a separate regularity
check in its actual local ring.

## q>1: no same-field transition is supplied

For an admitted q-chart, \(u_a^{q_a}=1/s_a\in K_{source}\), but generally
\(u_a\notin K_{source}\) and
\(K_a=K_{source}(u_a)\) has degree \(q_a\) over the source field. Given two
such charts, their parameters \((q_a,e_a,\beta_a)\) do not specify an
identification of \(K_i\) and \(K_j\). A joint calculation must first give
embeddings over \(K_{source}\) into a stated common extension (or a selected
component of the chart fiber product), then retain the Kummer monodromy and
the pullbacks of every denominator in \(X_{ij}\). The resulting localized
coordinate rings must be shown isomorphic on the actual overlap, including
any branch or quotient points not omitted from it. Merely setting
\(u_i=u_j\), or treating both chart planes as subrings of \(K_{source}\), is
invalid when either q exceeds one. Also keep the stabilizer degree \(g\),
residue degree \(f\), and missing-sheet degree \(e\) distinct.

## Literal output-ring integrality is intrinsic, not repaired by gluing

Let \(R=\mathbb C[P,Q]\subset S\) be the one literal target algebra of the
same hypothetical source. In every actually admitted chart the chart
outputs are pullbacks of these same P,Q. If \(u_a\) were integral over the
literal \(R\), then \(u_a^{q_a}=1/s_a\) would be integral over R. Its monic
equation would also be an equation over the normal ring S, forcing
\(1/s_a\in S\), impossible because \(s_a\) is a source coordinate. Hence
for an actual source each reciprocal fails this integrality test; proving
the opposite uniformly over a claimed admission class would instead
contradict existence of any source in that class. For q=1 this is the same
argument with \(u_a=1/s_a\).

This argument is chartwise and does not need a two-chart overlap. What can
glue is a conditional consumer: if a theorem derives reciprocal
integrality from the complete hypotheses of every admitted chart, then
applying it to even one actual chart gives the contradiction. It is not
valid to infer the needed integrality from an intersection of chart rings,
from equality of output algebras on (1), or from a q>1 cover without
preserving its source-field power \(u_a^{q_a}\).

## Exact first gap / falsifier

The q=1 common-source overlap and its rational transition are explicit
once both actual source frames are supplied. The missing data for a proposed
global two-chart theorem are: (i) the actual frame automorphism
\((X_{ij},Y_{ij})\); (ii) the full common open in Y, including which
boundary intersections and singular points are omitted; and, for q>1,
(iii) compatible Kummer embeddings and monodromy on that open. A concrete
falsifier for any claimed gluing theorem is two admitted charts whose
proposed transition fails one of the localized equalities or has a pole at
a boundary point asserted to belong to their common open. No universal
source selector or terminal W16 consumer follows from this packet.

## Provenance

The source frames, q/e/beta distinction, partial-normalizer singular-point
scope, and K_source/K_cover distinction are taken from the reviewed
W16 source-admission and coverage packets. The q=1 same-field formulas use
the reviewed two-chart pilot. See `freeze.json` for exact input hashes and
the task-start base. This author packet has not been independently reviewed.
