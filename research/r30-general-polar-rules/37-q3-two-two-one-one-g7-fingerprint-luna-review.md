# R30 note 37 — Luna review of the cubic-jet `g7` fingerprint

19 September 2026. Independent bounded review of note 36.

## Frozen inputs

- base commit: `3064df5860d60e9d5b9f3992698288dd199269e6`
- note 36 after scoped divisor-language repair:
  `9226d91d001d1b6bbe0edffd010329c08dcf2ea8e80e77386a783727ace168bd`
- checker: `37b4cb6668b7f96e0e4861e3051187c6278da9b9986a7aac4c99550baa31ec28`
- directly imported note24 checker:
  `916dd2e203517365a7ff9c35cfa1dbcbf4bf4ab834a38c47fa80c3ac56464c56`

## Verdict

**PASS after a scoped wording repair.** The original sentence saying that no
separation factor was divided out was inconsistent with the displayed
`P`/`1-S+P` denominators and the `S-1` interpolation pivot. It was replaced by
the precise legal-divisor statement; the checker code was unchanged.

Replay of
`check_q3_two-two-one-one_g7_fingerprint.py` passes. It reports

```text
root 0 cubic-jet stationarity: PASS
root 0 g7 fingerprint: (23, 993, (6, 14, 16, 3))
root 1 cubic-jet stationarity: PASS
root 1 g7 fingerprint: (23, 1289, (6, 14, 16, 3))
PASS R30 q3 [2,2,1,1] cubic-jet g7 fingerprints
```

## Audit

The critical graph has a unit quadratic Hensel pivot at each repeated root.
With `t=t1*s+t2*s^2+t3*s^3`, the checker verifies the stationarity residual
through orders one, two, and three. Hence the omitted true-graph correction is
`O(s^4)`. Since the approximate graph has derivative residual `O(s^4)` and
the true graph is stationary, the critical-value error starts at order eight
(the linear and quadratic Taylor contributions are both `O(s^8)`). The
coefficient through order seven is therefore exact.

For `G=4*Psi-s*Psi_s`, the order-seven Euler multiplier is `4-7=-3`, exactly
as implemented. The replay constructs the literal packet inherited from
note24, not a translated local normal form, and verifies the two stationarity
relations and both root fingerprints.

The exact generic legal locus is

```text
b*P*(1-S+P)*(S^2-4*P)*(S-1)*L != 0.
```

The interpolation/Hensel divisions use only `b`, `P`, `1-S+P`, `S-1`, and
rational constants. The discriminant `S^2-4*P`, leakage factor `L`, absolute
position `a`, and contact coefficients are retained as conditions and are not
inverted. The checker verifies the full denominator supports
`(S-1)^3*P^11*(1-S+P)^6` and
`(S-1)^3*P^6*(1-S+P)^11` up to rational units, as well as the primitive
fingerprints.

## Exact scope

This is an exact characteristic-zero cubic-jet/fingerprint checkpoint on the
generic `S != 1` packet. It supplies a raw `g7` row only. It does not impose
the joint `g5/g6/g7` system, saturate it, classify rank-drop or degree-drop
strata, or claim asymmetric closure or unrestricted JC2.
