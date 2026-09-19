# R30 note 27 — q=3 `[2,2,1,1]` `S=1` rank-drop `g5/g6`

19 September 2026. **EXACT-COMPUTATION-SCOPED; OPEN; independent review
pending.** The q=3 frontier and unrestricted JC2 remain **OPEN**.
Companion checker:
`check_q3_two-two-one-one_g56_rankdrop.py`.

This checkpoint treats only the two legal rank-drop compatibility strata from
note 24: `S=k+l=1`, with the absolute double-root position `a=0` or `a=-1`.
It reconstructs the literal packet, retains the free `J2/J3` parameter, and
derives the first two later contact coefficients at both double roots. It
does not use the generic `S != 1` interpolation and does not claim closure of
the rank-drop chart.

## Rank-drop packet and legal factors

After the legal weighted scaling `h=1`, write `p=P=k*l`, `T=b^2`, and let
`r=C1` be the remaining free packet coefficient. At `S=1`, the simple-root
separation factor is `1-4*p`; separation from the two double roots is `p`.
The two `J2/J3` equations at roots `a,a+1` have rank three over
`Q(p,b)`, and their augmented compatibility is exactly
`a*(a+1)=0` on `b*p != 0` (note 24). The two resulting solutions are

```text
a=0:
  C0 = b^2/(4*p),       C1 = r,       C2 = 2*p-r+2,
  d0 = -b*r/(2*p) + b^3/(8*p^3),
  lambda = -b*L0/(8*p^3),   L0 = 8*p^3 + 4*p^2*r - T;

a=-1:
  C0 = b^2/(4*p),       C1 = r,       C2 = -2*p+r-2,
  d0 =  b*r/(2*p) + b^3/(8*p^3),
  lambda =  b*Lm/(8*p^3),   Lm = 8*p^3 + 4*p^2*r + T.
```

Thus the legal saturation divisor in either stratum is

```text
D = T*p*(1-4*p)*L,                                  (1)
```

where `L` is `L0` or `Lm`. Here `T` retains `b != 0`, `p` retains
double/simple-root separation, `1-4*p` retains separation of the two simple
roots, and `L` retains `lambda != 0`. The contact calculation divides only by
the local quadratic coefficient `p`; no `1-S`, `a`, `a+1`, `1-4*p`, or
leakage factor is divided out.

## Exact later contacts

For a local root, write

```text
Psi(s,x)=A(x)+s*B(x)+s^2*C(x)+s^3*D(x)+s^4*E(x),
x=t1*s+t2*s^2+t3*s^3+...
```

with `W=[x^2]A`, `q=[x]B`, and `A3=[x^3]A`. The checker solves

```text
t1 = -q/(2*W),
t2 = -(3*A3*t1^2 + 2*b*t1 + [x]C)/(2*W),
```

and solves the coefficient of `s^3` in `Psi_x=0` for `t3` when computing
`g6`. Since `G=(4-s*d/ds)Psi`, it uses
`g_n=(4-n)*[s^n]Psi` on this stationary graph. This is an exact formal
coefficient calculation; the omitted critical-graph error is beyond the
displayed order.

After removing nonzero scalar factors, the `g5` equations are the following
primitive polynomials in `(p,r,T)`.

```text
a=0, root a:
  Q50 = 64*p^6 + 128*p^5*r + 48*p^4*r^2
        -16*p^4*T -96*p^3*T -72*p^2*r*T +27*T^2;

a=0, root a+1:
  Q51 = 192*p^6 + 192*p^5*r + 48*p^4*r^2
        +16*p^4*T -144*p^3*T -72*p^2*r*T +27*T^2;

a=-1, root a:
  Qm50 = 192*p^6 + 192*p^5*r + 48*p^4*r^2
         -16*p^4*T +144*p^3*T +72*p^2*r*T +27*T^2;

a=-1, root a+1:
  Qm51 = 64*p^6 + 128*p^5*r + 48*p^4*r^2
         +16*p^4*T +96*p^3*T +72*p^2*r*T +27*T^2.
```

The `g5` rational coefficients have the legal numerator factor `b` and
denominator supported on `p^7`. The primitive `g6` numerators have denominator
supported on `p^9` and no additional packet divisor. Their exact fingerprints
(total degree, number of terms, `(deg_p,deg_r,deg_T)`) are

```text
             root a                 root a+1
a=0, g5     (6,7,(6,2,2))          (6,7,(6,2,2))
a=0, g6     (9,13,(8,3,3))         (9,14,(9,3,3))
a=-1, g5   (6,7,(6,2,2))          (6,7,(6,2,2))
a=-1, g6   (9,14,(9,3,3))         (9,13,(8,3,3)).       (2)
```

## Bounded characteristic-zero saturation

For each of `a=0,-1`, the checker constructs the exact systems over
`Q[z,T,p,r]`

```text
Q5_a=0, Q5_(a+1)=0, z*D-1=0,                         (3)
```

and then appends both primitive `g6` equations. The first system returns the
non-unit msolve output `[1, 4, -1, []]:` in both strata, so it is recorded as
OPEN rather than interpreted as either an exclusion or a survivor. The
four-contact system returns

```text
a=0:   [-1]
a=-1:  [-1].
```

Therefore, at the exact finite scope of (1)--(3), no legal point has both
`g5` and `g6` zero at both double roots. Equivalently, once both necessary
`g5` equations hold, at least one of the two displayed `g6` coefficients is
nonzero. This is a later-contact filter only: the budget input forces both
`g5` equations, but does not by itself force both `g6` equations. The
remaining rank-drop problem can therefore include a `(g5_a,g6_a)` versus
`(g5_(a+1),g6_(a+1))` asymmetric contact allocation and remains OPEN.

## Scope and verification

This note covers the literal packet-13 q=3 `[2,2,1,1]` two-double-zero
stratum on `S=1`, separately at `a=0` and `a=-1`, under the fixed 24-unit
budget and nonzero leakage/submersion assumptions inherited from notes 22--24.
It does not close either rank-drop stratum, classify the g5-only algebraic
locus, treat generic `S != 1`, address other multiplicity profiles, or imply
anything for unrestricted JC2. No generic-dimension, finite-field, or
translation-covariance inference is used.

```text
python3 research/r30-general-polar-rules/check_q3_two-two-one-one_g56_rankdrop.py
```
