# First non-top H rows coupled to the common power jet

## Scope and exact coupling

Keep the selected strict q-chart=1 same pair, with `P,Q in I`, nonzero
`J(P,Q)=kappa`, `p=dh`, `q=dk`, and the reviewed content products
`U_P=Pi_P^2 Pi_Q`, `U_Q=Pi_P Pi_Q^2`. Write

```text
P=sum P_j(s)t^j=t^p A(s,z),  Q=sum Q_j(s)t^j=t^q B(s,z), z=t^(-1),
A=sum a_i z^i, B=sum b_i z^i, a_0=alpha*r^h, b_0=beta*r^k,
B^h-lambda*A^k=z^D G, lambda=beta^h/alpha^k, D=dhk-w>=1.
```

The first non-top coefficients are `a_1=P_(p-1)` and
`b_1=Q_(q-1)`. If `D>=2`, the exact coefficient of `z^1` in the power
identity is zero, hence

```text
h*b_0^(h-1)*b_1-lambda*k*a_0^(k-1)*a_1=0,
b_1=(k*beta/(h*alpha))*r^(k-h)*a_1.                 (C1)
```
This is an identity on the same arrays, not an independent coefficient-count
argument. It gives a useful coupling between the first non-top membership rows.
The boundary `D=1` is different: that coefficient equals `G(s,0)=gamma`, so
(C1) is not available there and must not be inferred.

Factor `P_(p-1)=U_P*T_P`, `Q_(q-1)=U_Q*T_Q` when `p,q>=3`. Their complete
low-u row requirements are

```text
[u^r](u^(3p-3) T_P(1/u)-p*u^(3p-1)T_p(1/u))=0, 0<=r<K_P,
[u^r](u^(3q-3) T_Q(1/u)-q*u^(3q-1)T_q(1/u))=0, 0<=r<K_Q,
K_P=2|V_P|+|V_Q|, K_Q=|V_P|+2|V_Q|.
```
Here `T_p=P_p/U_P=alpha*r^h/U_P` and `T_q=beta*r^k/U_Q` are fixed leading
quotients. Consequently, row `j=p-1` prescribes the high-degree tail of
`T_P`; row `j=q-1` prescribes the high-degree tail of `T_Q`. Under `D>=2`,
(C1) adds the exact same-source relation

```text
U_Q*T_Q=(k*beta/(h*alpha))*r^(k-h)*U_P*T_P.          (C2)
```
Equation (C2) is an additional divisor constraint on the quotient tails, but
the quotient coefficients are still unknown and the identity alone supplies no
contradiction. In particular, the endpoint conditions also constrain lower
rows and cannot be replaced by a valuation comparison of (C2).

## Disposition

This couples both first non-top membership rows to one common power jet and
retains the exceptional `D=1` case. It does not eliminate the resulting tail
conditions against `R_2`, any exact Jacobian row, `H_0,H_1`, or endpoint
residues; the compatible root orders show why (C2) alone is insufficient.
No full terminated array at the content budget is constructed. At
`Pi_P=Pi_Q=1`, `K_P=K_Q=0`, so both H systems are empty and no content
obstruction is claimed.

**Precise block remains.** The next falsifier is elimination of (C2) and the
prescribed quotient tails with the exact second power row and first coupled
Jacobian row, retaining `D=1` separately, all exceptional membership rows,
both endpoint specializations, and polynomial termination; alternatively,
exhibit a complete nonzero-`kappa` array at the budget. Neither a rank count
nor a Xi-zero criticality inference would settle this bridge.
