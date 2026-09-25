# Two-boundary jets are compatible on the even diagonal

25 September 2026. This capsule tests only whether the pure
`q=2,e=1,beta=w^2` residual `R=d` (even `d>=4`, `G>=3`) forces incompatible
bracket-one 1-jets on the two lines of the exact intersection
`I=C[Y,Z,B]/(Y^2B-Z(Z-1))`. It does not construct a global bracket-one pair.

## A same-element jet countermodel

Use the exact embedding

```text
Z=XY^2,       B=X(Z-1),       Y^2B=Z(Z-1),
```

and denote the two affine lines by

```text
L_0: Y=0, Z=0, B free;        L_1: Y=0, Z=1, B free.
```

`L_0` is the original-source line: there `B=-X`. `L_1` is the second
normalizer boundary. It is not an original-source curve, since every source
point with `Y=0` has `Z=XY^2=0`.

Fix even `d>=4` and coprime integers `h,k>=2`. Set

```text
m=dh/2,     n=dk/2.
```

Choose `tau in C` transcendental over `Q`. The polynomials

```text
f(T)=m T^(m-1)+1,       g(T)=n T^(n-1)+tau
```

are coprime: every root of `f` is algebraic over `Q`, while
`n T^(n-1)` at such a root is algebraic and cannot equal `-tau`. Hence
Bézout gives `U,V in C[T]` with

```text
U(T) g(T) - f(T) V(T) = 1,
deg U <= m-2,     deg V <= n-2.
```

Define two elements of `I` using this one common pair `U,V`:

```text
P = B^m + B + Y(1-2Z) U(B),
Q = B^n + tau B + Y(1-2Z) V(B).
```

Since `Y,Z,B` are the generators of `I`, these are source polynomials in
`I`. Their source `Y`-degrees are exactly `p=2m=dh` and `s=2n=dk`:

```text
B^m = X^m (XY^2-1)^m has top term X^(2m)Y^(2m),
B^n = X^n (XY^2-1)^n has top term X^(2n)Y^(2n).
```

The remaining terms have `Y`-degree at most `2m-1` and `2n-1`, respectively.
Thus the terminal leading coefficients are
`X^(dh)=(X^d)^h` and `X^(dk)=(X^d)^k`. This realizes the requested diagonal
data with `rho=X^d`, `R=d`, and `G=gcd(d,R)=d>=4`.

## The two jets of these same elements

Both lines are smooth, and `(Y,B)` are local coordinates near either line:
the derivative of `Y^2B-Z(Z-1)` with respect to `Z` is nonzero at `Z=0,1`.
Differentiating the relation at fixed `B` gives `Z_Y=0` along both lines.
The inherited Poisson brackets include

```text
{Y,B}=1-2Z.
```

Writing `f_B=mB^(m-1)+1` and `g_B=nB^(n-1)+tau`, the restrictions are

```text
P|L_epsilon = B^m+B,       Q|L_epsilon = B^n+tau B,
P_Y|L_epsilon = (1-2epsilon)U(B),
Q_Y|L_epsilon = (1-2epsilon)V(B),
```

for `epsilon=0,1`. Therefore the coordinate determinant of the same two
1-jets is

```text
P_Y Q_B - P_B Q_Y
  = (1-2epsilon) (U(B)g_B - f_B V(B))
  = 1-2epsilon.
```

Multiplication by the local Poisson coefficient `{Y,B}=1-2epsilon` yields

```text
{P,Q}|L_0 = 1,       {P,Q}|L_1 = 1.
```

So the two required bracket-one boundary jets coexist for the *same* elements
of `I`, uniformly for every requested `d,h,k`. The sign reversal of the
Poisson coefficient is matched by the sign reversal of the transverse jet
`Y(1-2Z)U(B)` (and its `Q` counterpart). The argument does not combine
restrictions from unrelated elements or identify `L_1` with a source curve.

## Scope

This refutes an obstruction based only on incompatibility of the two
boundary 1-jets plus the stated diagonal leading coefficients. It does not
assert `{P,Q}=1` away from `L_0 union L_1`; higher normal jets and the remaining
same-array Jacobian/power rows are not checked. It is not a Keller pair, chart
realization, source-admission result, W16 result, or JC2 claim. The second
line remains a normalizer boundary, and `K_source=C(X,Y)` remains distinct
from `K_cover=C(w,Y)`.
