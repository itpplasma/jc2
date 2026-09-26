# J2/J3 inside the inherited G2=G3=0 slice

25 September 2026. **Exact low-jet narrowing; R30/R31 remain unresolved.**
Allow the second and third coefficients of the same arrays to vary while
retaining the inherited first jet and setting `G_2=G_3=0`. The exact J2/J3
rows then restrict `A_2,A_3`; the lower literal membership rows listed in the
capsule do not eliminate the resulting parameter.

## Frozen scope

Use the fixed selected-chart profile `d=6,h=2,k=3`, with
`p=12,q=18,w=8,D=28`, `x=s-a`,

```text
A_0=alpha*x^18, B_0=beta*x^27, G_0=c0*x^12,
G_1=(kappa*beta/(3*alpha))*x^10, lambda=beta^2/alpha^3,
alpha*beta*c0*kappa != 0.
```

Keep `A_1=B_1=0`, the same complete `A,B,G` arrays, and set `G_2=G_3=0`.
No coefficient is detached from `B^2-lambda*A^3=z^28*G`.

## Exact R2/J2 and R3/J3 solution on this slice

The power rows below index 28 give

```text
R2: 2*B_0*B_2 - 3*lambda*A_0^2*A_2 = 0,
R3: 2*B_0*B_3 - 3*lambda*A_0^2*A_3 = 0.
```

Consequently

```text
B_2 = (3*beta/(2*alpha))*x^9*A_2,
B_3 = (3*beta/(2*alpha))*x^9*A_3.                 (1)
```

With `G_2=0`, the full J2 row is

```text
8*A_2'*G_0 - 10*A_2*G_0' = 0,
```

so `x*A_2' - 15*A_2=0`. Since `A_2` is a polynomial,
`A_2=C_2*x^15` for one constant `C_2 in C`; (1) gives
`B_2=(3*beta/(2*alpha))*C_2*x^24`.

The J3 row, retaining its nonzero right side, is

```text
7*A_2'*G_1 - 10*A_2*G_1'
  + 8*A_3'*G_0 - 9*A_3*G_0' = 2*kappa*B_2.
```

Substitution of `A_2,B_2,G_0,G_1` reduces this to

```text
c0*x^11*(8*x*A_3' - 108*A_3)
    = (4*kappa*beta*C_2/(3*alpha))*x^24.
```

The polynomial solution is unique:

```text
A_3 = -(kappa*beta/(3*alpha*c0))*C_2*x^13,
B_3 = -(kappa*beta^2/(2*alpha^2*c0))*C_2*x^22. (2)
```

Thus the inherited zero choice does **not** force `A_2=A_3=B_2=B_3=0`;
that is only the subcase `C_2=0`. Equations (1)–(2) solve these four rows
without changing the required nonzero `G_1`.

## Lower literal rows

In `P=sum_l a_l(s)t^l`, `A_2=a_10` and `A_3=a_9`. Their respective
contributions to `H^P_j`, for every `0<=j<=8`, are

```text
(-1)^(10-j)*binom(10,j)*C_2*u^(5+j)*(1-a*u)^15,
(-1)^(9-j)*binom(9,j)*C_3*u^(5+j)*(1-a*u)^13,
C_3=-(kappa*beta/(3*alpha*c0))*C_2.
```

For `Q`, `B_2=b_16` and `B_3=b_15`; their contributions to `H^Q_j` are
polynomials with respective powers `u^(8+j)*(1-a*u)^24` and
`u^(8+j)*(1-a*u)^22`. Therefore these already-solved coefficients create no
negative powers in the requested H rows and impose no further restriction on
`C_2`. This only checks the contribution of (1)–(2); it does not solve the
other terms of those H rows.

## Boundary

This calculation does not decide whether the same low-`t` coefficients can
satisfy `R30=R31=0` when `G_2=G_3=0`. Those rows involve the still-coupled
`A_6,...,A_12` and `B_12,...,B_18`; the complete intervening power rows,
Jacobian rows through `m=20`, and all requested H rows must hold on those same
arrays. No eliminant, revised nonzero `G_2/G_3`, full pair, or source-level
conclusion is claimed. The exact verifier checks the R2/R3 and J2/J3
identities and the stated polynomial H contributions, including mutated-row
controls; it does not solve the remaining system.

## Provenance

Base commit: `b16ccaa51b28fce3bd21aa82c21215c774082b1b`. Exact input hashes,
verifier result, and the worktree patch digest are in the adjacent `freeze.json`.
