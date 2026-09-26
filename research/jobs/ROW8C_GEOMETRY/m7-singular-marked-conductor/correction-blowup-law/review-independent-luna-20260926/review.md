# Independent Luna review: conductor blowup law

**Disposition: PASS WITH SCOPE.** This review audited the conditional local transformation identity in the capsule. It found no invalid bridge. It does not establish an actual-source blowup example, invariance, a sign, or a global consequence.

## Frozen input

- Reviewed capsule commit: `e1dd6e20e7483fa2eca97900f1083b3fcf794690`
- Reviewed file: `research/jobs/ROW8C_GEOMETRY/m7-singular-marked-conductor/correction-blowup-law/result.md`
- SHA-256: `05ed8a0ea7118a8bfca4ee6e006231a6aeaf6275cdd604ffb9439c1bf0a2287b`
- Review performed by a fresh independent Luna agent in a detached, read-only worktree at that commit.

## Audit findings

The normalization sequence
`0 -> K_J -> A/J -> Abar/J Abar -> C/JC -> 0`
gives the stated sign
`kappa_A(J) = length(A/J) - length(Abar/J Abar)`.
For the blowup chart, factoring each generator as
`h_i o sigma = u^(a_i) h_i^s` and removing `e=min(a_0,a_1)` retains both residual powers `a_i-e` in the two-generator weak transform. Restriction to the normalization gives the branch-summed normalized length difference `e sum_b v_b(E)` over the same finite cluster. Subtracting the two stage identities yields formulas (4) and (5) with the stated plus sign and with both conductor corrections explicit.

The branch length calculation requires finite colength of the weak-transform ideal on the strict transform. In the stated strict-transform setting this follows because the original ideal is nonzero on each curve branch and only the common exceptional factor is removed. The reviewer found no other invalid bridge.

## Scope and hostile actual-source test

The cited packet does not supply an actual m=7 source blowup chart, both strict transforms, branch valuations, or the four stagewise correction lengths. The capsule therefore makes no claim of invariance, sign, uniform bound, or m=7 source transfer. A hostile test must compute those data from one actual singular marked m=7 source and verify both formulas branchwise with all conductor and exceptional terms retained. Formal cusps and synthetic controls do not count.
