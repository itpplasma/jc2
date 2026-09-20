# Saturated one-seed Poisson-content obstruction

**Evidence class:** AUTHOR-DERIVATION; independent Luna review PASS WITH SCOPE.
This is not RNS closure or JC2.

## Statement

Let `R=C[x,y]`, `M=x^a y^b` with `a,b>0` and `gcd(a,b)=1`, and `S in R`.
Define

```text
A = C[M,M^(-1),S] ∩ R,       D = J(M,S).
```

The Poisson-content ideal

```text
j(A) = ( J(F,G) : F,G in A ) R
```

is proper. Hence no polynomial Keller pair lies in a one-transverse-seed
saturated algebra. The same conclusion applies when the RNS central term is
`H=M^g`, because adjoining the primitive `M` only enlarges the algebra.

## Proof

If `D=0`, the monomial derivative formula gives `S=phi(M)` and every bracket
in `A` is zero. Suppose `D != 0`. For `F,G in A`, write them as Laurent
polynomials in `M` and polynomials in `S`. The chain rule gives

```text
J(F,G) = D * A0(M,S) / M^N
```

for some `A0 in C[M,S]` and `N>=0`, so `M^N J(F,G)=D A0`.
If an irreducible factor `delta` of `D` is not associated to `x` or `y`,
then `delta` does not divide `M`; unique factorization forces
`delta | J(F,G)` for every pair. Thus `j(A)` is contained in `(delta)`.

It remains that `D` has only axis factors. Since

```text
D = x^(a-1)y^(b-1) (a*y*S_y - b*x*S_x),
```

and the exponent map is injective, the noncentral part of `S` has exactly one
monomial:

```text
S = alpha*x^i*y^j + phi(M),    Delta = a*j - b*i != 0.
```

Every monomial of `A` has exponent vector `m(a,b)+n(i,j)` with `m in Z` and
`n>=0`. For the source monomials `x` and `y`, Cramer's rule gives respectively
`n=-b/Delta` and `n=a/Delta`; one is negative because `a,b>0`. Therefore one
of `x,y` is absent from every element of `A`. The corresponding first partial
derivative vanishes at the origin for every element of `A`, so `J(F,G)(0)=0`;
hence `j(A) subset (x,y)`.

This proves properness in all cases. The argument is weight-free and does not
assume finite generation of `A` or equality with the full source ring.

## Exact RNS control and boundary

Take `H=xy^2`, `r=3`, `s=4`, `beta=1`,

```text
U = H^2*y + x,       V = (4/3)H*U + y,
P = H^3 + U,         Q = H^4 + V,
W = 3V - 4HU = 3y.
```

All displayed monomials lie in the literal rectangles and the first tied
negative cancellations occur for `w(x)=-6,w(y)=1`. The first seed `H^2*y`
does not generate `x` in `C[H,H^(-1),H^2*y]`; adjoining `x` gives the full
source ring. The exact Jacobian is

```text
J(P,Q)=1+2*x*y^5+3*x^2*y^6+(8/3)*x^2*y
       +(4/3)*x^3*y^6-(4/3)*x^4*y^11,
```

so this is a non-Keller control, not a counterexample. It falsifies the
unreviewed adapter “all tied native rows imply membership in one saturated
seed algebra.” It also shows why later transverse generators must be tracked.

## Independent review and exact open bridge

Luna review passes the chain-rule factor persistence, the axis-only
classification, the semigroup argument, and the displayed control. The first
unsupported implication is exactly

```text
all native RNS rows  =>  (P,Q) lies in one saturated algebra
                         C[M,M^(-1),S0] ∩ C[x,y].
```

No source-to-seed adapter, Poisson-generation theorem, or unrestricted
degree-one conclusion follows. Localized Jacobian-one maps, automorphisms,
proper powers, signed/zero weights, repeated roots, and arbitrary-depth
shadows remain outside the claimed closure unless their exact hypotheses are
checked. The reusable consumer is only: once one-seed membership is proved,
the Poisson-content obstruction rules out `J(P,Q) in C*`.
