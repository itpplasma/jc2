# Simple-root R3/E4 coupling at the nonzero top-support row

25 September 2026. **Scoped root-Taylor continuation; the full array remains
open.** This packet couples the exact R3 and E4 rows to the reviewed support
coefficient in the same polynomial arrays. It preserves the selected
`q_chart=1,n=3,beta=s` simple-root carrier, arbitrary marked root `a`, and
even source-surviving `d=2m>=6`; `x=s-a` is used only for local Taylor
coefficients. Membership remains in the original coordinate `s`.

## Fixed rows and notation

Specialize to the resonant `(h,k)=(2,3)` case. Then

```text
p=4m, q=6m, w=2m+2, D=10m-2,
A0=alpha*x^(2m), B0=beta*x^(3m), G0=gamma*x^(m+1),
alpha*beta*gamma != 0.
```

Write `c_{i,r}=[x^r]A_i(a+x)` and `g_{j,r}=[x^r]G_j(a+x)`. Since
`D>=28`, R1--R3 are exact zero power rows. Their lambda-cancelled formulas
through R3 are

```text
B1 = (3/2)(B0/A0) A1,
B2 = (3/2)(B0/A0) A2 + (3/8)(B0/A0^2) A1^2,
B3 = (3/2)(B0/A0) A3 + (3/4)(B0/A0^2) A1*A2
     - (1/16)(B0/A0^3) A1^3.
```

The reviewed first-row identity is
`G1=G0*((m+1)/(2m))*A1/A0+(eta/sigma)*G0`.
The nonzero support row is exactly
`g_{0,m+1}=gamma`, since `L=1` and `[t^w]W=G0`.

## The exceptional `m=3, ord(A1)=4` branch is locally compatible

Let `A1=c1*x^4+O(x^5)`, `c1!=0`. Then
`G1=g2*x^2+O(x^3)`, where `g2=2*gamma*c1/(3*alpha)`. Put
`c2=c_{2,2}`, `g20=G2(a)`, and `a30=A3(a)`. Extracting the exact
coefficients `x^5` of E2, `x^3` of E3, and `x` of E4 gives

```text
36*alpha*g20 + 4*gamma*c1^2/alpha - 24*gamma*c2 = 0,
24*c1*g20 - 4*gamma*c1*c2/alpha - 36*gamma*a30 = 0,
12*c2*g20 - 12*gamma*c1*a30/alpha = 0.
```

R2/R3 make the corresponding right sides vanish to these orders. The
three equations have the unique solution

```text
c2  = c1^2/(3*alpha),
g20 = gamma*c1^2/(9*alpha^2),
a30 = c1^3/(27*alpha^2).
```

All three coefficients are nonzero. R3 then gives
`[x^3]B3=35*beta*c1^3/(144*alpha^3)`. At the support order `x^3`, E4 has
the term `-32*gamma*[x^0]A4`; its other terms and this R3 right side only
set a value for `[x^0]A4`. For example, setting the other not-yet-used
Taylor coefficients in E4's `x^3` coefficient to zero gives

```text
[x^0]A4 = -35*kappa*beta*c1^3/(2304*gamma*alpha^3).
```

Thus the selected R2/R3 and E2/E3/E4 root coefficients admit a nonzero
support coefficient in this branch. This is a root-Taylor compatibility
control only; it is not a full coefficient array or membership control.

For the other `m=3` survivor, `ord(A1)>=5` or `A1=0`, the exact rows E2 at
`x^5` and E4 at `x` give
`36*alpha*G2(a)-24*gamma*c_{2,2}=0` and
`12*c_{2,2}*G2(a)=0`. Hence `c_{2,2}=G2(a)=0`; E3 at `x^3` then gives
`A3(a)=0`. R3 still leaves the E4 support-order equation to determine
`A4(a)`.

## Additional valuation narrowing for `m>=4`

Use the reviewed survivor `ord(A1)>=m+2` or `A1=0`, together with
`ord(A2)>=2`. E2 at `x^(m+2)` has the sole possible coefficient
`-2*(2m-3)*(m+1)*gamma*c_{2,2}`, so `c_{2,2}=0`.

For `m=4`, E2 at `x^7` and E4 at `x^2` reduce to
`64*alpha*g20-40*gamma*c_{2,3}=0` and `24*c_{2,3}*g20=0`, hence
`c_{2,3}=g20=0`. For every `m>=5`, E2 at `x^(m+3)` has sole coefficient
`-4*(m-2)*(m+1)*gamma*c_{2,3}`, hence `c_{2,3}=0`.

If `m>=6` and the remaining valuation is exactly `ord(A1)=m+2`, set
`c1=[x^(m+2)]A1!=0` and `g3=[x^3]G1=gamma*(m+1)*c1/(2m*alpha)`. E2 at
`x^(m+4)` and E3 at `x^6` give

```text
(2m-5)*(-2*(m+1)*gamma*c_{2,4} + (m-1)*c1*g3) = 0,
2*(5-2m)*c_{2,4}*g3 = 0.
```

The first forces `c_{2,4}=(m-1)*c1^2/(4m*alpha)!=0`; the second is
impossible. Therefore, for every integer `m>=6`, every marked `a`, and
every same-array candidate in the stated carrier with the reviewed leading
forms and nonzero constant Jacobian, the subbranch
`ord_a(A1)=m+2` is excluded. The remaining cases there have
`ord_a(A1)>=m+3` or `A1=0`. This is a necessary-row exclusion, not an
exclusion of the full simple-root branch.

## Why the support row does not separate the remaining arrays

For every `m>=3`, R3 gives

```text
[x^m]B3 = beta*(3*A3(a)/(2*alpha)
          + 3*[x^(2m)](A1*A2)/(4*alpha^2)
          - [x^(4m)]A1^3/(16*alpha^3)).
```

In E4's `x^m` coefficient, the `(i,j)=(4,0)` term contributes exactly
`-(p-4)*(m+1)*gamma*[x^0]A4`; its `A4'*G0` part starts at `x^(m+1)`.
Writing `C_m` for the `x^m` coefficient of the other E4 left-hand terms,
the exact row is

```text
C_m - (p-4)*(m+1)*gamma*[x^0]A4 = 2*kappa*[x^m]B3.
```

The denominator `(p-4)*(m+1)*gamma` is nonzero, so this row determines
`A4(a)` from the other coefficients. It does not force the reviewed
nonzero support coefficient `gamma` to vanish. R3/E4 therefore leave the
first gap at extending these local coefficients through the remaining
power rows, all Jacobian rows, and the literal `H^P_j,H^Q_j` membership
rows for the same pair. No chart/source admission or W16 conclusion follows.

## Verification and provenance

`verify_coupling.py` reconstructs the stated Taylor coefficients from the
exact E and R formulas, solves the `m=3,v=4` system over rationals in its
parameters, checks the `m=4` split and samples the uniform integer factors
and support coefficient for `m=3,...,12`. This is an exact arithmetic
cross-check of the coefficient extraction; the uniform factors are proved
in the displayed formulas. Frozen inputs, hashes, and base commit are in
`freeze.json`. This continuation has not received independent review.
