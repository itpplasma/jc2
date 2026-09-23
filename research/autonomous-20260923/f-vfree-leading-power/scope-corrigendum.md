# Scope correction: both displayed examples already meet full VL

23 September 2026. Coordinator correction to the overlap assessment in
`proof.md` and `review-astra/review.md`, frozen at base `fd303397` and
published in `37d7e2bf`. The two-axis leading equations and their
independent mathematical PASS are unchanged. The review's assertion that
the *general* variable-leading theorem does not cover examples (10) and
(11) is false. The narrower VL-B surface corollary does not enter because
the top normal-form coefficient vanishes at `x=0`, but the full reviewed
Theorem VL in
`research/autonomous-20260922/danielewski-all-degree-time-obstruction/variable-leading-onset.md`
does enter after literal minimal denominator clearing.

Put `t=v(v-1)=(z^2-1)/4`, so `w=t/x^2` and `1+4x^2w=z^2`.
For example (10), with every even `r>=4`, direct substitution gives

    x^6 F = H_r(x,z)
          = x^9+z^2(t^3+x^7+x^(r+2)t^2).

The denominator exponent `m=6` is minimal because the `z^2t^3` term
survives at `x=0`. The `z`-degree is `N=8`, its leading coefficient is
the nonzero constant `1/64`, and

    H_r(0,z)=z^2 t^3.

The root at `z=0` has multiplicity two, and those at `z=±1` have
multiplicity three. Thus VL's guards `m<=N`, `m>=s_beta` for every
root, and the nonzero-root multiplicity guard on the leading coefficient
all hold (the last vacuously). Theorem VL excludes even a *rational*
Poisson mate for (10).

For example (11), the minimal clearing is

    x^4 F = H(x,z)=x^7t+z^2(t^2+x^5).

Here `m=4`, `N=6`, the top `z`-coefficient is constant `1/16`, and
`H(0,z)=z^2t^2`, whose three roots all have multiplicity two. The same
VL guards hold, so this example likewise has no rational mate by the
older theorem.

Consequently the examples illustrate the new leading equations and
their independence from the branch and retained-line tests, but do not
establish a new excluded class over *full* VL. No arbitrary-output
normalization, universal deck-even exclusion, or JC2 conclusion follows.
The independent proof review remains a pass for equations (1), (1a),
(1b), and (9); its novelty/overlap paragraph is superseded by this note.
