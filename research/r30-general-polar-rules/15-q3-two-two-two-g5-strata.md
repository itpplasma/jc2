# R30 note 15 — q=3 `[2,2,2]` g5 strata after the Euler resonance

19 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** The q=3
lower multiplicity-two frontier and JC2 remain **OPEN**. Companion checker:
`check_q3_two-two-two_g5.py`.

This is the next bounded calculation after note 14. It derives the first
nonresonant coefficient after `g2=g3=g4=0` on a zero of the nonzero
quadratic band, handles the two-simple-zero and one-double-zero patterns, and
records the exact rank-drop and legal exceptional strata. It does not close
the `[2,2,2]` polar budget.

## 1. Local g5 formula

At a smooth double root where `B0(alpha)=0`, use the position-honest local
coordinates

```text
W(alpha+x)=w*x+z*x^2+x^3,
B0(alpha+x)=q*x+r*x^2,
C0(alpha+x)=c0+c1*x+c2*x^2+c3*x^3+...,
D0(alpha+x)=d0+d1*x,
E0(alpha+x)=e0+e1*x+...,                         (1)
```

with `w=W'(alpha)!=0`. The lower contacts from note 14 are

```text
J2=c0-q^2/(4*w^2),
J3=d0-q*c1/(2*w^2)+r*q^2/(4*w^4)-z*q^3/(4*w^5).   (2)
```

After imposing `J2=J3=0`, the exact coefficient `g5` is

```text
16*w^11*g5 =
12*c1^2*q*w^6*z - 4*c1^2*r*w^7 - 8*c1*c2*q*w^7
+ 8*c1*d1*w^9 - 8*c1*q^3*w^4 + 32*c1*q^3*w^3*z^2
 -36*c1*q^2*r*w^4*z + 8*c1*q*r^2*w^5
 -12*c2*q^3*w^4*z + 8*c2*q^2*r*w^5 + 2*c3*q^3*w^5
 +12*d1*q^2*w^6*z - 8*d1*q*r*w^7 + 8*e1*q*w^9
 -11*q^5*w*z + 21*q^5*z^3 + 8*q^4*r*w^2
 -41*q^4*r*w*z^2 + 24*q^3*r^2*w^2*z - 4*q^2*r^3*w^3. (3)
```

No division by `q`, `r`, or `lambda` is used. The only local denominator is
the smooth Hensel unit `w`; `g4=0` remains the Euler resonance.

## 2. One double zero of B0: a legal g5 exceptional stratum

Take the literal packet pattern

```text
B0=b*(u-alpha)^2,
D0=d0-b*u,
```

with `b!=0`. Here `q=0`, `r=b`, and the two lower contacts impose

```text
C0(alpha)=0,
d0=b*alpha.                                        (4)
```

Since the linear coefficient of `B0` is `-2*b*alpha`, the packet residual is
`λ=-b*alpha` after (4). Thus the legal locus retains
`b*alpha*W'(alpha)!=0`. Formula (3) simplifies exactly to

```text
g5=-b*C0'(alpha)*(C0'(alpha)+2*W'(alpha)^2)
       /(4*W'(alpha)^4).                             (5)
```

Both factors in (5) are genuine legal rank-drop strata, not artifacts of an
illegal division. For example, at roots `(alpha,c,d)=(1,2,3)` and `b=1`,
take `d0=1`, `C2=0`, and respectively

```text
(C0,C1)=(-168,262)       => C0(alpha)=C0'(alpha)=0,
(C0,C1)=(-160,254)       => C0(alpha)=0, C0'(alpha)=-8.
```

Both have `lambda=-1` and make `g5=0`. Therefore the one-double-zero
nonzero-`B0` stratum has no contact cap at `g5`; later contacts remain a real
open branch.

## 3. Two simple zeros of B0: pivot determinant and an exact position slice

Write the two-simple pattern in unrecentered coordinates as

```text
roots=(alpha,alpha+h,alpha+k),
B0=b*(u-alpha)*(u-alpha-h),
```

with `b*h*k*(h-k)!=0`. Imposing `J2=J3=0` at the first two roots gives four
linear equations in the three free quadratic coefficients of `C0` and `d0`.
Using the actual packet tail of `C0`, the determinant of this pivot system is

```text
-b*h^2*(h-2*k)/(2*k^2*(h-k)^2).                     (6)
```

Thus `h=2*k` is an additional position-dependent rank-drop stratum and must
be split; it is not a legal denominator to discard. Away from it, the
generic solution still has to retain the packet condition `lambda!=0`.

As an exact finite check away from the rank drop, specialize only the root
positions to `(alpha,alpha+h,alpha+k)=(0,1,2)`. The solved packet data are

```text
C0=b^2/16,
C1=-(3*b^2+128)/16,
C2=3*(b^2+64)/8,
d0=b*(b^2+32)/32,
lambda=b^3/32.                                     (7)
```

The two `g5` values are

```text
g5(alpha)= b^3*(27*b^2+448)/16384,
g5(alpha+h)= -b^3*(189*b^2+160)/1024.               (8)
```

The two affine factors in `T=b^2` have gcd one over `Q[T]`. Hence in this
fixed legal position slice, both simple-root `g5` contacts cannot vanish
simultaneously for `b!=0`; at least one of these two branches stops at order
five. The third root has `B0!=0` and stops at order one. This is a finite
position slice only, not a position-uniform exclusion.

## Scope and open remainder

The checker verifies (3), the double-zero formula and legal witnesses, the
position-honest determinant (6), and the exact slice (7)--(8) over
characteristic zero. The double-zero witnesses show that a uniform g5 cap is
false on that stratum. The generic two-simple g5 numerator remains too large
to promote from the displayed slice; the rank-drop `h=2*k` and all later
contacts remain open. No total `[2,2,2]` closure, finite-field inference,
generic-dimension inference, or unrestricted JC2 conclusion is claimed.

## Verification

```text
python3 research/r30-general-polar-rules/check_q3_two-two-two_g5.py
```
