# Same-array R20 coupling survives on the corrected quintic-simple gate

25 September 2026. **ROW-LEVEL SURVIVOR; full array unresolved.** On the
fixed `(d,h,k,a,b)=(4,3,2,2,5)` slice, the polynomial supplied by corrected
J2 can equal `[z^20](B^3-A^2)` on the reviewed top-cap-compatible gate locus.
A single coefficient array also meets the next power row `R3=0`; it can be
aligned with the already fixed `G0,G1` coefficients. This does not solve the
intervening rows `R4,...,R17` or establish a full array.

## Hypotheses and reviewed gate locus

Use the selected `q_chart=1,n=3,beta=s` carrier and keep the marked coordinate
`s` and roots `2,5` fixed. Set

```text
x=s-2, y=s-5, rho=x^5*y,
(d,h,k,p,q,w,D)=(4,3,2,12,8,6,18), lambda=1,
A0=rho^6, B0=rho^4, G0=rho^3.
```

The coefficient field is `C`, and all arrays have coefficients in `C[s]`.
The reviewed full-A1 corrected-J2 gate locus is parameterized by

```text
H=rho*J,       J monic of degree 10,
A1=12*rho^4*J, B1=8*rho^2*J,
K=12*J^2+rho*L,
A2=36*rho^2*J^2+rho^3*L, B2=8*J^2+(2/3)*rho*L,
Z=eta*(2*x+3)/(27*x^4), G1=6*rho*J+rho^3*Z, kappa=-2*eta,
eta in C^*.
```

The top caps require

```text
deg(L)=14, L_14=30, L_13=60*H_15+1350;
```

all lower coefficients of `L` are arbitrary in `C`. These are the reviewed
conditions from `qcap-j2-correction`, `r2-top-cap`, and `j2-full-a1-family`;
no root is identified with `s=0`.

## Corrected-J2 value of G2

For this slice, the corrected same-pair J2 row has right side
`6*kappa*B0*B1`. With

```text
F2=5*A1'*G1-11*A1*G1' + 6*A2'*G0-10*A2*G0' - 6*kappa*B0*B1,
```
the reviewed normal form is

```text
F2/(A0*G0)=M'+(rho'/rho)*M,
M=6*A2/A0-(3/2)*(A1/A0)^2+5*(A1/A0)*Z.
```

Writing `G2=(G0/12)*M+gamma*rho^2`, where the second term is the integration
constant, gives the exact simplification

```text
G2 = L/2 + (5*eta/27)*x*y*(2*x+3)*J + gamma*rho^2,
gamma in C.
```
Indeed `A1/A0=12*J/rho^2` and
`A2/A0=36*J^2/rho^4+L/rho^3`, so the `J^2/rho^4` terms in `M` cancel.
This `G2` is polynomial for every listed parameter choice; it has degree 14
and leading coefficient 15. The only exception in the parameter range is
`eta=0`, which is excluded because the same pair requires `kappa!=0`.

## Same-array R20 assignment

Let `A(z)=sum_(i=0)^12 A_i z^i` and `B(z)=sum_(i=0)^8 B_i z^i`. Define
`Avee(u)=u^12*A(s,1/u)` and `Bvee(u)=u^8*B(s,1/u)`. Since `D+2=20` and
`w-2=4`,

```text
[z^20](B^3-A^2)=[u^4](Bvee^3-Avee^2)
 =3*B8^2*B4+6*B8*B7*B5+3*B8*B6^2+3*B7^2*B6
  -(2*A12*A8+2*A11*A9+A10^2).
```

Keep the displayed `A0,A1,A2,B0,B1,B2` and the corrected-J2 `G2`. In these
same arrays choose

```text
A8=-G2/2, A9=A10=A11=0, A12=1,
B4=B5=B6=B7=0, B8=1.
```
Then `[z^20](B^3-A^2)=G2` exactly. Both arrays retain their required
`z`-degrees 12 and 8. The assignment does not change the reviewed first and
second P/Q top-cap rows or the G2 top-cap row: those rows involve only the
already fixed coefficients through `A2`, `B2`, and `G2`.

## Next mandatory power row R3

The next row in increasing `z` degree is

```text
R3=[z^3](B^3-A^2)
 =3*B0^2*B3+6*B0*B1*B2+B1^3-2*A0*A3-2*A1*A2.
```
Substitution of the gate-locus formulas reduces this to

```text
R3=rho^6*(3*rho^2*B3-2*A3+32*J^3+8*rho*J*L).
```
Thus it is soluble over `C[s]`: set `B3=0` and
`A3=16*J^3+4*rho*J*L`. This does not change the R20 coefficient above.

For consistency with the already fixed coefficients `G0,G1`, the same array
may also take `A4=A5=0`,

```text
A6=(3*B2-G0)/2, A7=-G1/2,
```
with `B3=0`. Direct coefficient extraction then gives `R18=G0` and
`R19=G1`, while the assignments for `A8,...,A12,B4,...,B8` give `R20=G2`.
The verifier checks `R0,R1,R2,R3,R18,R19,R20` on these single arrays.

## Boundary

Rows `R4,...,R17` are not checked. Neither the remaining power rows, lower
literal membership rows, nor ordinary-`t` endpoints are solved. The displayed
array is therefore a same-array coefficient-level survivor, not a full pair,
profile-wide result, source admission, W16 closure, or JC2 conclusion. The
The closest hostile all-K control fixes the earlier first-layer factor
`H=s^16`; it lies outside this gate locus because `rho` does not divide `H`.
