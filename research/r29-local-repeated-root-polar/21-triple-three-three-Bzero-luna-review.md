# R29 — Luna review of the `[3,3]`, `B=0` coupling

19 September 2026. **PASS at the stated partial scope.** This is not a
nonzero-`B` or full `[3,3]` closure. JC2 remains **OPEN**; no dashboard files
were edited.

## Frozen inputs

Base: `e0712a489bdf6733d3084a4d31cb834bc9b3fe07`.

```text
20-triple-three-three-Bzero-coupling.md    29dab9eb43c0cdcbd268182ad53b094d84f6cdd7df6b581e295b2ac328430c06
check_triple_root_3_3_Bzero_coupling.py   e7bf24428f967fc967b139cc295b253437799aa02a83e300d823fb6d06aac610
05-triple-root-newton-reduction.md        3ca0bed924fec7e51dc4b275162a7ce9966084a698149454cb77689b2605c6c6
06-triple-root-perfect-cube-bound.md      cb3fe1215c24fa07a5a38cb9042d6e44b0577e269f9a9e8f3ac045afe89fd9b0
07-triple-root-simple-tangent-special-strata.md
                                           cc96838a985ed09b943f37ce162dea4221e7e5f7c91a317bd21a89103d30e069
08-triple-root-generic-contact-compression.md
                                           b5da74c9b5a579cc36cbe7517f091152a7162f54527a565ef1d06d556b32d000
09-triple-root-A2-curve-exclusion.md       f8c18ec3baf30459b030ba2562dbb207899e9ef23b1a8442e69a2a537d680f81
15-triple-root-z-infinity-chart.md        b026fce9adb5056874a0c78687cab8f9a7822ddca2104755b7aed74d28394e54
```

## Fresh checker evidence

```text
PASS R29 [3,3] B=0 coupled k2 obstruction
legal simultaneous k2=0 system has Groebner consequence h^5*w^2
saturation by h*w is the unit ideal over Q
therefore at least one root has I<=8; reviewed other-root bound I<=14
coupled B=0 total bound: 22 < 24
scope: fixed packet-13 q=3, ell=0, r=2 [3,3], B=0 only
```

The reviewed local-bundle checkers also pass: the Newton reduction, perfect-
cube and special strata, corrected `A2=0` curve, generic `k7`, and
`z=infinity` checks. Their imported scope supplies `I_root<=14`, `I=4` when
the local `C0` jet is nonzero, `I=6` when there is no finite common tangent,
and `I=6+nu` on a simple common tangent. With `B=0` and `lambda!=0`, the
projective tangent at infinity is absent because the local `D0` coefficient is
`lambda`.

## Bridge audit

At either triple root, `I>8` first forces `C0=0`: `C0!=0` gives `I=4`, and
no finite common tangent gives `I=6`. A common tangent is simple here because
`B=0` makes the repeated-tangent condition `bw+3f=0` equal `3f=0`, while the
cofactor constant `f` is `-h^3` at `a` and `h^3` at `c`. Hence `I>8` is
equivalent to the common-tangent equations together with `k2=0` at both
roots (`k1=0` identically).

The exact tangent equations give

```text
C1(a)=3h^3/w^2,       lambda=-2h^3/w^3,
C1(c)=-3h^3/(rho^2*w^2),
lambda=2h^3/(rho^3*w^3),
rho^3+1=0.
```

Here `h!=0` and `w!=0`; `rho` is automatically nonzero from `rho^3+1=0`.
The checker reconstructs the global `C` polynomial at the actual positions,
solves the two `C=0` equations, verifies both local derivatives, and directly
replays the generic `k2` formula from the literal local family.

After reducing both `k2` numerators modulo `rho^3+1`, the exact Groebner system
has consequences `h^5*w^2` and `h^4*(rho+1)`. Explicit saturation by
`z*h*w-1` is the unit ideal over `Q`, so all displayed divisions are legal and
the simultaneous `k2=0` case is impossible.

Therefore at least one root has `I<=8`, while the other has the reviewed bound
`I<=14`; the total is at most

```text
8+14=22<24.
```

## Verdict and boundary

**VERDICT: PASS. FIRST BAD BRIDGE: none in the audited `B=0` coupling.** The
result closes only the fixed packet-13 `q=3, ell=0, r=2` `[3,3]` stratum with
global `B=0`. It does not address nonzero-`B` allocations, `[3,2,1]`, other
partitions or cells, `r>2`, `ell=1`, the immersed endpoint, or unrestricted
JC2.
