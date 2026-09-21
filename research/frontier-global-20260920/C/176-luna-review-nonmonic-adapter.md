# Independent audit: nonmonic fixed graph-dual adapter

VERDICT: PASS, scoped to fixed graph polynomials with nonzero leading
coefficients and to the marked-transport/generating-core interface. No new
source-Euler claim is certified.

## REVIEWED SCOPE

Frozen candidate:
`/tmp/codex-nonmonic-graph-dual-adapter.md`

Candidate SHA-256:
`7313ca1048c8f21e05bd742be964fb69c6d15965feb6dd4f96a1766fe6b938d2`.

I checked the individual affine normalization, preservation of literal root
markings, common-coordinate separated-core construction, nonmonic infinity
contact ledger, finite no-escape counts, and the perturbation/exterior
interface. Different component dilations are not used as a simultaneous union
coordinate change.

## FIRST BAD BRIDGE

None in the stated scope. One notation should remain explicit: `T_0` is the
complement only of effective polynomial-coincidence hyperplanes. Such a
hyperplane occurs for equal degree and equal leading coefficient when the
polynomial difference is constant; unequal-leading pairs can never coincide.
With that reading, all contact partitions are constant on `T_0`.

## INDIVIDUAL MARKING AND COMMON UNION COORDINATES

Writing `f_i=a_i g_i`,

    D_(f_i)=a_i D_(g_i),

so `(x,y)|->(x/a_i,y/a_i)` identifies the individual complement with its
monic model. Division of `f_i(z)+xz+y` by `a_i` leaves its roots unchanged,
and translates/shears used to put `g_i` in the depressed normal form preserve
the literal braid marking. This supplies the individual `B_(n_i)`, peripheral
centralizer, local paths, and compact witnesses. It is used separately for
each witness only; the actual union remains in its original common `(x,y)`
coordinates.

In those common coordinates, `x=-f_i'(t)` is proper for every nonzero `a_i`.
The discriminant of `f_i(z)+xz+y` has degree `n_i-1` in `y` and a nonzero
leading coefficient independent of `x`; after division by that scalar, the
product of all component equations is monic in `y`. Thus the common-fibre
punctured-line argument and lollipop generation apply without a simultaneous
rescaling.

## INFINITY LEDGER

At `[0:1:0]`, with `s=1/t`,

    U=-n_i/(n_i-1)s+O(s^2),
    V=1/((n_i-1)a_i)s^(n_i)+O(s^(n_i+1)),

so the graph coefficient is

    A_i=(-1)^(n_i)(n_i-1)^(n_i-1)/(n_i^(n_i)a_i).

The displayed coefficient is correct. A vertical shift changes the local
graph first at order `2 n_i`, with nonzero leading term
`(n_i-1)b_i A_i^2 U^(2 n_i)`.

If degrees differ, the pair contact is `min(n_i,n_j)`. If degrees agree and
leading coefficients differ, `A_i!=A_j`, so the contact is exactly `n`, and
Bezout leaves finite length `n^2-n`. If leading coefficients agree, the same
scalar dilation applied to that pair makes both polynomials monic; C/86--89
then gives finite length `n(n-2)+k` and infinity contact `2n-k`, with
coincidence excluded. These are invariant intersection calculations, not a
global coordinate change.

The first shifted jet is later than every unequal-leading or unequal-degree
separation. Constant-difference classes separate at order `2n` precisely off
their effective coincidence hyperplanes. Therefore the labelled shared-jet
blowups and relative SNC infinity boundary from C/156 apply unchanged. The
finite residual schemes are proper and zero-dimensional; Bezout gives the
constant lengths above, so tangency/triple bad loci remain algebraic and the
connected finite-good locus and marked transport survive.

## SEPARATED CORES AND PERTURBATION INTERFACE

At a separated tuple, transport each individual witness back from its monic
model to the original coordinates. Properness of each fixed derivative
projection over a compact `x`-rectangle gives one finite separation bound for
all other components. A common generic vertical fibre has `n_i-1` punctures
from component `i`; disjoint translated discs and common lollipop stems put
their meridians in the actual component cores. The normalized product
discriminant is monic in `y`, so the common fibre group surjects onto the
union complement group. The component cores therefore jointly generate,
without commuting or forming a product.

The same resolved `T_0` infinity family controls a small mutual-contact
perturbation. Intrinsic finite germs are merely translated copies, and no
source action or source-Euler ledger is inferred from this adapter.

## NON-CLAIMS / REOPENING

This does not classify arbitrary nonproper components, permit zero leading
coefficients, or establish pending retained-system/action gluing or source
Euler conclusions. Reopen if the discriminant leading coefficient depends on
`x`, if a pair's effective leading data can vanish away from the stated
coincidence hyperplanes, if individual affine normalizations are used on the
union itself, or if the residual infinity intersection is not removed by the
relative blowups.
