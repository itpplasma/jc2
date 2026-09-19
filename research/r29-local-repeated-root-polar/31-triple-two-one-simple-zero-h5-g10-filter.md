# R29 note 31 — `[3,2,1]` simple-zero `H5=0` `g10` filter

This note records a bounded exact filter for the exceptional `H5=0` branch
of the fixed packet-13 simple-zero chart. It does not claim a local contact
cap or close the `[3,2,1]` partition.

## Literal chart and legal hypotheses

The source keeps the actual root positions

```text
A0(u)=(u-(c-h))^3 (u-c)^2 (u-(c+q)),
h*q*(h+q) != 0,
B(c+t)=m*t+b*t^2,   m != 0.
```

The local coordinate is `u=c+t`; no source translation is made. The smooth
branch is reconstructed from the literal packet equations

```text
F=∂t Ψ=0,
G=4 Ψ-s ∂s Ψ,
Ψ=A0(c+t)+s B(c+t)+s^2 C(c+t)+s^3 D(c+t)+s^4 E(c+t).
```

The Hensel divisor is `F_t(0,0)=-2*h^3*q`. The first two contacts force

```text
C0 = -m^2/(4*h^3*q),
d0 = -C1*m/(2*h^3*q) + b*c
      - b*m^2/(4*h^6*q^2) - m^3/(8*h^6*q^3)
      + 3*m^3/(8*h^7*q^2).
```

After `g5=0` is written as an equation rather than used as a `C2` pivot,
the exceptional divisor is solved legally for `C1`:

```text
C1 = (-4*b*h*m*q + 4*h^7*q^3 - 3*h*m^2 + 9*m^2*q)/(4*h^4*q^2).
```

Only `h` and `q` are used in this division. The leakage scalar `lambda` and
the partition separation `h+q` remain undivided. The later quadratic-remainder
norm has denominator `m^8`; this is also legal because `m != 0` is part of
the simple-zero chart.

## Contact polynomials through `g10`

The literal branch has `g1=g2=g3=g4=0`. After the displayed `C1` solution,
the `g5` numerator is the retained equation `J5`, independent of `C2`.
The cleared contact numerators `P6`, `P9`, and `P10` have denominators and
`C2` degrees

```text
P6:  32*h^19*q^7,    degree 2,
P9:  2048*h^31*q^13, degree 3,
P10: 2048*h^35*q^15, degree 4.
```

The leading coefficients checked literally are

```text
[C2^2]P6  = -16*h^10*m^2*q^4,
[C2^3]P9  = -1280*h^15*m^2*q^7
             *(4*b*h*q + 7*h*m - 21*m*q),
[C2^4]P10 = -3072*h^20*m^2*q^10.
```

The `P9` leading factor is retained; it is not divided out.

## Quadratic-remainder `P6/P10` filter

Instead of expanding a large raw resultant, divide the quartic `P10` by the
quadratic `P6` over `Q(b,c,h,q,m)`. The remainder is `r1*C2+r0`. Because the
leading coefficient of `P6` is nonzero on the legal chart, a common `C2` root
forces the exact quadratic norm

```text
S610 = a6*r0^2 - b6*r0*r1 + c6*r1^2,
P6=a6*C2^2+b6*C2+c6.
```

The polynomial division uses the leading coefficient
`a6=-16*h^10*m^2*q^4`; its factors are legal on this chart. No division by
`h+q`, `lambda`, or the displayed `P9` leading factor occurs.

The norm has denominator `m^8`. Clearing it gives a primitive numerator with
content `144`. Removing the legal factor `h^10*q^6*m^4` leaves `S610` with

```text
total degree 127, 3903 terms,
degrees_(b,c,h,q,m)=(8,15,92,36,26), content 1.
```

The exact characteristic-zero gcd is `gcd(S610,J5)=1`. On the legal shared
allocation `m=b*h`, `S610` has the legal factor `h^26`; the quotient has

```text
total degree 101, 978 terms,
degrees_(b,c,h,q)=(26,15,66,36), content 1,
gcd(S610_shared,J5_shared)=1,
```

where `J5_shared=J5(b,c,h,q,b*h)/(b*h^5)` and `b*h^5` is legal in the
simple-zero shared chart.

## First obstruction and nonclaims

The remainder norm supplies a necessary finite filter for simultaneous
`P6=P10=0`; it is not an emptiness certificate. Coprimality with `J5` only
removes a common hypersurface factor and does not make the full contact ideal
unit. The complementary `m != b*h` allocation, the `H5 != 0` branch, and
contacts after `g10` remain open. No local bound, `[3,2,1]` closure, or
unrestricted JC2 conclusion is claimed.

## Verification

Run:

```text
python3 research/r29-local-repeated-root-polar/check_triple_root_3_2_1_simple_zero_h5_g10_filter.py
```

The checker reconstructs the source and reports the general and shared
remainder fingerprints.
