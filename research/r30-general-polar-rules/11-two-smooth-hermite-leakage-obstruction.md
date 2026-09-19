# R30 note 11 — two-smooth-root Hermite obstruction with leakage

19 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** The R30
generalization programme and JC2 remain **OPEN**. Companion checker:
`check_two_smooth_hermite_leakage_obstruction.py`.

This is the smallest explicit two-smooth-repeated-root model found so far in
which the first Hermite compatibility functional is nonzero. It is a finite
local obstruction, not a packet-13 source reconstruction or a global JC2
argument.

## Model and legal locus

Work over characteristic zero with `h,gamma,delta,lambda` satisfying

```text
h*gamma*delta*(delta+gamma*h)*lambda != 0.
```

Use two smooth repeated roots at `u=0` and `u=h`:

```text
A(u)=u^2*(u-h)^2,
B(u)=u*(u-h)*(gamma*u+delta),
C(u)=C0+C1*u+C2*u^2,
Psi(s,u)=A(u)+s*B(u)+s^2*C(u)+s^3*lambda,
G=4*Psi-s*Psi_s.                                    (1)
```

The two native variable bands have degrees `3` and `2`; `lambda` is a fixed
nonzero leakage band, not a free jet. At both roots
`A'(root)=0` and `A''(root)=2*h^2`, so the two critical graphs are smooth.
The conditions `delta!=0` and `delta+gamma*h!=0` are exactly
`B'(0)!=0` and `B'(h)!=0` up to the legal factor `h`.

## Local contact equations

At a smooth double root `alpha`, write

```text
A(alpha+x)=A2*x^2+A3*x^3+...,
B(alpha+x)=B0+B1*x+B2*x^2+...,
C(alpha+x)=C0+C1*x+...,
```

and solve `Psi_u=0` by Hensel. The Euler identity gives `g_n=(4-n)phi_n`.
Direct coefficient extraction through order three gives

```text
g1 = 3*B0,
g2 = 2*C0-B1^2/(2*A2),
g3 = lambda-B1*C1/(2*A2)+B2*B1^2/(4*A2^2)
      -A3*B1^3/(8*A2^3).                             (2)
```

The required lower contacts `g1=g2=g3=0` at both roots first use
`B(0)=B(h)=0`, which is already built into (1). They then force the four
quadratic-band Hermite data

```text
C(root)=B1^2/(4*A2),
C'(root)=2*A2*lambda/B1+B2*B1/(2*A2)-A3*B1^2/(4*A2^2). (3)
```

No division is made by `lambda`; division by `B1` is restricted to the
explicit legal locus above.

## Exact left-nullspace residual

For a quadratic `C`, the four data at `0,h` obey

```text
K_C = 2*(C(0)-C(h))+h*(C'(0)+C'(h)) = 0.             (4)
```

For (1), the local data are

```text
A2(0)=A2(h)=h^2,  A3(0)=-2*h,  A3(h)=2*h,
B1(0)=-delta*h,   B1(h)=h*(delta+gamma*h),
B2(0)=delta-gamma*h,
B2(h)=delta+2*gamma*h.                               (5)
```

Substituting (5) and (3) into the left-nullspace functional (4) gives the
exact residual

```text
K_C = -2*gamma*h^3*lambda/(delta*(delta+gamma*h)).    (6)
```

It is nonzero on the legal locus. Hence no quadratic `C` can make both
smooth branches satisfy `g1=g2=g3=0` in this two-band model. For example,
`(h,gamma,delta,lambda)=(1,1,1,1)` gives `K_C=-1`.

The degree choices matter. If `B` is restricted to degree two while still
vanishing at both roots, then `gamma=0` and (6) vanishes identically; this is
the exact zero-compatibility obstruction recorded after note 10. If `C` is
allowed degree three, its four Hermite data are freely interpolable and this
particular left-nullspace obstruction disappears. Thus (6) is a rank/pivot
certificate with a precise failure criterion, not a degree-uniform theorem.

## Scope and nonclaims

The checker reconstructs (1) directly and verifies the contact formulas and
factor (6) over `Q`. This model has two smooth repeated roots, but it is not
the literal packet-13 q=3 family: no source-to-normal-form bridge, native
rectangle, Keller identity, or global polar budget is supplied. Triple-root
branches, additional bands, and later contacts are outside scope. The result
does not promote a uniform Hermite incompatibility theorem or unrestricted
JC2 conclusion.

## Verification

```text
python3 research/r30-general-polar-rules/check_two_smooth_hermite_leakage_obstruction.py
```
