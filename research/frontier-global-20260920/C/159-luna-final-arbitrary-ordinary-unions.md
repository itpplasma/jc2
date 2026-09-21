# Final composition audit: arbitrary ordinary graph-dual unions

Date: 2026-09-21.  Composition review only; no repository files were
changed.

## Frozen inputs

- Candidate `/tmp/codex-all-ordinary-dual-unions-composition.md`:
  SHA-256 `869747c9d4039a520ce1442d546513ae1b1d308f06dc5ef7a70c82c6341d63c5`.
- New adapter `/tmp/codex-arbitrary-ordinary-dual-union-transport.md`:
  SHA-256 `78b4c9ebd54b6e1abfdbdee5af7193bd048d378ff3b6cda135b7b7abb84133c1`.
- C149--151 are frozen at research commit
  `8a48468812d8970644e7a02b0c38d1be6f6e7fe7`:
  - C149 source Euler: SHA-256
    `d73aec3eb5138982cdca2934442c853ad80f43d585187e1c8068d7424d142f11`;
  - C150 Euler review: SHA-256
    `0f42687df1efa07c1705980e68e056628e3ff957bb527b5e136ffd97e3ea8779`;
  - C151 separated-core review: SHA-256
    `22b7adfd99685402823fe4594838f085d8434f45c157216aca8955c80ba569de`.
- The available adapter report
  `/tmp/luna-review-arbitrary-ordinary-dual-union-transport.md` is stale:
  it reviews packet SHA `21a791fc5d0948e066fba318e611c29108830ce79cee953f9a96d0bf207567b8`,
  not the repaired adapter above.  A fresh review was requested and is not
  yet present.

## Verdict

**PASS for the composition itself, conditional on a fresh independent PASS
of the repaired adapter; this is not an unconditional PASS.**  The only
remaining certification boundary is the adapter's repaired relative-boundary
and arbitrary-shape transport claim.  No additional composition gap was
found.

## First bad bridge / exact interface

There is no new bad bridge after accepting the repaired adapter.  The
composition consumes the adapter at exactly one point: the target tuple
`b=0` must lie in its `T_fin`, and a sufficiently separated tuple must lie in
the same path-connected `T_fin` with marked embedded-pair transport between
them.  The candidate's hypotheses (distinct components; ordinary intrinsic
singularities; finite mutual intersections transverse at smooth points; no
finite triples or intrinsic collisions) are precisely the repaired `T_fin`
conditions for the fixed shapes.  The coincidence hyperplanes are excluded
by “components distinct.”

At the separated tuple, the adapter supplies, for every degree `n_i`, an
actual subgroup `B_(n_i)` in the union complement: literal root marking,
full own half-twist centralizer in the component peripheral group, intrinsic
cusp/node branch connectors, and a common-fibre lasso system jointly
generating the union complement.  These are exactly the abstract marked-core
hypotheses in committed C149 section 2, including arbitrary `n_i>=4`; C149
does not require the core actions to commute or the degrees/shapes to agree.

The relative transport then carries actual component labels, positive normal
meridians, local branch paths, finite presentation witnesses, centralizer
loops, and the joint generating system to the target.  It carries no
hypothetical Keller map and no source sheet labels.

## Actual-source boundary

If a Keller source existed over the target union, its connected finite
normalization and sheet set are introduced freshly at `b=0`.  Retained sets
are evaluated on the transported target meridians and branch paths.  C31,
C67, and C126 are then applied to this actual source and its actual boundary;
they are not obtained by continuing a source cover from the separated tuple.
The simultaneous basepoint conjugation caused by pair transport is harmless
because C149's retained family is centralizer-equivariant and its node
identity is a set-level identity in a common local frame.

Thus C149--150 gives, for the target source,

    chi(X) = -mu*(h-1) + sum_i |T_i| <= 0,

since each `T_i` is contained in the fixed sheets of the corresponding core,
the cores jointly generate, and transitivity with `mu>1` forbids a sheet in
all `T_i`.  For a plane Keller source `X=C^2`, `chi(X)=1`, yielding the
contradiction.  No source action factorization, root-quotient descent,
marked product, pure-braid transitivity, or C4 is smuggled into this step.

## Adapter-dependent checks before promotion

The fresh adapter review must certify, at its repaired SHA, the exact
replacement for the old report's gap: the mixed-degree/shape infinity
contact tree is constant on the coincidence-hyperplane complement; the
relative SNC resolution includes the line at infinity; residual finite pair
schemes cannot escape to that boundary and are finite; `T_fin` is nonempty
and path connected; and the affine normal-form change preserves each
literal root marking.  It must also certify the common monic-discriminant
fibre surjection and separated-core compactness for differing shapes.

## Conditional suffix and non-claims

Once that adapter is independently passed, the arbitrary-shape exclusion
follows at the stated scope.  It does not cover nonordinary components,
finite tangencies/triples, intrinsic collisions, arbitrary reducible curves,
non-monic or otherwise unadapted graph-dual families, or arbitrary Keller
geometry.  The stale adapter REPAIR report cannot discharge the repaired
packet; reopen this composition if the fresh review finds any of the listed
transport, no-escape, root-marking, or joint-generation interfaces false.

## Dependency-discharge addendum

The fresh adapter review `/tmp/luna-review-arbitrary-dual-union-v2.md`,
SHA-256 `76a919bc300b97804d8657d4a912e2498dfde0bf382940353b3f75a74515d06c`,
is a scoped PASS of the exact repaired adapter SHA
`78b4c9ebd54b6e1abfdbdee5af7193bd048d378ff3b6cda135b7b7abb84133c1`.
It explicitly discharges every pending item above: mixed-degree contact
tree and relative infinity SNC resolution; residual no-escape/properness;
nonempty path-connected `T_fin`; differing-shape separated-core compactness
and common monic-fibre surjection; and the affine normalization preserving
literal root marking.  It also confirms actual marked transport and no
source-cover or product-factorization import.

Therefore the composition verdict is now **PASS at the stated scope**, with
only the already-frozen C149--151 actual-source/Euler hypotheses remaining
as explicit theorem dependencies.
