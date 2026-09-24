# Frozen m=7 residual source packet

Frozen derivation/input base: `5f73e733e6a53ca500c68907b0d9c8fdad24037c`. Publication commit for the initial checkpoint: `933d1759d1fc142884f8ed7fc5fd6c65f6ebec71`; the current working tree is based on the publication commit.
Scope: exact m=7 split-chart source, full off-line contribution `T_iB` for actual `B -> Gamma_3`; not unrestricted JC2.

## Exact setup and reviewed identities
For one original plane Keller pair and its actual finite normalizer, retain the common-frame cubics
`g_i(X,Y)=(Y-theta*X-zeta)^2-lambda^2*(X-beta_i)*(X+alpha+beta_i/2)^2`, with `beta_1-beta_0 != 0`, `A=alpha+3(beta_0+beta_1)/4 != 0`; actual Chau normalization `(p,q)` of degrees `(2n,3n)` and its leading ratio; and each actual `B -> Gamma_3` with normalization map `q_B` of degree `delta_B`. Set `h_i=g_i(p,q) o q_B` and `Delta_B=P_B-x_*`.

Reviewed complete ledger: `delta_B*d_i=3*I_iB+T_iB`; `T_iB` includes retained-source, every other missing prime, and all exceptional contacts with multiplicities. Reviewed division gives `(h_i,Delta_B)=(R(Q_B),Delta_B)` and `(h_0,h_1)=(R(Q_B),Delta_B)`. These determine line support and multiplicities only; off-line cubic zeros remain unconstrained. `d_i<=6n-1` implies `T_iB <= (6n-1)*delta_B-3*I_iB`, which scales with `delta_B`. Source CAP bounds a weighted positive-`a_B` sum using `C(P)` but has no upper bound on `C(P)` and gives no control for all `a_B<=0`; preserve every signed `a_B` and divisor term.

## Controls / forbidden transfers
The target-curve control `(lambda,theta,zeta,alpha,beta0,beta1)=(1,0,0,0,0,1)`, `(p,q)=(z^2,z^3+z)` has line roots where both cubic restrictions are nonzero; it is not an actual Keller source. The separate smooth-fibre control has Jacobian `-f(u)`, not 1. These reject target-only or fibre-only allocation claims, not a stronger theorem from the original source. Do not repeat line-scheme or smooth-fibre-only arguments.

## Required question
Compute/eliminate `Q_B` between the two cubic restrictions away from `P=x_*`, tracking divisors and multiplicities. Determine whether the resultant imposes a source-valid restriction on every off-line zero, or only target-equation information. No target-equation conclusion transfers to the original source without an explicit adapter.

## Exact reviewed files and SHA-256
- `research/coord-20260924/queue/contact/m7-full-source-incidence/candidate.patch` `ba376e7e498a159ccc59037c95aebbf3814231ba8afa37749803798f66e20107`
- `research/coord-20260924/queue/contact/m7-full-source-incidence/freeze.json` `4b8a7fd9e620da7cbd8155e12d5be092e63ac14c504a6a241a9545f7b41ad84a`
- `research/coord-20260924/queue/contact/m7-full-source-incidence/result.md` `51f81866729c58f72f66f98ecd2091b82e1c1a7f479324f72ba77383822a836e`
- `research/coord-20260924/queue/contact/m7-full-source-incidence/review-luna/review.md` `bd6225ede0689836ecf0f55963829772e67ccb5b5b652e643b0551e29ecbd0ab`
- `research/coord-20260924/queue/contact/m7-line-cubic-source-incidence/candidate.patch` `c1cb8f367da4410ad921e692fd5d7b54ca378a9797826a9af6ec395de41df519`
- `research/coord-20260924/queue/contact/m7-line-cubic-source-incidence/freeze.json` `370216178f84792643f37a5dece53ebf4cf0a91879000efb8b4bdcc21f96a659`
- `research/coord-20260924/queue/contact/m7-line-cubic-source-incidence/result.md` `ac239d75d62931a13a5415f6f39247cb1420dfe18d57e1dfb1acdd9a71b4625a`
- `research/coord-20260924/queue/contact/m7-line-cubic-source-incidence/review-luna-max/review.md` `4e1008030b6d8d9809c52655eb7f641fef62b57c87a8993487e6be29102a6e6d`
- `research/coord-20260924/queue/normalizer-divisors/m7-source-bound/candidate.patch` `ee2bad28b91a561bbc22f3a500e6a403ef43eac768c1d14fe8d6874e5efee982`
- `research/coord-20260924/queue/normalizer-divisors/m7-source-bound/freeze.json` `d3b5e4ef388e09eb8c9051452e9c45708917b8ee88bf0fcddd4cfcf09c6c23bc`
- `research/coord-20260924/queue/normalizer-divisors/m7-source-bound/result.md` `e1584a71b116edeabd78c442ea251848586264b6ec9a25d0de954122ecd67eaa`
- `research/coord-20260924/queue/normalizer-divisors/m7-source-bound/review-freeze.json` `e8b1971dbd6a85084c64b334e5b33e8cf024e25a097aadffdfc85e9340f1a80a`
- `research/coord-20260924/queue/normalizer-divisors/m7-source-bound/review-luna/review.md` `fad4da5c070e662b27a6bbbbea53c3434e69b2eff7878af7a0e0f51ec32a1373`
- Closest control `research/coord-20260924/queue/contact/m7-full-residual-bound/result.md` `5241801143dbcb5e8eb4e9851b3a35f353a006c1a4e12a43f63866683d9c83c4`
