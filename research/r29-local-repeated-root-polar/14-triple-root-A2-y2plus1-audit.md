# R29 note 14 — omitted `Y^2+1` factor in the triple-root `A2=0` audit

19 September 2026. **EXACT-COMPUTATION-SCOPED.** JC2 remains **OPEN**.
Companion checker: `check_triple_root_A2_y2plus1.py`.

This note independently audits the `Y^2+1` factor that appears in the
corrected projection gcd for the original `k5,k6` equations on the
simple-tangent `A2=0` curve.  It is a narrow repair of the curve audit; it is
not an exclusion of the remaining `A2!=0` finite candidate set.

## Scope and setup

Use the exact coordinates of R29 notes 08--09:

```text
r=a+1,       c=b+3,       Y=X/c,
```

The legal generic simple-tangent branch has `r*c*Y != 0`.  After the already
forced equations `P2=k3=0`, the fourth contact numerator is

```text
P4=A2 c^2+A1 c+S^2,
```

with

```text
A2=(Y-1)^2(Y^4-6Y^3+5Y^2+4)r^2
   +16Y(Y-1)(Y^2+1)r+16Y^2(Y^2+1).                  (1)
```

The curve branch under audit is `A2=0`.  The corrected exact gcd of the two
original `k5,k6` curve conditions contains an additional factor `Y^2+1`
(besides the factors already listed in note 09).  This factor must be checked
before claiming that only the `P16` component remains.

## Exact elimination of the omitted factor

Reduce (1) in the quotient ring `Q[Y]/(Y^2+1)`.  Since

```text
(Y-1)^2(Y^4-6Y^3+5Y^2+4) = 12       mod (Y^2+1),
```

and the other two terms in (1) contain `Y^2+1`, the exact remainder is

```text
A2 = 12 r^2       mod (Y^2+1).                       (2)
```

The legal branch has `r!=0`.  Introducing an auxiliary inverse `q` for this
legal factor gives the characteristic-zero system

```text
Y^2+1=0,
A2=0,
q r-1=0.                                             (3)
```

The companion checker computes the Groebner basis of (3) over `Q` and obtains
the unit ideal `[1]`.  Equivalently, (2) makes `A2=0` force `r=0`, which is
outside the legal coordinate chart.  Thus neither root `Y=+i` nor `Y=-i`
produces a legal point on the `A2=0` curve, and the omitted projection factor
does not supply a counterexample or a new local-contact branch.

## Evidence scope and nonclaims

The calculation is an exact characteristic-zero saturation of the omitted
factor against the original `A2` equation.  It does not use finite fields,
numerical roots, or a dimension count.  It repairs only the `A2=0` curve
audit.  It does not close the `A2!=0` finite candidate set, establish a
uniform bound on the remaining simple-tangent branch, exclude `[3,3]`,
`[3,2,1]`, or `[3,1,1,1]`, or address any broader JC2 case.

Run:

```text
python3 research/r29-local-repeated-root-polar/check_triple_root_A2_y2plus1.py
```
