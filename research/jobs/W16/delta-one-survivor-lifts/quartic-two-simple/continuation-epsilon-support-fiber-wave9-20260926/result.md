# Nonzero-epsilon fiber power-support check

26 September 2026. **Precise computational block; no exclusion.** This tests
one exact fiber of the corrected `d=4,h=2,k=5`, `epsilon=1` sample, while
leaving the second-layer coefficient free. It preserves the source coordinate
and uses the same normalized `A0,B0` and exact `G0,G1` data as the frozen
sample.

At `x=2`, the first layers give `A1/A0=97/48` and `B1/B0=485/96`.
Write `c=C2(2)/A0(2)`; the corrected `R2` gives
`A2/A0=7/4+c` and `B2/B0=95/8+(5/2)c`. The exact test imposes the remaining
same-fiber power rows `R21` through `R27`: `R21..R25=0`, and `R26,R27`
equal the fixed `G0/B0^2,G1/B0^2`. It leaves the six higher `A3..A8` fiber
values free and allows the full variable `c`.

The exact rational ideal was sent to Singular for a Gröbner basis. The
computation exceeded the 115-second subprocess limit before producing a basis.
Therefore this test neither excludes the sample nor constructs a compatible
fiber. It does not yet impose the `z^28` row `G2`, its coupling to `J2` and
`H^W_12`, or global endpoint/membership conditions. The previously frozen
38-rank calculation still establishes only consistency of the linear `J2` and
`H^W_12` prefix, with 20 free dimensions; it does not imply same-array power
support.

**Next falsifier:** reduce the fiber ideal using the exact `J2/H^W_12` affine
relations (or derive a lower-degree eliminant), then impose `R28` from the same
finite `A,B` arrays and actual coefficient endpoints. No profile-wide result,
source admission, or W16 conclusion follows.
