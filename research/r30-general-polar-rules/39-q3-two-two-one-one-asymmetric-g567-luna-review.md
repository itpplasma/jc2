# R30 note 39 — Luna review of the asymmetric `g5/g6/g7` filter

19 September 2026. Independent Luna Max review of note 38.

## Frozen inputs

- base commit: `c6e6c6c6`
- note 38: `e37eaa7b1a13a83fd1f91e6f0f40ace8331b9104ef6e05f6d3ca4e7306acb3ef`
- checker: `9cff33c7ad943dfce0a90a8f58aa99d31385c02df43ac00d527d3c878b7395ec`

## Verdict

**PASS; no scoped repair required.** The checker replays all note-24
fingerprints, cubic-jet stationarity, and both characteristic-zero `msolve`
systems, each returning `[-1]`.

The reconstruction is position-honest:

```text
A0=t^2*(t-1)^2*(t^2-S*t+P),   B0=b*t*(t-1),
```

with the literal packet `C,D,E` bands reconstructed globally. The cubic jet
solves stationarity through order three; omitted graph terms affect the
critical value only from order eight, so the Euler multipliers `-1,-2,-3`
give exact `g5,g6,g7` numerators. Denominator inspection finds only powers of
`S-1`, `P`, and `R=1-S+P`; no division by `a`, `a+1`, the simple-root
discriminant, the residual scalar, or a contact coefficient is made.

The saturation divisor

```text
T*P*(1-S+P)*(S^2-4*P)*(S-1)*L
```

retains the full legal generic locus. The two root-exchanged systems cover
which marked branch supplies the budget-forced `g7` equation. Within the
fixed generic `S != 1`, four-distinct-root, nonzero-residual chart, the
asymmetric necessary system has no legal solution.

## Scope

This is an independently reviewed exact-computation exclusion only for the
fixed packet-13 q=3, `ell=0`, `r=2`, `[2,2,1,1]` generic `S != 1` chart under
the `K0 != K1` budget necessity. The `K0=K1` stratum, other partitions and
passports, and unrestricted JC2 remain open.
