# R29 note 26 — `[3,2,1]` simple-zero `g8` and exceptional next filter

19 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** JC2 remains
**OPEN**. Companion checker:
`check_triple_root_3_2_1_simple_zero_g8_filter.py`.

This note extends note 25 by one contact equation. It does not prove a local
bound or a `[3,2,1]` closure.

## Generic `H5!=0` branch

Retain the forced `g2=g3=0` values and the notation

```text
K5=16*h^5*m*q^3*H5,
M_n = numerator of g_n after d0 substitution,
E_n=K5^deg(M_n,C2)*M_n(-R5_0/K5).
```

All divisions here are only by the legal `H5!=0` pivot and the already
legal `h*q*m!=0` factors.

The exact primitive residuals through `g8` are:

```text
Q6: degree 47, 350 terms;
Q7: degree 53, 586 terms;
Q8: degree 70, 1694 terms,
```

where `Q6,Q7` are those of note 25 and

```text
Q8 = primitive(E8)/(h^15*q^9*m).
```

For `Q8`, the integer content before removing the displayed legal factor is
`4096`; its variable degrees in `(C1,b,c,h,q,m)` are

```text
(7,9,9,45,21,16).
```

The extra `h^5*q^3` relative to the `Q6,Q7` common factor is legal and is
removed in the displayed normalization.

On the shared allocation `m=b*h`, `Q8` has the legal factor `b^2*h^16`.
After removing it, its residual fingerprint is

```text
degree 53, 589 terms, degrees (C1,b,c,h,q)=(7,14,9,33,21).
```

This is an exact finite filter, not a no-solution result: later common zeros
and contacts remain open. The other allocation is `m!=b*h`.

## Exceptional `H5=0` branch

Solve `H5=0` for `C1` over the legal `h*q` localization and retain
the exact `J5=0` equation from note 25. After these substitutions, let
`P_n` denote the cleared numerator of `g_n` as a polynomial in `C2`.
The exact denominators and degrees are

```text
P6/(32*h^19*q^7): degree 2, 3 terms;
P7/(64*h^23*q^9): degree 2, 3 terms;
P8/(256*h^27*q^11): degree 3, 4 terms.
```

The leading coefficients are

```text
[P6]_(C2^2) = -16*h^10*m^2*q^4,
[P7]_(C2^2) = -24*h^10*m^2*q^4*(2*b*h*q+3*h*m-9*m*q),
[P8]_(C2^3) = -256*h^15*m^2*q^7.
```

Thus the `g6` quadratic is nonzero on the legal locus; the `g7` leading
coefficient has its own explicit pivot factor, while `g8` is cubic with a
nonzero leading coefficient.

The small exact resultant filter is

```text
Res_C2(P6,P7) = 576*h^21*m^3*q^10*R67,
degree(R67)=68, terms(R67)=284,
degrees_(b,c,h,q,m)(R67)=(2,9,49,18,15),
content(R67)=1.
```

Over `Q`, `gcd(R67,J5)=1`. On the shared allocation `m=b*h`, `R67`
has legal factor `b*h^15`; after removing it, the residual has

```text
degree 52, 164 terms, degrees_(b,c,h,q)=(14,9,35,18),
content 1,
```

and it remains coprime to the shared `J5/(b*h^5)`.

These gcd/resultant statements remove common hypersurface factors but do not
show that the simultaneous zero set is empty. A true local bound still
requires later contacts or an exact saturation of the remaining systems.

## Scope and nonclaims

The actual simple root has `I_d=0`; the reviewed triple-root rule gives
`I_a=2` for `m!=b*h` and `I_a=3` for `m=b*h`. The legal leakage
condition `lambda!=0` and partition condition `h+q!=0` are retained and
never divided out. No finite-field inference, generic-dimension argument,
source translation, or unrestricted JC2 conclusion is made.
