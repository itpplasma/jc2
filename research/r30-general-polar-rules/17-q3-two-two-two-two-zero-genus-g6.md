# R30 note 17 — q=3 `[2,2,2]` two-zero bridge and bounded g6 controls

19 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** The q=3
lower multiplicity-two frontier and JC2 remain **OPEN**. Companion checker:
`check_q3_two-two-two_two_zero_genus_g6.py`.

This note treats only the literal packet-13 `[2,2,2]` two-zero pattern

```text
W=(u-a)(u-a-h)(u-a-k),   A0=W^2,
B0=b*(u-a)*(u-a-h),     b*h*k*(h-k) != 0,
```

with `lambda=b1+d0 != 0`, the packet-13 bands, the submersion hypothesis,
and the fixed 24-unit opposite-face budget. The third root `a+k` is a
nonzero `B0` root. The shared-fiber argument below is position-honest. The
coupled algebra is deliberately bounded: it covers the generic-pivot control
slice `(h,k)=(1,2)` with free absolute position `a`, and the midpoint control
slice `(h,k)=(2,1)`. It does not assert a result for all `h != 2*k`.

## 1. Literal setup and contact bookkeeping

Use the literal packet reconstruction

```text
Psi=A0+s*B0+s^2*C0+s^3*D0+s^4*E0,
P(x,y)=x^4*Psi(1/x,y),

B0=b0+b1*u+b2*u^2,
C0=c0+c1*u+c2*u^2-2*a4*u^3-2*a5*u^4-2*u^5,
D0=d0-b2*u,
E0=u^4+a5*u^3+a4*u^2-(c2+a3)*u-(c1+a2).
```

At a root `rho` of `W`, write `u=rho+t_rho(s)` for the unique smooth
critical graph of `Psi_u=0` and set

```text
G=4*Psi-s*Psi_s,       I_rho=ord_s G(s,rho+t_rho(s)).
```

The unit is `W'(rho)`, and the local Euler coefficients are

```text
g1=3*B0(rho),
g2=2*J2,
g3=J3,
g4=0.
```

Consequently a zero of `B0` can have first contact only `2`, `3`, or `5`
before the `g5=0` condition; if `g5=0`, its contact is at least `6`. At the
third root `a+k`,

```text
B0(a+k)=b*k*(k-h) != 0,
```

so `I_(a+k)=1`. The fixed budget therefore gives the exact identity

```text
I_a+I_(a+h)=24-1=23.                         (1)
```

No division by `lambda` is used in this bookkeeping.

## 2. Shared-fiber genus bridge

For any critical-value coefficient `K`, let

```text
f_K(s,u)=Psi(s,u)-K*s^4.
```

This is the affine equation of the fiber `P-K=0` after multiplication by
`s^4`. Its closure has bidegree `(4,6)`: the `s^4` band has monic degree four
in `u`, while the leading `u^6` term comes from `A0=W^2`. These monic leading
coefficients rule out both boundary lines; the only point over `u=infinity`
is the corner below. Thus its arithmetic genus is

```text
p_a=(4-1)*(6-1)=15.                          (2)
```

The packet corner calculation, with `X=1/x` and `V=1/u`, is

```text
H(X,X^2)=X^12*(-K+lambda*X+(a1+c0)*X^2+b0*X^3+a0*X^4),
H_V(X,X^2) in X^8*C[X],
H_VV(0,0)=2.
```

Since `lambda != 0`, the corner has Morse form `Y^2+X^12` when `K != 0`
and `Y^2+X^13` when `K=0`; in either case its delta invariant is `6`. There
are at most two local branches there. At the two zero roots, the simple-zero
pivots

```text
[x^3] P_y(x,a)   = B0'(a)   = -b*h != 0,
[x^3] P_y(x,a+h) = B0'(a+h) =  b*h != 0
```

exclude horizontal components. At the third root `P(x,a+k)-K` has nonzero
`x^3` coefficient `B0(a+k)`, so it is not horizontal either. Hence every
remaining component meets the unique `u=infinity` corner and the number `R`
of global components is at most two. The normalization sequence gives the
away-from-corner capacity

```text
sum_(p != infinity) delta_p <= 15+2-1-6 = 10.       (3)
```

Now choose the fiber coefficient `K_high` to be the `s^4` coefficient of
the critical value at whichever of the two zero roots has the larger
contact. At that root, parameter Morse splitting gives

```text
delta_high=floor(I_high/2).                         (4)
```

If the other contact is at most five, (1) and the resonance `g4=0` leave
only the following possibilities:

```text
I_low   I_high   delta_low on the same K_high fiber   delta_high   total
  2       21                 1                           10          11
  3       20                 1                           10          11
  5       18                 2                            9          11
```

For `I_low=2` or `3`, the critical value of `f_K` already starts in order
two or three, independently of `K`. For `I_low=5`, its order is four if its
`s^4` coefficient differs from `K_high`, and order at least five if it agrees;
both cases have delta at least two. Thus the displayed lower deltas really
are on the same fiber, without identifying the two critical values or
dividing by `lambda`.

Each total in the table contradicts (3). Therefore

```text
I_a >= 6,   I_(a+h) >= 6,   I_a+I_(a+h)=23.           (5)
```

In particular, simultaneous `g5=0` at the two `B0` zeros is necessary. This
is a genus/delta bridge, not a closure of the remaining `(6,17)`, `(7,16)`,
..., `(11,12)` contact allocations.

## 3. Generic-pivot control slice: legal g5 survivors and g6 filter

The exact `J2=J3=0` pivot determinant for the two simple zeros is

```text
-b*h^2*(h-2*k)/(2*k^2*(h-k)^2).                     (6)
```

Thus `h=2*k` is a real rank-drop stratum, while (6) is a unit only after the
explicit conditions `b*h*k*(h-k)*(h-2*k) != 0` are imposed. For the bounded
generic-pivot slice `h=1, k=2` (with free absolute position `a`), solving
the four lower contacts gives

```text
C0=(288*a^5+1376*a^4+2368*a^3+18*a^2*b^2+1664*a^2
    +9*a*b^2+384*a+3*b^2)/48,
C1=-(1152*a^4+4480*a^3+5856*a^2+36*a*b^2+2816*a
     +9*b^2+384)/48,
C2=(912*a^3+2704*a^2+2368*a+9*b^2+576)/24,
d0=b*(32*a^2+224*a+3*b^2+96)/96,
lambda=b*(32*a^2+32*a+3*b^2)/96.                    (7)
```

Put `T=b^2`. The two `g5` equations are `N1=N2=0`, where

```text
N1=81*T^2+(576*a^2+1152*a+1344)*T+4096*a*(a+1)^2,
N2=-567*T^2+(-576*a^2+576*a-480)*T
   +1024*a^2*(a+1)*(a+2).                            (8)
```

Their exact resultant is

```text
Res_T(N1,N2)=-2293235712*a*(a+1)*H(a),
H=69*a^6+573*a^5-966*a^4-4992*a^3-5254*a^2-1008*a+620. (9)
```

This is a genuine legal g5 survivor family over the complex numbers, not an
artifact of the factors `a*(a+1)`. Indeed set

```text
D=108*a^2+270*a+279,
N=32*a*(a+1)*(a^2+30*a+28),
T_*=-N/D.
```

Exact polynomial remainders show `N1(a,T_*)` and `N2(a,T_*)` are multiples
of `H(a)`. The checker verifies

```text
gcd(H,a*(a+1)*D*N)=1,
32*a*(a+1)+3*T_* = 480*a*(a+1)*(7*a^2+12*a+13)/D,
gcd(H, a*(a+1)*(7*a^2+12*a+13))=1.                 (10)
```

Also `gcd(H,H')=1`, so each of the six roots of `H` gives a nonzero `T_*`,
and a nonzero complex square root `b`; (7) then has `lambda != 0`. Thus a
g5-only exclusion on the generic-pivot slice is false.

The next exact contact is nevertheless finite on this slice. The local
critical-graph calculation gives `g6(a)=-Q6(a,T)/442368`; the checker embeds
the full integer polynomial `Q6` and verifies the characteristic-zero
Groebner certificate

```text
Groebner_Q[T,a](N1,N2,Q6) = [T, a*(a+1)].           (11)
```

Hence no legal `T != 0` g5 survivor can also have `g6(a)=0`. This leaves the
position-slice possibility `I_a=6`, with the other branch still open; it is
not a full two-zero closure.

## 4. Midpoint rank drop and its legal g5 survivors

For the midpoint slice `h=2, k=1`, use roots `(a,a+2,a+1)` and
`B0=b*(u-a)*(u-a-2)`. The four augmented `J2=J3=0` minors have, after the
legal assumption `b != 0`, the common compatibility condition

```text
a*(a+2)=0.                                         (12)
```

Thus the midpoint is not discarded; it reduces to the two legal position
slices `a=0` and `a=-2`. At `a=0`, write `t=d0/b` and `T=b^2`. The two g5
equations are

```text
M0=3*T^2+(-34+24*t)*T+64-128*t+48*t^2,
M2=3*T^2+(-46+24*t)*T+192-192*t+48*t^2.             (13)
```

Their resultants are `12288*T*(3*T+32)` and
`2304*(t-4)*(t-2)`. The legal solution is therefore

```text
T=-32/3,  t=4,  lambda=b*(t-2)=2*b != 0,
g6 at the root a=0 = -16/27.                       (14)
```

The reflected slice `a=-2` gives `T=32/3`, `t=-4`,
`lambda=b*(t+2)=-2*b != 0`, and `g6` at the root `a=-2` is `400/27`.
Thus the midpoint also has legal simultaneous g5 survivors, but its first
later contact is nonzero at g6.

## Scope and nonclaims

The shared-fiber bridge (1)--(5) is an exact characteristic-zero argument
under the literal packet reconstruction, submersion, and fixed 24-unit
budget. The checker independently reconstructs the packet, corner, local
critical contacts, the generic-pivot determinant, the sextic/resultant and
g6 Groebner certificate, and the midpoint minors/resultants.

The coupled algebra is only the free-position slices `(h,k)=(1,2)` and
`(2,1)`. It does not prove a statement for all `h != 2*k`, does not compute
g7 or later contacts, and leaves the high-contact allocations after the
position-slice g6 filter open. It does not treat one-zero/double-zero,
two-simple-zero in arbitrary positions, other multiplicity partitions,
finite fields, generic-dimension inference, or unrestricted JC2.

## Verification

```text
python3 research/r30-general-polar-rules/check_q3_two-two-two_two_zero_genus_g6.py
```
