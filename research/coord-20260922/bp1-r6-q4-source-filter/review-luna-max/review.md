# Independent Luna Max review — Q4 finite branch filter

## Freeze

- Review base: `73ea85a430659be05d312c4d0cdb6a47bc0dbe0a`; `origin/main` matched.
- No tracked worktree patch. The untracked candidate and its listed dependencies are frozen by `SHA256SUMS` (SHA-256 `c33729bde7ff82d2e1acf7a9ecd3da236ed98744807d86b6468e04fa85f2d8e9`); `sha256sum -c` passed all 20 entries.
- Candidate hashes: `proof.md` `c2cfa9f567adc4aa95da10eab73e3554a18d45a78e482f88013b4fe09375776d`; `extract_orbit.sage` `5c22081b6c92855f27e0b336af81e0f1c689f5f940dd559cb164059d0d033614`; `branch_certificate.sage` `a40242f231633ef3eca2fc64cb4944e6094d39c6e8e6bdadb325323316063d63`; `Dfac.sobj` `1d06a1d32996231c514747529fd1a5d2bc9c5ec2451c2781195fe4633cc1bc28`; `bad.sobj` `6d289d1e28ae84b02abd1f5654ca2e5610219576b1e4a942634a2323b54e368f`; `Q4.sobj` `2dc12726d7040ad3042b2a7fd99877e24ffd9b139b4dfcc8e0ba25706de36f7d`.
- Producer sources replayed and pinned: bb5 `locus.sage` `8427c3359fe98c972bc55386003206bd717f085a74cbf6f4ed76b56a52f464cb`, `bad.sage` `94d26661715e6fef3164e74e19c65a283c46cb272d537fdfa7deabb04d25b49f`; bb5 proof/review `e4996939af13d734abe4b187e2913ad0358eb32fb99900986452f708e3f44dcb` / `daa6d656a7cbd9c2f7df7c529225ca4dda1d99bf9c6cbabeb1a9b48e1a8c9eff`.
- Reviewed source-count dependency: proof/review `ca90540eeb06e7a79f251338f9952810d76b6ee07ce74061942814002c136d67` / `bb1ad6d15becc40f0cae446bb643c17c94bec46728e60222182f712b97381da3`. Hostile Q3 control proof/review: `9ea9b9e837df83a0480b4b940d54be086a77f79e08273f483aff67fe85e39e07` / `188a6ddb1fca620d92debe22199017d8b71fdc6c44bd017d74225eabc71aa4d5`.
- I replayed bb5 `locus.sage`, `bad.sage`, then both Q4 scripts in a fresh `/tmp` directory; all completed under the 120-second limits and reproduced the logged factorization and branch assertions. No upstream scratch files were overwritten.
- Independent oracle source/log: `independent_norm_oracle.sage` SHA-256 `442e71a35f5e01af0f5fc532dcfb11caa43cc02a6431d4e61b3357920acc8615`; `independent_norm_oracle.log` SHA-256 `7fa743e546f7d70fa18cec0a6c40a30c2d6cf1658982fe46e1116e4885bae333`. The recorded run was `timeout 120 sage research/coord-20260922/bp1-r6-q4-source-filter/review-luna-max/independent_norm_oracle.sage`.

## Verdict

**PASS-WITH-SCOPE.** For every complex root of the irreducible degree-11 Q4 factor, the stated parametrized curve has exactly two ordinary cusps, eight ordinary nodes, and one ordinary tacnode among its finite singularities; it has no finite triple point, is birationally parametrized with normalization `A1`, and passes the displayed necessary `I=2`, two-prime source-count ledger. No first bad bridge occurs inside that claim.

This establishes an admissible curve and scalar ledger only. It does not realize actual missing primes, a global cover, a Keller pair, or a cap adapter; no actual-source conclusion is inferred.

## Evidence

### Q4 provenance and independent exact oracle

The bb5 source defines `q_a` as the polynomial part of
`w^7-(3a/10)w^5+a w^3+(70-6a)w`, with `w^2=t^4+4t`. Replaying its exact resultant/discriminant calculation gives
`D=unit (x+3)(x^2-3x+9)^3 f10(a,x)^2`, `deg_x f10=10`. Replaying `bad.sage` forms the squarefree part of `lc(f10) disc_x(f10) Res(f10,x+3) Res(f10,x^2-3x+9)`; its factor degrees are `1,1,1,2,2,2,2,4,6,11`. The unique degree-11 factor is exactly the displayed Q4. Sage certifies it irreducible, so its eleven distinct complex roots are the embeddings of one characteristic-zero number field. This confirms the Q4 provenance against bb5; bb7's older review covers Q2 only and is not used to infer a Q4 verdict.

I independently rebuilt `q_a` from the Laurent binomial formula
`Pol(w^m)=sum_{0<=k<=floor(2m/3)} binom(m/2,k) 4^k t^(2m-3k)`. Over `K=Q[alpha]/(Q4)`, I formed the multiplication-by-`q` matrix in `K[x][t]/(t^4+4t-x)`, took its characteristic polynomial in `y`, then its `y`-discriminant. This is a norm/characteristic-polynomial computation, not the packet's parameter-resultant calculation. The coefficient field is the exact degree-11 number field K; the matrix basis is 1,t,t^2,t^3, in the nested rings K[x], K[x][t], and K[x][y]. All coefficients are exact elements of K; q introduces only denominator 10 beyond the rational coefficients of Q4. No saturation or localization is used. Exact factor degrees and multiplicities are `(1,1),(1,4),(2,3),(8,2)`; the factors identify respectively the fold `x=-3`, repeated coordinate `x0`, cusp factor `x^2-3x+9`, and a squarefree degree-eight factor. The degree-eight factor is disjoint from the fold, cusp factor, and `x0`. The direct specialization at `x0` factors in `y` with degrees/multiplicities `(1,2),(2,1)`: exactly one double value and two other simple values. This independently confirms the key discriminant and “one collision, not a triple point” facts.

### Complete finite singularity census

The exact specialized `f10` has degree ten and
`gcd(f10,f10')=x-x0`; its valuation at `x0` is two, and the quotient is squarefree of degree eight. The Q4 specialization is disjoint from `-3` and the two cusp values. Thus each of the eight remaining `f10` roots has a separable `p(t)-x` fibre. Locally the four `y` values are analytic functions of `x`; a discriminant zero of order two is exactly one pair with first-order separation, hence one transverse ordinary node. These give eight distinct nodes.

At `x0`, the direct norm polynomial has one double `y` value and two distinct simple values. The exact gcd `gcd(p-x0,q-y0)` is a squarefree irreducible quadratic, and `p'` is coprime to it, so the double value has exactly two distinct smooth normalization preimages. Their tangent determinant vanishes. The numerator of the difference of their second derivatives as local graphs `y(x)` is coprime to that quadratic; hence the second derivatives differ at both conjugate preimages. Their contact is exactly two, giving one ordinary tacnode (type `A3`). The two other points in this fibre are distinct and smooth. In particular the repeated discriminant coordinate is not two nodes or a triple point.

Finally `gcd(p',q')=t^2-t+1`. At these two critical parameters `p''` and the determinant of the second and third derivative vectors are nonzero, so both are ordinary cusps. At the other critical parameter `t=-1`, `q'(-1) != 0`; independently its exact field norm is `1401923318159347171511500800000000000/25793`. That fold is a smooth point of the parametrized curve. Each ordinary cusp contributes exactly order three to the projection discriminant; the displayed cusp exponents leave no additional collision in those fibres. The fold's simple ramification accounts for its order-one exponent. The discriminant support accounts for every possible finite collision, while `gcd(p',q')` accounts for every possible failure of immersion; therefore there are no other finite singularities.

The divided-difference resultant of `p(t),q(t)` is nonzero, so a generic parameter has no second parameter with the same image. The map is finite because `t` satisfies the monic relation `t^4+4t-p=0`. Thus it is a finite birational map from `A1`, which is the normalization of the irreducible image. All identities and nonvanishing tests are in the Q4 number field, so they transport through all eleven embeddings.

### Intrinsic excess and source ledger

The two cusp branches have multiplicity two and contribute `I=2`. Every node and both tacnode branches are smooth, so they contribute zero to `I`. The plane-curve delta invariant of the tacnode is two, but the source-count symbol `Delta_y` in the reviewed ledger is not that delta invariant: it sums branch multiplicities `(m_beta-1)J-L_beta`. At the tacnode both branches have `m_beta=1`, so `Delta_y=0`, regardless of contact order.

For two hypothetical missing primes `(a_j,f_j)=(2,1),(2,1)`, `e=4,c=2,J=e-c=2`. With `L=0`, the reviewed identity gives
`mu-1=e+I J-L=4+2*2=8`, hence `mu=9`. At either cusp `b_y=1, Delta_y=2, n_y=9-4-2=3`; at each node and at the tacnode `b_y=2, Delta_y=0, n_y=9-8=1`; at a generic smooth point `b_y=1, Delta_y=0, n_y=5`. All displayed counts are nonnegative and the ledger is internally consistent.

The hostile Q3 control has a finite ordinary triple point and its reviewed source count is `n_y=1-2c-L<0`; that contradiction does not apply to Q4. The reviewed isolated-cusp `I=2` positive control already shows that `c=2` is allowed by these scalar counts. Q4 is a concrete finite-curve carrier for that relaxation, not evidence that the local counts glue to an actual Keller source.

## Scope boundary

No cap, complement group, or source-admission premise is needed for this finite branch theorem. The next obstruction belongs to global realization/filling. R6(c), the broader R6 `I>=2` sector, and unrestricted JC2 remain open.
