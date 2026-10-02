# Retained versus omitted behavior under raw iteration

## Source and claim

Fix one dominant polynomial map `F=(P,Q): X=A^2 -> A^2` and its unchanged
polynomial outputs at every iterate. Let `v` be a nontrivial divisorial
valuation of the source function field. Call its behavior retained when its
center on the source affine plane is nonempty (equivalently, every polynomial
has nonnegative `v`-value); call it omitted/infinity when its center there is
empty. This is a center classification, not a post hoc label on a permutation.
For a raw image use `F_*v(g)=v(g o F)` on the target polynomial ring, before
primitive rescaling.

**Claim (one-way invariance).** If `v` is retained, then every raw iterate
`(F^n)_*v` is nonnegative on every polynomial and hence remains
affine-centered. Indeed, for every `g in C[x,y]`, `g o F^n` is a polynomial,
so `v(g o F^n)>=0`. More generally, if an omitted valuation `v` first has
`v(P)>=0` and `v(Q)>=0`, its raw image is retained, and all subsequent raw
images remain retained. Thus retained and omitted behavior cannot exchange in
both directions along one raw orbit: entry from omitted to retained is
possible; exit from retained to omitted is impossible.

This statement concerns raw valuations and affine centers. If the valuation
is instead represented by its primitive restriction to the target field, the
positive restriction/normalization index must be recorded separately. It is
not `mu=[C(x,y):C(P,Q)]`, polynomial degree, or the infinity normalization
denominator. When both output orders are nonnegative, that denominator for
the normalized infinity-tree action is zero, so that action is undefined;
there is no legitimate finite endpoint value obtained by continuity. A
retained center can be a curve or a point, and residue-field degree,
ramification index, and center codimension remain separate data.

## Iteration and Keller volume

For any valuation for which the restriction is expressed as `F_*v=e w`, the
volume/divisor-order identity is

`A(v)+v(J_F)=e A(w)`.

For a Keller map `J_F=1`, this becomes `A(v)=e A(w)` at each step where the
valuations and restriction are defined. Under iteration the Jacobian remains
one. This identity does not force an omitted valuation to remain omitted or
force a positive discrepancy to accumulate: at an omitted-to-retained step
one must use the actual affine-centered valuation and its residue and
ramification data. In particular, the normalized infinity action stops at
that step. The index `e` is local valuation ramification, not `mu`.

## Controls and actual-source gap

The existing exact control `G=(x,xy)` has omitted divisor valuation
`v(x)=1, v(y)=-1`; its raw output values are `(1,0)`, so the image is
retained/affine-centered. Here `J_G=x` and `v(J_G)=1`, which supplies the
correction in `A(v)+v(J_G)=eA(w)`. It proves the one-way transition is possible
for polynomial maps and explains why the Keller hypothesis cannot be omitted;
it is not a Keller source.

The polynomial automorphism `H_d=(y,y^d-x)` is a Keller control whose
line-at-infinity raw image remains at infinity. Its normalized action rescales
by its infinity denominator `d`, demonstrating that polynomial/dynamical
degree and the primitive valuation normalization are not the field degree
`mu`. It supplies no counterexample to the one-way claim.

For a hypothetical actual Keller source, the forward-invariance statement for
retained affine centers is exact, but this calculation does not decide whether
any actual missing prime has `v(P),v(Q)>=0` (or enters that region at a later
iterate), nor does it prove a stable infinity domain for the remaining orbit.
The transition condition must be tested on the actual source's marked
normalizer primes, keeping each omitted prime, retained center, residue map,
ramification index, and local normalization index distinct. No retained or
missing label may be reassigned from an unmarked valuation action.

## Quantified gain and consumer consequence

Before: retained and omitted marks had no established iteration relation.
After: for every dominant polynomial `F` and every valuation already centered
on affine `A^2`, all raw iterates remain affine-centered; an omitted-to-retained
transition, if it occurs, is absorbing. The reverse transition is ruled out
by polynomiality alone.

This narrows `VALUATIVE_DYNAMICS` by ruling out a two-way exchange mechanism
for raw affine centers. It does not supply the Keller-specific missing-prime
orbit theorem, stable-domain adapter, source-wide coverage, or either closing
route in `dynamics-path.md` (separation budget or bounded curve defect with
recurring collisions). The first falsifier/application is to compute the
actual raw image of each omitted prime of one unchanged hypothetical Keller
source and determine whether both output orders become nonnegative; if so,
carry its affine center and full residue/ramification data thereafter rather
than applying infinity normalization.
