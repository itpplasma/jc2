# R29 — Luna review of the `[3,3]` nonzero-`B` ledger

19 September 2026. **PASS at the stated partial scope.** This is not the
`B=0` or full `[3,3]` closure. JC2 remains **OPEN**; no dashboard files were
edited.

## Frozen inputs

Base: `e0712a489bdf6733d3084a4d31cb834bc9b3fe07`.

```text
21-triple-three-three-nonzero-B-accounting.md
                                         f2667c0e5ebaba69f1bcc84de25a95ee744af4f52028cf97003cf31b6c5ba754
check_triple_root_3_3_nonzero_B_accounting.py
                                         306ae7f24e52faf1e2fa9542acad3e606c401787575ddbe13e047c901e9dfdb6
20-triple-three-three-Bzero-coupling.md  29dab9eb43c0cdcbd268182ad53b094d84f6cdd7df6b581e295b2ac328430c06
check_triple_root_3_3_Bzero_coupling.py  e7bf24428f967fc967b139cc295b253437799aa02a83e300d823fb6d06aac610
05-triple-root-newton-reduction.md       3ca0bed924fec7e51dc4b275162a7ce9966084a698149454cb77689b2605c6c6
06-triple-root-perfect-cube-bound.md     cb3fe1215c24fa07a5a38cb9042d6e44b0577e269f9a9e8f3ac045afe89fd9b0
07-triple-root-simple-tangent-special-strata.md
                                         cc96838a985ed09b943f37ce162dea4221e7e5f7c91a317bd21a89103d30e069
```

## Fresh evidence

The candidate checker passes:

```text
PASS R29 [3,3] nonzero-B allocation ledger
allocations: [((0, 0), 4), ((0, 1), 5), ((0, 2), 16), ((1, 0), 5), ((1, 1), 6), ((2, 0), 16)]
all nonzero-B totals are <24; B=0 remains the coupled note-20 stratum
scope: fixed packet-13 q=3, ell=0, r=2 [3,3], B!=0 only
```

The R27 smallest-q3 budget checker also passes. The reviewed triple-root local
bundle supplies `ord(B)=0 => I=2`, `ord(B)=1 => I=3`, and `ord(B)=2 =>
I<=14` under the global legal leakage condition.

## Independent audit

With actual roots `c=a+h`, `h!=0`, the checker verifies the position-honest
cofactor expansions

```text
A0(a+v)=v^3(v-h)^3,   f_a=-h^3,
A0(c+v)=v^3(v+h)^3,   f_c=+h^3.
```

Thus both local residual constants are units on the distinct-root chart, and
the imported local order map applies at both roots. A nonzero polynomial of
degree at most two has total vanishing order at most two at the two distinct
roots, so the six and only six allocation pairs are

```text
(0,0), (1,0), (0,1), (1,1), (2,0), (0,2).
```

Their exact bounds are respectively

```text
4, 5, 5, 6, 16, 16,
```

all strictly below the imported opposite-face requirement `24`. The order-two
cases use the reviewed complete local bound `I<=14`; the other root has
`B!=0` and contributes exactly `2`. The separate `B=0` coupling is not inferred
from this table and remains the audited note-20 stratum.

**VERDICT: PASS. FIRST BAD BRIDGE: none in the nonzero-`B` ledger.** Scope is
only fixed packet-13 `q=3, ell=0, r=2`, opposite-face `[3,3]`, `B!=0`.
Nonzero-`B` claims here do not promote to full `[3,3]`, other partitions or
source cells, `r>2`, `ell=1`, the immersed endpoint, or unrestricted JC2.
