# Equal-pole specialization of the full coefficient audit

2 October 2026. **NO NEW INFORMATION for UFC_SIGN.** This specializes the
full polynomial coefficient audit to the equal-pole, nonzero-center capsule;
it proves no discrepancy bound and does not promote a theorem.

## Exact specialization

Let `F=(P,Q) in C[x,y]^2` be an actual polynomial Keller pair with
`det DF=kappa != 0`. In the capsule, `v_E(x)=v_E(y)=-M`, the x-chart center
is `(u,v)=(0,c)` with `c != 0`, and `rho=v_E(v-c)` satisfies
`1 <= rho < M`. Set `z=y-cx`, `xi=v-c=z/x`, and `u=1/x`. Then

```text
v_E(u)=M,   v_E(xi)=rho,   v_E(z)=-(M-rho).
```

Write the complete finite homogeneous expansions in the polynomial
coordinates `(x,z)`:

```text
P = sum_{d=0}^D x^d p_d(xi),       p_d(xi)=sum_{m=0}^d a[d,m] xi^m,
Q = sum_{e=0}^N x^e r_e(xi),       r_e(xi)=sum_{n=0}^e b[e,n] xi^n.
```

All coefficients and all homogeneous degrees are retained. Since
`dx wedge dz = -u^-3 du wedge dxi`, the complete Keller equation is
`P_u Q_xi - P_xi Q_u = -kappa u^-3`. Thus for every `k,ell >= 0`,

```text
sum_{d+e=k} sum_{m+n=ell+1} (e*m-d*n) a[d,m] b[e,n]
    = -kappa  if (k,ell)=(2,0),
    = 0       otherwise.
```

This is the specialization of the complete system in
`research/jobs/UFC/global-differentials/volume-poles/campaign-20261002/polynomial-coefficient-audit.md`;
the nonzero value of `c` is absorbed by the polynomial coordinate change and
does not delete a coefficient or a vertical neighbor.

For an individual monomial `x^d xi^m`, its valuation is
`-dM + m rho`. The reviewed polynomial-extension lemma supplies two or more
distinct minimizing homogeneous degrees in `P` and
`deg(P) >= M/gcd(M,rho)`. Neither fact constrains the full `Q` coefficients,
their Jacobian coupling strongly enough to locate cancellations along the
chosen infinitely-near valuation path, or the path's discrepancy.

## First unsupported bridge and quantified gap

The missing source lemma remains: for every allowed marked valuation `E`,
the complete coefficient system above together with
`v_E(P)=0` and nonconstant residue, `v_E(Q)=-q> -infinity` with `q>0`,
forces `A_E >= 2M` (equivalently `e_E=A_E-M-rho >= M-rho`). This is the
first unsupported bridge from exact polynomial coefficients to the
branch-specific discrepancy.

Currently established from the source-volume identity and reviewed
discrepancy floor only:

```text
e_E >= 0,
q-M = M-rho-e_E <= M-rho.
```

The desired sign exclusion needs the additional bound
`e_E >= M-rho`, which would yield `q-M <= 0`. This specialization establishes
no positive increment to the lower bound `e_E >= 0`; positive gradient
(`q>M`) remains unexcluded. No source-valid equal-pole Keller valuation with
`e_E<M-rho` is constructed either. The polynomial coefficient equations are
exact but do not, by themselves here, prove or refute the missing lemma.

**Review status:** synthesis only; no independent mathematical review has
been run on this note. No finite checks or claim of realization/exclusion.
