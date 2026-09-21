# Final composition audit: ordinary vertical-translate exclusion

Date: 2026-09-21.  This is a composition review only; no repository files
were changed.

## Frozen inputs

- Candidate composition `/tmp/codex-all-ordinary-translates-exclusion-v2.md`:
  SHA-256 `55099116c3ac855a243aaec85861845a1ffe6d18f17a13f995c2c7aecb9c384a`.
- Relative transport v2 `/tmp/codex-vertical-translate-transport-v2.md`:
  SHA-256 `3aff1a9b7bf1f88c228ef7148943c3a692038e8f95e23d9e76a9d6b5e32e349b`.
- Transport review (final v2 verdict) `/tmp/luna-review-vertical-translate-transport.md`:
  SHA-256 `e559af44b2e0591615b32fa5cc36a485f4f431e049933f27782a946e6905b48d`.
- Separated-core construction `/tmp/astra-transitive-mixed-kernel.md`:
  SHA-256 `d73aec3eb5138982cdca2934442c853ad80f43d585187e1c8068d7424d142f11`.
- Separated-core review `/tmp/luna-review-separated-core-generation.md`:
  SHA-256 `22b7adfd99685402823fe4594838f085d8434f45c157216aca8955c80ba569de`.
- Core Euler review `/tmp/luna-review-generating-core-euler.md`:
  SHA-256 `0f42687df1efa07c1705980e68e056628e3ff957bb527b5e136ffd97e3ea8779`.

## Verdict

**PASS, scoped to the stated ordinary finite-target hypotheses and the
explicit source-interface hypotheses of the reviewed core/Euler theorem.**
There is no first bad bridge after the v2 transport repair.

## Exact composition bridge

Let the target tuple be the distinct shifts in the candidate.  “Finite mutual
intersections transverse at smooth component points, no finite triple, and no
finite intrinsic singularity on another component” is exactly membership in
the repaired finite good locus `T_fin` of the transport packet.  The common
non-transverse incidence at infinity is intentionally not a finite-locus
condition.  The v2 packet supplies both facts needed here: `T_fin` is
nonempty and connected, and it contains a sufficiently separated tuple.

At that separated tuple the compact-core construction supplies actual
complement loops/discs, own-centralizer peripheral loops, actual cusp/node
branch paths, and a jointly generating system.  The reviewed Euler consumer
uses these as marked target-pair data and supplies the retained-set ledger;
it does not require a product decomposition or commuting mixed braids.

Choose a path in `T_fin` from the separated tuple to the target.  The repaired
relative blowups at infinity, followed by the relative horizontal fields and
blowdown, give an embedded-pair transport.  Thus the induced complement
isomorphism carries component labels, oriented normal meridians, both local
node branches, cusp normalization paths, presentation witnesses, and the
generating loops/relations to the actual target complement.  This is the
precise reason the separated-core hypotheses, rather than only singularity
counts, hold at the target.

## Source/label boundary

The transport does **not** transport a hypothetical Keller source, its finite
normalization, or its sheet labels.  If the target were a complete nonproper
Keller divisor, take that target map and its actual connected source cover
freshly.  Evaluate its retained sets on the transported target meridians.
The reviewed centralizer-equivariant marking and the actual local
same-branch/node retention statements are invariant under the simultaneous
basepoint conjugation introduced by pair transport.  Consequently the
set-level retained-label equalities and the reviewed Euler ledger apply to
the target source itself; no label assignment from the separated hypothetical
source is being assumed.

The joint-generation and global transitivity hypotheses are likewise about
the transported target complement and the freshly chosen actual source cover,
not about a source monodromy factorization.  Hence the source Euler interface
gives `chi(X) <= 0`, while a Keller source `X = C^2` has `chi(X)=1`, a
contradiction for degree `mu>1`.

## Scope / reopening conditions

This does not cover finite tangencies, triples, intrinsic singularity
collisions, nonordinary components, unequal shapes, or arbitrary reducible
divisors.  It also does not claim source-cover transport, a marked direct
product, disc filling, or any assertion beyond the reviewed C31/C126-style
actual-source interface.  Reopen if the target is not in `T_fin`, if the
separated-core witnesses are not actual marked pair data, or if the source
Euler theorem is invoked without its stated finite-normalization and branch
retention hypotheses.
