# R30 note 36 — q=3 `[2,2,1,1]` cubic-jet `g7` fingerprint

19 September 2026. **EXACT-COMPUTATION-SCOPED; independent Luna review
required.** This is the next-contact input for the reviewed different-value
budget bridge. It is not a saturation or closure result.

Starting from the literal generic `S != 1` packet reconstruction of note 24,
solve the critical graph through its cubic jet `t=t1*s+t2*s^2+t3*s^3`.
The stationarity equations vanish through order three. Since the omitted
critical-graph error first affects the critical value at order eight, the
coefficient of order seven is exact. The Euler coefficient is

```text
g7 = -3*[s^7] Psi(s, a+t(s))
```

after the cubic-jet substitution. Direct characteristic-zero replay gives
primitive numerator fingerprints

```text
root a:     (total degree, terms, (deg_a,deg_S,deg_P,deg_T))
            (23, 993,  (6,14,16,3))
root a+1:   (23, 1289, (6,14,16,3)).
```

On note 24's generic legal locus
`b*P*(1-S+P)*(S^2-4*P)*(S-1)*L != 0`, the exact variable denominators,
before removing the odd `b` factor and encoding `b^2=T`, are supported by

```text
root a:     (S-1)^3 * P^11 * (1-S+P)^6,
root a+1:   (S-1)^3 * P^6  * (1-S+P)^11.
```

The interpolation/Hensel divisions use only the displayed legal pivots
`b`, `P`, `1-S+P`, and `S-1` (and rational constants). No absolute position
`a`, discriminant `S^2-4*P`, leakage factor `L`, or contact coefficient is
divided out; those factors remain explicit legal conditions.
This supplies an exact `g7` row for the asymmetric system forced by note 34;
the actual joint `g5/g6/g7` projection and all rank-drop strata remain OPEN.

Verification:

```text
python3 research/r30-general-polar-rules/check_q3_two-two-one-one_g7_fingerprint.py
```
