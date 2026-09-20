# Luna Max review 166: Y3 coordinate H_fill control

20 September 2026. Fresh Luna Max independent review of the coordinate-Kummer
source packet. The audit is deliberately source-scoped: it checks the supplied
finite cover, its source subgroup, the displayed relation vectors, and the
Smith-quotient table. It does not promote the control to an actual Keller
normalization or to a universal filling theorem.

## Verdict

**PASS WITH SCOPE.** The exact H_fill calculation is correct for the supplied
source record. No repair was required.

## Frozen inputs

The packet was reviewed from the following frozen files (controller base
`6084abe0768236de4fadecdd40377d9a4e99d3d2`):

```text
166-y3-coordinate-hfill.md
  870f440b8a1a7650ade4991cdb5ab0be48d40a62847eb420b0d28aa3efa9b246
check_y3_coordinate_hfill.py
  f3a23376ae37746ac74b67a735ffa95536b0a33e03c1714c374fc638f660bec5
y3-coordinate-hfill-receipt.json
  eb6005c186d5c394298fba9ef6fe753eff108bdf6da0beec6a36883f725af1ba
```

## Replay and reconstruction

```text
PYTHONDONTWRITEBYTECODE=1 python3 \
  research/r30-general-polar-rules/frontier-survivor-gluing-20260919/166-y3-coordinate-hfill/check_y3_coordinate_hfill.py
```

Observed status:

```text
PASS_EXACT_SOURCE_HFILL_COORDINATE_KUMMER_CONTROL
```

The source subgroup is correctly written in the H-basis (alpha,beta)=(a^3,b),
with index three in Gamma=Z^2. The boundary relation vectors are

```text
E_P=(1,0),  E_Q=(0,1),  infinity=(-1,-1).
```

Recomputing the seven subsets gives the stated Smith quotients: the empty
set gives Z^2, a single relation gives Z, and every listed pair gives the
trivial group. The two mod-three quotient controls are also correct: alpha is
killed by E_P but survives E_Q, while beta is killed by E_Q but survives E_P.
There is no ambient-basis confusion in the calculation; the source basis,
rather than a,b, is used for filling.

## Scope and first unsupported bridge

The result is a complete filling computation for the supplied non-Keller
coordinate-Kummer record. The word called "infinity" is a formal/projective
source relation, not an additional affine retained prime. The source map has
Jacobian 3x^2, so the record cannot be transferred to a Keller source.

The first unresolved implication remains

```text
actual hypothetical Keller normalization
  -> certified (Gamma,H,paths,retained/missing labels)
```

to which this Smith computation applies. No universal H_fill=1 statement,
filling contradiction, or JC2 conclusion follows.

PLAN, the proof graph, and the frozen registry were not modified by the
reviewer.
