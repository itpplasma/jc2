# Two cubic roots: nonzero `A2` low-layer locus and uniform `R4` obstruction

25 September 2026. Keep the frozen `q_chart=1,n=3,beta=s`, `h=2,k=5`
coefficient array and the marked coordinate `s`. Put

```text
R=(s-a)^3(s-b)^3, S=a+b, a!=b,
A0=alpha*R^(2n), B0=beta*R^(5n), G0=gamma*R^(3n+1),
p=4n, q=10n, w=6n+2, D=14n-2, beta^2=lambda*alpha^5,
M=ceil((3n-3)/2), n>=2.
```

All scalar parameters used below are nonzero, and `A1` is the cap-compatible
family from `continuation-family-j2-transfer-20260925`, with exact root orders
`ord_a(A1)=ord_b(A1)=M`, degree `12n-2`, and leading coefficient `p*alpha`.
Write `c1=[s^(12n-3)]A1`.

## Exact low-layer locus with nonzero `A2`

The same-array `R2` equation determines, for every polynomial `A2`,

```text
B1=(5/2)*(beta/alpha)*R^(3n)*A1,
B2=(5/2)*(beta/alpha)*R^(3n)*A2
   +(15/8)*(beta/alpha^2)*R^n*A1^2.
```

Let

```text
K_P=s^4*A2-(p-1)*s^2*A1+p(p-1)/2*A0,
K_Q=s^4*B2-(q-1)*s^2*B1+q(q-1)/2*B0.
```

The literal rows `H^P_(p-2),H^Q_(q-2)` are polynomial exactly when
`deg(K_P)<=3p-2`, `deg(K_Q)<=3q-2`. The joint locus is precisely

```text
A2 = (p(p-1)/2)*alpha*s^(12n-4)
   + ((p-1)*c1 + 3*n*p*(p-1)*S*alpha)*s^(12n-5) + C(s),
deg(C)<=12n-6.
```

Indeed the two highest coefficients of `K_P` give the displayed top two
coefficients of `A2`. For the Q row, the top coefficient of `B2` is
`5*n*(10*n-1)*beta = q(q-1)*beta/2`, so `[s^(3q)]K_Q=0`. Its next
coefficient is

```text
[s^(3q-1)]B2 = 5*(10n-1)*beta*(c1-6*n^2*S*alpha)/(2*alpha),
[s^(3q-3)]B1 = 5*beta*(c1-9*n*p*S*alpha)/(2*alpha),
[s^(3q-1)]B0 = -15*n*S*beta.
```

Substitution gives `[s^(3q-1)]K_Q=0`. All lower terms have degree at most
their respective caps. In particular this locus is
nonempty and forces `A2!=0`; it includes the fixed `(n,a,b)=(2,2,5)` locus
`A2=sum_(i=0)^18 c_i*s^i+1568*s^19+28*s^20`.

For any such `A2`, a polynomial same-array `J2` solution is

```text
G2=R^(3n)*V + (w*gamma/(4*n*alpha))*R^(n+1)*A2 + c*R^(3n),
V=(6n+1)/(4n*alpha)*A1*gamma*Z/R^(2n-1)
  +(w/p)*(n+1)*gamma/(4n*alpha^2)*A1^2/R^(4n-1),
Z=-4*eta*(s-(a+b)/2)/((b-a)^2*(s-a)^2*(s-b)^2),
eta=-kappa*beta/(2*n*alpha*gamma),
```

where `c` is arbitrary. The first term is the primitive already derived for
`A2=0`; the second is the exact `A2` contribution to the corrected `J2`
equation; the last is its homogeneous solution. The pole bounds from the
frozen family and the explicit factor `R^(n+1)` show `G2` is polynomial.
Thus `R1,R2,J1,J2` and the first two marked membership layers have a
nonzero-`A2` locus.

## The actual same-array prefix fails at `R4`

The high-row convention is
`B^2-lambda*A^5=z^D*G`, with the same finite arrays
`A=sum_(i=0)^p A_i*z^i`, `B=sum_(i=0)^q B_i*z^i`, and
`G=sum_(j=0)^w G_j*z^j`. Hence the requested row is exactly

```text
R_(D+2): sum_(i=4n)^(10n) B_i*B_(14n-i)
         -lambda*sum_(i1+...+i5=14n, 0<=i1,...,i5<=4n)
                    A_i1*...*A_i5 = G2.
```

This is not an independent coefficient equation for a new `G2`. A row-only
assignment can match it without using the endpoint `B_q`: set `A_i=0` for
`i>=3`, set `B_(5n)=1`, `B_(9n)=G2/2`, and set other as-yet-free `B_i=0`.
Then `[z^(14n)]A^5=0` and `[z^(14n)]B^2=G2`, while `B_q=0`. This assignment
does not satisfy the intervening rows and is not a prefix survivor.

At any root `r` of `A0` where `A1(r)` has finite order `nu`, the mandatory
lower row `R4=0` obstructs a polynomial array whenever `nu<9n/4`, regardless
of the polynomial coefficients `A2,A3,A4`. Write `x=s-r`; then

```text
ord_x(A0)=6n, ord_x(B0)=15n,
ord_x(x1)=nu-6n, where xi=A_i/A0.
```

Because `D>4`, rows `R1` through `R4` force
`B/B0=(A/A0)^(5/2) mod z^5` in `C(s)[[z]]`. Its exact coefficient at order
four is

```text
[z^4](B/B0)=(5/2)*x4+(15/4)*x1*x3+(15/8)*x2^2
                +(15/16)*x1^2*x2-(5/128)*x1^4.
```

For arbitrary polynomial `A2,A3,A4`, `ord_x(xi)>=-6n` for `i=2,3,4`.
When `nu<3n`, the last term has order `4nu-24n`, strictly below each other
term: the closest possible competitor, `x1^2*x2`, has order at least
`2nu-18n`, with gap `6n-2nu>0`. Thus the `x1^4` term is uniquely least.
It follows that

```text
ord_x(B4)=15n+(4nu-24n)=4nu-9n<0,
```

which is negative exactly when `nu<9n/4`. This contradicts `B4 in C[s]`.
For the constructed family, `nu=M=ceil((3n-3)/2)<9n/4` at both roots, so the
entire family is excluded before `R_(D+2)`, uniformly for every polynomial
`A2,A3,A4`. The obstruction is independent of the membership parameters,
all higher coefficients, `B_q`, and both endpoint equations. It does not
exclude J2 survivors whose order at every relevant root is at least
`ceil(9n/4)`; that is the residual local range for this R4 test.

## Scope and reproduction

This is a uniform characteristic-zero obstruction for the stated two-cubic
`A1` family and every integer `n>=2`, plus the local criterion `nu<9n/4`.
The exact nonzero-`A2` low-layer locus does not survive the mandatory `R4`
row in that family. No exclusion is claimed for the residual order range,
other first jets, chart admission, W16, or JC2. The verifier performs exact
rational checks of the coefficient formulas and representative integer
parameters; the valuation inequalities prove the arbitrary-`n`, arbitrary-
root statement.

Run:

```sh
python3 research/jobs/W16/delta-one-survivor-lifts/two-cubic-roots/continuation-uniform-r4-obstruction-20260925/verify_uniform_r4.py
```
