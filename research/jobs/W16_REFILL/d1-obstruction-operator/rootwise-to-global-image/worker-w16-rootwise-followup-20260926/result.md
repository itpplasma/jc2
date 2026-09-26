# Same-array endpoint compatibility cut: exact empty fiber

26 September 2026. Consumer `W16_INTEGRALITY`. Scope: the fixed
`d=1, p=2, q=3, deg(r)=3` source system in the named discriminator, with
`A0=alpha*r^2`, `B0=beta*r^3`, nonzero `alpha,beta,kappa`, one common
polynomial pair, all seven literal membership rows, R0--R6, K1--K2, E0-cut,
and both actual endpoints. The residual full-system fiber is empty.

## Proof

Three necessary rows already contradict. The literal membership row

```text
H^P_1 = u^3*A1(1/u) - 2*u^5*A0(1/u) in C[u]
```
contains a nonzero `u^-1` term from the degree-six polynomial `A0`. A term
of `A1` of degree `j` contributes at exponent `3-j`. For `j>4`, this is a
negative exponent below `-1`, which no term from `u^5*A0(1/u)` can cancel.
For `j<4`, no term of `u^3*A1(1/u)` can cancel the nonzero `u^-1`
coefficient. Thus polynomiality forces `deg(A1)=4`; in particular the
coefficient at degree four cannot vanish.

R1 is the cross-multiplied identity

```text
2*A0*B1 = 3*B0*A1.
```
Because `C[s]` is a domain, substituting `A0=alpha*r^2` and
`B0=beta*r^3` and cancelling only the nonzero polynomial `r^2` gives

```text
B1 = (3*beta/(2*alpha))*r*A1.
```
The scalar is nonzero and `deg(r)=3`, so the forced degree-four leading
coefficient of `A1` gives a nonzero degree-seven leading coefficient of
`B1`.

Now in the literal row

```text
H^Q_2 = u^4*B1(1/u) - 3*u^8*B0(1/u) in C[u],
```
the degree-seven term of `B1` contributes a nonzero `u^-3` coefficient.
The second summand has lowest exponent `8-deg(B0)=8-9=-1`, so it has no
`u^-3` term. Hence `H^Q_2` is not a polynomial, contradiction.

This proves the full ideal empty: R0--R6, K1--K2, E0-cut and the two endpoint
identities are retained as required rows of the target system, but they cannot
repair inconsistency in its R1/H subset. No division by `A1`, `B1`, `X'`,
`T`, or any endpoint coefficient is made. The contradiction also covers every
root stratum of the cubic `r`: only its degree and nonvanishing are used.

## Named discriminator, first missing implication, and falsifier

The discriminator `same-array-endpoint-compatibility-cut` returns empty. The
first missing implication in any proposed completion is the simultaneous
polynomiality of `H^P_1` and `H^Q_2` under R1; it fails before choosing `T`,
`B3`, or imposing E0-cut. Thus no separate scalar-cut solution, `G3` endpoint
completion, or later polynomial termination needs to be tested to decide this
fixed fiber.

Hostile same-source falsifier: a common polynomial tuple with cubic nonzero `r`,
`deg(A1)=4`, R1, and polynomial `H^Q_2`. Its forced leading `u^-3` coefficient
would have to be canceled by the `B0` term, whose lowest possible negative
exponent is only `u^-1`; therefore no such tuple exists. This is a direct
same-array challenge to the obstruction, not a pointwise-root surrogate.

Scope stops at this exact branch. It gives no conclusion for other `d,p,q`,
other degrees of `r`, chart admission, q>1 transfer, literal-ring integrality,
or universal W16.
