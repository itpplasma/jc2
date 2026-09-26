# q=2 even diagonal: exact top weight face and its Jacobian contribution

25 September 2026. This is a conditional coefficient-array result for the
fixed chart `q=2,e=1,beta(w)=w^2`, the terminal diagonal `R=d` with even
`d>=4`, `G=gcd(d,R)>=3`, and `p=dh`, `s=dk` for coprime `h,k>=2`. Both
source outputs have positive degree. It does not assert chart admission,
identify source and cover fields, or prove a full Keller-pair obstruction.

## Exact two-root classification

For either source polynomial `F(X,Y)=sum_(a,j) c_(a,j)X^aY^j` of
`Y`-degree `D`, write

```text
C_(nu,F)(z) = sum_(2a-j=nu) c_(a,j) z^j.
```

The reviewed exact membership criterion is imposed on this whole polynomial
at each weight, not on its individual monomials:

```text
C_(nu,F)(-z)=(-1)^nu C_(nu,F)(z),
(z+1)^ceil(nu/2) | C_(nu,F)(z)   for nu>0.
```

The first condition transports the required multiplicity at `z=-1` to the
same multiplicity at `z=+1`. Consequently

```text
(z^2-1)^ceil(nu/2) | C_(nu,F)(z)   (nu>0).
```

Since `deg C_(nu,F)<=D`, weights `nu>D` vanish. For the highest weight
`nu=D`, with `D` even, the two root multiplicities consume the entire degree:

```text
C_(D,F)(z)=c_D (z^2-1)^(D/2),   c_D=[X^D Y^D]F != 0.
```

This is the unique possible highest-weight polynomial, and each root has
exact multiplicity `D/2`. In particular, with `a=alpha*rho^h`,
`b=gamma*rho^k`, `lambda=lc_X(rho)`, `a0=alpha*lambda^h`, and
`b0=gamma*lambda^k`, the two faces are

```text
C_(p,P)(z)=a0(z^2-1)^(p/2),
C_(s,Q)(z)=b0(z^2-1)^(s/2).
```

For completeness, the adjacent positive weights have the following exact
form. If `nu=p-2r>0`, then

```text
C_(nu,P)(z)=(z^2-1)^(p/2-r) E(z),
E even, deg E<=2r.
```

If `nu=p-(2r+1)>0`, then

```text
C_(nu,P)(z)=(z^2-1)^(p/2-r) E(z),
E odd, deg E<=2r.
```

The same formulas hold with `p,P` replaced by `s,Q`. In the odd case `r=0`
the only such `E` is zero, so `C_(p-1,P)=0` and `C_(s-1,Q)=0`. Thus the
coefficient `A` of `Y^(p-1)` has degree at most `p-2`, and `B` has degree at
most `s-2`. The even adjacent face `nu=p-2` has a two-dimensional residual
factor `E`; it does not determine all lower coefficients.

## The highest faces are powers of one polynomial

Let `S=X(1-XY^2)`. Reading the coefficients of `C_(p,P)` by the exponent
`j` gives the complete maximal-weight part of `P`:

```text
P_face = sum_(2a-j=p) c_(a,j)X^aY^j
       = (-1)^(p/2) a0 S^(p/2).
```

Similarly `Q_face=(-1)^(s/2)b0 S^(s/2)`. This uses the multiplicities at
both weight roots; requiring divisibility at only one root would leave an
arbitrary cofactor and would not imply this form. The two faces are powers
of the same `S`, so their Poisson bracket vanishes identically:

```text
{P_face,Q_face}=0,   {F,G}:=F_X G_Y-F_Y G_X.
```

This is the exact contribution of the forced highest faces to every source
Jacobian coefficient, including the first row beyond the top two.

## First still-unconstrained source Jacobian row

Write the same full source arrays as

```text
P=aY^p + A Y^(p-1) + C Y^(p-2) + ...,
Q=bY^s + B Y^(s-1) + D Y^(s-2) + ... .
```

The coefficient of `Y^(p+s-1)` in `{P,Q}` is `s a'b-pab'`, which vanishes
because `a=alpha*rho^h`, `b=gamma*rho^k`, `p=dh`, and `s=dk`. The reviewed
first-subleading row at `Y^(p+s-2)` is

```text
(s-1)a'B + s b A' - p a B' - (p-1)A b' = 0.
```

The next row, at `Y^(p+s-3)`, is the first still-unconstrained source
Jacobian coefficient:

```text
J2 = (s-2)a'D + (s-1)A'B + s b C'
     - p a D' - (p-1)A B' - (p-2)C b' = 0.       (J2)
```

Here `p+s-3>0`, so the right side is zero for a constant Jacobian. In the
top-face truncations the relevant coefficients are

```text
a_face=a0 X^p,   A_face=0,   C_face=-(p/2)a0 X^(p-1),
b_face=b0 X^s,   B_face=0,   D_face=-(s/2)b0 X^(s-1).
```

Their contribution to `J2` is exactly

```text
(p*s/2)*a0*b0*X^(p+s-2)
  * (-(s-2) -(p-1) +(p-2) +(s-1)) = 0.
```

Equivalently this cancellation is the `Y^(p+s-3)` coefficient of
`{P_face,Q_face}=0`. The highest face therefore supplies no forced
nonzero term in `J2`; the residual equation depends on lower-weight parts.
This does not say the full `J2` equation is automatic for arbitrary lower
coefficients.

## Surviving control and precise limit

For the allowed subcase `rho=lambda X^d`, the two face polynomials themselves
have the stipulated leading coefficients, satisfy all q=2 membership rows
(each has just its classified highest weight), and have zero Jacobian. They
realize the face classification and show that the highest-face/J2 mechanism
alone cannot force a contradiction. They are a zero-J control, not a Keller
pair: the required constant `kappa!=0` fails. For general `rho`, the
classification of the highest-weight face remains valid, but this control
does not realize its lower coefficients.

The full arrays must still satisfy later Jacobian rows and the nonzero
constant row together with all remaining weight conditions. The permitted
exception `rho=c(X-xi)^d` from the previous `Z` equation and the `Z=0`
branch are both retained; no root-multiplicity condition is imposed on each
monomial. The fields remain `K_source=C(w^2,Y) subsetneq K_cover=C(w,Y)`.

Inputs: reviewed [q=2 degree-family result](../../../W16/q2-weight-degree-family-20260925/result.md),
[q=2 residual control](../../../W16/q2-weight-residual-control-20260925/result.md),
and [nonpower third-row result](../diagonal-nonpower-third-row/result.md).
