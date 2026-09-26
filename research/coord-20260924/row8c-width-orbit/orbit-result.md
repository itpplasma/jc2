# What marked split data determine about source-coordinate orbits

24 September 2026. Scoped orbit analysis; not an actual Keller source or a
JC2 result. Base: `22ab5f66124dcb48d133a94acf256a33e9284522`.

## Statement

Let `F=(P,Q)` be any hypothetical actual source satisfying the frozen
reviewed split-chart contract in
`../row8c-shear-width-control/proof.md`, with its two actual marked
normalizer primes. Consider source presentations `F o sigma` under polynomial source
automorphisms `sigma`, with their normalizers identified over the identity
on the fixed target and with the marked chart data transported. Then:

1. The reviewed automorphisms `sigma_N=(x+y^N,y)` lie in this stabilizer for
   all sufficiently large `N` (indeed they fix both marked first exceptions
   pointwise and preserve any specified finite jet once `N` is large).
2. `W(P o sigma_N)` and `W(Q o sigma_N)` are unbounded, with the exact
   linear formulas in the reviewed proof. Therefore the split-chart data do
   not define a bounded-width coordinate representative, and width itself
   is not an invariant of the marked orbit.
3. The set of widths in a nonempty orbit is a nonempty subset of
   `N x N`, so lexicographic minimizers exist. The reviewed constraints
   alone provide no proved estimate on that minimum. In particular the
   shear calculation neither proves nor refutes `min W(P)<=11`.

This is the strongest unconditional orbit conclusion supported by the
reviewed control. A countermodel with minimum width greater than 11 would
need more than the shear: it would have to satisfy the complete marked
source contract and rule out *every* other allowed automorphism. No such
countermodel or full stabilizer classification is supplied by the reviewed
inputs, and none is asserted here.

## Stabilizer checks

The exact selected valuations have `v_E(x)=-2`, `v_E(y)=3`. An affine
coordinate swap sends this ordered valuation pair to `(3,-2)`, so it cannot
preserve the marked E chart. More generally an invertible affine map
`(X,Y)` with `v_E(X)=-2`, `v_E(Y)=3` must have

```
X=a*x+b*y+c,   Y=e*y,       a*e != 0,
```

since any nonzero `x` coefficient in `Y` gives value `-2`, and a nonzero
constant gives value zero. Requiring the exact D0 residue coordinate `B=x^3 y^2` and normal
parameter `t=xy` fixes `ae=a^3e^2=1`, hence `a=e=1`. Requiring also the
actual `w` parameters on both first exceptions fixes `c=0`; the remaining
term `b*y` is higher order at those selected charts. Thus affine swaps do not create a second reduction
direction compatible with these markings.

This affine calculation is not a classification of the full polynomial
stabilizer. Jung–van der Kulk factorizations can contain nonlinear
triangular factors and swaps whose intermediate frames fail the marking
conditions but whose composite could restore them. The current reviewed
split data do not exclude that possibility. Any claim that the full
stabilizer is exactly one triangular subgroup, or that a descent in width
terminates at a representative satisfying a numerical bound, needs a new
argument.

## Orbit-invariant replacement datum

The appropriate invariant carrier is the complete colored divisorial
valuation profile of the fixed target coordinates on the finite target
normalizer:

```
Pi(F) = { (Z, v_Z(P), v_Z(Q), e_Z, f_Z, image(Z), marked-incidence(Z)) }
```

Here `Z` ranges over *all* missing prime divisors. Incidence data are
compared on the same chosen completion transported along the induced
normalizer isomorphism; they are not claimed intrinsic across unrelated
compactifications. Under precomposition by any source automorphism, the induced normalizer
isomorphism over the identity on the target transports each `Z` and
preserves every entry. Thus `Pi(F)` is
an orbit invariant, unlike original-coordinate width. Its full valuation component contains data not retained by the two
selected split primes or any fixed finite collection of their jets: in particular the valuations and incidence of every other
active or inactive missing prime. It is the natural input for a global
consumer such as the reviewed polar and signed-ledger identities; those
identities depend on the entire source support and cannot be evaluated from
the selected shear-fixed charts alone.

This replacement is a profile, not a numerical width bound. The result
therefore identifies what a genuine reduced-coordinate theorem must use:
either prove a bound for the minimum over the *full* marked stabilizer, or
derive an orbit-invariant restriction from `Pi(F)` (or stronger source
data) that controls the global polar/negative-sector terms. Neither is
provided by the reviewed shear control.

## Evidence and scope

The shear and width identities, including normalizer transport over the
identity on the target and pointwise preservation of both split primes, are
exactly those in the
freshly Luna-reviewed `row8c-shear-width-control/proof.md`. The affine
stabilizer check above uses only the chart values
`v_E(x)=-2`, `v_E(y)=3` and the displayed `t,B` marking. No finite
computation is needed. The closest global consumer is the reviewed
original-plane polar theorem and its entire-support hypotheses; it does
not assert a minimum-width bound.

No authoritative state, proof graph, registry, route ledger, status, or
Git history is changed by this note. No Keller pair is constructed.
