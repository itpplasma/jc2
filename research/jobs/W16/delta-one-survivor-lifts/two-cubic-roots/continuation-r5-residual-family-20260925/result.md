# Two-cubic residual orders: low-layer family through R4, first failure at R5

25 September 2026. Exact characteristic-zero continuation of the reviewed
uniform R4 obstruction. For every integer n>=2 and distinct marked roots a,b,
there is a cap-compatible first jet in the residual range
`ord_a(A1)=ord_b(A1)=N=ceil(9n/4)` satisfying the exact same-array
`R1,R2,J1,J2,H^P_(p-2),H^Q_(q-2)` rows. It also extends through the power
rows R3 and R4. The first next power row R5 cannot hold for any polynomial
A2,A3,A4,A5 with that first jet. Thus the residual range is nonempty at the
low-layer level, but this constructed family is not a full-array survivor.

## Frozen two-cubic carrier and construction

Use the same selected carrier, marked coordinate s, and constants as the
reviewed setup, with

```text
R=(s-a)^3(s-b)^3, S=a+b, Delta=b-a, m=(a+b)/2,
A0=R^(2n), B0=R^(5n), G0=R^(3n+1),
p=4n, q=10n, w=6n+2, D=14n-2, n>=2, Delta!=0.
```

For this witness take alpha=beta=gamma=lambda=1 and kappa=-2n, so the
normalization beta^2=lambda*alpha^5 holds and eta=-kappa/(2n)=1. Set

```text
N=ceil(9n/4), M=ceil((3n-3)/2), ell=12n-2-2N,
H=(s-m)^ell,
A1=p*(s-a)^N*(s-b)^N*H.
```

Here ell>=0, H is monic, and H(a)H(b)!=0. Thus A1 has the exact top P
cap (degree 12n-2 and leading coefficient p), and exact orders N at both
roots. Since N>=M, the reviewed necessary-and-sufficient J2 polynomiality
criterion is satisfied. Define

```text
Z=-4*(s-m)/(Delta^2*(s-a)^2*(s-b)^2),
G1=G0*Z+(w/p)*(G0/A0)*A1,
c1=[s^(12n-3)]A1,
A2=p*(p-1)/2*s^(12n-4)
   +((p-1)*c1+3*n*p*(p-1)*S)*s^(12n-5),
B1=(5/2)*R^(3n)*A1,
B2=(5/2)*R^(3n)*A2+(15/8)*R^n*A1^2.
```

This A2 is the minimal polynomial choice on the exact joint top-membership
locus: it gives `deg K_P<=3p-2` for
`K_P=s^4 A2-(p-1)s^2 A1+p(p-1)/2 A0`. The Q-side row uses
`K_Q=s^4 B2-(q-1)s^2 B1+q(q-1)/2 B0`. Direct multiplication using
`[s^(12n-4)]A2=p(p-1)/2` and the displayed next coefficient gives

```text
[s^(3q-4)]B2 = 5*n*(10*n-1),
[s^(3q-5)]B2 = 5*(10*n-1)*(c1-6*n^2*S)/2,
[s^(3q-3)]B1 = 5*(c1-36*n^2*S)/2,
[s^(3q-1)]B0 = -15*n*S.
```
The degree `3q` coefficient of K_Q is
`5*n*(10*n-1)-q*(q-1)/2=0`. Its degree `3q-1` coefficient is

```text
5*(10n-1)*(c1-6n^2*S)/2
 -(10n-1)*5*(c1-36n^2*S)/2
 -75*n^2*(10n-1)*S = 0.
```
Thus `deg K_Q<=3q-2` exactly.

The same-array J2 polynomial is

```text
G2=R^(3n)*((6n+1)/(4n)*A1*Z/R^(2n-1)
          +(w/p)*(n+1)/(4n)*A1^2/R^(4n-1))
   +(w/(4n))*R^(n+1)*A2.
```

The exact derivative identity in the reviewed family packet verifies J2 for
this G2; N>=M clears the local poles at both marked roots. R1,R2,J1 and both
stated H rows follow from the same coefficient formulas. No independent
rootwise ledger or reassigned array is used.

## Same-array power-row boundary

Let `x_i=A_i/A0` in `C(s)` for any hypothetical continuation of this same
array, and expand

```text
B/B0=(1+sum_(i>=1) x_i*z^i)^(5/2).
```

Because `D=14n-2>5`, the rows R1 through R5 are unshifted coefficients of
this identity. For every polynomial A_i and either marked root r,
`ord_r(x_i)>=-6n` for i>=2, while `ord_r(x_1)=nu-6n`, where
`nu=ord_r(A1)`.

At degree 4, the coefficient is

```text
(5/2)x4+(15/4)x1*x3+(15/8)x2^2+(15/16)x1^2*x2-(5/128)x1^4.
```

For `nu=N>=9n/4`, all five terms after multiplication by `B0` have
nonnegative order; specifically the x1^4 term has order `4N-9n>=0`.
Thus the constructed family extends through R4 with polynomial B1,...,B4.

At degree 5, the `x1^5` term has coefficient
`binom(5/2,5)=3/256`. For `nu=N<3n`, it is uniquely lowest among all other
monomials in the degree-five coefficient: each other partition replaces at
least one x1 factor by some x_i, i>=2, whose order is bounded below by
-6n. The strict gaps reduce to `6n-2N>0` (for x1^3*x2),
`12n-4N>0` (x1*x2^2), `12n-3N>0` (x1^2*x3),
`18n-5N>0` (x2*x3), `18n-4N>0` (x1*x4), and
`24n-5N>0` (x5). All hold because `N=ceil(9n/4)<3n` for n>=2.
Consequently the exact leading order of the forced coefficient is

```text
ord_r(B5)=ord_r(B0)+5*ord_r(x1)=5N-15n<0.
```

No choice of polynomial A2,A3,A4,A5 can cancel this unique lowest term.
Therefore R5 is the first next power row that blocks this explicit residual
family, despite its exact low-layer and R1-R4 compatibility. This does not
prove every possible residual first jet is blocked by R5; other residual
families and all lower membership rows/endpoints remain unclassified.

## Verification and limits

`verify_residual_r5.py` checks the exact rational sample n=2 with
(a,b)=(-1,2): low R2/J1/J2/H identities, independent raw-convolution and
binomial-series calculations of R0,...,R5, polynomiality of B1,...,B4, and
the exact nonzero R5 pole order `5N-15n`. The all-n result is the valuation
argument above, not finite-sample extrapolation. Scope is only this explicit
family in the residual orders; there is no full array, source admission,
W16, or JC2 conclusion.
