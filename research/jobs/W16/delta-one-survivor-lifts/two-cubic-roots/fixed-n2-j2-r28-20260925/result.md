# Fixed n=2: exact same-array obstruction before R28

25 September 2026. For the continuation-family construction at `n=2`, `a=2`,
`b=5`, take the stated normalization

```text
R=(s-2)^3(s-5)^3, A0=R^4, B0=R^10, G0=R^7,
p=8, q=20, w=14, D=26, lambda=1, kappa=-4,
A1=8(s-2)^2(s-5)^2 s^18.
```

This is an instance of the construction (`H=s^18`); more generally its stipulated
`H(2)H(5)!=0` gives `ord_2(A1)=ord_5(A1)=2`. All coefficient arrays below
are the actual finite arrays
`A(z)=sum_(i=0)^8 A_i z^i`, `B(z)=sum_(i=0)^20 B_i z^i`,
`G(z)=sum_(j=0)^14 G_j z^j` in the same power and Jacobian identities.

## The R2/J2 and membership subsystem is compatible

The first rows determine

```text
B1=(5/2) R^6 A1,
Z=-4(s-7/2)/(9(s-2)^2(s-5)^2),
G1=R^7 Z+(7/4)(G0/A0)A1.
```

Writing `A2` for the unrestricted polynomial coefficient, `R2` fixes

```text
B2=(5/2)R^6 A2+(15/8)R^2 A1^2.
```

Exact Laurent coefficient elimination in the two literal rows gives the joint
locus

```text
A2(s)=c0+c1*s+...+c18*s^18+1568*s^19+28*s^20,
with arbitrary c0,...,c18 in Q.
```

There are no terms of degree above 20. Substitution in `R2`, `J1`, `J2`,
`H^P_6`, and `H^Q_18` is checked exactly in `verify_fixed_n2.py`. For example,
`A2=1568*s^19+28*s^20` is a simultaneous low-row survivor. Its `J2` coefficient
is the polynomial

```text
G2=R^6 * ( (13/8) A1*Z/R^3 + (21/32) A1^2/R^7 + (7/4) A2/R^3 ).
```
The last summand is the actual `A2` contribution to `J2`; it is not an
independent choice of `G2`.

## Exact empty-locus certificate from R4

Every complete array must also satisfy `R4=0`, since `4<D=26`. Work in the
local Laurent series field at `s=2`, writing `x=s-2`. Here

```text
ord_x(A0)=12, ord_x(A1)=2, ord_x(B0)=30,
ord_x(A1/A0)=-10.
```

Because `B0^2=A0^5` and `B/B0` has constant coefficient 1, the same-array
power rows `R1` through `R4` force, in `Q(s)[[z]]`,

```text
B/B0 = (A/A0)^(5/2),
[z^4](B/B0) = (5/2)x4 +(15/4)x1*x3 +(15/8)x2^2
                       +(15/16)x1^2*x2 -(5/128)x1^4,
where xi=Ai/A0.
```
For arbitrary polynomial `A2,A3,A4`, their local orders satisfy
`ord(xi)>=-12` for `i=2,3,4`. Thus the unique lowest-order term in this
coefficient is `-(5/128)x1^4`, of order `-40`; all other displayed terms have
orders at least `-32`. Multiplication by `B0` gives `ord_x(B4)=-10`, which is
impossible for the actual polynomial coefficient `B4`.

This obstruction is independent of every choice of `A2,A3,A4` and therefore
of the membership parameters `c0,...,c18`. The exact requested system is empty
already at `R4`; in particular no choices of the remaining actual coefficients
can satisfy the later row

```text
R28:  sum_(i=8)^20 B_i*B_(28-i)
      - sum_(i1+...+i5=28, 0<=i1,...,i5<=8) A_i1*...*A_i5 = G2.
```
Here `R28` is the required `[z^28]` coefficient of `B^2-A^5=z^26 G`, not a
free `G2`. It cannot be reached by a polynomial array because the earlier
mandatory row already has no solution.

## Scope

This is a finite exact exclusion for the fixed `n=2`, `a=2`, `b=5` member (and
indeed any member of this displayed `H(2)H(5)!=0` family, by the same local
orders). It does not exclude different first jets with larger root orders,
other `n`, or the broader W16/JC2 problem. The membership and `J2` subsystem
alone has survivors; the obstruction is the mandatory same-array power row
`R4`.
