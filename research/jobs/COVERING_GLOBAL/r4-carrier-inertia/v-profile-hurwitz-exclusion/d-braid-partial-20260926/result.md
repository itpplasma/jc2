# D-cusp braid derived; joint-carrier test blocked

26 September 2026. **Scoped partial narrowing / precise block.** This note
advances the proposed same-carrier test only as far as the supplied source data
permit. It does not update shared status or claim a source exclusion.

## Exact local motion forced by the cusp

The carrier ledger specifies `D: v^2=u^3`. On a small punctured disk around
`v=0`, its three intersections with a fixed `v`-fibre are

`u_j(v) = omega^j v^(2/3)`, for `j=0,1,2`, where `omega=exp(2 pi i/3)`.

For one positive circuit of `v` around zero, analytic continuation sends
`u_j` to `u_(j+2 mod 3)`. Thus the local braid on the three D punctures is
the two-step cyclic rotation (in the standard three-puncture convention,
`(sigma_1 sigma_2)^2`), up to conjugacy from the chosen access path and
choice of standard generators. This is a geometric braid on D's three
punctures, not yet a based braid automorphism of the complete punctured
u-line or a specified permutation of the eleven sheets.

## Why the joint relation cannot be evaluated

The frozen carrier ledger specifies for `D'` only a normalization isomorphic
to `A^1`, coordinate degrees `(deg_u,deg_v)=(4,6)`, and generic normalizer
prime data `(e,f)=(2,1)`. It supplies no equation or parametrization of `D'`,
no locations or labels for its six generic v-fibre intersections, and no
exceptional-fibre or projective-infinity germs. The source inputs also supply
no common base fibre, access paths, based generators for the full complement,
or eleven-sheet transport identifying the D and D' meridians between fibres.
The completed generic v-fibre is expressly unresolved in the ledger.

Consequently the D local braid above cannot be extended from these inputs to
the requested based action `beta` on all nine finite punctures, nor can one
compute the actual transport `h` and test
`r(beta(gamma)) = h r(gamma) h^-1` for the 28 abstract certificates. The
certificates carry factor types and product-one data only; their generators
are not identified with based meridians of this carrier. Exceptional fibres
and infinity cannot be checked from degree data alone. Selecting D' strands,
paths, `h`, or extra relations would add source data not present in the frozen
contract.

## Precise next input

A continuation must provide, on one admitted unchanged source: an explicit
normalization/parametrization of `D'` and its six moving v-fibre marks; a common
regular base value and labeled access system for all nine finite marks; the
actual eleven-sheet representation on those based meridians; and the local
models/markings at every exceptional v-value and at projective infinity.
With these, compute the induced based braid and sheet transport, then impose
its joint relations on every row of `witnesses.json`, retaining all eleven
letters and both D and D' markings. Current evidence supplies none of these
joint data, so the carrier-level Hurwitz test is precisely blocked at this
bridge. The already-reviewed conditional conclusion remains: passport
existence alone eliminates nothing, while a source-derived joint relation
may still do so.
