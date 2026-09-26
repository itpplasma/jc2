# Single-cycle sole-active R7: complete support marking and exact block

**Disposition: NARROWED / BLOCKED at source-derived based data.** This packet
records the source-valid prime-to-sheet adapter for one still-open branch of
`COVERING_R7_RESIDUAL`. It does not promote that consumer or assume Row8c.

## Selected source predicate

Fix one hypothetical actual plane Keller pair `F=(P,Q)` of field degree
`mu>1`, its finite normalizer `pi:Y -> A^2_target`, and the original open
source `X=A^2_source` in `Y`. Let

```text
M = Y \ X,     D = (pi(M))_red = W union C_1 union ... union C_h.
```

The selected root-capacity residual predicate is: `D` is the complete
nonproper support; `W` is its unique active component; every `C_i` is
inactive; a positive generic meridian of `W` has exactly one nontrivial
cycle; and one original toric D0 chart (`m>=1`) has a positive `P`-pole
whose leading coefficient has exactly one distinct nonzero root. This is the equality
slice left by the reviewed prime-capacity bound. It is not an asserted
source witness, and other source-specific closures are outside this slice.
Current trigonal closures are not used here.

The source predicate that would exclude this one-root slice is membership
in the reviewed GI-visible face on that **same original** toric chart:
`t=xy`, `B=x^(m+1)y^m`, `m>=2`, positive D0 pole
`P=t^-r_P a(B)+...` with `r_P=m d`, `ord_0(a)=d` for an integer `d>=1`,
and a chosen nonzero root of `a`. Here `d` is an integer, separate from
the complete divisor `D`. The GI-visible condition requires that this
root's multiplicity is not divisible by `r_P`. The sole-active predicate
and one-cycle meridian do not imply these coefficient and pole conditions.

## Complete prime and sheet marking forced by the source predicate

The based action is the one supplied by this same finite map,

```text
rho: pi_1(A^2_target \ D, b) -> Sym(Omega),   |Omega|=mu.
```

It is transitive because `X` is connected. For each actual prime divisor
`Z` of `Y` over a target component, retain its image, normalized ramification
index `e_Z`, and residue degree `f_Z`. At a generic point of `W`, the
inertia permutation has one `e_Z`-cycle for each of the `f_Z` residue
labels of every ramified prime over `W`; hence

```text
c = number of nontrivial cycles of rho(m_W)
  = sum_{Z over W, e_Z>1} f_Z = 1.
```

Thus there is exactly one ramified missing prime `Z_*` over `W`, with
`(e_*,f_*)=(e,1)` for some `e>=2`. A based generic `W`-meridian is one
`e`-cycle and `mu-e` fixed letters. The fixed letters are not discarded:
they include every retained sheet and every index-one missing prime over
`W`, with multiplicities recorded by their actual residue degrees.

More precisely, over a generic point of `W`, let `Z` range over every
irreducible component of `pi^-1(W)`, retained or missing. The full degree
and cycle marking are

```text
mu = sum_{Z over W} e_Z f_Z = e + sum_{Z != Z_*} f_Z,
rho(m_W) has type (e)(1^(sum_{Z != Z_*} f_Z)).
```

Every term in the fixed-sheet sum remains attached to its actual prime;
the source predicate does not identify which labels lie in `X` and which
belong to index-one omissions.

For every inactive `C_i`, every missing prime over `C_i` has `e_Z=1`; its
based meridian is the identity on all of `Omega`. This retains each `C_i`
in `D` and in the end-link even though its action is trivial. The full
missing-prime inventory is therefore

```text
P_miss = {Z_*} union {all e=1 missing primes over W}
             union {all e=1 missing primes over C_1,...,C_h}.
```

Let `u` count every index-one missing prime in `P_miss`. No value of
`u`, no component count `h`, and no residue degree of an index-one prime is
supplied by the selected predicate. In particular, the identity meridians
do not authorize removing inactive components from the complete support
or from an Euler or end-link calculation.

The actual ends are retained as
`K_D = K_W union K_{C_1} union ... union K_{C_h}` on a sufficiently large
target 3-sphere. The reviewed G0 entrance gives each component an
`A^1` normalization, hence one normalization end per component; it does
not specify the knots, mutual linking, or how their end meridians are
based. The same issue occurs at finite singular values: the unique prime
`Z_*` maps to `W` with residue degree one, but the local orbit over a
singular point may contain retained labels in addition to the generic
`e`-cycle. Its orbit size and its labels must be taken from the actual
normalizer point, not set equal to `e`.

Since all `C_i` meridians map to the identity, `rho` factors through
`pi_1(A^2 \ D,b) / <<m_C_1,...,m_C_h>>`. This is a quotient statement
about the actual action; it does not provide a generating frame. For any
chosen paths from `b` to local disks, based `W`-meridians are conjugates
of the same actual `e`-cycle. The predicate supplies neither the paths nor
the conjugating words or their permutations. Transitivity is a property of
the original action, not something recovered by choosing a compatible
abstract tuple.

## Valid narrowing from the reviewed root-prime theorem

On any original toric D0 chart where `P` has positive pole and leading
coefficient `a(B)`, the reviewed Theorem R turns every distinct nonzero
root of `a` into a distinct ramified missing prime of this same `Y`.
Sole-active support forces each such prime to lie over `W`; the actual
inertia formula above then gives

```text
number of distinct nonzero roots of a <= c = 1.
```

This is source-valid and leaves the complete inactive support present. If
the additional GI-visible predicate above holds, the reviewed primitive
root argument supplies a second distinct nonzero root, contradicting
`c=1`. Without that face, the selected one-root case is compatible with
the capacity bound and remains the exact root-route residual.

The closest controls preserve this boundary. The reviewed global
`C(P)`-capacity identity sums all actual positive-`xy` missing primes,
including index-one omissions, but does not constrain primes with
`v_Z(xy)<=0` or give a based complement action. The reviewed
Chebyshev-frame theorem constructs a common full-complement frame only in
its stated higher-projection exact-cusp/nodal carrier; it does not admit an
arbitrary sole-active `W` to that carrier. Neither control fills the
missing source predicate above.

## Exact block and next input

The open R7 predicate determines the complete list of *types* of primes
and their generic cycle contributions, but it does not determine an actual
end link or a source-derived based generating tuple. No pinned record in
this consumer supplies one concrete `F`, the equations for all `C_i`, the
end-link markings, and the connector words together. Therefore there is no
source-valid way here to identify the `mu-e` fixed labels prime-by-prime
at all local values, or to compare different cusp groups in a common
frame. The first missing hypothesis for the root route is the GI-visible
original-D0 face; the first missing data for a global marked-action route
are the actual complete-divisor equations and their based connector system.

The next decisive input is one same-source certificate giving `F`, all
components of `D`, all actual primes and `(e_Z,f_Z)` maps, their projective
ends, and based meridian words in `pi_1(A^2 \ D)`. It must then either
establish the GI-visible root predicate or supply a full-complement
relation that excludes the marked action. No source is synthesized from
unrelated controls.

The required same-source certificate may be a theorem deriving the complete
based frame from a named source stratum; it need not posit an actual
noninvertible Keller pair. A compatible curve tuple or abstract permutation
tuple alone is insufficient.

## Pinned controls

- The archived sole-active root-prime proof and review are pinned at
  `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`:
  `research/autonomous-20260923/astra-root-prime-r7-soleactive/{proof.md,review-astra/review.md}`.
  The review passes the prime-capacity implication and names root
  production as the first unsupported bridge.
- The reviewed multi-prime cusp budget is
  `research/coord-20260922/bp1-r7-multiprime-cusp-budget/{proof.md,review-luna-max/review.md}`.
  It supplies the actual orbit-to-prime interface and retains arbitrary
  index-one inactive omissions in its `u` count, within the trigonal scope.
- The reviewed support-capacity control is
  `research/coord-20260924/row8c-global-active-support/{proof.md,review-luna-low/review.md}`.
  It retains every positive-`xy` prime but explicitly leaves other
  boundary sectors open.
- The reviewed full-complement frame control is
  `research/coord-20260924/higher-projection-cusp-frame/{proof.md,review-luna-low.md}`.
  Its common frame is conditional on its exact cusp/nodal carrier and
  source-separation contract.

No Row8c chart admission, shared-frame generation, or new literature
transfer is asserted.
