# R29 — Luna review of the `[3,2,1]` simple-zero first contact

19 September 2026. **PASS at the stated first-contact scope; no simple-zero or
`[3,2,1]` closure is claimed.** JC2 remains **OPEN**. No dashboard files were
edited.

## Frozen inputs

Base: `b53e7967346e7938f1ec453c9d056c93ba96bd11`.

```text
23-triple-two-one-simple-zero-first-contact.md
                                         f4606bdf05135599fe8c26912b78b7cfc78b6d60176f3098b052aedc6b26ad70
check_triple_root_3_2_1_simple_zero_first_contact.py
                                         e4e2f169bc2847ffcd012a9703c0bd2e5e5e19ec18262618f5750eef21352b46
19-triple-two-one-double-root-partial.md f448e1fa8d8aa3a0dabf7509f28ca1ac432a3e0f0cf9f7a6a6441b39b8d8af0b
check_triple_root_3_2_1_double_root_partial.py
                                         87a6b4cd22bb95e354df289a914ba527fb47fce5b79e17f2138e7a7600808f73
```

## Fresh checker evidence

```text
PASS R29 [3,2,1] simple-zero first-contact reduction
g2=(4*C0*h^3*q+m^2)/(2*h^3*q); g3=-N3/(8*h^7*q^3); g4=0
g2=g3=0 forces C0 and d0 over the legal h*q localization
g5 numerator is K5*C2+R5_0, K5=16*h^5*m*q^3*H5
H5!=0: C2 is uniquely fixed; H5=0: retain R5_0=0 as an exceptional branch
shared allocation m=b*h: H5=-4*C1*h^2*q^2-3*b^2*h+5*b^2*q+4*h^5*q^3
scope: fixed packet-13 q=3, ell=0, r=2 [3,2,1] chart through g5 only
```

Note 19's position-honest dependency checker also passes, including the
partition separation `h+q=d-a!=0` and the remaining simple-root unit
`I_d=0`.

## Audit

The literal chart retains `c,h,q` and uses

```text
A=t^2(t+h)^3(t-q),   B=m*t+b*t^2,
D=(d0-bc)-bt,        lambda=m+d0-2bc.
```

The smooth-branch denominator is `F_t(0,0)=-2h^3q`; the legal chart adds
`h+q!=0`, `m!=0`, and `lambda!=0`, but no division by `h+q` or `lambda` is
made. Exact composition gives `g1=0`, the displayed `g2,g3,g4`, and forces
the shown `C0,d0` only after legal division by powers of `h,q`.

On the forced `g2=g3=0` locus, the exact `g5` numerator is affine in `C2`:

```text
K5*C2+R5_0,       K5=16*h^5*m*q^3*H5.
```

Since `h*q*m!=0`, the `H5!=0` chart uniquely solves `C2`; on `H5=0` the
checker makes no such division and correctly retains the separate condition
`R5_0=0`. The specialization `m=b*h` is exactly `B(a)=0`, with simple order
one there (`B'(a)=-b*h`); its displayed `H5` specialization is verified.
The complementary `m!=b*h` chart is not silently specialized away.

For the low-contact ledger, `I_d=0` and the reviewed triple-root rule gives
`I_a=2` when `m!=b*h`, `I_a=3` when `m=b*h`. Thus the first-contact outcomes
have coupled totals at most `5` when `g2!=0`, `6` when `g2=0,g3!=0`, and
`7/8` when `g2=g3=0,g5!=0`, all strictly below the imported budget `24`.
The locus `g2=g3=g5=0`, including the explicit `H5=0` branch, remains open.

**VERDICT: PASS. FIRST BAD BRIDGE: none within this first-contact reduction.**
Later `H5!=0` contacts, the `H5=0` branch, other allocations/partitions,
other cells, and unrestricted JC2 remain outside scope.
