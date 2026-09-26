# Quintic-simple: exact R3 and R20 same-array slices

25 September 2026. **Scoped narrowing; no R20 compatibility verdict.** This
packet keeps the fixed `(d,h,k,a,b)=(4,3,2,2,5)` family and the reviewed
corrected-J2 gate locus. It records the first lower power recurrence and the
exact endpoint-sensitive `R20` expression. The gate's forced `G2` passes the
two leading `H^G_4` coefficient conditions, but the remaining R20 equation
has not been solved together with the earlier rows and full membership.

## Fixed gate data

Let

```text
x=s-2, y=s-5, rho=x^5*y, p=12, q=8, w=6, D=18,
A0=rho^6, B0=rho^4, G0=rho^3,
H=rho*J, K=12*J^2+rho*L,
```

where `J` is monic of degree 10, `L` has degree 14,
`L_14=30`, `L_13=60*H_15+1350`, and all lower coefficients of `L` are
free. Keep `eta!=0`, `kappa=-2*eta`, and
`Z=eta*(2*x+3)/(27*x^4)`. The reviewed first two coefficient layers are

```text
A1=12*rho^4*J,       B1=8*rho^2*J,
A2=36*rho^2*J^2+rho^3*L,
B2=8*J^2+(2/3)*rho*L,
G1=6*rho*J+rho^3*Z.
```

These formulas retain both roots and the original membership coordinate `s`.
No endpoint coefficient is assigned independently to `G`.

## First untested lower power recurrence

Use `R_m=[z^m](B(z)^3-A(z)^2)`, with the same coefficient arrays. Direct
convolution gives

```text
R3=3*B0^2*B3+6*B0*B1*B2+B1^3-2*A0*A3-2*A1*A2
  =rho^6*(3*rho^2*B3-2*A3+32*J^3+8*rho*J*L).
```

Thus `R3=0` is equivalent to

```text
A3=(3/2)*rho^2*B3+16*J^3+4*rho*J*L.
```

For every polynomial `B3`, this assigns a polynomial `A3`. If `deg(B3)<=18`,
then `deg(A3)<=30`, matching the individual coefficient degree bounds from
the literal carrier. So the first next power row has no divisibility
obstruction on the reviewed gate locus. This does not verify the next
membership rows `H^P_9,H^Q_5` or the following power row `R4`.

## The actual R20 endpoint equation

Write `P=sum_(ell=0)^12 a_ell(s)t^ell` and
`Q=sum_(ell=0)^8 b_ell(s)t^ell`, so `A_i=a_(12-i)` and `B_j=b_(8-j)`.
The same-array power row is exactly

```text
G2=[z^20](B^3-A^2)=[t^4](Q^3-P^2)
 =3*b0^2*b4+6*b0*b1*b3+3*b0*b2^2+3*b1^2*b2
  -2*a0*a4-2*a1*a3-a2^2.
```

Both ordinary bottom endpoints `a0,b0` remain present. This is the first
omitted coupling with the corrected-J2 solution

```text
G2_J2=L/2+5*rho*J*Z+C*rho^2,  C in C.
```

It is not an independent choice of `G2`: the displayed convolution must
equal this polynomial on coefficients of the same `P,Q`.

## Exact top-membership comparison and first gap

If `P,Q` satisfy all literal membership rows, then `W=Q^3-P^2` lies in the
same ring. Its `H^W_4` row is

```text
s^4*G2-5*s^2*G1+15*G0 has degree at most 16.
```

Let `j9=[s^9]J`. Exact expansion on the full gate locus gives

```text
[s^14]G2_J2=15,
[s^13]G2_J2=30*j9+225+(10/27)*eta,
[s^16]G1=6,
[s^15]G1=6*j9-90+(2/27)*eta,
[s^18]G0=1,  [s^17]G0=-45.
```

Therefore the coefficients of degrees 18 and 17 in the `H^W_4` expression
vanish identically. The corrected-J2 family meets these two leading
membership conditions for every `J,L,eta,C`; they do not obstruct the R20
coupling. The lower coefficients of the displayed R20 convolution, all
earlier power rows `R4,...,R19`, and the remaining literal membership rows
have not been eliminated. In particular, this packet proves neither a
same-array R20 survivor nor an R20 obstruction.

**First unresolved bridge:** solve the exact same-array coefficient equation
above while retaining `R4,...,R19`, every `H^P_j,H^Q_j`, both endpoint
coefficients, and `eta!=0`; only then can later shifted rows be tested.

## Controls, check, and boundary

The reviewed unbounded delta-one control has `kappa=0`; it cannot supply the
retained forcing. The reviewed resonant simple-root finite-prefix control is
a different root profile and fails a later power row and Jacobian row. Neither
is used as evidence for this two-root locus.

Run:

```sh
python3 research/jobs/W16/delta-one-survivor-lifts/quintic-simple/children/r20-g2-compat-20260925/verify_r20_slice.py
```

The verifier checks the symbolic R3 recurrence, independently checks the
`z`-array to ordinary-`t` R20 coefficient map on exact fixtures, verifies the
full-family `H^W_4` leading cancellations, and includes mutations of R3, R20,
and the cap coefficient. Every computation is exact rational polynomial
arithmetic and completes under 120 seconds. Fresh independent review is
required before any integration or promotion. No graph, queue, PLAN, or other
shared state was changed.
