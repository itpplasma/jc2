# Executed boundary-height / conductor-residue pivot

2026-10-04. Read base `414e32f6d020d08594e2be64618d6c9ee7148840`.
This records the user's requested replacement for the deformation/inverse-degree
favorite. It contains author calculations, not independent mathematical acceptance.
`docs/proof-graph.yaml` remains the sole acceptance registry; its terminal status
is unchanged. The diagram below states implications and missing edges, not a
second set of accepted theorem statuses.

Full arguments and the explicit control are in
`research/jobs/B0/structural-global-20261004/boundary-heights-residue/result.md`.
Run that directory's `verify.py`; `verification.json` records the actual run.

## Executed calculations

The actual boundary-generated geometric height matrix was constructed with
integral degree normalization and all vertical corrections, including infinity.
Its positivity is real, but its rank is exactly `N+n_inf-nu_P-1`. No independent
upper height budget was obtained. Removing an explicit additive N from an upper
rank bound would not by itself force N=0; the numerical strength must also be
proved. This is the stopping point of the unaugmented Shioda--Tate route.

The requested fallback was executed next. The anti-invariant conductor residue
is a dualizing-sheaf descent condition, and its full divisor is plane-curve
adjunction with the normalization-conductor correction. An explicit polynomial
plane map survives these conditions, has nodal unramified normalization and the
full hypersurface Jacobian ideal equal to the conductor, and has a collision on
every t-fibre. Its Jacobian equals one on the conductor but has a disjoint
critical divisor elsewhere. The control does NOT satisfy the full Keller
identity, nor H_T proportional to the conductor generator.

The actual P dQ action distinguishes this control from a Keller pair even
though an arbitrary exact secant primitive does not. That distinction is
computed explicitly; the already-known exact-chord law is not promoted to a
new exclusion theorem.

## Scoped proof diagram

```text
actual polynomial Keller pair
  |
  +-- generic P-fibre, boundary generators [existing producer]
  |     |
  |     +-- integral normalized divisors, corrected height [author calculation]
  |     |       |
  |     |       +-- positive semidefinite; rank = N+n_inf-nu_P-1
  |     |
  |     +-- NEW map-coupled quantitative bound [NOT PROVED]
  |             |
  |             +-- sufficiently strong comparison [NOT PROVED] --> N=0
  |
  +-- finite source-coordinate nodal normalization [existing author producer]
        |
        +-- residue + involution + full infinity divisor [duality/adjunction]
        |       |
        |       +-- proposed residue-only exclusion FAILS on explicit control
        |
        +-- actual P dQ secant action, not any exact primitive
                |
                +-- separates the displayed non-Keller control
                |
                +-- universal obstruction to nonempty gluing [NOT PROVED]

N=0 --> mu=1 --> polynomial inverse [existing conditional suffix]
```

## Execution decision

Do not replenish fresh deformation/inverse-degree jets, generic inverse-bound
reformulations, automatic symmetry producers, or residue-only variants on the
strength of this packet. This supersedes the earlier *favorite*, not the
historical evidence. No running ownership was inspected and no process was
stopped; frozen work must be preserved. No extra secant lane is created.

Keep the full height/ramification coupling and the actual-action data available
for a genuinely new inequality. Neither repeating the computed matrix nor
finding another exact residue/primitive is a new theorem-producing task.
A further producer must state an additional constraint, its full-source adapter,
and a falsifier before consuming broad worker capacity.

Fresh independent reconstruction is required before any new author lemma is
accepted in the canonical graph. Even acceptance of all identities in this
packet would leave the quantitative/exclusion edge above open. No JC2 proof,
new terminal dependency, changed success percentage, or completed global
vanishing theorem is recorded here.
