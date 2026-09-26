# Independent audit: primitive-Xi reduced Bezout cofactors

25 September 2026. **PASS WITH SCOPE.** The exact reduced-cofactor calculation,
degree bounds, denominator support, and claimed specialization gap are valid in
the frozen literal q=1 terminal source-profile slice with `G>=3`. The first
missing bridge remains a consequence of the complete same-pair system that
controls the fibrewise reduced Bezout pair. No source pair is constructed or
excluded.

## Frozen inputs

The audited result is pinned by the job freeze at base
`b64656298e6c03aa1b47fb0bba86a9c7caa3f68d`. Its result hash is
`94615c8dbb85039d7397d3141eaedd6aa6191ea8cc49623c82bbbf97e2f5c499`, and its
candidate patch hash is
`d47f15bd88051cc5fa1f2128079f7b737aa01d316ffeadad45e2caa4a66885d8`; both
match `freeze.json`. The cited primitive-cofactor predecessor has hash
`4a5c1a56ca69475d0c4a3c26a2a0a1de4192d3e5659abad16c497662a62a020c` and its
independent review has hash
`8392473465f852899e43ee9c2050d449d0ac43c80252f52cde00be4c9fa47a67` as
recorded in the job freeze. The reviewed vertical-content result hash is
`afd74091d5b250016ed4de679caaa28063487585379e62751fa550d2f1914e47`; the
strict-Wronskian divisor result hash is
`2caf6abb2c80c10d03f3036569c69c250dd722bf327afd3ec80fdee4a7029be2`; and the
Moskowicz filter review hash is
`b8a81b464e64e668147106989dae43e518b6316c181238fd520a3836aab6a62b`.

## Independent algebra check

Put `F=P_t`, `K=Q_t`. The constant Jacobian gives
`(-Q_s/kappa)F+(P_s/kappa)K=1`, so `F,K` are coprime in `C(s)[t]`. For
`p,q>=2`, the unique reduced representative has
`deg_t(u)<q-1`, `deg_t(v)<p-1`; uniqueness follows because a difference of
Bezout pairs has form `(T K,-T F)`, and the strict bounds force `T=0`.

Divide `Q_s=H K+R_Q`. Since `deg_t(Q_s)<=q` and `deg_t(K)=q-1`, `H` has
degree at most one. Writing `Q=sum_(j=0)^q b_j(s)t^(q-j)`, its coefficients
are exactly

```text
H1=b0'/(q*b0)=rho'/(d*rho),
H0=(b1'-(q-1)*b1*H1)/(q*b0),   b0=beta*rho^k.
```

Then `u=-R_Q/kappa`, `v=(P_s-H P_t)/kappa` give `uP_t+vQ_t=1`. The
leading `t^p` term in `P_s-H P_t` cancels because
`(alpha*rho^h)'/(alpha*rho^h)=p*rho'/(d*rho)=H1`, giving
`deg_t(v)<=p-1`. If equality held, `vQ_t` would have degree `p+q-2`, while
`uP_t` has degree at most `p+q-3`; their sum could not be 1. Thus
`deg_t(v)<=p-2`, as claimed. Subtracting these cofactors from
`(-Q_s/kappa,P_s/kappa)` gives exactly the syzygy
`(H Q_t/kappa,-H P_t/kappa)`.

The only divisions are by `q*b0` in `H` and its use in the remainder and `v`;
a common denominator supported on roots of `rho` exists (a denominator
`b0^2` suffices). The `G>=3` arithmetic is only a filter on `d` and
`deg_s(rho)`; it imposes no order condition at a chosen root and no condition
on the lower coefficients there. The cited Moskowicz review supports this
filter only for a literal same-source q=1 profile and grants no chart
admission.

## Specialization and retained constraints

For any chosen common denominator `delta`, the cleared identity is
`delta*u*P_t+delta*v*Q_t=delta`. At a root `s0` of `rho` where `delta(s0)=0`,
both leading coefficients vanish, and specialization is indeed `0=0`. This
does not assert that every reduced denominator vanishes at every root; when a
particular denominator does not vanish, the cleared identity specializes to
the corresponding nontrivial fibre identity. Neither case yields the claimed
pole contradiction. The original polynomial Jacobian specializes to
`P_s Q_t-P_t Q_s=kappa`, so the specialized derivatives are coprime; their
reduced Bezout degrees are governed by the smaller fibre degrees and need not
match the generic pair.

Differentiating `J=kappa` in `s,t` gives the two displayed cross-derivative
identities with the stated signs. They are consequences of the exact
constant-J row. The vertical-content review classifies roots of the content
of `Xi` as exactly one-output-zero fibres; it does not assert that every root
of `rho` is such a content root or remove the degree-drop specialization gap.
The strict-Wronskian result likewise retains the complete power, Jacobian,
cross-Jacobian, and chart-membership systems. The membership rows listed in
the target constrain the original coefficient arrays; they do not assert
membership of rational `u,v` or cancel their denominators. Membership of `W`
is automatic from `W=Q^h-lambda*P^k` once `P,Q` lie in the chart ring.

## Verdict and boundary

**First invalid bridge: none found.** The exact reduced pair and bounds pass,
and the denominator-clearing argument establishes only the stated no-go for
this cofactor route. The full common-power convolution, every Jacobian and
cross-Jacobian coefficient, and all actual membership rows remain coupled and
uneliminated. No full profile, source admission, q-chart>1 transfer, target
integrality, W16 conclusion, or JC2 conclusion follows.
