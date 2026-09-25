# Independent review: W16 strict-delayed delay-bound

## Disposition

The zero-J control and source-coordinate coefficient identity are correct within the stated `q_chart=1, n=3, beta=s` scope. They do not establish any inference for `kappa != 0`. The only valid numerical conclusion from the control is that the power identity plus all literal membership rows alone do not force a stronger universal `D`/`delta` law if zero-J pairs are admitted.

## Independent reconstruction of the control

Choose `d>=1`, coprime `h,k>=2`, `1<=m<=k`, and impose `d(h+k-m)-1>=2`. For `epsilon != 0`,

```text
P(s,t)=t^(dh),   Q(s,t)=t^(dk)+epsilon*t^(d(k-m)),
q_chart=1, n=3, beta=s, p=dh, q=dk, z=t^(-1).
```

On the selected chart the leading forms are `A=B=1`, with `B=1+epsilon*z^(dm)` after the lower Q term is included, and `D=dm`. Then

```text
B^h-A^k = (1+epsilon*z^(dm))^h-1
         = z^D * sum_(nu=1)^h binom(h,nu) epsilon^nu z^(D*(nu-1)).
```

This is an exact polynomial identity retaining all `h` coefficients. The residual has nonzero constant coefficient `h epsilon`, hence `w=dhk-D=d(hk-m)`. Both P and Q depend only on `t`, so `J_(s,t)(P,Q)=0`; identity (2) is satisfied with `kappa=0`. The stipulated strict degree convention gives

```text
D=dm,
delta=w-(d(hk-h-k)+1)=d(h+k-m)-1,
D+delta=d(h+k)-1.
```

For membership, a monomial `t^r` contributes `(-1)^(r-j) binom(r,j) u^(2r+j)` in row `j` when `j<=r`, and zero otherwise. Thus P has the stated single monomial row; Q has the sum of the `r=dk` and `r=d(k-m)` rows, with the latter zero-padded for `j>d(k-m)`. Each row is a polynomial in `u` throughout `0<=j<=q`; the endpoint `m=k` is included by taking the lower exponent to be zero. This verifies the complete literal row ranges, not just leading rows.

The family is a valid obstruction to a bound deduced solely from the power and membership constraints in a class allowing `J=0`. It is not a Keller pair and makes no claim in the `kappa != 0` class.

## Source-coordinate equation (4)

For `u=1/s`, `c=s^3 t+s`, the inverse is `s=1/u`, `t=u^3 c-u^2`. The coordinate determinant is
`det(d(u,c)/d(s,t))=-s`; therefore `{f,g}_{u,c}=-kappa*u` for a source pair of constant Jacobian `kappa`. With `v=g^h-lambda f^k`, the derivation rule gives `{f,v}_{u,c}=-h*kappa*u*g^(h-1)`.

Writing `f=sum_i f_i c^i`, `v=sum_j v_j c^j`, the coefficient of `c^N` in the bracket is

```text
sum_(i+j=N+1) (j*f_i'*v_j-i*f_i*v_j').
```

Since `N=q(h-1)` and `p+w-1-q(h-1)=delta`, this is the first coefficient with a possibly nonzero right side; it yields exactly (4). Setting `a=p-i`, `b=w-j` in its index condition gives `a+b=delta`, so the sum includes the full delta layer. The source-polynomial top coefficient satisfies `g_q(u)=beta*u^(3q)*R(1/u)^k`; if `deg_s R=r`, its order at zero is `k(3d-r)`. Thus the right side of (4) has order `1+(h-1)k(3d-r)`, as claimed, when the leading coefficients are `R^k,R^h`.

This identity is an exact necessary equation, not an obstruction: no argument here proves its convolution cannot cancel, nor that its order contradicts polynomiality. The missing inference remains the complete same-pair system with `kappa != 0`.

## Freeze and artifact audit

- Frozen base `7c5a216578e7f41fe57226079e6d3c55d95c809a` is available and is an ancestor of the current checkout. The candidate patch is scoped to adding `result.md`; it applies cleanly to an isolated archive of that base.
- `result.md` SHA-256 matches freeze: `2df76ca910baf2919a53ce34ad75fa02ba56067e8f2c401c878b80e391666094`.
- `candidate.patch` SHA-256 matches freeze: `c95c499ca66a15c10c0ce0303a8a27abaa259148b521424f46606871974e7771`.
- Six of seven listed input file hashes match. `docs/queue/w16.yaml` currently hashes to `cea8c5928ab9fbfe3e25e787adf155ebd77c321f2a170aa8ccb277c88d96f0f9`, whereas freeze records `a17fdd6e0831925a218f25a974edc7506577a2c26c514f32b9fe33ccf728b63d`.
- Recomputing the recorded `tracked_diff + LF + untracked_diff` construction against the frozen base and the currently present inputs yields `2ea38266f66bed80e5fe6b3523dd02fbb79681141ac9a997d75e03013244ce76`, not recorded `293e7c3ed9dda736a09c07ae34478cdbb2dc2d91e2588fad854c1661b14f818e`. The current queue-file mismatch explains that the source snapshot is no longer byte-identical; the recorded digest itself cannot be independently reproduced from the current workspace.
- The prescribed `proof_context.py job W16/strict-delayed/delay-bound` reader could not run because the live `docs/proof-graph.yaml` fails YAML parsing at line 1171 (`mapping values are not allowed here`). This does not affect the isolated patch-application check or the algebra above.

No author files or shared state were changed; this review is the sole output of the audit.
