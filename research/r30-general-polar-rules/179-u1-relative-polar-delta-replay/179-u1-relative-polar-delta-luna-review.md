# Independent Luna Max review: U1 relative-polar/delta replay

20 September 2026. **PASS WITH SCOPE.** Independent Luna Max review of the
packet at frozen base `f9d3760fa9b125fba7dd11d6f2b9a90b402b54ef`.

## Replay

The command

```text
PYTHONDONTWRITEBYTECODE=1 python3 research/r30-general-polar-rules/179-u1-relative-polar-delta-replay/check_u1_relative_polar_delta.py
```

returns:

```text
PASS_EXACT_U1_RELATIVE_POLAR_DELTA_WITH_SCOPE
```

## Findings

The identity (2\delta=J-m+b) and all recorded controls are consistent:
the binomial family, the ramified case
\((J,m,b,\delta)=(8,4,2,3)\), all 30 family cases, and the
smooth, repeated-polar, and reducible controls. The invalid nonreduced and
`s`-component strata are rejected as specified. The receipt agrees with the
replay and frozen file hashes.

Hashes:

```text
base:    f9d3760fa9b125fba7dd11d6f2b9a90b402b54ef
note:    16723609806bfafa82f3c1bad4e5923831db348da5d0c5a934ff3f0885deae3b
checker: 6a91ffd630fce9d3da1fd0a0074403f3fffde5f4c9ca26b9b28e2cf0093f5cb5
receipt: b6eefbe0d7991d512653e07d360fa37a404e25b792e5f767759a65c855badc1b
```

## Scope boundary

The first unsupported bridge remains:

```text
local relative-polar identity -> complete actual-source branch adapter
including vertical, nonreduced, infinite and missing-boundary strata
```

No global polar-capacity or JC2 conclusion is supported. The packet is safe
for `INDEPENDENT-PASS-WITH-SCOPE` promotion.
