# JC2 — R26 audited degree-125 frontier

18 September 2026. **OPEN.** Work directly on `main`. No polynomial inverse and no genuine characteristic-zero plane Keller counterexample has been obtained.

## Evidence contract

Terminal success means a polynomial inverse with all four identities, or an explicit polynomial Keller nonautomorphism with an independently checkable noninvertibility certificate. Keep `PROVED HERE`, `QUOTED-CHECKED`, `EXTERNAL-EXACT-INDEPENDENTLY-AUDITED`, `AUTHOR-PROOF`, `CONDITIONAL`, and `OPEN` distinct. Fixed-degree exclusions are not unrestricted JC2.

Primary graph: `docs/proof-graph-r26.yaml`.

## Conditional degree reset

The published GGHV complete-chain/census work leaves `(72,108)` (up to reversal) as the only degree pair below maximum degree `125`; Proposition 4.3 reduces its surviving row to two Laurent/Newton systems. A 2026 exact-certificate artifact excludes both transcribed systems, with an independent public replay/adjudication.

```text
GGHV reduction / Prop. 4.3             QUOTED-CHECKED external input
both transcribed systems impossible    EXTERNAL-EXACT-INDEPENDENTLY-AUDITED
(72,108) impossible                    CONDITIONAL on GGHV exhaustiveness
```

Conditional on those interfaces, the first fixed-degree frontier is `(75,125)` Family F2, ratio `(3,5)`. GGHV Theorem 2.20 item (8), applied to the F2 step, gives `m_lambda=6,k0=3`; since the first P-edge is `[x r(xy^5)]^3`, the selected nonzero root of the quartic `r` has multiplicity exactly two.

## Literal F2 system

Use

```text
w=x y^5,
t=y,
x=w t^-5,
p=t^15 P,
q=t^25 Q.
```

Then

```text
E_k=sum_{i+j=k}[(i-15)p_i q_j'+(25-j)p_i' q_j],
E_k=0 for k<36,
E_36=-kappa.
```

The first-edge factor is

```text
R0=x r(w),  deg r=4, r(0)!=0,
p0=lambda_P (w r)^3,
q0=lambda_Q (w r)^5.
```

The corrected K1--K7/K6 chain gives

```text
- tuned double-root channel impossible at Q18;
- deep double-root channel impossible at Q19;
- every double root robust;
- P14=r^2 h, deg h<=3;
- P13=r s,   deg s<=7;
- root partition only [2,2] or [2,1,1].
```

Define

```text
U=3 lambda_P s-h^2,
V=27 lambda_P^2 P12-h^3,
W=V-3hU,
sigma=rad(r).
```

The robust residues are

```text
F6=W^2-3U^3,
F7=hF6+3U^2W,
```

so `sigma|U,W`.

## Strongest global Q17/Q16 collapse

The contact-free-only notes remain valid controls/subcases, but the stronger global packet is

```text
research/r26-degree125-frontier/05-f2-q17-q16-hermite-collapse.md
research/r26-degree125-frontier/check_f2_q17_q16_hermite.py
```

and should be consumed first.

Write

```text
r=d^2 tau,
sigma=d tau,
```

where `d` is the squarefree double-root divisor and `tau` the simple-root divisor.

### Q16 kills the W-simple h-contact escape

At an h-contact double root, if `ord W=1`, the raw depth-nine Q16 leading polynomial has the unique order-three term `W^3`; every other term begins at order at least four, while Q16 polynomiality requires order at least eight. Hence globally

```text
r|W,
r|hU,
r|U^2.
```

Introduce polynomial quotients

```text
A=U^2/r,
Y=hU/r,
Z=W/r,
```

with exact syzygy

```text
hA=UY.
```

This supersedes the older five `gcd(d,h)` classes as the primary organization.

### Q17 becomes one quadratic over C[w]/(r)

Put

```text
X=81 lambda_P^3 P11.
```

The exact Q17 residue is

```text
Q8(X)=X^2-(3A+2hZ)X+L8=0 mod r,
```

where

```text
L8=3A^2-3hYA+6hAZ-UZ^2+h^2Z^2.
```

Its discriminant is

```text
Delta=-3A^2+12UY^2-12UYZ+4UZ^2.
```

In the abstract Artin quotient `C[w]/(r)`, the quadratic is locally soluble: at simple roots and double roots with `ord U>=2`, `Delta=0`; at U-simple double roots `Delta` is a unit. This is compatibility, not a native-support theorem for `P11`.

### First Q16 Hermite residue and U-simple divisor

The first Q16 residue after the quotient substitutions is

```text
H16=
 9A^2h-4AUZ-6AXh+2UXZ
 +X^2h-2XZh^2+Z^2h^3.
```

It is automatic on the discriminant-zero residue fields. At a double root where `ord U=1`, put `t=X/A`; Q17 gives

```text
t^2-3t+3=0,
```

and Q16 forces

```text
3Y=2Z.
```

Define the squarefree U-simple double-root divisor

```text
a=d/gcd(d,u),
U=sigma u.
```

Then

```text
a|h,
a|(3Y-2Z).
```

The intrinsic finite classes are now

```text
S22 : deg a=0,1,2,
S211: deg a=0,1.
```

When `a=1`, `U` has full order at all double roots and therefore

```text
r|U,V,W.
```

### Final Q16 P10 pivot

Center the Q17 quadratic with

```text
C=X-hZ-(3/2)A.
```

There is an exact identity

```text
4C^2-Delta=4Q8(X).
```

The coefficient of `P10` in the final Q16 Hermite layer is, up to a nonzero unit, `C`.

At a U-simple double root, `Delta=-3A^2` is nonzero, so `C` is a unit and the final Q16 equation determines the required `P10` value uniquely. There is therefore no pointwise contradiction on U-simple roots.

At simple roots and double roots with `ord U>=2`, the discriminant vanishes and the P10 pivot is nonunit. These are the remaining **discriminant-zero cells**.

The contact-free Q17/Q16 notes `05-f2-contactfree-q17.md`, `06-f2-contactfree-q16-cusp.md`, and `07-f2-contactfree-q16-hermite.md` agree with this packet on their common scope; their V/NV classification is a useful control, but it is not the sharpest global organization.

## Primary open producer: discriminant-zero final Q16 layer

This is higher leverage than marching immediately to Q15, because depth ten introduces a new homogeneous resonance while the unresolved Q16 cells contain no new resonance.

Exact next action:

1. Work first in the class `a=1`, where `r|U,V,W` globally.
2. Compute the **final** Q16 Hermite layer on:
   - simple roots of `r`;
   - double roots with `ord U>=2`.
3. Reduce by the Q17 quadratic, `hA=UY`, and the already-known Q16 first residue before introducing any new variables.
4. Determine whether the remaining condition forces a new divisibility, an exact `P10` Hermite value, or a contradiction with literal P10 support.
5. Then treat `deg a>0`, carrying the unit-pivot P10 values on U-simple roots simultaneously with the discriminant-zero conditions.
6. Only if all Q16 cells are compatible move to Q15/depth ten, explicitly adding the new resonance `(25-10)/5=3`.

Do not replace this by a raw full `St(75,125)` Groebner computation.

## Fallback and branch audit

If the F2 route reaches a proved structural dead end, the standing `(2,3)` fallback is `g=42`, with narrow packet `(u,v,e)=(10,32,53)`, `106<=mu<=116`; the `mu=116` infinity packet is `(116,1,117,118)`.

All four R22 worker refs remain strict ancestors of `main`. The R16 controller has one stale pre-R24 bookkeeping commit and is far behind; its mathematical evidence was already consumed. No merge is justified.

## Ranked tactics

1. **Primary:** finish the discriminant-zero Q16 Hermite layer, starting with `a=1`.
2. **Then:** combine U-simple P10 pivots with discriminant-zero conditions for `deg a>0`.
3. **Only then:** move to Q15 with the new depth-ten resonance explicitly included.
4. **Review:** hostile-review the global Q17/Q16 collapse and its checker before promoting beyond `AUTHOR-PROOF`.
5. **External dependency:** audit `(72,108)` internally only if promotion becomes strategically necessary.
6. **Fallback:** use `g=42` only after a proved F2 dead end.
7. **Constructive symmetry:** reconstruct every exact survivor.

Stop only for a full polynomial inverse or a genuine polynomial Keller counterexample with rigorous noninvertibility.
