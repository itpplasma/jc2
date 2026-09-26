# Fixed-nonzero-J image: exact block after the full-power control

**Scoped block; no exclusion or surjectivity claim on the required locus.**
Consumer: W16_INTEGRALITY. Capsule:
`W16_REFILL/delayed-cohomology-return/correction-to-period-map`.

## Scope retained

Keep the selected q_chart=1 source and target charts
`I=C[s,t] intersect C[u,c]`, with `u=1/s`, `c=s^3*t+s`; one unchanged
finite pair `P,Q in I`; the complete `A,B,G` arrays in
`B^2-A^3=z^(4d)G`; both full chart-membership conditions including the
endpoints; and the exact constraint `J_(s,t)(P,Q)=kappa in C*`. Retain the
nonpower `M=3d`, `d>=4`, `A0=R^2`, `B0=R^3`, `deg R=3d`, and distinct-root
count `n=2` or `3`. No source/cover transfer or prime relabeling is used.

The previous exact quotient result gives dimension `n-2` after the two
source endpoint rows. Thus the two-root case has no return coordinate and
this first return cannot exclude it. The three-root case has one scalar
zero-infinity coordinate, with positive-genus periods retained in that
coordinate. The endpoint cancellation is valid for every infinity point.

## What complete power compatibility does establish

The existing explicit family sets `C0=L_d(R)`, `V=L_(d-2)(S)` in `I`,
`U=C0+V`, and

    P=U^2+a,  Q=U^3+(3a/2)U,  a^2=-4/3,

for every `deg S<=3(d-2)`. These are finite source polynomials in the same
intersection ring and have the specified full leading rows. Directly,
`Q^2-P^3=U^2-a^3`, so every power row is satisfied, while the variation
`(Delta A2,Delta B2)=(2RS,3R^2S)` maps onto the full one-dimensional
zero-infinity quotient when `n=3`. It spans a zero-dimensional quotient
when `n=2`.

This is an exact onto result for complete power compatibility plus literal
membership **on the `kappa=0` locus**: both outputs are polynomials in `U`,
so `J(P,Q)=0` identically. Consequently it is not an image computation on
the required `kappa in C*` stratum. It neither gives a point of that stratum
nor supplies a deformation that preserves its Jacobian rows.

## Exact missing implication

Let `X_full` be the finite coefficient locus of the same `P,Q` arrays
satisfying every power row, every Jacobian row for the fixed nonzero
constant `kappa`, both complete `I`-membership tests, and the frozen lower
and leading coefficients. Let `pi` send an element of `X_full` to the
first-return correction class in the one-dimensional quotient. The task
requires `im(pi)` (or the affine image of differences from a fixed point
of `X_full`) on this exact locus.

The constructed family lies in the larger power-plus-membership locus but
is disjoint from `X_full`. No proof shows its correction directions extend
to the higher rows with `kappa` fixed. Conversely, no full-row identity has
been established that forces the scalar functional to vanish or fixes it.
A tangent image would not settle this nonlinear finite locus, and the
endpoint argument only removes infinity residues; it does not remove the
remaining three-root period functional.

Therefore, with `kappa!=0` retained, the three-root image is **undetermined**
by this return. In the two-root stratum the return is retired regardless,
since its quotient is zero. The two-root statement concerns this differential
only, not solvability of the full coefficient system.

## Precise next discriminator

Compute the projection of the *finite same-array solution locus* `X_full`
into the zero-infinity scalar for the three-root stratum. The first useful
step is to derive the exact higher power/Jacobian equations on a correction
`(Delta A2,Delta B2)` while freezing the same lower rows, then prove either:

1. a finite polynomial family in `I` integrates a nonzero-J correction whose
   scalar projection is nonzero (onto); or
2. every such finite correction satisfies one exact scalar relation that
   kills or misses the forced class (an obstruction).

Any result must keep `kappa` nonzero, the complete finite arrays, all power
and Jacobian rows, and both endpoint membership rows on that single source.
The zero-J full-power family above is a positive control only for the larger
power-plus-membership locus; the existing rational nonzero-J mate is not a
source polynomial and cannot fill this gap.
