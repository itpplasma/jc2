# P1-CJ frozen author handoff

22 September 2026. Base: `30808f8615ca57143d7bc2371072a64bf546c833`.
Author packet only; no authoritative state, other author's files, index,
commit or remote ref was changed by this worker.

## Load-bearing result

Every simultaneous good CI-04d pair has literal total degrees `(99,99)`
and generic map degree sixteen. The existing primary-text import
`GGHV22-125` gives a degree floor of 108 for a noninvertible Keller pair.
Hence this fixture cannot be Keller: its Jacobian is a nonzero nonconstant
polynomial, with an actual interior critical divisor. This is a scoped
application of an imported preprint, not a new all-degree theorem. Section
1 explicitly addresses degree meaning, noninvertibility, and non-increasing
legal target normalization; it does not assert the paper's pair list without
its inherited conventions.

Review this short application separately from the optional new material:

- Section 2: exact local/global coframe equations including `div(J)`.
- Section 3: 45-dimensional bracket space with actual decomposable input,
  tail inequalities, and a legal reduction to a difference of degree <=66.
- Section 4: explicit degree-99 pair in a legal specialization; its
  degree-126 Jacobian has the interior factors `x*(xy^3-1)^6` with exact
  multiplicities. The control is independent evidence, not a premise of
  the uniform literature-based application.

## Frozen bytes

```
02-result.md
52edd979594ed404f311e0fc04d2e23608b6fb672e81cdd1f845f0827c9ebf36

check_jacobian.py
43c6786601f01a854f51203acc43bd1474b4070fcffe3d4b655a7e5328ce02f4
```

The addition-patch SHA256 is
`28e5e27e56cca9a482eaef6adbd6deab992b918108836347847f95b2d1bada79`.
It hashes the concatenation of the two `git diff --no-index /dev/null`
patches in the order above. This handoff is not part of that input digest.

## Actual execution

Executed from the repository root:

```
python3 research/unblock-round-20260920/torsion/workers-20260921/CI-04c-discriminant-induction/CI-04d-pencil-realizability/cluster-rank-astra/jacobian-astra/check_jacobian.py
```

Exit status 0; **32 PASS checks, `FAILS 0 []`**. Python 3.14.6, SymPy
1.14.0. The checker uses exact QQ arithmetic, direct independent polynomial
differentiation against the compact Jacobian formula, actual finite-point
evaluation, a 294-step rational-boundary cohomology certificate, positive
and negative polynomial maps, and deliberate center/coframe mutations.
Its displayed SHA256 agrees with the frozen code above. The cohomology
certificate digest was
`4e4dfef5eb0f938c829975e2c8ee42dcbcc00a369a2621456a5c4cb07b4d0052`.

`git diff --check` also passed. The geometric source-to-polynomial adapter
and the imported literature theorem are not established by these scalar
checks. Fresh independent review, repository gate, and Lean were not run
by this worker. No dependency or evidence status is self-promoted.

## Decision

Review and integrate the bounded imported exclusion first. Optional control
review must not hold up that short application. The next discovery task
should add an all-degree source invariant or name a source class outside
the existing degree theorem; a larger solve of this fixture's coefficient
system adds no coverage by itself.
