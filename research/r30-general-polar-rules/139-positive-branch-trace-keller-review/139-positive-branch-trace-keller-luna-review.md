# Luna Max review 139: smooth-divisor trace obstruction

Review type: independent robustness review. Frozen base: `70e6951f`.
Reviewed note SHA-256:
`8024cfbaab3dc04f1d0aeea477fcfe233c0eaca5280d5e3283f49715d6401a16`.

## Verdict

**REFUTED WITH SCOPE — local smooth-divisor route retired.** The
constant-Jacobian traced exact-form identity cannot, by itself, turn a pure
coordinate-trace pole at a smooth missing divisor into a contradiction.
Keller-specific trace regularity, source-uniform missing-branch exclusion,
and JC2 remain open.

## Checked obstruction

At a smooth target divisor with completed local ring

```text
R = C[[u,v]][1/u],
```

every Laurent top form is locally exact. If `H_v = tau*J`, with `J` a unit,
then

```text
tau*J du wedge dv = d(-H du).
```

In particular, `d((r*v/u) du) = -r/u du wedge dv`. Thus the traced
top-form identity cannot exclude a pure endpoint pole. The ordinary-node
projector only kills mixed-negative coefficients in the two-axis ring and
does not transfer to this one-axis localization.

The exact quasi-finite control

```text
F_m=(x, x*y^m+y),  m>=2,
Tr(y^(m-1))=-(m-1)/u,
J(F_m)=1+m*x*y^(m-1)
```

has a retained sheet, lower-trace cancellation, and the pure pole above, but
is explicitly non-Keller. It is therefore a stress test, not a counterexample.
The degree-one triangular Keller replay checks signs and inverse conventions
only.

## Exact replays

```text
python3 research/r30-general-polar-rules/frontier-native-fiber-trace-20260919/check_fiber_trace.py
python3 research/r30-general-polar-rules/112-positive-trace-lane/check_sharp_coordinate_trace_cutoff.py
```

The first returns `PASS_EXACT_CONTROLS_NOT_UNIVERSAL_REVIEW` for the recorded
`F_m`/Newton controls; the second returns `PASS; N=2,...,8`. Checker hashes:

```text
f8c4da08a622c66cb9fc7f8f85b3c81a1198841c59ed660ffa0294aa978cc996
8fcfc8fa316a620f455e3b01e5ac54fbf1a597fd3ac0764386be8e1419b16ca5
```

The first unsupported implication is exactly the Keller-specific assertion
that every lower coordinate trace is regular at every smooth missing target
divisor. A repair must use source multiplication or global compactification
data beyond local one-axis exactness.
