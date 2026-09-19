# Repair addendum: sharp coordinate-trace cutoff

19 September 2026. The author applied the scoped wording repair identified
in the fresh Luna review: the positive-dimensional fiber is now correctly
stated as the fiber over `(c,d)=(0,0)`, and the generic `c!=0` escape path is
explicit.

## Repaired input and replay

The repaired note hashes to:

```text
4f01ca971fa226950f6eb976938d98facf1544b66d6ce88016c5f3d547b839e3  sharp-coordinate-trace-cutoff.md
```

The checker hash is unchanged:

```text
8fcfc8fa316a620f455e3b01e5ac54fbf1a597fd3ac0764386be8e1419b16ca5  check_sharp_coordinate_trace_cutoff.py
```

Replay command and result:

```text
python3 research/r30-general-polar-rules/112-positive-trace-lane/check_sharp_coordinate_trace_cutoff.py
sharp coordinate-trace cutoff: PASS; N=2,...,8
```

The repair is mathematically correct and does not alter any calculation,
trace convention, endpoint pole, or scope boundary. The existing review's
**PASS WITH SCOPE** verdict remains valid for the repaired input. The family
remains a non-Keller sharp-cutoff control only; it supplies no Keller or JC2
conclusion.
