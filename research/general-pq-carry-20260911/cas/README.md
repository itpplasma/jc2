# Stratum-preserving CAS campaign

This directory contains discovery/replay tools, not mathematical certification.
All Python entry points are run with `uv`; modular ideals are delegated to
Singular. Zero coefficients are retained. A nonzero assumption is represented
only by an explicit inverse equation such as `d0*dinv-1`, and every omitted
complementary branch must be run separately.

The default reconnaissance prime is `1013` (`2 mod 3`), so cubing is bijective
and the required coefficient `gamma^3=36` exists uniquely.

`beta5_local_jet_ideal.py` builds square rows through the first remainder
contact and bracket rows through scalar order for beta5 balances `rho=4,5,6`
in the finite local ring at a `T`-root disjoint from `D`. (For `rho=6` the
square contact is later than the scalar row.) It stores one extra `u`
coefficient before differentiating and then reduces equations modulo
`u^precision`.

Examples:

    uv run --with sympy python \
      research/general-pq-carry-20260911/cas/beta5_local_jet_ideal.py \
      --rho 6 --precision 1 --run

    uv run --with sympy python \
      research/general-pq-carry-20260911/cas/beta5_local_jet_ideal.py \
      --rho 4 --precision 2 --emit > /tmp/a12-k2.sing

The current branch is deliberately explicit: `T=u^M`, `D(0)!=0`. Shared-root
branches require a separate generator invocation/schema; they are never
discarded by saturation. Precision one is reconnaissance only because local
derivative variables remain free. A proof candidate must survive increasing
precision and exact characteristic-zero reconstruction.

The corrected `rho=6`, precision-one ideal has 53 variables and 9 equations;
the bounded `slimgb` smoke run timed out at 20 seconds. This is a complexity
diagnostic, not evidence of emptiness. Use `--run` for loading/counting and
add `--groebner` only for bounded reconnaissance.
