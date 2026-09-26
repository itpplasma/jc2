# Source selector and branch retest

Base: `cad573c12911ab688aa21afc9cea734e9539237a`. Scope: this capsule's
W16_BRIDGES route. Fix one unchanged source pair `P,Q` with `J(P,Q)=kappa!=0`
and its complete set of actual missing primes `M_i`; retain every chart record,
coefficient row, endpoint, and the source/cover field distinction.

## Audit of the two adapters

The source-delay-one result is conditional on its original-source common-leading-
form hypotheses and `ell=2` in the same coordinates as the actual chart. Under
those hypotheses its barrier gives `deg(a)>=6` and `q_i deg(a)<=2(q_i+e_i)`.
For a record with `e_i=2q_i`, the explicit descent is source-field/deck
invariant and preserves this same `P,Q`, its source degrees, and residual degree;
the selected-chart exclusions for both slope partitions then exclude equality.
Thus `e_i>2q_i` follows for records satisfying that entire chain. This is a
record-wise conditional consequence, not a selector: it does not establish
`ell=2`, common leading forms in a legal common frame, or `e_i=2q_i` for any
actual prime. Records with `e_i>2q_i` survive the bound and no full-source
contradiction follows for them. The source-delay manuscript itself remains an
author proof candidate; this audit uses the reviewed equality-consumer result
only conditionally on the manuscript's stated barrier.

For `ell>=3`, the higher-delay construction is conditional on its exact finite
arrays and a simple root of the leading source Euler coefficient. It constructs
a polynomial chart in the same function field, with a nonconstant boundary,
and hence a new actual prime with `q_new=1`, `e_new=ell-1`. This proves chart
entrance when the simple-root hypothesis holds; it does not prove that any
source has such a root. The displayed leading identities `r^ell=C A^d` and
`A=C' g0/r^L` constrain multiplicities but do not force a simple root or even
a root. For `ell=3`, the normalized `beta=s` chart still needs the same pair's
partial degrees and residual degree recomputed before applying a selected
profile exclusion. For larger `ell`, the new chart is not the selected profile.
The checked selector test is a limitation of these leading identities, not a
counterexample satisfying the full Keller system.

Consequently the two adapters do not yield a source-quantified selector into
an excluded chart. Their hypotheses are not exhaustive, and their constructive
outputs are not themselves contradictions. No chart is replaced and no
unrelated chart solution is assembled.

## Same-source split retest

* `r=1`: There is no cross-prime coupling. If the sole record meets the exact
  delay-two hypotheses, equality is conditionally excluded and its chart must
  have `e>2q`; this leaves the strict branch open. At higher delay with a
  simple slope root, a second actual prime is constructed, so that case moves
  into `r>=2` rather than furnishing an exclusion. Higher delay without a
  simple root, delay one, and failure of the common-leading-form hypotheses
  remain open. No singleton whole-source contradiction is obtained.
* `r>=2`: For the unchanged arrays, the beta-bearing rows at every actual
  prime must encode the same `g_P,g_Q` in the common Kummer field. The exact
  shared-function identities and existing top/off-residue degree bounds are
  retained. They yield no new restriction on the residue components and no
  contradiction in the remaining lower rows. This closes no multi-prime
  branch; it supplies a necessary compatibility system only. `K_cover` is not
  identified with `K_source` when some `q_i>1`.

## First missing implication

The first gap is from the complete same-source hypotheses and actual-prime
records to at least one record satisfying a reviewed excluded profile with
all of that profile's source hypotheses preserved (including recomputed
degrees after any chart change), or to a contradiction from the full arrays.
In particular, no argument forces delay two, a simple slope root at higher
delay, or a new chart's entry into an excluded profile. For `r>=2`, the exact
shared-function identities have not been eliminated against the complete lower
Jacobian and membership rows; for `r=1`, no such coupling exists. Therefore the
universal selector and both source-wide branches remain open. No reciprocal-
integrality premise, global degree bound, or W16/JC2 conclusion is used.
