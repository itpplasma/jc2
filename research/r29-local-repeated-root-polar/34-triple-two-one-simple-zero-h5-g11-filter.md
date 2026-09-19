# R29 note 34 — `[3,2,1]` simple-zero `H5=0` `g11` filter

19 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** JC2 remains
**OPEN**. Companion checker:
`check_triple_root_3_2_1_simple_zero_h5_g11_filter.py`.

This note extends the reviewed `H5=0` filter by one literal Hensel contact.
It does not claim a local contact cap or close the `[3,2,1]` partition.

## Literal chart and legal hypotheses

The source retains the actual positions

```text
A0(u)=(u-(c-h))^3 (u-c)^2 (u-(c+q)),
h*q*(h+q) != 0,
B(c+t)=m*t+b*t^2,   m != 0.
```

The local packet-13 recurrence is the literal one

```text
F=∂t Ψ=0,
G=4 Ψ-s ∂s Ψ,
Ψ=A0(c+t)+s B(c+t)+s^2 C(c+t)+s^3 D(c+t)+s^4 E(c+t).
```

The smooth-branch divisor is `F_t(0,0)=-2*h^3*q`. After `g2=g3=0`,

```text
C0=-m^2/(4*h^3*q),
d0=-C1*m/(2*h^3*q)+b*c-b*m^2/(4*h^6*q^2)
   -m^3/(8*h^6*q^3)+3*m^3/(8*h^7*q^2).
```

On `H5=0`, solve using only the legal `4*h^4*q^2` denominator:

```text
C1=(-4*b*h*m*q+4*h^7*q^3-3*h*m^2+9*m^2*q)/(4*h^4*q^2).
```

The order-five equation is retained as `J5=0`; no division by `J5` is made.
The partition factor `h+q` and leakage scalar
`lambda=m+d0-2*b*c` remain undivided. The complementary `m!=b*h` chart and
the legal shared specialization `m=b*h` are kept separate.

## New `g11` contact

After the displayed substitutions, the cleared `g11` numerator is

```text
P11/(8192*h^39*q^17),   degree_(C2)(P11)=4,
[C2^4]P11 = -43008*h^20*m^2*q^10
             *(b*h*q+2*h*m-6*m*q).
```

The preceding exact pivots used in the check are

```text
P6/(32*h^19*q^7),     degree 2,
P10/(2048*h^35*q^15), degree 4,
[C2^2]P6=-16*h^10*m^2*q^4.
```

The `P6` leading coefficient is nonzero on the legal `h*q*m` locus. The
displayed factor in the `P11` leading coefficient is retained and is not
divided out.

## Legal quadratic-remainder filter

Divide `P11` by `P6` over `Q(b,c,h,q,m)`. The linear remainder has the form
`r1*C2+r0`. Since the leading coefficient of `P6` is legal, a common `C2`
root forces

```text
S611 = a6*r0^2 - b6*r0*r1 + c6*r1^2 = 0,
P6=a6*C2^2+b6*C2+c6.
```

The norm has denominator `m^8`. Its primitive numerator has content `784`;
removing the legal factor `h^10*q^6*m^4` leaves `S611` with

```text
total degree 133, 6424 terms,
degrees_(b,c,h,q,m)=(10,16,94,38,28), content 1,
gcd_Q(S611,J5)=1.
```

On the legal shared allocation `m=b*h`, `S611` has factor `b^2*h^28`.
After removing that factor, the shared residual has degree `103` and `1339`
terms, and the checker verifies its gcd with
`J5_shared=J5(b,c,h,q,b*h)/(b*h^5)` is `1`. No factor `b^2*h^28` is removed
from the complementary chart; the two allocation charts are not identified.

## First remaining obstruction and nonclaims

The new norm is a necessary filter for simultaneous `P6=P11=0`; its
coprimality with `J5` does not make the full contact ideal unit. The unresolved
exceptional system remains

```text
J5=P6=P7=P8=P9=P10=P11=0,
H5=0,
h*q*(h+q)*m*lambda != 0,
```

with `m!=b*h` for the complementary allocation and `m=b*h` for the shared
specialization. No resultant saturation, local bound, `[3,2,1]` closure,
finite-field inference, generic-dimension argument, source translation, or
unrestricted JC2 conclusion is claimed.

The remaining simple root has unit derivative
`(h+q)^3*q^2`, hence `I_d=0`; the reviewed triple-root contribution is `I_a=2`
on `m!=b*h` and `I_a=3` on `m=b*h`.

## Verification

```text
python3 research/r29-local-repeated-root-polar/check_triple_root_3_2_1_simple_zero_h5_g11_filter.py
```
