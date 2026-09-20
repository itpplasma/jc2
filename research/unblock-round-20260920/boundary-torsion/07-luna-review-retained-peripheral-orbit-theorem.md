# Luna review: retained peripheral orbits and source components

20 September 2026. **VERDICT: PASS WITH SCOPE.** This is a fresh audit of
packet 06 at the current main base. It certifies only the actual-source orbit
identity under its literal hypotheses; it does not promote the universal
target plumbing bridge, C1--C5 impossibility, or JC2.

## Frozen inputs

The current main at the freeze was clean with respect to all reviewed inputs,
although unrelated concurrent work left other files modified. The base was:

    5432d8dcd7e2e6313d13c041fba8ef25544c1b3e
    Review B0 cusp contact comparison

The tracked worktree patch present at the freeze (unrelated to the reviewed
files) had SHA-256:

    8e35b03147f53f8ec0b0d42f67d891bd4bdb47fe9482c00fd3cf6a6e331f006e

Reviewed input hashes:

    research/unblock-round-20260920/boundary-torsion/06-retained-peripheral-orbit-theorem.md
      b0a9e547fc6162e4561d7e6b2b490e357c3e1eea4606f0e98042a4ead902b8df
    research/unblock-round-20260920/boundary-torsion/01-plane-boundary-theorem.md
      e1e3dbe1dff0d377cbb08e69d48ab7fcc79c9fe3b4364effc8727d15c8caa789
    research/unblock-round-20260920/02-luna-review-monodromy-basic-conditions.md
      28ae0218c966344d526db25b4c24a152fbd9966a926069b2a40bcf011b2aa322
    research/unblock-round-20260920/boundary-torsion/check_boundary_torsion.py
      52122d49c45ab261b27ebe2e1ede32c5ada2599cf43795750d07f7318264b52f
    research/unblock-round-20260920/boundary-torsion/exact-receipt.json
      dc6997ecf98f1be410125c70f7e20757cfc2a965ae79266886a0ddf8712ec4d3

No PLAN, proof-graph, or route-ledger file was edited by this review.

## Literal scope

For an actual polynomial Keller map, take the complete reduced nonproper
divisor `D`, `Sigma=F^(-1)(D)`, `U=A^2\Sigma`, and `V=A^2\D`. The reviewed
claim is, for each irreducible target component `h_i`,

    c_i = number of Gamma_i-orbits contained in R_i,

where `Gamma_i` is the image in `G=pi_1(V)` of the fundamental group of an
actual boundary circle bundle over a smooth finite-open `h_i^o`, and `R_i`
is the set of sheets whose radial limits are finite retained source points.
The hypotheses include that `F|_U:U->V` is the connected finite etale cover
of degree `mu`, and that `D` is the actual complete nonproper set. These are
inherited source hypotheses, not consequences of an abstract passport.

## Replay control

The packet has no C3P-specific checker. I replayed the available exact
boundary-torsion control:

    python3 research/unblock-round-20260920/boundary-torsion/check_boundary_torsion.py \
      --max-degree 12 --monodromy-degree 6 \
      --output /tmp/c3p-boundary-torsion-receipt.json

It exited `0` with `EXACT-COMPUTATION-SCOPED`, Python `3.14.6`, SymPy
`1.14.0`, and the frozen script hash above. The cyclic, Fox/SNF, trefoil,
mutation, and `S_3` outputs agree with the checked receipt. This is only a
control for the earlier PB/LF model presentations; it does not test the
universal C3P orbit theorem or construct a target plumbing adapter.

## Audit of the proof

### 1. Finite-open and etale reduction

For a Keller map, the Jacobian condition gives an etale, hence quasi-finite,
source map. The complete nonproper set is the image of the missing boundary
of the finite normalization, so the prior monodromy input gives that

    F|_U:U -> V

is finite etale. The complement of a complex affine plane curve is connected,
so its monodromy action on a generic fibre is transitive. The reviewed PB
input independently supplies the source complement homology once `Sigma` is
the actual reduced curve.

Fix `h_i`. Each irreducible component `C` of `Sigma` whose image dominates
`h_i` maps by a dominant quasi-finite morphism of curves: a curve cannot be
contracted because the ambient Keller map has finite fibres. A quasi-finite
curve map is finite over a nonempty target open. Removing the finite
non-finite locus, the singular values of `D`, and all affine intersections
with other components makes `h_i^o` smooth and makes

    C^o -> h_i^o

finite etale. Ambient etaleness is enough here: over a smooth point of `h_i`
the local analytic isomorphism identifies the reduced preimage with a smooth
local branch and gives an unramified curve map. No global smoothness of
`Sigma`, `D`, or the normalization is being assumed.

The phrase “sufficiently small tubular neighborhood” must be read as a
chosen (possibly variable-radius) tubular neighborhood of the noncompact
smooth `h_i^o` whose boundary lies in `V`; a single uniform Euclidean radius
near infinity is not required. With that actual choice, `P_i` is a circle
bundle and its inclusion into `V` defines `Gamma_i`.

### 2. Retention and the peripheral action

At a retained point over `h_i^o`, the ambient map is a local analytic
isomorphism. In local coordinates the target divisor is `z=0` and the source
divisor is its local preimage `w=0`; a normal meridian `z=epsilon*exp(it)`
lifts to a closed normal meridian on the same source sheet. Hence the normal
meridian acts trivially on `R_i`.

Horizontal transport along `h_i^o` lifts in the finite etale cover
`C^o->h_i^o`, so it preserves retained sheets. The circle-bundle homotopy
sequence surjects onto `pi_1(h_i^o)` with kernel generated by the normal
circle. Since that kernel acts trivially on `R_i`, the action of the actual
peripheral image `Gamma_i` on `R_i` is precisely the monodromy action of the
finite etale retained-source cover, up to the usual basepoint relabelling.
This remains true if the normal circle bundle has no chosen global section:
different lifts of a horizontal loop differ by a meridian, which is already
trivial on `R_i`.

An unramified missing sheet can also have trivial meridian permutation, but it
does not enter `R_i`; the proof uses the finite radial limit, not merely a
fixed point of `rho(m_i)`.

### 3. Source-component identification and orbit count

Over `h_i^o`, every point of `Sigma` lies on a component dominating `h_i`:
a component mapping into another target component meets `h_i` only over the
removed finite intersections, and a component mapping to a point is
impossible by quasi-finiteness. Thus the retained preimage is the finite
etale cover

    Sigma_i^o = F^(-1)(h_i^o) -> h_i^o.

Different irreducible source components cannot meet over `h_i^o`: the target
is smooth there and the ambient map is locally an isomorphism. Conversely,
each irreducible `C` dominating `h_i` remains connected after deleting the
finite set removed above. Therefore the connected components of
`Sigma_i^o` are exactly the `C^o`, and their number is `c_i`.

Connected components of a finite covering are exactly the orbits of its
monodromy action. By the preceding paragraph, this monodromy has the same
orbits as `Gamma_i` on `R_i`. This proves C3P. Summing over target components
counts every irreducible source component once, because an irreducible curve
has one irreducible target image; hence the displayed total `c` is valid.

Enlarging `B_i` removes finitely many points from each connected irreducible
source curve. Such a curve remains connected, so its covering-component
count is unchanged. The added puncture loops may enlarge the peripheral
presentation, but their retained action preserves exactly the same connected
cover orbits. Basepoint, tubular-radius, and trivialization changes only
conjugate the subgroup/action or relabel the fibre.

## First unsupported source-to-peripheral adapter

No invalid bridge remains inside C3P once the actual `F`, `D`, finite-open
cover, circle bundle, and retained labels are supplied. The first unsupported
bridge for a universal consumer is the source-faithful target-to-peripheral
adapter:

    arbitrary target singularity/infinity data or coarse passport
      -> an actual presentation of G=pi_1(A^2\D),
         the inclusion pi_1(P_i)->G,
         and its rho-labelled retained subset R_i.

This requires Zariski--van Kampen/plumbing at every finite singularity and at
infinity, including subgroup inclusions, gluing, and source-sheet labels.
Cycle types, an anonymous graph, or the existence of a link at infinity do not
provide it. The prior cyclic-braid and meridional-link sectors supply this
adapter only in their explicitly marked models.

The setup's finite-etale cover and the PB homology formula are also
conditional if one starts from synthetic passport data rather than an actual
Keller source; they are established for the actual source by the reviewed
upstream inputs and are not a new universal passport theorem here.

## Conditional suffix and non-claims

At scope, C3P may be consumed as the exact source-component formula once the
actual peripheral subgroup and retained action are known. It does not make
`c` computable from cycle types, prove that every nontrivial cover violates
C1--C5, or supply a contradiction for arbitrary singular/multi-component
nonproper divisors. It does not alter B0, C0, E, D0, or JC2.

No packet repair is required for the mathematical claim. The only bounded
wording clarification is to make the variable-radius/actual-tubular-choice
meaning of `P_i` explicit for a noncompact component. No PLAN, graph, route
ledger, or unrelated concurrent file was changed.
