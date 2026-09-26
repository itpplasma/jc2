# Finite boundary data do not control the global Laurent endpoints

26 September 2026. **SCOPED NO-GO; exact-source endpoint coupling remains open.**
For every fixed chart order \(N\), the reviewed m=9 two-chart construction has
source-polynomial pairs preserving both complete boundary maps (hence all seven
marked adapters) and matching the Jacobian to order \(N\). This closes any
argument that derives a forbidden extreme \(D\)-coefficient from only a fixed
finite amount of those boundary/Jacobian data. The pairs depend on \(N\) and are
not exact Keller pairs; they neither falsify nor strengthen the endpoint theorem
for one exact pair.

## Frozen setting and endpoint target

Use the unchanged source variables
\[
t=xy,\quad D=x^3y^2,\quad x=D/t^2,\quad y=t^3/D,
\]
and the two specified charts \(D_0=1+t^2w_0\) and
\(D_1=1+t+t^2w_1\). The m=9 adapter fixes the full boundary maps
\((P,Q)|_{M_i}=\gamma_i(w_i)\) on both \(M_i=(t=0)\); in particular it
retains the two simple roots and one double root on the first marked fibre and
the four simple roots on the second. The transferred endpoint theorem applies
to a single actual pair with exact \(J(P,Q)=1\): for
\[
F=Q^2-P(P+1)^2=\sum_{j=l}^h A_j(t)D^j,
\]
both nonzero extreme coefficients must be Laurent monomials in \(t\).

The question here is whether the fixed m=9 boundary adapters, together with
any fixed finite number of chartwise Jacobian coefficients and source
polynomiality, already force either extreme \(A_l,A_h\) to violate that
condition. They do not.

## Uniform finite-order obstruction to that route

On the specified carrier let \(A=A_0\cap A_1\) and
\(B=A\cap\mathbb C[x,y]\). The reviewed source-intersection result proves
that \(B\to\mathbb C[w_0]\times\mathbb C[w_1]\) is onto, so the exact pair
of m=9 boundary maps lifts to source polynomials. The reviewed common-ring
construction strengthens this for every finite \(N\): there are
\(P^{[N]},Q^{[N]}\in A\) with those same boundary maps, with source-polynomial
lifts in \(B\), and
\[
dP^{[N]}\wedge dQ^{[N]}-dx\wedge dy
   \in t^N\mathcal O_{U_i}\,dt\wedge dw_i\quad(i=0,1).
\]
Thus the actual seven marked branch adapters, including the double-root
contact, remain fixed while every preassigned finite chart truncation of the
Jacobian is matched by source-polynomial data.

This is a scoped falsifier of any proposed derivation whose inputs stop at a
fixed chart order: choose the construction at that order, and its hypotheses
hold without supplying an exact global Jacobian pair or any global Laurent
endpoint statement. It is not a falsifier of the exact endpoint theorem, since
no single \(N\)-independent pair or exact \(J=1\) is obtained. Nor does it
show that the endpoint coefficients can be chosen arbitrarily; no such
coefficient freedom is established here.

## Exact scope and surviving gap

The finite-order pairs are evidence about only the specified two-chart carrier.
The charts are not proved to exhaust the full normalizer, and these pairs do
not define an exact source Keller map. No actual retained-prime partition,
missing-prime data, exceptional contribution, or source-infinity order is
computed or removed. The cofactor/adjunction ledger remains on the same actual
factor with every retained term; this continuation adds no divisor identity
and makes no m=9 exclusion.

The first viable discriminator is still a source-global identity for one
fixed finite-support pair in \(B\subset\mathbb C[x,y]\) satisfying exact
\(J(P,Q)=1\), which couples the full m=9 boundary restrictions to the
extreme coefficients of \(Q^2-P(P+1)^2\), or to the complete retained,
missing, exceptional, and infinity ledger. The all-layer coefficient
convolution is exactly that defining equation and currently supplies no extra
relation. A claim of contradiction from finite jets, or from a support ceiling
not derived from the same pair, is falsified by the reviewed finite-order
controls or unsupported, respectively.

No decisive new theorem is asserted here. Any later exact source-global
endpoint implication would require fresh independent Luna review before
promotion. No shared state or other capsule is edited.

## Frozen inputs

- `research/jobs/ROW8C_GEOMETRY/m9-all-source-obstruction/nonlinear-rh/luna-endpoint-intersection-20260926/result.md` (reviewed monomial endpoint condition and exact-J convolution).
- `research/lane-depth/ROW8C_GEOMETRY/m9-all-source-obstruction/source-polynomiality/continuation-source-intersection-20260925/result.md` (source-polynomial boundary surjectivity).
- `research/lane-depth/ROW8C_GEOMETRY/m9-all-source-obstruction/source-polynomiality/continuation-common-ring-20260925/result.md` (all finite chart orders and seven adapters).
- `docs/proof-graph.yaml`, entries `ROW8C_M9_SOURCE_INTERSECTION_BOUNDARY_SURJECTIVITY` and `ROW8C_M9_COMMON_RING_FORMAL_JACOBIAN_CONTROL`.
