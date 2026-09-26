# Finite-image audit for the rootwise-to-global bridge

26 September 2026. Consumer `W16_INTEGRALITY`. Result: scoped no-go for a
closed-image shortcut to full-array termination. No source pair, full-array
exclusion, or parent-state promotion is claimed.

## Exact scope

Keep one unchanged strict-membership pair over `C`, with the complete finite
arrays, fixed marked source coordinate, nonzero `kappa`, all exact `R/J`
rows, and every literal membership row. The degree-`3d` second-layer theorem
already gives the right local-to-global result at its stated layer: its
finite-root congruences are combined by one CRT residue, and the correction
has degree below `deg(U2)` while the infinity cap is
`Ninf=deg(U2)+3m*-6`. In the exceptional degree-3 array, `p=2,q=3,w=3`,
`d=1`, `deg(r)=3`, the infinity modulus is a unit and second-layer gluing
has no infinity obstruction. These are established layer-two facts, not
full-array termination.

## Why finite-image closedness does not bridge the remaining rows

For fixed source data and fixed support bounds, the coefficients of complete
`A,B,G` arrays form a finite-dimensional affine space. The coefficient
identities and literal membership constraints define a closed algebraic
subset of that space. This observation is useful for writing the exact
finite-array problem; it does not turn local solvability into global
solvability. Projection of such a closed set along coefficient variables is
not generally closed. A closed-image theorem would require identifying the
relevant projection and proving it finite or proper (or supplying another
closed-image hypothesis). No such property is established for the full
`R/J/H` coefficient system here. Bounded degree makes the coefficient space
finite-dimensional; it does not make the projection finite or proper.

Pointwise roots also do not encode one bounded-degree polynomial choice.
For example, separate local conditions `x(0)=0` and `x(1)=1` each have a
constant local solution, while no single degree-zero polynomial satisfies
both. Allowing degree one makes the CRT interpolation possible. This is only
a logical counterexample to the inference from separate local solvability; it
is not data from, or a counterexample to, the JC2 source system. The existing
second-layer theorem avoids this gap by proving the exact shared congruence
compatibility and the necessary degree inequality. That proof cannot be
reused for later nonlinear rows without a new argument.

In the residual `d=1,p=2,q=3,deg(r)=3` stratum, the remaining test is the
same-array polynomial system `R0--R6`, `K1--K2`, all seven literal `P,Q`
membership conditions, and the scalar endpoint identity from
`full-array-cut.md`. In particular, `B3` occurs both in the endpoint and in
`R3--R6`; treating a pointwise choice of the scalar `T` as independent of
`B3`, or choosing roots separately for each coefficient, changes the
problem. The checked second-layer finite-root and infinity controls do not
verify this full system.

## Status and next falsifier

No legitimate uniform finite-image argument has been found. This blocks the
proposed closed-image shortcut, while leaving the exact residual system
undecided. To make that shortcut valid, first specify the morphism from the
full bounded coefficient variety, prove it finite/proper over the retained
source data, and show its fibers encode one common polynomial array. The
immediate mathematical falsifier remains the exact residual test: either
exhibit one common polynomial completion satisfying every listed `R/J/H`
row and endpoint with `kappa != 0`, or prove the corresponding fixed-data
fiber empty. Separate local roots or a finite-prefix survivor do neither.

The existing capsule verifier was run to completion and passed. It verifies
the second-layer primitive, chart covariance, CRT/cap controls, shared-root
incompatibility and the infinity-only falsifier; it explicitly does not
verify later power rows, termination, or endpoints. No new verifier was
added because this result rules out an inference rather than asserting a new
coefficient identity.
