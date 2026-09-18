# R29 note 25 — `[3,2,1]` simple-zero later-contact filter

19 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** JC2 remains
**OPEN**. Companion checker:
`check_triple_root_3_2_1_simple_zero_later_filter.py`.

This note continues note 23 only after `g_2=g_3=g_5=0` in the literal
packet-13 `q=3, ell=0, r=2` `[3,2,1]` chart with `ord_c B=1`. It gives an
exact finite filter and an explicit exceptional pivot. It does **not** prove a
uniform local bound and is not a `[3,2,1]` closure.

## Common forced locus

Use the position-honest variables from note 23:

```text
h=c-a != 0, q=d-c != 0, h+q=d-a != 0,
t=u-c,
B=m t+b t^2, m!=0,
D=(d0-bc)-bt,
lambda=m+d0-2bc.
```

The smooth critical graph is localized only at `h*q`. After `g_2=g_3=0`,

```text
C0 = -m^2/(4*h^3*q),
d0 = -C1*m/(2*h^3*q) + b*c - b*m^2/(4*h^6*q^2)
     -m^3/(8*h^6*q^3) + 3*m^3/(8*h^7*q^2).
```

The legal leakage condition `lambda!=0` is retained. Put

```text
H5 = -4*C1*h^4*q^2 - 4*b*h*m*q + 4*h^7*q^3
     -3*h*m^2 + 9*m^2*q.
```

The `g_5` numerator is `K5*C2+R5_0`, with

```text
K5=16*h^5*m*q^3*H5.
```

## Generic pivot `H5!=0`

On `H5!=0`, solve `C2=-R5_0/K5`; this is the only new division. Let `M_6`
and `M_7` be the numerators of `g_6` and `g_7` after substituting the forced
`d0` above, before this `C2` substitution. Both are quadratic in `C2`.
Define the cleared evaluations

```text
E_n = K5^2*M_n(-R5_0/K5),   n=6,7.
```

Their primitive integer polynomials have the legal common factors and exact
fingerprints

```text
E6: content 256, then h^10*q^6*m;
    Q6 = primitive(E6)/(h^10*q^6*m),
    total degree 47, 350 terms,
    degrees (C1,b,c,h,q,m)=(5,6,6,30,14,11).

E7: content 384, then h^10*q^6*m;
    Q7 = primitive(E7)/(h^10*q^6*m),
    total degree 53, 586 terms,
    degrees (C1,b,c,h,q,m)=(5,7,6,34,16,12).
```

The exact multivariate gcd over `Q[C1,b,c,h,q,m]` is `1`. In the shared-band
suballocation `(ord_a B,ord_c B)=(1,1)`, `m=b*h`; after this substitution
`Q6,Q7` share exactly the legal monomial `b*h^11`, and the residual gcd is
again `1`. The corresponding residual fingerprints are

```text
Q6/(b*h^11): degree 36, 168 terms,
             degrees (C1,b,c,h,q)=(5,10,6,22,14);
Q7/(b*h^11): degree 41, 232 terms,
             degrees (C1,b,c,h,q)=(5,11,6,24,16).
```

This is a finite later-contact filter: there is no common codimension-one
factor of the first two post-`g_5` equations, including on the shared-band
subchart. It is **not** a no-solution certificate; their common zero locus and
all later contacts remain open. The complementary allocation `(0,1)` is
`m!=b*h` and uses the generic `Q6,Q7` equations.

## Exceptional pivot `H5=0`

Here no `C2` division is legal. The exact equation `H5=0` solves for `C1`
using only `h*q`:

```text
C1=(-4*b*h*m*q + 4*h^7*q^3 - 3*h*m^2 + 9*m^2*q)/(4*h^4*q^2).
```

After this substitution,

```text
R5_0 = 4*q^2*J5,
```

where

```text
J5 = 8*b*h^15*q^5 + 32*c^3*h^12*m*q^4 - 48*c^2*h^13*m*q^4
     +16*c^2*h^12*m*q^5 + 8*c^2*h^6*m^3*q^2
     -24*c*h^7*m^3*q^2 + 8*c*h^6*m^3*q^3
     +4*h^15*m*q^4 - 12*h^14*m*q^5 - 3*h*m^5 + m^5*q.
```

Thus order-five contact on this exceptional branch first requires `J5=0`.
After `H5=0` and `g_2=g_3=0`, the exact `g_6` equation is

```text
(-16*h^10*m^2*q^4)*C2^2
 + (16*h^5*q^2)*L1*C2 + A0 = 0,
```

with

```text
L1=h^14*q^5 - 3*h^8*m^2*q^2 + 9*h^7*m^2*q^3
   -3*h*m^4 + 3*m^4*q.
```

`A0` is the exact constant numerator reconstructed by the companion checker
(equivalently, `32*h^19*q^7*g_6` after the displayed substitutions and
`C2=0`). Its full expanded form is deliberately generated from the literal
source rather than copied as an unaudited transcription. The leading
coefficient is nonzero on the legal locus `h*q*m!=0`, so this is a genuine
quadratic pivot in `C2`; it is not legal to divide it into a linear branch.

## Scope and nonclaims

The remaining simple root has `I_d=0`, and the reviewed triple-root rule gives
`I_a=2` for `m!=b*h` and `I_a=3` for `m=b*h`. The new equations therefore
filter, but do not bound, the `I_c>=6` locus needed for the `[3,2,1]` budget.
No finite-field inference, generic-dimension argument, source translation,
or unrestricted JC2 conclusion is made. A complete local bound still needs
later contacts on both `H5!=0` and `H5=0` branches.
