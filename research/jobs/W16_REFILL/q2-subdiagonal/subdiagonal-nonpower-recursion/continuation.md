# Subdiagonal continuation: factorized row and endpoint boundary

26 September 2026. This note continues the conditional profile
`q=2,e=1,beta=w^2`, `0<R<d`, `gcd(d,R)>=3`, with the previously proved
`Z=0`. It is not an admitted-chart or Keller-pair result.

## Integration constant from the exact next row

Use the notation `U,W,T,lambda` of `result.md`, and put
`S=W-(h/k)T`. The next same-pair Jacobian row is equivalent to

```text
d S' + 2 lambda S = -(k-h)/h * (d U U' + lambda U^2).
```

Since `L(f)=d f'+2 lambda f` satisfies
`L(U^2)=2(dUU'+lambda U^2)`, the complete rational solution is

```text
S = -(k-h)/(2h) U^2 + c rho^(-2/d),   c in C.
```

Indeed, for the homogeneous part `H`, `(H^d rho^2)'=0`; hence
`H=c rho^(-2/d)`. Writing `rho=c0 prod_i (X-xi_i)^(m_i)`, a nonzero
homogeneous term is rational exactly when `d | 2m_i` for every root. With
`0<R=sum m_i<d`, this is impossible for odd `d`. For even `d` it forces one
root of multiplicity `R=d/2`; this stratum is compatible with `gcd(d,R)>=3`
exactly when `d/2>=3`. Thus polynomial termination forces `c=0` on every
strict-subdiagonal root stratum except
`rho=c0(X-xi)^(d/2)`, `d>=6` even. In that exceptional stratum the homogeneous
term has a simple pole, within the separate lift bounds `ord(W)>=-hm_i`,
`ord(T)>=-km_i`; polynomiality of the lifted coefficients alone does not
force its coefficient to vanish. The whole-weight membership intersection
could still do so, but this note establishes no such claim.

## Endpoint rows and what they leave open

For any finite coefficient arrays
`P=sum p_i(X)Y^i`, `Q=sum q_j(X)Y^j`, the low-end constant-J row is exactly

```text
J_0 = p_0' q_1 - p_1 q_0' = kappa != 0.
```

It contains none of `W,T` directly. It can constrain them only through the
remaining intermediate rows that propagate the same coefficient arrays down
from degrees `p-2,s-2` to `0,1`. Consequently the factorized next row plus
the two endpoint conditions do not yet force polynomial termination or
exclude nonzero `U`. An exact family in the sibling two-end packet
`research/jobs/W16_REFILL/q2-subdiagonal/subdiagonal-two-end-eliminant/result.md`
already satisfies all q=2 membership rows, the prescribed leading forms,
zero first-subdiagonal coefficients, and `J_0=kappa` for every `0<=R<d`;
its interior Jacobian is generally nonconstant. This confirms only that the
ends cannot replace the intermediate rows.

The unresolved discriminator remains the intersection, on the same arrays,
of: (i) the relation for `S` above (including its exceptional homogeneous
term), (ii) all rootwise polynomial-lift bounds, (iii) every positive-weight
membership condition for every coefficient, and (iv) all intermediate exact
Jacobian rows through `J_0`. No nonzero-`U` emptiness or existence result is
claimed. `K_source=C(w^2,Y)` remains distinct from `K_cover=C(w,Y)`; no chart
admission, W16, or JC2 conclusion follows.
