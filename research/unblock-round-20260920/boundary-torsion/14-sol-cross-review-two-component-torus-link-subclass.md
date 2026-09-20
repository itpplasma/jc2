# Sol cross-review: two-component torus-link subclass

20 September 2026. **PASS WITH SCOPE REPAIR.**

The calculations for
`D_k:(v-u^k)(v+u^k)=0` pass: the local braid is `sigma^(2k)`,

    G_k=<a,b | (ab)^k=(ba)^k>,
    z=(ab)^k=(ba)^k,
    lambda_a=z*a^(-k), lambda_b=z*b^(-k), s=z^(-1).

For `k=3`, `a=(12)`, `b=(23)` is transitive, each component meridian has a
fixed sheet, and the unfilled cycles are `{1,2}` and `{2,3}`. An independent
cellular replay gives

    dim_Q H_1(H/N_fix;Q)=2,

so retained meridian lifts cannot normally generate the cover subgroup.

The exact scope is only the displayed `k=3`, degree-three marked action. It
does not exclude arbitrary `k`, arbitrary degree, or an arbitrary
two-component common-slope divisor; a complete-divisor/source-peripheral
adapter is still required for any polynomial-source conclusion.
