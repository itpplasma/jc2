# Handoff: d=5h quintic triangle excludes the r=3h b-nonzero stratum

Source branch: `worker/r8-resj-ten-generator-fitting-support-gpt-5-6-sol-20260916`
Source commit: `6b9ba696cc304fa1fbe8cede27d4caa5507d844b`
Checker commit: `a4f00010e55375236053c0c66556b3d46759fc52`
Status: **AUTHOR PROOF**, unreviewed.

## Exact theorem

For every integer `h>=2`, put `d=5h`, `r=3h` and

    H=A_d/(q_1,...,q_(r-1)), u=q_r.

At both leading roots, with every later q and source `c=mu3` retained,

    b=0 in H[u^(-1)].

Equivalently some power `u^N b` belongs to
`I_d+(q_1,...,q_(r-1))`. Hence no `b!=0` residual point can have first
nonzero q-coordinate `q_(3h)`.

## Mechanism

The all-index quartic-response cofactor identity produces actual rows

    G_j=beta_j u^4 q_(3h+j)+tails(q_(3h+1),...,q_(3h+j-1)),
    1<=j<=h-1,

all quintic. Every beta_j is a scalar unit at both roots. The final
`j=h-1` coefficient is recomputed with the exceptional b pivot and the b
source terms; it is still a unit. Localizing only at u therefore kills all
q_(3h+1),...,q_(4h-1). The remaining available weights are 3h and >=4h
(and source c of weight5h); none can form weight `wt(b)=10h-1`, so b=0.

## Target workers

- `worker/r8-ci-regular-sequence-*`: the proof is a mixed-fiber triangular
  cascade, not an axis pivot, and may be the model for consuming k=4/5
  scalar pivots in the normalized fiber.
- ten-generator/Fitting continuation: extend from `5r=3d` to the strict
  seventh band `7r>4d, 5r<=3d`.
- B16 controller: this is a direct b-exclusion on an infinite degree family;
  it does not require full origin support.

## What it supersedes / does not supersede

It supersedes no reviewed theorem. It strengthens the previous fixed-degree
seventh-band evidence on the boundary `5r=3d`. It does NOT prove the full
seventh band, CI_d, origin support or B16.
