# Independent Luna review: m=7 total residual aggregate

**VERDICT: PASS WITH SCOPE.** No invalid bridge occurs within the frozen
aggregate claim. The identity is exactly the weighted sum of the reviewed
per-prime ledger and the generic residue-degree formula. The resulting
bounds depend on source data; they do not give a uniform per-prime residual
bound.

## Freeze and review route

The candidate freeze pins base commit
`608cbe36ec7d0fa6b5958ff065f3b2368058a3eb`. The shared checkout later
advanced to `f14f99ab85a1c1383682b31bad8339ac1097c6eb` while this review
was being recorded. The candidate result, its patch, and all eight cited
input hashes match `freeze.json`; the audit is on those frozen bytes. I read
the exact source-bound per-prime ledger and its
review, the full-source-incidence and line-cubic incidence packets/reviews,
and the positive-`xy` CAP proof/review. The review was a fresh direct
`gpt-6-luna` agent run at maximum reasoning effort, separate from the
packet author.

## Aggregate reconstruction

For every actual missing prime `B -> Gamma_3`, the reviewed common-resolution
ledger is

```text
delta_B*d_i = 3*I_{i,B} + T_{i,B},   I_{i,B}, T_{i,B} >= 0.
```

Here `delta_B=f_B` is the residue degree for `B -> Gamma_3`; `T_{i,B}`
retains the other source, missing, and exceptional intersections. The
degree `d_i=deg g_i(p,q)` is the same for every prime over `Gamma_3`.
At its generic point the target divisor is smooth, and the residue
extension is separable in characteristic zero. Thus the finite-normalizer
decomposition formula is

```text
sum_{D -> Gamma_3} rho_D*delta_D = mu.
```

For retained `D`, the generic point lies in the original plane `U`, where
the Keller map is étale, so `rho_D=1`. Therefore
`mu_miss=sum_{B missing -> Gamma_3} rho_B*delta_B=mu-mu_ret`, with
`mu_ret=sum_{D retained -> Gamma_3} delta_D`. Multiplying each reviewed
ledger equation by `rho_B` and summing gives exactly

```text
sum_B rho_B*T_{i,B}
  = d_i*(mu-mu_ret) - 3*sum_B rho_B*I_{i,B}.
```

Nonnegativity gives `0 <= sum rho*T <= d_i*mu_miss`. The reviewed leading
term cancellation in `g_i(p,q)` gives `0 <= d_i <= 6n-1`: the degree-`6n`
terms `q^2` and `lambda^2*p^3` cancel, and all remaining terms have degree
at most `6n-1`. Hence
`sum rho*T <= (6n-1)*mu_miss <= (6n-1)*mu`. This is an exact
source-dependent aggregate, not a uniform constant.

## Signed bound, CAP, and per-prime scope

The two-form step is valid. For `a_B=v_B(xy)>0`, put `t=xy` and
`H=x^3*y^2`; then `dx wedge dy=-dt wedge dH/H`. At a normalized divisorial
valuation with `v_B(t)=a_B`, this gives
`ord_B(dx wedge dy) >= a_B-1`. For a finite map over the generically
smooth target curve, the codimension-one differential calculation gives
`ord_B pi^*(dP wedge dQ)=rho_B-1`; the residue extension is separable.
Since `dP wedge dQ=dx wedge dy`, it follows that `a_B<=rho_B`. For
`a_B<=0`, this inequality follows directly from `rho_B>=1`.

Since `T_{i,B}>=0`, primes with `a_B<=0` contribute nonpositively to
`A_i=sum_B a_B*T_{i,B}`. For the positive sector, the per-prime ledger
gives `T_{i,B}<=delta_B*d_i`, while `a_B<=rho_B`; therefore

```text
A_i <= d_i*sum_{a_B>0} a_B*delta_B
    <= d_i*mu_miss.
```

The reviewed CAP identity is used only for `a_B>0`. The two marked primes
contribute `4`, and every positive-`a_B` prime over `Gamma_3` contributes
`2n*a_B*delta_B`, so
`sum_{a_B>0}a_B*delta_B <= (C(P)-4)/(2n)`. Combining these inequalities
with `d_i<=6n-1` gives the displayed bound

```text
A_i <= (6n-1)*min{(C(P)-4)/(2n), mu}.
```

The bound is source-dependent because neither `C(P)` nor `mu` has a
uniform upper bound in the reviewed carrier. The per-prime estimate
`T_{i,B}<=delta_B*(6n-1)` also grows with residue degree; it is not a
`delta_B`-independent bound. CAP gives no control of the `a_B<=0` sector.
The line-scheme identity identifies the common intersection on
`P=x_*` only; it gives no bound for the rest of `T_{i,B}`. The scaling
and local rational-function models are explicitly formal controls and
do not construct an actual polynomial Keller source.

## Scope and remaining gap

**FIRST BAD BRIDGE:** none within the candidate's conditional claims.
The exact aggregate and signed bounds follow from the reviewed inputs.

The first missing source input remains a bound on the missing residue mass
over `Gamma_3`, the retained complementary mass, or a source-derived
control of the off-marked and exceptional residual contacts. No uniform
per-prime bound, actual-source counterexample, row-8c exclusion, or JC2
conclusion follows. The review does not elevate the formal scaling control
to an actual source.
