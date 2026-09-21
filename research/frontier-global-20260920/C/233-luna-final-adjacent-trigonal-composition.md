# Final composition audit: adjacent trigonal source exclusion

Date: 2026-09-21.  Scope: faithful composition of the adjacent normal form,
canonical geometry, real corridor C218, and the actual Keller-source
interface.  This is not a re-review of the local normal form or Wronskian
proof.  No repository or Git state was changed.

## Frozen inputs

* Composition candidate
  `codex-adjacent-trigonal-source-composition.md`, SHA-256
  `74f3a7db8d982245f65569b1aff0c515f8dd5f9826254124c9a091c2760729b5`.
* Normal form candidate SHA-256
  `6c51d85304df5b66c65eeac1147c248c657241cb475ca1541292c6d62f54955d` and
  independent review SHA-256
  `a80b9c418a480d1ae101072705da9ea9b005bbfd1d4e08e89a3d15dc0c90f238`.
* Canonical geometry `sol-asymmetric-iterated-cubic-v2.md`, SHA-256
  `fb88d271a595488e04ab81712e3574fa515b0c8971122733584dc640ce805da3`, and
  fresh review SHA-256
  `5094c547cce8fc81da6fbce8038e2c4f4e7660a4da0cbc7af5e2ba0cc6165bb6`.
* C218 real corridor SHA-256
  `1796e56789aa29155d3d5b22b00514b0d67849ced0371803650ddc508578684a`, with
  C219 review SHA-256
  `e20f0bb4348e7032461a99ef4037266d7d6899a17a415ee0adbd43c08c9d7af8`.
* Actual-source interface C201/C202 were consumed at SHA-256
  `1894446186b2eb2de07599a12f03140c36812f53e221f84ab314a8a125e409be` and
  `ae6dd997fc7d5bbb31089c180ebe8ea44fa075c15ccb6de70f799d93dafb7236`,
  respectively.  C218's C31/C126 imports remain at its reviewed scopes.

## Verdict

**VERDICT: PASS, conditional only on the frozen geometry and imported actual
source interfaces.**  The composition is faithful for every `m>=1`: the
complex normal-form automorphism is applied to the actual Keller map, and the
resulting curve is the displayed rational real curve `(p,Q_m)`.  C218's
hypotheses then match exactly.  The Euler contradiction is independent of
the node count, so the geometry's `N=m` output is not silently used as an
extra arithmetic premise.

No first bad bridge remains in this composition scope.

## The real-structure adapter is lawful

The normal-form producer gives a complex polynomial target automorphism `T`
and an affine parameter re-description such that

    T(C) = {(p(t),Q_m(t)) : t in C},
    p=t^3/3-t^2/2,
    Q_0=(t-1)^2,
    Q_(j+1)=integral_0^t p'(z)Q_j(z) dz.

The recurrence has rational coefficients, so the transformed curve itself
is defined over `R`, regardless of whether the original curve or `T` was
defined over `R`.  C218 is applied to this transformed target, not to the
original coordinate presentation; hence no original-reality hypothesis is
missing.

Postcompose the actual original Keller map `F` by `T`.  Since `T` is a
polynomial automorphism, its Jacobian is a nonzero constant and

    Jac(T o F) = (nonzero constant) Jac(F).

The target automorphism induces an isomorphism of function fields, so the
generic degree `mu` is unchanged.  It is also an isomorphism (therefore
proper), and the complete nonproper locus satisfies exactly

    N(T o F) = T(N(F)).

This is equality in both directions by applying `T` or `T^{-1}` to a
nonproper sequence; no reconstructed source or new cover is introduced.
The actual source cover, retained labels, node meridians, and Euler ledger
are transported by the same target isomorphism.

## Matching C218's curve hypotheses

The fresh canonical-geometry review supplies, for every `m>=1`:

* finite birationality of `t -> (p,Q_m)` and hence an irreducible reduced
  image with `A^1` normalization;
* exactly the `A_(2m)` endpoint at `t=0` and `A_(2m+2)` endpoint at `t=1`;
* no third normalization preimage at either endpoint;
* no tangencies or triple collisions, and exactly `m` other finite ordinary
  nodes;
* no node preimage in the real normalization interval `(0,1)`.

Because `Q_m` has rational coefficients, the transformed target satisfies
C218's explicit `q in R[t]` premise.  Thus its finite map, irreducibility,
reducedness, endpoint conditions, all-finite-singularity condition, and
real corridor condition are precisely the hypotheses C218 requires.  The
geometry review is used only for these stated facts; its proof is not
reconstructed here.

## Faithful use of C218 and the actual source

C218 applies to the complete reduced nonproper support of `T o F`, assuming
the original support is the single irreducible component in the composition
claim.  C201/C202 supply the actual finite normalization, connected finite
etale complement cover of degree `mu`, divisorial full SNC boundary, and
actual retained labels required by C31/C126.  Target postcomposition preserves
all of these source-side hypotheses.  In particular, no abstract
permutation representation is substituted for the original Keller source.

For `mu>1`, C218 gives a common retained test `R_B` of size `d` and endpoint
fixed counts `n_0,n_1`.  Joint generation and transitivity give disjoint
endpoint fixed subsets of this same set:

    n_0+n_1 <= d.                                      (1)

Its actual-source Euler identity, with all `N` ordinary nodes, is

    1 = N*mu -(1+2N)*d + n_0+n_1 + N*(2d-mu)
      = n_0+n_1-d.                                     (2)

Equations (1) and (2) contradict.  This cancellation works for every finite
`N`; the geometry's `N=m` is needed only to verify the curve's complete finite
singularity list, not to make the arithmetic work.

## Scope boundary

The result is therefore a valid all-`m>=1` composition for the exact claim:
one irreducible reduced complete nonproper support with the stated
degree/cusp parametrization and an actual Keller map of generic degree
`mu>1`.  It does not cover `mu=1`, extra nonproper components, nonprimitive
infinity, other cusp orders, or arbitrary asymmetric configurations.

**FIRST BAD BRIDGE:** none after the frozen geometry review.  The remaining
conditions are explicit hypotheses of the claim or imported C201/C202,
C31/C126 interfaces.  Do not promote beyond this scope without a separate
review of any changed source or geometry premise.
