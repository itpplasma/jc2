# U1 relative-polar and delta exact replay

20 September 2026. **EXACT-COMPUTATION-SCOPED.** This packet replays the
classical local identity proposed in the uniform-bridge guidance; it is an
adapter and calibration, not a new global JC2 obstruction.

For a reduced germ `f(s,v)` with `s` not dividing `f`, finite polar
intersection, transverse order

\[
m=i_0(f,s)=\operatorname{ord}_v f(0,v),
\]

local branch count `b`, and

\[
J=i_0(f,\partial_v f),
\]

the replay checks

\[
2\delta(f)=J-m+b.
\]

The controls include `v^2+s^k`, the ramified germ
`v^4/4-s^2v`, the family `v^m/m-s^k v`, a smooth germ, a repeated polar
factor, a reducible germ, and invalid nonreduced or `s`-component cases.
For the binomial factors the checker uses the exact branch formula
`gcd(p,q)` and the standard binomial delta formula; it does not infer a
global source theorem from these germs.

The ramified control gives `J=8`, `m=4`, `b=2`, and `delta=3`, explicitly
rejecting the unsafe individual-branch shortcut `floor(J/2)=4`. The family
control gives `J=m*k` and `b=1+gcd(m-1,k)`.

The first unsupported implication is unchanged: converting this local identity
into a complete all-branch adapter for an actual RNS/Keller source, including
vertical/common components, nonreduced fibers, infinite intersections and
missing boundary charts. No global polar-capacity or JC2 claim follows.

Replay:

```text
PYTHONDONTWRITEBYTECODE=1 python3 \\
  research/r30-general-polar-rules/179-u1-relative-polar-delta-replay/check_u1_relative_polar_delta.py
```

Expected output:

```text
PASS_EXACT_U1_RELATIVE_POLAR_DELTA_WITH_SCOPE
```
