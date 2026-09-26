# e=2 same-array lower-row coupling

Disposition: **precise block at the requested elimination step**. The exact
lower row can be coupled to literal membership and the top-support theorem on
one unchanged source pair, but this coupling has not been eliminated to a
contradiction or solved by a full compatible pair. All conclusions here are
conditional on the candidate chart from `worker6-lower-row-test-20260926.md`;
there is no chart-admission claim. This is the architecture-fallbacks.md
section E fallback 2: the exact same-array source equations are the test, with
no forced curve-field adapter assumed.

## One chart and two unchanged source polynomials

Fix `q=2`, `e=2`, `n=4`, `beta(w)=w`,

```text
x=w^2=u^(-2),   y=w^(-4)(c-w)=u^4 c-u^3.
```

Use the same source polynomials throughout,
`P=sum_(j=0)^D f_j(x)y^j` and `Q=sum_(j=0)^E g_j(x)y^j`, with
`f_j,g_j` in `C[x]`. Their literal chart rows are

```text
A_l(u) = sum_(j=l)^D binom(j,l) f_j(u^(-2)) (-u^(-1))^(j-l) u^(4j),
B_l(u) = sum_(j=l)^E binom(j,l) g_j(u^(-2)) (-u^(-1))^(j-l) u^(4j).
```

Every row `A_l,B_l` must be in `C[u]`. In particular, the top rows are
`A_D=u^(4D)f_D(u^(-2))`, `B_E=u^(4E)g_E(u^(-2))`; their exponents are even.
This is literal source membership after substitution, not a claim that `u` is
a source coordinate. The actual source pair remains `P,Q`.

## Top support and the first lower determinant row

The highest exact-J row gives

```text
E A_D' B_E - D A_D B_E' = 0.
```

For positive `D,E`, set `m=gcd(D,E)`, `D=mh`, `E=mk`, `gcd(h,k)=1`.
Unique factorization gives `A_D=alpha S^h`, `B_E=gamma S^k` for nonzero
constants `alpha,gamma` and `S in C[u]`. Since both top rows have even
support, `S` has even support as well. This is compatible with the literal
top source rows and imposes no condition on the lower source coefficients by
itself.

The coefficient of `c^(D+E-2)` in the actual chart determinant vanishes and
is exactly

```text
E A_(D-1)' B_E - (D-1) A_(D-1) B_E'
+ (E-1) A_D' B_(E-1) - D A_D B_(E-1)' = 0.
```

Substituting the common top powers gives the coupled equation

```text
gamma S^(k-1) [ E S A_(D-1)' - (D-1) k A_(D-1) S' ]
+ alpha S^(h-1) [ (E-1) h S' B_(E-1) - D S B_(E-1)' ] = 0.
```

Here `A_(D-1)` and `B_(E-1)` are not free residue arrays: they are the
displayed literal rows formed from the same `f_j` and `g_j` as all other
coefficients. For example,

```text
A_(D-1) = u^(4D-4) f_(D-1)(u^(-2)) - D u^(4D-1) f_D(u^(-2)),
B_(E-1) = u^(4E-4) g_(E-1)(u^(-2)) - E u^(4E-1) g_E(u^(-2)).
```

The first summands have even powers and the correction summands odd powers;
membership requires the full expressions to be polynomials. This parity
statement alone yields no incompatibility with the coupled differential
equation: cancellation and coefficient relations are controlled by the same
source arrays, and no rank or divisibility argument excluding them has been
established.

## Retained rows and exact scope

The lower endpoint remains the source determinant equation

```text
A_0' B_1 - A_1 B_0' = -2 kappa u,   kappa != 0.
```

All intermediate exact-J rows must also hold:

```text
sum_(i+j=t+1) (j A_i' B_j - i A_i B_j') = 0,   t>=1.
```

Thus the coupled test retains every membership row, both endpoints, and the
actual determinant. I have not solved or eliminated this full system. The
result is only a precise block for this candidate `q=2,e=2,beta=w` profile;
actual chart admission, other `q>1` profiles, and global exclusion remain
open. No q=1 formula or independent cover-coordinate source pair is used.
