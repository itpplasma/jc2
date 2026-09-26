# G05c: the next nonlinear alternating word fails at D0

24 September 2026. Exact all-parameter valuation calculation. No CAS used.

## Claim and scope

Let

```text
L_r(x,y)=(x,y+c*x^r),
U_n(x,y)=(x+a*y^n,y),
L_m(x,y)=(x,y+b*x^m),
phi=L_m o U_n o L_r,
```

with rightmost factor applied first, `m,n,r >= 2`, and `a*b*c != 0`.
In the literal marked chart

```text
t=x*y,  B=x^3*y^2,  x=B/t^2,  y=t^3/B,
```
this `L U L` word fails the D0 marking: `ord_D0(t') < 0`, whereas preserving the ordered D0 marking requires `ord_D0(t')=1`. The exact factorizations below show that no allowed choice of coefficients cancels the leading term.

This is a calculation about the stated polynomial automorphisms and the fixed marked chart. It is not an actual Keller-source construction and proves no full-stabilizer theorem, width bound, or JC2 consequence.

## Exact successive factorizations

Work in the D0 completed local field with `B=B0+O(t)` and `B0 != 0`; thus `B` is a unit. Put

```text
alpha = t^(2*r+3)/(c*B^(r+1)),
gamma = B^(1-r*n)*t^(2*r*n-2)/(a*c^n),
D = (1+alpha)^n + gamma.
```

After the first, lower shear, write `(x1,y1)=L_r(x,y)`. Direct substitution gives

```text
x1 = B*t^(-2),
y1 = c*B^r*t^(-2*r)*(1+alpha).
```
Indeed `y/(c*x^r)=alpha`. After the upper shear, write `(x2,y2)=U_n(x1,y1)`. Factoring the dominant `a*y1^n` term gives the exact identity

```text
x2 = a*c^n*B^(r*n)*t^(-2*r*n)*D,
y2 = c*B^r*t^(-2*r)*(1+alpha).
```
Here `x1/(a*y1^n)=gamma/(1+alpha)^n`, which verifies the displayed bracket `D`.

For the final lower shear define

```text
lambda = B^(r*(1-m*n))*t^(2*r*(m*n-1)) / (a^m*b*c^(m*n-1)),
F = D^m + lambda*(1+alpha).
```
Then `(X,Y)=L_m(x2,y2)` has the exact factorization

```text
X = a*c^n*B^(r*n)*t^(-2*r*n)*D,
Y = b*a^m*c^(m*n)*B^(r*m*n)*t^(-2*r*m*n)*F.
```
For the second identity, factor `b*x2^m` out of `y2+b*x2^m`; the remaining bracket is exactly `D^m+lambda*(1+alpha)`.

The correction orders are

```text
ord(alpha)  = 2*r+3 > 0,
ord(gamma)  = 2*r*n-2 > 0,
ord(lambda) = 2*r*(m*n-1) > 0.
```
Consequently `D` and `F` both have residue one and are units. This also proves directly that the leading terms of all four nonconstant intermediate/final coordinates cannot cancel:

```text
ord(x1)=-2,       ord(y1)=-2*r,
ord(x2)=-2*r*n,    ord(y2)=-2*r,
ord(X)=-2*r*n,     ord(Y)=-2*r*m*n.
```
Their leading coefficients are respectively `B0`, `c*B0^r`, `a*c^n*B0^(rn)`, `c*B0^r`, `a*c^n*B0^(rn)`, and `b*a^m*c^(mn)*B0^(rmn)`; each is nonzero under the hypotheses.

## The transformed marking

Using `t'=X*Y` and `B'=X^3*Y^2`, the exact products are

```text
t' = a^(m+1)*b*c^(n*(m+1))*B^(r*n*(m+1))*t^(-2*r*n*(m+1))*D*F,

B' = a^(2*m+3)*b^2*c^(n*(2*m+3))*B^(r*n*(2*m+3))*t^(-2*r*n*(2*m+3))*D^3*F^2.
```

Since `D` and `F` are units of residue one,

```text
ord_D0(t') = -2*r*n*(m+1) < 0,
ord_D0(B') = -2*r*n*(2*m+3) < 0.
```
The leading coefficient of `t'` is
`a^(m+1)*b*c^(n*(m+1))*B0^(r*n*(m+1))`, a nonzero monomial. No sum of same-order terms is hidden in either bracket: the only correction terms have strictly positive t-order. Hence no permitted coefficient choice restores the required `ord_D0(t')=1`. D0 alone decides the claim, so E/M is unnecessary.

## Relation to the reviewed word calculations

At their exact stated scopes, the reviewed packets cover nonlinear `U L` and `L U` words of length two (G05b), and the nonlinear `U L U` word of length three (G05). This result adds the other nonlinear length-three shape, `L U L`. Together they exclude those four displayed reduced-word families at D0.

The affine-only S18 calculation does not transport through nonlinear factors; its scoped review explicitly leaves nonlinear composites open. Therefore exponents equal to one, affine endpoint interactions, and words containing affine factors are not included here. All longer reduced words and the full marked-stabilizer problem remain open. The reviewed high-tail upper-shear subgroup remains the only established general subgroup in the cited marked-shear result.

## Evidence boundary and provenance

The proof is exact in the stated Laurent chart for every `m,n,r >= 2` and every `a,b,c != 0`. It uses no finite grid, CAS, or assumed Keller source. It establishes no monotonicity for arbitrary Jung words, no width/capacity statement, and no JC2 consequence. Source revisions and hashes for this packet are recorded in `freeze.json`; review inputs are frozen there.
