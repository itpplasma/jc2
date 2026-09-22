# Independent audit of actual polar sections

22 September 2026. Fresh independent Astra Low review.

VERDICT: PASS.

REVIEWED SCOPE: The stated conditional theorem for an original plane Keller
map in the noninvertible equality case `R_U=mu`: two global polar sections,
smooth normalization near them, constant pole orders, generic Laurent
representation over `C(u)`, and a degree-`mu` critical divisor wholly omitted
from the retained generic source.

## Frozen inputs

- Base: `9f978f7a148acc15d3d644db056768df38f4ac76`.
- Candidate `../proof.md`, SHA256:
  `fe535bb6f1f41070a07826738f65cda8a76a47e4cf0c508297fb73c24a30d837`.
- `/tmp/two-polar-source-sections.patch`, SHA256:
  `011a96b57c1a3c0719c48db96fd0299e8f75d49829587eb9002ee4db09790629`.
- Directional proof SHA256:
  `aaf2125c0c8267ffc55cb64e2244a8b95f6cb206803ef0bdef97e4118aba3dac`.
- Its unchanged scoped review SHA256:
  `3125995e4b2cc4965981daf18f093f9d926a767ab7751b61c6023d7c39953d70`.

All digests were recomputed. The dependency and scoped review were read;
the existing review of their primary-source inputs is reused, not claimed
as a new literature audit. The carrier contract and C3 control were read.

FIRST BAD BRIDGE: none.

EVIDENCE: The complete nonproper support is finite over the U-line. Over a
relatively compact small disk its V-values are bounded. Thus the exterior
product sees all `mu` sheets of the actual source, and coincides with the
normalizer there. This is substantially stronger than generic polar count.

Every connected finite unramified cover of that disk times a punctured
disk corresponds to `eZ` inside `Z`, hence is the standard cyclic cover
`(u,z)->(u,z^e)`. The covering isomorphism is holomorphic. Filling its
puncture gives a finite normal analytic space. Uniqueness of normalization
identifies it with the analytic restriction of Z. This also prevents any
hidden component or special-fibre collision: a finite normal extension
cannot acquire an additional component supported only over the boundary,
and the standard filled components are disjoint. Hence reduced D is smooth
and finite étale over the entire U-line. The reviewed polar count gives
degree two. Simple connectedness splits it, and the finite degree-one
normal-base argument makes both sections algebraic isomorphisms.

The generic fibre is the normal projective curve with function field L
over `C(u)`. Characteristic zero and reviewed geometric integrality make
it a smooth geometrically integral genus-zero curve. A section supplies a
rational point; Riemann–Roch yields the stated coordinate. Pole orders
`m,n` sum to `mu`. For `t=0,infinity`, `dv` has respective orders
`-m-1,-n-1`; its total divisor degree is `-2`, giving exactly `mu` zeros
with multiplicity. The Keller coframe makes `dv` nowhere zero relatively
on `X_K`. No equality between polar count and total puncture count is used.

The controls were checked directly. For `u=x+x²y`, `du` has no zero;
at `u=0`, the line gives one pole of `x+y`, while the hyperbola gives two.
For the nonplane model, the quadratic relation has discriminant `v²-4`,
and the ramification points are exactly `t=±1`, both simple; deleting them
makes the retained map étale while preserving both polar sections.

REPLACEMENT ARGUMENT: none needed.

CONDITIONAL SUFFIX THAT SURVIVES: the entire stated conditional theorem.

UNNECESSARY DEPENDENCIES: No new classification or computation is needed.

NON-CLAIMS: No exclusion of equality, global Laurent coordinate, polynomial
Laurent coefficients, or unrestricted JC2 result. The C3 control has
surface fibres and is not excluded.

REOPENING CONDITION: A changed dependency or loss of complete-support
finiteness. Excluding equality still needs new original-plane information.
