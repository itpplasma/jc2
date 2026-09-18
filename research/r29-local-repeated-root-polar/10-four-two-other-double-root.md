# R29 `[4,2]` other-double-root distribution

18 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** JC2 remains
**OPEN**. Companion checker:
`check_four_two_other_double_root.py`.

This note repairs one of the accounting gaps identified by the independent
Luna Max review of note 04. It treats the `[4,2]` stratum in which the
quadratic `B` has its double zero at the separate double root rather than at
the fourfold root.

## Local family at the two roots

Let `u=a` be the fourfold root, `u=c` the distinct double root, and put

```text
h=c-a != 0,   t=u-c,   A0=(u-a)^4(u-c)^2,
B0=b(u-c)^2,  b!=0.
```

The packet-13 formulas rebuild `C0,D0,E0` from this literal global `A0,B0`.
At the double root, write `Psi(t,s)` for the resulting local family and

```text
F=Psi_t,   G=4Psi-s Psi_s.
```

Since `F_t(0,0)=2h^4`, `F=0` is a unique smooth graph `t=t(s)`. Therefore
the local polar contribution is the order of `G(s,t(s))`.

## Exact contact coefficients

The checker reconstructs the graph through order nine over `QQ(c,h,b,c0,c1,c2,d0)`.
The first relevant coefficients are

```text
g2 = -2(20c^5-32c^4h+12c^3h^2-c^2 C2-c C1-C0),
g3 = d0-bc,
g4 = 0,
```

and, with

```text
X=52c^4-88c^3h+36c^2h^2-2c C2-C1,
```

```text
g5 = -b X(X-2h^4)/(4h^8).                           (1)
```

Thus only the two strata `X=0` and `X=2h^4` can continue after `g2=g3=0`.

On `g2=g3=0`, the `X=0` stratum gives

```text
g6=b^2/(2h^4) != 0.                                 (2)
```

On `X=2h^4`, put

```text
R=b^2+8c^3h^4-16c^2h^5.
```

Then

```text
g6=R/(2h^4).                                         (3)
```

If `R=0`, the next coefficient reduces to

```text
g7=-3b(36c^3-68c^2h+36ch^2-C2-8h^3)/(2h^4).         (4)
```

After also setting the numerator in (4) to zero, the eighth coefficient is

```text
g8=4c^2(8c-17h)/h.                                   (5)
```

The leakage scalar is `lambda=b1+d0`, with `b1=-2bc`. On `g3=0`, therefore
`lambda=-bc`; legality excludes `c=0`. The only remaining possibility in (5)
is `8c=17h`. On that locus, the ninth coefficient reduces modulo `R` to

```text
g9=1105 b/(128 h^2) != 0.                            (6)
```

Consequently the double-root contribution satisfies

```text
I_c <= 9.                                            (7)
```

## Coupled `[4,2]` accounting

At the fourfold root, `B0(a)=b h^2!=0`, so the ordinary low-contact calculation
gives contribution `I_a=3`. Combining with (7),

```text
I_a+I_c <= 3+9=12 < 24.                              (8)
```

Thus the `[4,2]` distribution with `B` double at the separate double root
cannot absorb the required opposite-infinity polar budget. This is a scoped
repair only; the generic `C0=0` fourfold chart and the other quadratic-`B`
distributions still require their own accounting.

## Evidence scope

The position-honest family, the smooth-branch reduction, and the implication
from (1)--(6) to (7)--(8) are AUTHOR-PROOF. The branch coefficients and all
reductions modulo `R` are EXACT-COMPUTATION-SCOPED by the companion checker.
No complete `[4,2]` or unrestricted JC2 conclusion is claimed.
