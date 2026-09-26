# Coefficient coupling: corrected scope

## Setup and exact equations

Use the single literal source polynomial from the archived RNS packets,
`T = Q^r - beta^r P^s = prod_i T_i`, with `J(P,Q)=kappa != 0`, and put
`H_i = prod_{k != i} T_k`. For coefficient notation, write
`P = sum_m p_m x^{m_x}y^{m_y}`, `Q = sum_m q_m x^{m_x}y^{m_y}`,
`T_i = sum_n c_{i,n}x^{n_x}y^{n_y}`, and
`H_i = sum_u h_{i,u}x^{u_x}y^{u_y}`. Let `[F]_gamma` be the coefficient
of `x^{gamma_x}y^{gamma_y}` in `F`.

The whole-source identities are

```
J(P,T) = r kappa Q^(r-1),
J(T,Q) = - beta^r s kappa P^(s-1).
```

Applying the product rule to `T=H_i T_i` gives the exact per-factor
identities

```
H_i J(P,T_i) - r kappa Q^(r-1) = T_i K_i,
    K_i := -J(P,H_i),

H_i J(T_i,Q) + beta^r s kappa P^(s-1) = T_i L_i,
    L_i := -J(H_i,Q).
```

Thus these are congruences modulo `T_i`, not global equalities. Their exact
coefficient rows, for every multi-index `gamma`, are

```
Σ_{u+m+n=gamma+(1,1)} h_{i,u}(m_x n_y - m_y n_x) p_m c_{i,n}
  - r kappa [Q^(r-1)]_gamma
    = Σ_{v+w=gamma} c_{i,v} K_{i,w},

Σ_{u+m+n=gamma+(1,1)} h_{i,u}(n_x m_y - n_y m_x) c_{i,n} q_m
  + beta^r s kappa [P^(s-1)]_gamma
    = Σ_{v+w=gamma} c_{i,v} L_{i,w}.
```

Here `K_{i,w}`, `L_{i,w}` are coefficients of the displayed quotient
polynomials. Since `H_i` is the product of every other factor, the rows
express genuine cross-factor dependence. The factorization itself also gives
the usual coefficient convolutions

```
[Q^r - beta^r P^s]_gamma
  = Σ_{delta_1+...+delta_N=gamma} prod_i c_{i,delta_i}.
```

Together these only expand the factorization and the already-known whole-source
Jacobian identities. They give no independent numerical bound on the divisor
orders, no sign for `ord_p(eta_i)-ord_p(H_i)`, and no contradiction by
themselves.

## Correction and scope

An earlier attempted global row `H_i J(P,T_i)=r kappa Q^(r-1)` (and its
symmetric counterpart) omitted `T_i J(P,H_i)` (respectively
`T_i J(H_i,Q)`) from the product rule. That claim is erroneous and must not
be used. The corrected quotient equations above are sound.

The reviewed identity

```
H_i dz = kappa beta^((r-1)) z^((r-1)(s-1)) eta_i
```

implies at the reviewed clean finite contacts that
`ord_p(eta_i)-ord_p(H_i)=e_j/gcd(e_j,I_y)-1`. Summing gives (7), exactly
`R_fin`: this is source-faithful cross-factor divisor bookkeeping, but it
rewrites the known normalized-base-change ramification contributions. It does
not establish the required sign. The review's total degree check cancels by
Riemann--Hurwitz, so total divisor degree alone adds no constraint.

**Next distinct test:** use the literal RNS rectangle support and its leading
coefficient convolutions to bound the signed boundary divisor of
`eta_i/H_i` on the complete source boundary tree. The test must control the
aggregate contribution across factors; repeating the clean-contact identity,
local expansions, or total-degree calculation would add no new information.

## Provenance

Retrieved by `git show` from archive commit
`c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`:

- `research/frontier-parallel-20260920/B0/25-translation-stable-rns-and-generic-equilibrium-fibre.md` — SHA-256 `e38d9564c993919dbc953243960711072e9b8345185318503481520b632c4cd7`.
- `research/frontier-parallel-20260920/B0/42-global-cross-factor-adjunction.md` — SHA-256 `64c8ac7bd66c5056dfe26553352bce66b219f78ee41ededb862db7d8055dd2dd`.
- `research/frontier-parallel-20260920/B0/43-independent-review-cross-factor-adjunction.md` — SHA-256 `5b7c9a4a5bef60314471e7429992d73ee825e65a09d77259fd7fc95ef3835ae1`.
- `research/frontier-parallel-20260920/B0/52-luna-review-adjunction-sign-strata.md` — SHA-256 `124617dd77eb08853a97988d69c646786efe0d24d62c462308a287afd04d84ec`.

Controller-supplied review snapshot `/tmp/jc2-low-first-20260926/B0-archived-review.md`
has SHA-256 `124617dd77eb08853a97988d69c646786efe0d24d62c462308a287afd04d84ec`.
