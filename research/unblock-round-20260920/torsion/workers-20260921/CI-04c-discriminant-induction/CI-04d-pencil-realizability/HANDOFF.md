# CI-04d author handoff

22 September 2026. Author/discovery only. The requested reduction is frozen;
the polynomial-pencil realizability question remains open.

## Result and scope

Both CI-04c classes pull back to degree-99 plane classes with 37 positive
base multiplicities each. Their common multiplicities are

```text
v2,v3,v4,v5,v6,v7,v8,v9,v10,v11,v12,v13,v14:
72,24,24,24,8,8,8,27,27,27,18,9,9;
a0,...,a7: all 1.
```

Add sixteen multiplicity-one P-tail points for `F_P`, or sixteen Q-tail
points for `F_Q`. All other multiplicities vanish. Thus
`sum beta=309`, `sum beta^2=9801`, square zero, canonical degree 12, and
mixed intersection 16.

The common pre-tail divisor `T0` is effective and nef, with `T0^2=16`,
`K.T0=-4`, and `h^0(T0)>=11`. Each desired pencil imposes sixteen further
simple infinitely near conditions. Its virtual dimension is -5, but its
boundary section always exists; this forces speciality and is not an
obstruction.

The essential union is a predecessor-closed 53-point cluster: 47 smooth
point choices and six prescribed nodes. The remaining 88 blowups are
pullbacks for both classes and do not change either section space. The
ledger does not specify the 47 relevant smooth points. The note gives
their exact parent components and noncollision conditions, without
misidentifying that number as the dimension of a moduli quotient.

The first missing implication is the survival of sections avoiding every
polar component at those actual marked points. Once such sections exist
for both classes, their two pencils give a degree-16 polynomial map;
constant nonzero Jacobian is a further polynomial condition. No such
sections, pair, or obstruction are asserted here.

## Frozen review input

Base commit:

```text
3f060a81a4eadb91e20a4116449de1c3ff110eb4
```

Review additions in this order:

```text
02-result.md
check_class_reconstruction.py
```

Their concatenated `git diff --no-index --binary -- /dev/null PATH`
outputs, with `PATH` relative to the repository root, contain 22,104 bytes
and have SHA256:

```text
c7506a8e986335cd793c469575f65371a104f967536c353b8587fd19b6f17437
```

Individual SHA256 values:

```text
e0e19df9cbcf5f7b2a661dde9ecf5ff7bc9146d301f19a23524eab13cea650d5  02-result.md
f1db26218b3ece65c00408004d763989ced6458641f41a1d37584dfc33abb238  check_class_reconstruction.py
```

This handoff is excluded from the digest. Transitive input pins appear in
the note, and the checker refuses a changed CI-04c review-oracle input.

## Executed validation

Executed from the repository root:

```text
python3 research/unblock-round-20260920/torsion/workers-20260921/CI-04c-discriminant-induction/CI-04d-pencil-realizability/check_class_reconstruction.py
```

Python 3.14.6, standard library only, integer arithmetic. The initial full
run exited zero. The final bytes, after disabling imported bytecode
writes, were replayed and printed `FAILS 0 []` with the script hash above.
Checks covered the two pullbacks, both independent class expansions, all
multiplicities, intersection/canonical numbers, the T boundary rows and
sixteen-point reductions, essential-point counts, and a line-pencil
control. A wrong marked centre, wrong restored exceptional coefficient,
omitted tail condition, and node treated as a smooth point are rejected.

`git diff --check` exited zero for the worktree's tracked diff. The new
files are frozen by the addition patch above; no repository gate or Lean
run was performed. This arithmetic validation is not a fresh independent
mathematical review. No authoritative file, existing author packet,
commit, or remote ref was changed by this worker.

## Next decision

Review the reduction and the `h^0(T0)>=11` argument. Then either supply a
marked essential cluster with exact charts for a bounded realizability
test, or formulate a theorem over the parameter space of those clusters.
Do not infer nonexistence from virtual dimension, or infer the Keller
condition from the boundary ramification class.
