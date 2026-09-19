# R29 note 31 — `[3,2,1]` generic simple-zero `g10` checkpoint

19 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** JC2 remains
**OPEN**. Companion checker:
`check_triple_root_3_2_1_simple_zero_g10_checkpoint.py`.

This note extends the literal packet-13 simple-zero double-root chart through
`g10` for the complementary allocation `m!=b*h`. The shared `m=b*h`
allocation has its independent note 29/30 review. No local cap or
`[3,2,1]` closure is claimed.

## Generic `H5!=0` branch

Use
`h=c-a!=0`, `q=d-c!=0`, `h+q!=0`, `m!=0` and
`B=m*t+b*t^2` at `u=c+t`. After `g2=g3=0`,

```text
C0=-m^2/(4*h^3*q),
d0=-C1*m/(2*h^3*q)+b*c-b*m^2/(4*h^6*q^2)
   -m^3/(8*h^6*q^3)+3*m^3/(8*h^7*q^2).
```

The literal `g5` pivot is `K5=16*h^5*m*q^3*H5`, with

```text
H5=-4*C1*h^4*q^2-4*b*h*m*q+4*h^7*q^3-3*h*m^2+9*m^2*q.
```

On `H5!=0`, set `C2=-R5_0/K5`. The exact `g10` numerator after the
`d0` substitution has denominator

```text
65536*h^35*q^17
```

and degree four in `C2`. Clearing the `K5` pivot to degree four gives a
primitive residual `Q10` with

```text
content before the legal factor: 98304,
Q10 = primitive(E10)/(h^20*q^12*m),
total degree 92, 5593 terms,
degrees_(C1,b,c,h,q,m)=(9,12,12,60,28,21),
content(Q10)=1.
```

Only `h,q,m` and the explicitly split `H5` are divided out. Neither the
partition factor `h+q` nor leakage `lambda=m+d0-2bc` is divided out. The
complementary allocation condition `m!=b*h` is retained as a chart
condition; the shared specialization is not silently included in this
generic branch.

## Exceptional `H5=0` branch

Solve `H5=0` for `C1` using only the legal `h*q` denominator and retain the
order-five residual `J5=0`. Let `P_n` be the cleared `C2` numerator after
this substitution and after the forced `C0,d0` values. The exact finite
data through `g10` are

```text
P6/(32*h^19*q^7):   degree 2, 3 terms,
P7/(64*h^23*q^9):   degree 2, 3 terms,
P8/(256*h^27*q^11): degree 3, 4 terms,
P9/(2048*h^31*q^13): degree 3, 4 terms,
P10/(2048*h^35*q^15): degree 4, 5 terms.
```

The leading coefficients are

```text
[C2^2]P6  = -16*h^10*m^2*q^4,
[C2^2]P7  = -24*h^10*m^2*q^4*(2*b*h*q+3*h*m-9*m*q),
[C2^3]P8  = -256*h^15*m^2*q^7,
[C2^3]P9  = -1280*h^15*m^2*q^7*(4*b*h*q+7*h*m-21*m*q),
[C2^4]P10 = -3072*h^20*m^2*q^10.
```

The `P6` leading coefficient is nonzero on the legal `h*q*m` locus. The
later displayed factors are retained pivots; none is divided out here.

## Computational boundary and nonclaims

An exact symbolic attempt at `Res_C2(P6,P10)` did not finish within the
bounded exploratory run (approximately one minute) and was stopped. Thus no
resultant or saturation conclusion is asserted for `P6..P10`. The next
unresolved ideal is explicitly

```text
J5=0, P6(C2)=P7(C2)=P8(C2)=P9(C2)=P10(C2)=0,
h*q*(h+q)*m*lambda != 0,
H5=0.
```

The remaining simple root has unit derivative
`(h+q)^3*q^2` and contributes `I_d=0`. The reviewed triple-root rule gives
`I_a=2` on `m!=b*h`. No finite-field inference, generic-dimension
argument, source translation, local bound, or unrestricted JC2 conclusion is
made.
