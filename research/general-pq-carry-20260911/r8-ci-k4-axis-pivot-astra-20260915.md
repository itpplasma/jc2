# R8 CI: provenance correction for the nonresonant quartic axis pivot

**AUTHOR REPLAY / DUPLICATE CHECK, unreviewed.** The inherited file
`r8-ci-half-band-sections-gpt-6-astra-pro-20260916.md`, Theorem 2, already
proves the all-degree quartic coefficient nonvanishing in the strict
upper-half band, including the source-resonant correction. Therefore the
first version of this file incorrectly labelled the nonresonant subcase as a
new result. This revision records only the independent rederivation and its
scope; it is not counted as progress toward CI_d.

Branch: `worker/r7-finite-colength-ci-astra-20260915`.
Existing checker: `check_r8_ci_k4_axis.py`.

## Replayed subcase

Put `theta^2=d/3`, `lambda=1/(4(1-2 theta))`. For

    d/2 <= r < 2d/3,

write

    A=2d-3r,  B=2r-d,

so `d=2A+3B`, `r=A+2B`. The source resonance `3r=2d-1` is exactly
`A=1`. In the nonresonant range `A>=2`, setting all free q-coordinates
except `q_r=u` to zero and setting miner `c=mu3=0`, the scalar descending
recurrence gives a pure quartic coefficient in the ACTUAL row `R_(4r)`.
Its conjugate norm reduces, after `A=2+U`, to a polynomial in `U,B` all of
whose coefficients are strictly positive. Hence

    [u^4] R_(4r) != 0

at both leading-root embeddings.

This is precisely a subcase of the stronger inherited half-band theorem,
which also treats `3r=2d-1` and the `3r=2d` boundary. The independent
checker/rederivation remains useful as a regression against that theorem,
but supplies no new theorem node.

## First gap

Unchanged: finite free high-coordinate covers do not imply origin support.
The live load-bearing step is the low-coordinate fiber-unit/norm-descent
problem for the ACTUAL remaining prefix rows. CI_d, uniform origin support,
b-rigidity, B16 and JC2 remain OPEN.