# R29 note 28 — `[3,2,1]` simple-zero `g9` filter

19 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** JC2 remains
**OPEN**. Companion checker:
`check_triple_root_3_2_1_simple_zero_g9_filter.py`.

This note extends notes 25–26 through `g9` in the literal packet-13
`q=3, ell=0, r=2` `[3,2,1]` simple-zero chart. It is a bounded filter,
not a local-contact cap or a partition closure.

## Generic `H5!=0` branch

After the legal `g2=g3=0` pivots and `C2=-R5_0/K5` on `H5!=0`, the
primitive cleared `g9` residual is

```text
Q9 = primitive(E9)/(h^15*q^9*m),
content before the displayed factor: 20480,
total degree: 75,
terms: 2535,
degrees_(C1,b,c,h,q,m)=(7,9,9,49,23,17).
```

On the shared allocation `m=b*h`, `Q9` has legal factor `b^3*h^17`. The
quotient has

```text
degree 56, 783 terms,
degrees_(C1,b,c,h,q)=(7,14,9,34,23),
content 1.
```

The complementary allocation `m!=b*h` uses the generic residual. These
fingerprints are exact characteristic-zero polynomial data; no zero-set
emptiness is inferred.

## Exceptional `H5=0` branch

Keep the exact `J5=0` equation and the quadratic `P6` from note 26. After
solving `H5=0` for `C1`, the new cleared numerator `P9` satisfies

```text
P9/(2048*h^31*q^13): degree 3 in C2, 4 terms,
[C2^3]P9 = -1280*h^15*m^2*q^7
             *(4*b*h*q + 7*h*m - 21*m*q).
```

The displayed leading factor is retained as a pivot condition; it is not
divided out. The exact pairwise resultant gives a finite next filter:

```text
Res_C2(P6,P9) = 102400*h^30*q^14*m^2*R69,
degree(R69)=102, terms(R69)=2073,
degrees_(b,c,h,q,m)(R69)=(6,12,74,28,22),
content(R69)=1.
```

Over `Q`, `gcd(R69,J5)=1`. On `m=b*h`, `R69` has legal factor `b^2*h^22`;
after removing it the residual has

```text
degree 78, 614 terms,
degrees_(b,c,h,q)=(20,12,54,28),
content 1,
```

and is coprime to the shared `J5/(b*h^5)`.

Thus the `g9` layer removes another common hypersurface factor but does not
make the remaining ideal unit. The `P6,P7,P8,P9` simultaneous zero problem
and all later contacts remain open.

## Scope and nonclaims

The legal factors remain `h*q*(h+q)*m*lambda!=0`; only `h,q,m` and the
explicit `H5` pivot are used for divisions. The other simple root has
`I_d=0`, while the reviewed triple-root rule gives `I_a=2` for `m!=b*h` and
`I_a=3` for `m=b*h`. No finite-field inference, generic-dimension argument,
source translation, local bound, or unrestricted JC2 conclusion is made.
