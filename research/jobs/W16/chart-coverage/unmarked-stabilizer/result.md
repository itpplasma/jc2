# W16 unmarked stabilizer: valuation control and exact remaining block

25 September 2026. **NARROWED; target-ring stabilizer unresolved.** This capsule tests the proposed implication from the actual selected source chart and marked boundary valuation. It gives an explicit source automorphism preserving that valuation but moving the base fibration. It does not satisfy or refute the additional condition that the automorphism stabilize the literal ring of a specified admitted Keller pair.

## Frozen setup and claim

Use the selected admitted (q=1,e=2,n=3,\beta(w)=w) chart, in the source ring (S=\mathbb C[x,y]):
```
x=u^(-1),  y=u^3 c-u^2,  c=x^3*y+x,  T=C[u,c].
```
Let (v=operatorname{ord}_{u=0}) on (K=mathbb C(x,y)), with residue field (\mathbb C(c)). Thus (v(x)=-1), (v(y)=2), and (v(c)=0).

**Control theorem (source ring plus marked valuation only).** For every integer (m\ge1), the polynomial involution
```
phi_m(x,y)=(-x-2*y^m, y)
```
is an automorphism of (S), preserves (v), and does not preserve (\mathbb C[x]).

This proves that preservation of the actual source ring and the selected marked boundary valuation alone does not force preservation of the chart fibration. It does not establish (\phi_m(R)=R) for the literal (R=\mathbb C[P,Q]) of an actual admitted Keller pair.

## Proof

Put (X=-x-2y^m), (Y=y). In coordinates (z=x+y^m,y), the map is ((z,y)\mapsto(-z,y)), so it is an involutive polynomial automorphism. Since (y\notin\mathbb C[x]), (X\notin\mathbb C[x]); hence (phi_m(\mathbb C[x])\ne\mathbb C[x]).

In the selected chart,
[
X=-u^{-1}-2(u^3c-u^2)^m=-u^{-1}(1+O(u^{2m+1})),
quad
U=X^{-1}=-u(1+O(u^{2m+1})).
]
The transformed marked chart coordinate is
[
C=X^3Y+X
=-c-6x^2y^{m+1}-12xy^{2m+1}-8y^{3m+1}-2y^m
=-c+O(u^{2m}).
]
All correction terms have strictly positive (u)-order: their orders are respectively (2m,4m+1,6m+2,2m). Thus (U,C\in\mathbb C[c][[u]]), with (U=-u+O(u^2)) and (C=-c+O(u)). The induced change on the completed generic boundary chart has invertible linear part, so it preserves the (u)-adic divisorial valuation (v). Equivalently, for every (f\in S\setminus\{0\}), (v(\phi_m(f))=v(f)).

## Literal target-ring condition: unresolved

For the actual admitted pair (F=(P,Q)), the needed group is
[
\operatorname{Aut}(S)\cap\operatorname{Stab}(R)\cap\operatorname{Stab}(v),
\qquad R=\mathbb C[P,Q]\subset S.
]
The control above proves membership in the first and third factors only. The reviewed selected-chart admission packet records that (P,Q) pull back to polynomials in (T) and records the chart Jacobian, but it gives no unmarked classification of (\operatorname{Stab}(R)). Choosing a new (R), or using a chart automorphism, would not furnish the required actual-source control. No theorem showing every member of this intersection preserves (\mathbb C[x]) follows from the reviewed beta-orbit calculation.

Accordingly the proposed inference is **not established**: the beta-orbit packet starts by assuming preservation of (\mathbb C[x]), and the valuation cannot supply that assumption by itself. The first remaining bridge is either to prove (\phi(R)=R\Rightarrow\phi(\mathbb C[x])=\mathbb C[x]) for the actual admitted pair, or to exhibit a particular admitted (F) and an automorphism in the displayed three-way intersection that moves (\mathbb C[x]).

## Scope and field distinction

The calculation is in the selected (q=1) chart, where (w=x\in K_{source}). It makes no transfer to (q>1): there (w^q=x) and the chart field is a Kummer extension of (K_{source}=\mathbb C(x,y)) in general. It does not identify (q) with residue degree (f), select a chart for every source, normalize beta under an unmarked action, or imply a W16/JC2 conclusion.

## Frozen provenance

Base commit: `638e6689db33b17fec5a14e9947e5e32feec6b5d`. The uncommitted shared tree already contained unrelated staged and untracked changes; this capsule changes only files under its assigned output directory. Input hashes and this result's digest are in `freeze.json`.
