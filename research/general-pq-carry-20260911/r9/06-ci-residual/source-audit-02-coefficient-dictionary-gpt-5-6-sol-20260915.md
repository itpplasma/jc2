# R9-06 source audit 02 — exact coefficient dictionary and prefix scope — GPT-5.6 Sol — 2026-09-15

BASELINE
- frozen main: `2eee20e8262c66033c8242ba76061f175d71436d`
- evidence class: reconstructed dictionary from registered/reviewed miner input plus corrected-contract namespace audit

## 1. Freeze the two historically conflicting `c` symbols

The corrected B16 contract fixes

- `m = mu3 = q(0)`, weight `d`;
- `b = mu2 = A'(0)`, weight `2d-1`;
- `eta = [y^2]A = A''(0)/2`, weight `2d-2`.

Route B historically writes `c=eta`. The R5 residual miner writes `c=m`. These are different variables. In R9-06:

- `c_miner` means `m=mu3=q(0)`;
- `eta_jet` means `[y^2]A`;
- bare `c` will not be used when both namespaces are in play.

This prevents the invalid substitution of the miner slice `(b,c_miner)=(0,0)` by the Route-B slice `(b,eta_jet)=(0,0)`.

## 2. Exact miner ring and leading-root algebra

Let `d>=3`. The R5 miner uses the complete quadratic leading-root algebra determined by

`(6-8d) lambda^2 - 3 lambda + 3/8 = 0`,

represented by its audited quadratic root algebra and retaining every factor when it splits. In each field factor `K` of that algebra, write

`q(y)=y^d Q(t)`, `t=1/y`,

`Q(t)=1+q_1 t+...+q_(d-2)t^(d-2)+c_miner t^d`.

After the proved descending solve for the coefficients of `A`, all remaining equations are exactly

`R_e=[y^(4d-e)]E`, `2d <= e <= 4d-4`,

with

`wt(q_r)=r`, `wt(c_miner)=d`, `wt(R_e)=e`.

No free coefficient other than the required missing linear term of `q` has been set to zero. The miner proves conversely that zeros of all these rows reconstruct exactly the normalized polynomial-solution locus at its reviewed dictionary scope.

Thus the actual graded ring for the prefix-CI target in one field factor is

`S_d = K[q_1,...,q_(d-2),c_miner]`,

of dimension `d-1`, and the ACTUAL prefix is literally

`J_d=(R_(2d),R_(2d+1),...,R_(3d-2)) subset S_d`,

exactly `d-1` homogeneous generators. The full residual ideal is

`I_d=(R_(2d),...,R_(4d-4))`.

Any cover or normal-form argument in R9-06 must therefore carry images of these literal `R_e`; a relation only among a larger surrogate ideal, Route-B rational identities, the companion module after adding later rows, or a comparison model does not establish membership in `J_d`.

## 3. First prefix row and safe monic elimination

For every `d>=4` and every leading-root factor, the miner proves that the coefficient `gamma_d` (called `eta_d` in that miner note, not `eta_jet`) of `c_miner^2` in `R_(2d)` is a unit. Hence

`R_(2d)/gamma_d = c_miner^2 + ell*c_miner + h`

with `ell,h in K[q_1,...,q_(d-2)]`.

Therefore quotienting by the ACTUAL first prefix row produces a rank-two free module over `K[q_1,...,q_(d-2)]`, with basis `(1,c_miner)`, without discarding `c_miner=0` or the discriminant-zero stratum. This is a legitimate first monic finite-free step because the monic polynomial is itself an actual generator of `J_d`.

The older companion module (miner equation (13)) uses every `R_e` for `e>2d` and was built for the full residual ideal. It may not be substituted wholesale for a `J_d` proof: for CI descent only the columns/images coming from `2d<e<=3d-2` are prefix rows; rows `e>=3d-1` belong only to `I_d`.

## 4. CI-to-B16 consumer status

The live graph's `direct-resj-ci-alone-suffices-prefix-certificates` is AUTHOR-PROOF/review-pending, but its elementary Proposition 1 has been controller-verified: if these `d-1` literal prefix rows are a regular sequence/origin-supported for `d>=4`, then the quotient top weight is `2d^2-3d`; in particular the full residual rows of larger weight do not create the finite-colength conclusion — CI alone already yields it. R9-06 will rederive the degree step before terminal consumption rather than promote the unregistered note wholesale.

## FIRST GAP
Construct the finite-free descent using only images of `R_(2d),...,R_(3d-2)`. The first quadratic cover is safe. Every subsequent purported cover must exhibit a monic scalar relation whose coefficient is an explicit combination of remaining ACTUAL prefix rows in the current finite-free algebra.

## PERSISTENCE DECISION
FOLLOW THROUGH. The coefficient dictionary and the first actual-prefix free cover are now frozen without namespace collision. Next executable step: reconstruct the generic norm/adjugate theorem, including base change, factorwise handling, grading and the origin fibre, and then inspect the R8 JC2-specific section certificates to see exactly which descending coordinates they close with all higher variables retained.
