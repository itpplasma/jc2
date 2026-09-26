# Dispatch continuation: singleton chart class

Consumer: `W16_SCOPE_ASSEMBLY`. Outcome: precise block; the class ledger yields no singleton exclusion.

## Round finding

Independent audit confirms `Cl(Y)=Z[M]`, `[C0]=q[M]`, and `[K_Y]=(e-1)[M]` leave `q=1,e>=3` compatible: no reviewed identity relates the primitive retained class to the canonical coefficient. The class-zero hostile finite-normalization family is not an actual Keller source because its full Jacobian is nonconstant; it cannot bridge this gap.

## Missing implication and next falsifier

The missing implication is a Keller-specific source relation beyond divisor classes. On one actually admitted unchanged polynomial Keller pair in the `q=1,e>=3` branch, impose the complete constant-J coefficient equations on both full `P,Q` arrays, all literal source membership rows, endpoints, and actual missing primes. Derive a contradiction or exhibit a complete compatible array. A class ledger, finite prefix, or finite-cover control does not falsify the branch.

## Inputs checked

- `luna-source-gap-20260926/result.md`, SHA-256 `bc7f6dde19d5e4396c4816027fe85eb9d3df476952c2cdd09086b096ec24e299`.
- `research/coord-20260926/proof-paths/w16-assembly.md`, SHA-256 `9830e9b197dcf5cbac48eb528e576ad84e85ef0c443e53da2156f7658e8a5d10`.

## Continuation: full q=1 array interface for the unresolved branch

The q=1, `e>=3` branch is equivalently `n=e+1>=4` in the literal chart
`c=s^n*t+beta(s)`, `u=s^-1`. After removing only the terms of beta in
`s^n C[s]` by the reviewed source shear, exact-J forces the coefficient
`b_e=b_(n-1)` to vanish. Thus the unresolved normalized chart has
`beta(s)=sum_(1<=k<=n-2) b_k s^k`, with the actual interior-support
condition still required. This narrows the arrays, but does not make beta
equal to `s` or identify a chart cover with the source field.

For one pair, write the complete terminating source arrays
`P=sum_(i=0)^p a_i(s)t^i` and `Q=sum_(j=0)^q b_j(s)t^j`. Their exact
membership equations are, for every `0<=ell<=p` and `0<=ell<=q`,

```text
g^P_ell(s) = sum_(i=ell)^p binom(i,ell)*a_i(s)*s^(-ni)*(-beta(s))^(i-ell)
                 in C[s^(-1)],
g^Q_ell(s) = sum_(j=ell)^q binom(j,ell)*b_j(s)*s^(-nj)*(-beta(s))^(j-ell)
                 in C[s^(-1)].
```

These Laurent-support conditions retain every coefficient, including the
`c=0` and `u=0` endpoint data. On those same arrays, the full Jacobian
system is

```text
J_m = sum_(i+j=m+1) (j*a_i'(s)*b_j(s)-i*a_i(s)*b_j'(s)),
J_0=kappa!=0; J_m=0 for 1<=m<=p+q-1.
```

This is a genuine joint system: the `J_m` rows use the same coefficient
polynomials constrained by both complete membership lists. The degree
filter `p=d*h`, `q=d*k`, `gcd(h,k)=1`, `h,k>=2`, and `gcd(d,deg rho)>=3`
is also necessary after lawful terminal shears. However, `n` and the actual
`b_k` enter every lower membership row, and `n` is unbounded. The fixed
`n=3,beta=s` elimination therefore has no valid uniform extension by
relabeling indices. I find no rank or valuation consequence eliminating
the displayed system for all `n>=4` and all admitted beta.

The finite-normalization family from the earlier result remains a valid
hostile test of class-only reasoning, but its interior Jacobian divisor
means it supplies no compatible array for `J_m=0` above. Conversely, no
complete actual Keller array has been found to show compatibility. The
precise remaining implication is to eliminate these same-array full `J`,
membership, and endpoint equations uniformly in `n,beta`, or provide one
complete compatible actual-source array. Until then `q=1,e>=3` survives;
the class identities and the present exact-array reduction do not decide it.
