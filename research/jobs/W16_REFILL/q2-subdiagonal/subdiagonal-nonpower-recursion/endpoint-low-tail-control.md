# Endpoint-only compatibility control

26 September 2026. This is a scoped no-go for deriving the nonzero-Jacobian
contradiction from the endpoint row together with the terminal data and the
first two high Jacobian rows. It does not solve the intervening rows.

Take the admissible arithmetic profile

```text
d=6, R=3, gcd(d,R)=3, h=2, k=3,
p=dh=12, s=dk=18, rho=X^3,
a=X^6, b=X^9.
```

The two monomials

```text
P0=X^6 Y^12,     Q0=X^9 Y^18
```
have the required leading forms and satisfy every q=2 membership row: each
has weight `2a-j=0`. Their top Jacobian row vanishes, since
`18*(6X^5)*X^9-12*X^6*(9X^8)=0`; their first subdiagonal coefficients
`A,B` vanish, so the next row vanishes too. The exact `J_2` row also vanishes
because `C,D=0`.

Now use the actual q=2 intersection members

```text
B=X^2Y^2-X,      Y.
```
For `B`, the only nonzero weight polynomial is `z^2-1` at weight 2, so it
satisfies the exact divisibility and parity predicates. `Y` has weight -1
and also satisfies them. Set

```text
P=P0+B,      Q=Q0+Y.
```
The terminal data are unchanged. The added terms have Y-degrees 2 and 1, so
the top row and the first two subdiagonal rows remain unchanged (their
coefficient equations involve only terms within two Y-degrees of the top).
But the constant-in-Y Jacobian coefficient is

```text
p_0'(X) q_1(X) - p_1(X) q_0'(X) = (-1)(1)-0 = -1.
```
Thus the endpoint value can be nonzero while all membership rows, the
terminal profile, and the named high rows above are satisfied by the same
source arrays.

This is not a full compatible array: the added low terms produce other
nonzero Jacobian coefficients. Direct expansion gives

```text
J(P,Q)=-1 + 2XY^2 - 6X^5Y^12 + 18X^9Y^17 + 18X^10Y^19.
```

In particular, the intervening rows at Y-degrees 2, 12, 17, and 19 fail.
No claim is made that the remaining exact rows vanish. This only shows that
endpoint compatibility cannot by itself
eliminate this profile or determine the unresolved intermediate rows. Any
full exclusion still has to couple the low endpoint coefficients to those
intervening same-pair equations, preserving grouped q=2 weight membership.

Source/cover scope is unchanged: these are source polynomials tested by the
q=2 all-row membership criterion; no equality of `K_source` and `K_cover`,
actual chart admission, W16, or JC2 conclusion follows.
