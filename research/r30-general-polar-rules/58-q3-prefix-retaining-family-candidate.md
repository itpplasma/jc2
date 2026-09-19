# q=3 prefix-retaining coefficient family — bounded candidate

19 September 2026. **AUTHOR-PROOF / EXACT-COMPUTATION-SCOPED; JC2 remains
OPEN.** Companion checker: `check_q3_prefix_retaining_family.py`.

This is a direct replay of the enlarged coefficient family from the U3
source-transport proposal. It keeps the terminal prefix coefficients rather
than setting them to zero. The removable constant prefix has been translated
away (`a=0`). No passport-to-chart bridge or Keller mate is asserted here.

## Family and direct chart calculation

In the literal `[0,4] x [0,6]` rectangle put

```text
P=x^4 A(y)+x^3 B(y)+x^2 C(y)+x D(y)+E(y),
```

where

```text
A = y^6+a5*y^5+a4*y^4+a3*y^3+a2*y^2+a1*y+a0,
B = b0+b1*y+b2*y^2-2*(beta*a5+delta)*y^3-2*beta*y^4,
C = c0+c1*y+c2*y^2-2*(a4+gamma)*y^3-2*a5*y^4-2*y^5,
D = d0+(2*beta*gamma-b2)*y+2*(beta*a5+delta)*y^2+2*beta*y^3,
E = y^4+a5*y^3+(a4+2*gamma)*y^2
    +(beta^2-c2-a3)*y-(c1+a2)+beta^2*a5+2*beta*delta+gamma^2.
```

Direct exact substitution into

```text
y=x^(-2)+beta*x+(gamma+w)*x^2+delta*x^3
```

has no negative powers and gives

```text
P_hat = w^2 + lambda*x + O(x^2),
lambda = d0+b1+beta*c2+2*beta*a3-beta^3-2*gamma*delta.
```

The checker verifies both identities symbolically, as well as the support
rectangle and the chart Jacobian `det d(x,y)/d(x,w)=x^2`. Setting
`beta=gamma=delta=0` recovers the packet-13 family and
`lambda=b1+d0`.

## Nonconstant-prefix control and primary polar order

The specialization

```text
P_ctrl = x^4*(y^6+1)-2*x^3*y^4-2*x^2*y^5+x*(2*y^3+2)+y^4+y
```

is a member of the displayed family at
`beta=1, gamma=delta=0, a0=1, d0=2`, with all other free coefficients zero.
Its chart `y=x^(-2)+x+x^2*w` has first rows `w^2+x`; hence it retains a
nonconstant prefix. This is a P-only control, not a Keller pair or JC2
counterexample.

For this control, homogenize to degree ten,
`Phi(sigma,X)=sigma^10*P_ctrl(X/sigma,1/sigma)`, and form the projective
gradient polars

```text
F=Phi_X,
G=10*Phi-sigma*Phi_sigma-X*Phi_X.
```

The exact resultant in `X` is

```text
Res_X(F,G) = 32*sigma^27*(
  8*sigma^24+192*sigma^21+152*sigma^18+312*sigma^15
  +396*sigma^12-48*sigma^9-368*sigma^6-69*sigma^3-8),
```

so the primary projective polar order at `[0:1:0]` is exactly `27` (leading
coefficient `-256`). This is one explicit control replay only. The statement
that every legal member of the enlarged family with `lambda != 0` has primary
order `27` is **OPEN**; no uniform-primary-27 claim is made.

Reproduce with:

```text
python3 research/r30-general-polar-rules/check_q3_prefix_retaining_family.py
```
