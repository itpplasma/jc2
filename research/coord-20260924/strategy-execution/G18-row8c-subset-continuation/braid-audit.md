# Row-8c based braid and subset affordability audit

24 September 2026. Worker evidence note for the G18 continuation. The checkout
was `e6fb098a5fe70c4ef5fcb75f86e20593569e0a4b`, equal to `origin/main` when
read. This is not an authoritative status update.

## Finding

No source-derived based relation currently identifies a proper subset of the
generic `P`-fibre meridians as sufficient for the actual transitive action
under the reviewed split-face hypotheses. There is a conditional local
half-twist relation at an isolated smooth projection fold, but the source
packet does not establish the needed isolation, complete marked braid, or
transported-cluster action. Independently, **any** subset of generic-fibre
meridians that itself generates the transitive action is strictly too costly
for the reviewed affordable-core criterion. Thus a braid relation cannot make
such a transitive subset both sufficient and affordable.

## Source-pinned inputs

- [G18 full-fibre result](../G18-row8c-fiber-budget-no-go/result.md) and
  [review](../G18-row8c-fiber-budget-no-go/review-luna/review.md): on the
  literal split first-free carrier with complete active `P`-projection degree
  at least two, the full generic-fibre meridians plus retained vertical
  lassos generate the full complement; inactive generators act trivially on
  source sheets. Each meridian keeps its own based connector and transported
  clusters. The full family fails the affordable-core inequality.
- [Split-face source application](../../../autonomous-20260923/row8c-index-placement-max/application.md)
  and [review](../../../autonomous-20260923/row8c-index-placement-max/review-astra/review.md):
  the two first-free roots give distinct actual primes with `(e,f)=(3,1)`;
  their image components may coincide. The application supplies no based
  meridian relation. The
  [distinct-image application](../../row8c-actual-adapter/proof.md) and
  [review](../../row8c-actual-adapter/review-luna-low/review.md) require a
  third active component if those images differ.
- [Multi-active fixed-core proof](../../../connector-20260923/multi-active-fixed-core/proof.md)
  and [review](../../../connector-20260923/multi-active-fixed-core/review-luna/review.md):
  for selected local points, affordability plus generation of the actual
  action is the operative criterion. Separate tube transport alone supplies
  a fixed core, not generation. Added permutations that restore transitivity
  must have total index at least `1+u`; this is a necessary deficit bound.
- [Six-sheet correction control](../../../coord-20260922/bp1-row8c-correction-word/result.md)
  and [review](../../../coord-20260922/bp1-row8c-correction-word/review-luna-low/review.md):
  normal generation and matching linking do not certify that a based
  correction fixes a selected cluster. An actual word needs a pointwise
  transported-set check for every conjugated factor.
- The reviewed [same-prime nodal transport](../../../coord-20260922/bp1-row8c-nodal-transport-repair/proof.md)
  and [review](../../../coord-20260922/bp1-row8c-nodal-transport-repair/review-luna-max/review.md)
  do supply a genuine source-based relation on one component cluster:
  `rho(h_C)|S_M = rho(m)^4|S_M = rho(m)|S_M` with its one specified tube and
  connector system. It is a component-knot longitude statement on `S_M`, not
  a relation identifying generic `P`-fibre meridians on all sheets or a Q54
  fibre marking.

## Attempted based braid reconstruction

The exact split-image application puts each cubic in the form

```text
X = v^2 + B_i,
Y = L_i v^3 + C_i v^2 + D_i v + E_i,
delta_i = D_i/L_i.
```

At `v=0`, `X` has a simple ramification. If `delta_i != 0`, then
`dY/dv = D_i != 0`, so this is a smooth point of the image curve and the
projection has a simple fold there. **Conditionally**, if a small target ball
around this fold meets no other component of the complete divisor, the two
nearby points of a regular `X`-fibre exchange by one half twist. With the
standard distinguished arcs in that ball, van Kampen identifies their based
meridians with the same smooth-branch meridian. This would remove one of the
two fibre generators for that component.

The split-face result leaves `delta_i` unrestricted and allows the image to
be either nodal (`delta_i != 0`) or cuspidal (`delta_i = 0`). In the isolated
cusp model the local braid is the third power of a half twist and yields the
trefoil relation `aba=bab`, not equality of the two meridians. More
importantly, neither application isolates the fold from the rest of the
complete divisor. In the distinct-image case a third active component must
exist, but its position relative to either fold is not controlled. At a
multiple point, the total based braid word can involve other branch
meridians. C/126 gives pointwise triviality of other branch meridians on a
specified local orbit; it does not turn that into an equality of the full
permutations on all transported clusters.

So the conditional fold relation is a real local candidate, not the missing
global connector certificate. The first missing source datum is the marked
braid monodromy of the **complete** divisor under `P`: all critical values,
all punctures and their distinguished arcs, including crossings with every
other active or inactive component. A usable relation must then be evaluated
on each separately transported prime cluster. G18's connector identity
`gamma_j = c_j (tau_j m_j tau_j^-1) c_j^-1` names the correction, but the
actual source supplies neither its word in a based presentation nor the
factorwise transported-set certificates.

## Independent cycle-cost derivation for any transitive subset

Let `J` be any selected subset of generic `P`-fibre meridians. For active
component `B_i`, let `c_i` count selected fibre points on it and let `w_i` be
the support size of one generic meridian of `B_i`; every such meridian has
support `w_i`. Put

```text
ind(g) = mu - number_of_cycles(g),
kappa(g) = number_of_nontrivial_cycles(g),
support(g) = ind(g) + kappa(g),
K_J = sum_(j in J) kappa(rho(gamma_j)).
```

If the selected images generate a transitive action, cycle decomposition
into transpositions gives `sum_J ind(rho(gamma_j)) >= mu-1`. Hence

```text
sum_i c_i w_i = sum_(j in J) support(rho(gamma_j))
             >= mu - 1 + K_J.
```

For the selected smooth generic points the selected local defects are zero.
The reviewed source identity is
`sum_i w_i + Delta = mu - 1 - u`, where
`Delta = sum_y Delta_y` and `u >= 0` counts index-one missing primes. The
affordable-core cost therefore obeys

```text
sum_i (c_i - 1) w_i
  = sum_i c_i w_i - sum_i w_i
  >= u + Delta + K_J.
```

But affordability requires this to be at most `Delta`. Since `mu>1`, a
transitive selected family has at least one nonidentity generator, so
`K_J >= 1`; the criterion misses by at least `u+1`. This derivation also
allows `c_i=0` for an omitted component: the subtraction of `sum_i w_i`
still gives the displayed criterion exactly. G18's stronger `K>=4` or
`K>=6` is for the complete family in its coincident- or distinct-image
case; it need not hold for an arbitrary subfamily.

Consequently, if a source-derived braid relation made a proper subset's
meridian images generate the full transitive action, that subset would still
be blocked by the cycle-cost invariant. If the subset is not transitive and
connector words supply further orbit mergers, the affordable-core generation
hypothesis has not been met. One then needs separate based words and
pointwise or setwise core certificates; the reviewed transport-deficit bound
alone does not exclude such corrections.

## Scope

This is not a claim that no local braid relation exists in every actual
source. It records the conditional smooth-fold relation, the first missing
global based data, and the unconditional cost obstruction for a transitive
selected family. No finite computation or literature import was used.
