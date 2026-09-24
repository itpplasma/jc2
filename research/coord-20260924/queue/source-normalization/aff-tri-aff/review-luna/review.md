# Independent Luna review: affine–triangular–affine word at D0

**VERDICT: PASS.** No bad bridge; no repair needed.

## Frozen input

I independently checked `result.md` against the candidate digest in the
adjacent `freeze.json`. Every listed input and control hash matches.

## Reconstruction

The `A_1` cases give `v(x_1)>=-2`, while `v(y_1)=-2`; the determinant
condition supplies `B_1!=0` when `A_1=0`. Thus `p(y_1)` has a unique
leading term of value `-2d`, including when `d=2`: possible cancellation
among terms of value `-2` cannot affect its degree-two term of value `-4`.
Arbitrary translations have strictly higher valuation.

At the last affine factor, `A_2!=0` gives `v(X)=-2d`; `A_2=0` forces
`B_2!=0` and gives `v(X)=-2`. In both cases `v(Y)=-2d`, so `v(XY)<0`.
The nonzero `C_i` and `deg(p)>=2` also establish reducedness in
`Aff *_S E`.

## Scope and controls

The exact surviving claim excludes reduced `A-E-A` words under the stated
hypotheses from preserving the ordered D0 mark. Together with the reviewed
`E-A-E` result, it excludes both reduced length-three patterns with
nonlinear triangular syllables and affine syllables outside `S`. The
affine-only and nonlinear-shear controls do not independently settle this
word.

No longer-word, full-stabilizer, source-normalization, or JC2 conclusion
follows.

## Review route

Fresh independent `gpt-6-luna` review, reasoning effort `max`, spawned
directly through the agent interface; no model wrapper or further agents.
