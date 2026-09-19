# R30 note 25 — q=3 `[2,2,1,1]` generic `g5` legal-saturation probe

19 September 2026. **EXACT-COMPUTATION-SCOPED; OPEN; independent review
pending.** The q=3 frontier and unrestricted JC2 remain **OPEN**.
Companion checker:
`check_q3_two-two-one-one_g5_generic_saturation.py`.

This bounded probe starts from note 24's literal two-double-zero packet and
tests the generic interpolation chart only. It does not treat the rank-drop
slice `S=1`, and it does not claim a closure from a failed computation.

## Exact saturated system

Use the legal `h=1` scaling and the position-honest variables

```text
S=k+l,  P=k*l,  R=1-S+P,  T=b^2,
```

with the generic interpolation condition `S != 1`. Note 24's exact packet
replay gives primitive characteristic-zero residuals

```text
Qa(a,S,P,T)=0,   Q_(a+1)(a,S,P,T)=0,
```

with fingerprints

```text
Qa       : total degree 15, 193 terms, (deg_a,deg_S,deg_P,deg_T)=(4,9,10,2),
Q_(a+1) : total degree 15, 235 terms, (deg_a,deg_S,deg_P,deg_T)=(4,9,10,2). (1)
```

The packet leakage numerator is `L(a,S,P,T)`; its fingerprint is degree 6,
17 terms, and degrees `(2,3,4,1)`. The full legal divisor used for saturation
is

```text
D=T*P*R*(S^2-4*P)*(S-1)*L.                         (2)
```

Thus the exact characteristic-zero saturation probe is the finite polynomial
system over `Q[z,T,a,S,P]`

```text
Qa=0,
Q_(a+1)=0,
z*D-1=0.                                             (3)
```

The factors in (2) retain `b != 0` through `T`, both simple-root separations
through `S^2-4P`, separation from the double roots through `P*R`, the
interpolation pivot through `S-1`, and the packet leakage condition through
`L`. The derivation divides only by the generic interpolation factors
`b,P,R,S-1`; it does not divide by `a`, `a+1`, the discriminant, or `lambda`.

## Exact computation and result

The checker regenerates the literal packet and both residuals, constructs (3),
and invokes `msolve` over characteristic zero with a 15-second bounded limit.
The exact output is

```text
OPEN: msolve timeout after 15 seconds; no saturation certificate
```

This is a computational boundary, not a unit-ideal result and not evidence of
a legal survivor. The first unresolved implication is whether the ideal (3)
is empty, positive-dimensional, or contains a legal algebraic point after
the full divisor is enforced. No generic-dimension or finite-field inference
is made.

The `S=1` rank-drop compatibility and its separate `g5` equations remain the
explicit boundary recorded in note 24; they are not silently included in this
generic probe.

## Scope and verification

This note covers only the literal q=3 `[2,2,1,1]` two-double-zero stratum on
the generic `S != 1` interpolation chart, through simultaneous `g5=0`. It does
not compute `g6`, close the generic system, treat `S=1`, or address other
partitions or unrestricted JC2.

```text
python3 research/r30-general-polar-rules/check_q3_two-two-one-one_g5_generic_saturation.py
```
