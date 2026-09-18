# R30 note 07 — `(2,0), C0=0` next Hensel contact

18 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED over
characteristic zero.** JC2 remains **OPEN**.

Companion checker: `check_four_two_c0_hensel_p7.py`.

## Working scope

**FULL-SCOPE GOAL:** prove the unrestricted two-dimensional complex Jacobian
Conjecture or construct a genuine characteristic-zero polynomial Keller
nonautomorphism.

**ESTABLISHED FACTS:** R30 note 03 gives the branch-complete `(2,0), C0=0`
chart for the literal packet-13 family. On the `rho!=0` Hensel branch it gives

```text
I_a = 7 + nu,
nu = ord_s K(s,w_*(s)),
```

where `w_*(0)=-rho` is the simple root of `H=G(s,sw)/s^3`, and the legal
leakage locus is

```text
b*rho*(rho^2-a) != 0.
```

The separate double root has `B!=0`, hence contributes `I_c=1`. A
critical-point-free source would require `nu=16`. The exceptional `rho=0`
branch was already bounded by `I_a=9` in note 03.

**FIRST OPEN STEP:** test the next nonresonant Hensel coefficient after the
four residual equations `F23=F24=F25=F26=0` of note 03, while retaining the
literal leakage divisor.

**FAILURE CRITERION:** dropping `rho=0`, replacing the packet-13 family by a
translated or generic family, or reading a finite-field computation as a
characteristic-zero result invalidates this note. The auxiliary inverse
equation is expanded before the exact characteristic-zero replay, and the
solver output is interpreted only over the algebraic closure of `Q`.

## Literal Hensel coefficient

Use the exact local packet-13 family from note 03:

```text
A=v^4(v-1)^2,
B=bv^2,
C=2b*rho*v+C2*v^2+(-2a^2-4a-2)v^3
  +(2a+4)v^4-2v^5,
D=b*rho^2-bv,
E=(-2b*rho+a*C2+a^4-a^2)
  +(-C2-2a^3-2a^2)v+(3a^2+4a+1)v^2
  +(-2a-2)v^3+v^4,
Psi=A+sB+s^2C+s^3D+s^4E,
F=Psi_v,
G=4Psi-s*Psi_s.
```

On the linear chart `v=sw`, set

```text
K=F(s,sw)/s^2,
H=G(s,sw)/s^3.
```

Then

```text
K(0,w)=2b(w+rho),
H(0,w)=b(w+rho)(3w+rho),
H_w(0,-rho)=-2b*rho.
```

Thus `w_*(s)` is a unique formal Hensel branch on `b*rho!=0`. Write

```text
K(s,w_*(s)) = sum_{n>=0} k_n*s^n.
```

The exact recursion has `k_0=k_1=0`; after primitive normalization the
numerators of `k_2,...,k_6` are the `P2,...,P6` reconstructed in note 03.
The next coefficient has

```text
den(k_7) = 512*b^6*rho^6,
P7 = primitive numerator of k_7,
```

and the literal reconstruction has the fingerprint

```text
P7: total degree 21, 200 terms,
    degrees (C2,a,b,rho) = (7,6,7,21), content 1.
```

As a cross-check against the residual-factor route, direct elimination gives

```text
Res_C2(P2,P7) = unit*b^2*rho^14*F27,
F27: total degree 40, 793 terms,
     degrees (a,b,rho) = (21,12,40), content 1.
```

The checker derives `P7` and `F27` from the displayed literal source; no
precomputed expansion is imported.

## Exact characteristic-zero saturation

Introduce `z` and impose the expanded equation

```text
-a*b*rho*z + b*rho^3*z - 1 = 0,
```

which is exactly `z*b*rho*(rho^2-a)-1=0`. The companion checker sends the six
primitive equations

```text
P2=P3=P4=P5=P6=P7=0
```

together with this auxiliary equation to `msolve` with characteristic `0`.
The exact replay returns

```text
[-1]:
```

meaning that the augmented system has no solution in the algebraic closure of
`Q`. This is a characteristic-zero saturation result for the displayed finite
system, not a finite-field inference.

Since `nu>=8` would force `P2=...=P7=0`, the legal `rho!=0` branch satisfies
`nu<=7`. Hence

```text
I_a <= 14,   I_a+I_c <= 15 < 24.
```

Therefore the legal `rho!=0` part of the `(2,0), C0=0` chart cannot meet the
opposite-infinity polar budget. The already audited `rho=0` branch has
`I_a=9` and `I_c=1`, so it also lies below budget (and if its leakage scalar
vanishes it is illegal anyway). This closes only the stated `C0=0` chart; it
does not close the other `(2,0)` charts, the other `[4,2]` allocations, or
JC2.

## Verification

Run:

```text
python3 research/r30-general-polar-rules/check_four_two_c0_hensel_p7.py
```

Expected final lines are:

```text
PASS R30 [4,2] (2,0), C0=0 next Hensel coefficient
P7 fingerprint: total degree 21, 200 terms, degrees (7,6,7,21)
F27 fingerprint: total degree 40, 793 terms, degrees (21,12,40)
Q characteristic-zero legal system: [-1]:
scope: fixed P2..P7 legal system only; fresh Luna review pending
```

The evidence is **EXACT-COMPUTATION-SCOPED**. It is a necessary-condition
exclusion for this fixed packet-13 chart, not an unrestricted JC2 proof.
