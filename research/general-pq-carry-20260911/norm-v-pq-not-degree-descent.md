# The norm of `V-PQ` is not a degree descent

13 September 2026. **PROVED-HERE scoped negative control.** Original
unrestricted plane JC2 remains OPEN.

This records the exact boundary of a tempting replacement for the missing
transverse-regularity producer. The norm has a genuine leading-support
cancellation, but that cancellation is not a decreasing invariant in the
standing original-plane degree order.

## Setup

Use the finite packet from `finite-magnus-transverse-packet.md` in the actual
signed-strip chart. Write

```text
n=deg_t A=beta*p,    m=deg_t B=beta*q,
V=P*U_box,           W=V-P*Q,
Y^p=P.
```

Assume `gcd(p,q)=1`, `a_q != 0`, and retain the nonzero selected-branch
coefficient

```text
U_box-B = sigma*t^(1-n) + lower t-order,
sigma != 0.
```

The Kummer conjugates are `Y -> xi*Y`, `xi^p=1`. On the selected branch,
`W_1` has degree one with leading coefficient `sigma`: multiplication by the
monic `P=A` raises `t^(1-n)` to `t`. For `xi != 1`, the top term is

```text
W_xi = a_q*(xi^q-1)*t^(n+m) + lower terms.
```

Because `gcd(p,q)=1`, the nontrivial residues `xi^q` permute the nontrivial
`p`-th roots. Therefore

```text
prod_(xi != 1) (xi^q-1) = prod_(xi != 1) (xi-1) = (-1)^(p-1)*p.
```

Consequently the exact norm support is

```text
N=Norm(W)=(-1)^(p-1)*p*a_q^(p-1)*sigma
  *t^((p-1)*(n+m)+1) + lower terms.                       (1)
```

This keeps the other Magnus constants and their zero strata; only the stated
generic top residue is used for (1).

## What the norm does and does not give

Since `V` is integral over `R=C[P,Q]`, `W` is integral over `R`. Its norm lies
in `L=Frac(C[x,y])`; normality of `R` and integrality give

```text
N=F(P,Q),    F in C[u,v].                                  (2)
```

The support cancellation is real, compared with the unreduced product bound
`p*(n+m)`. But for `q>p`,

```text
(p-1)*(n+m)+1 > m > n,
```

so `N` is not a lower-degree replacement for either coordinate. Moreover,
`F` has `v^p` coefficient `(-u)^p`, hence

```text
J(P,N)=kappa*F_v(P,Q)
```

is nonconstant. This is not a new Keller pair. At `u=0`, the norm specializes
to `F(0,v)=a_(-p)^p`; dividing by a power of `P` therefore requires a separate
zero-stratum argument and cannot be done universally.

## Boundary

The norm calculation is a reusable negative control against the inference

```text
norm support cancellation => original-plane degree descent.
```

It does not refute other norm identities, nor the terminal target. A useful
norm route would need an independent descent invariant beyond (1), with all
zero, gcd, endpoint, and source strata retained.

Replay: `check_norm_v_pq_not_degree_descent.py`.
