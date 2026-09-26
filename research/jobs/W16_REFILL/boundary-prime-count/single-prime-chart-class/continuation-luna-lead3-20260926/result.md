# Singleton q=1 source-array check

26 September 2026. Consumer: `W16_SCOPE_ASSEMBLY` (also bears on the
`W16_INTEGRALITY` alternative). Base: `4d967f008699ed1548b17e5db8da5bc41682c136`.

**Disposition: precise block.** The complete same-source array equations can
be written without losing the singleton chart endpoints or its source field,
but this check yields no uniform contradiction for `q=1,e>=3` and no actual
compatible Keller array. The branch remains live.

## Actual-source scope and chart record

Keep one hypothetical original pair `P,Q in S=C[x,y]` with
`J(P,Q)=kappa in C*`, `R=C[P,Q]`, `K_source=Frac(S)`, and its actual finite
normalization `Y=Spec(A)` in `K_source`. Assume its actual boundary consists
of exactly one height-one prime `M_1`. The chart record is

```text
(P,Q, M_1, q_1=1, e_1=e>=3, beta_1=beta(s),
 source inclusion K_source -> E_1=K_source, chart map,
 all chart branches/endpoints and any chart-omitted singular or infinity data).
```

Use the admitted whole-chart coordinates `(s,t)` and its chart coordinates
`u=1/s`, `c=s^n*t+beta(s)`, `n=e+1>=4`, with
`beta(s) in s*C[s]` and with at least one actual interior coefficient below
degree `n` (the admitted affineness condition; arbitrary formal charts are
not admitted). The singular-normalizer adapter gives `V=X union M_1`
connected, affine and normal, with `M_1,red ~= A1`; in this singleton case
the chart is the whole actual normalizer, not a newly constructed cover.
Thus

```text
U = Spec C[s,t],     V = Spec C[u,c],
s = 1/u,              t = u^n*(c-beta(1/u))
```

on their common open. Since `q_1=1`, this chart uses the original source
field; no Kummer cover is substituted for it. `M_1` is the actual omitted
prime, not a prime selected after a permutation action. The calculation below
keeps this record fixed and does not identify it with a chart from another
source. It does not assume that partial chart opens restore any singular or
infinity point omitted by the admitted construction.

The chart Jacobian in order `(c,u)` is
`J_(c,u)(s,t)=u^(n-2)`, so the same actual pair satisfies
`J_(c,u)(P#,Q#)=kappa*u^(n-2)`. This records the whole-chart form of the
nonzero constant source Jacobian. A lawful source shear removes terms of
`beta` divisible by `s^n`; exact-J forces the remaining `s^(n-1)` term to
vanish. Hence its normalized actual form is
`beta(s)=sum_(k=1)^(n-2) beta_k*s^k`, with at least one `beta_k!=0`.
No normalization to `beta=s` is justified here.

## Complete arrays and every membership row

Write both terminating arrays on this same source frame:

```text
P(s,t) = sum_(i=0)^p a_i(s)*t^i,     a_i(s) in C[s], a_p != 0,
Q(s,t) = sum_(j=0)^q b_j(s)*t^j,     b_q(s) in C[s], b_q != 0.
```

For `F=P` or `Q`, write its coefficients as `f_i(s)` and its actual
`t`-degree as `N`. The full chart expansion, with no truncation in `i` or
the chart-power index `ell`, is

```text
F(1/u, u^n*(c-beta(1/u))) = sum_(ell=0)^N H^F_ell(u)*c^ell,
H^F_ell(u) = sum_(i=ell)^N binom(i,ell)*f_i(1/u)*u^(ni)*(-beta(1/u))^(i-ell).
```

Literal chart membership is exactly
`H^P_ell,H^Q_ell in C[u]` for every `0<=ell<=p` and `0<=ell<=q`.
These are coefficient identities in the same `a_i,b_j` as the source
polynomials; they retain both ends of each finite array and every power of
`c`. The `ell=0` rows are the `c=0` restrictions; regularity of every row
at `u=0` includes the actual chart-boundary endpoint. The retained-source
endpoint `s=0` is evaluated from the same original arrays, including their
bottom and top coefficients. No endpoint value is introduced as independent
data. The affine chart is the whole actual `Y` in this singleton case; any
compactified infinity branches remain the actual-source branches recorded by
the admission data and are not replaced by a chart-cover branch.

The full exact-J system on these arrays is

```text
J(P,Q) = sum_(m=0)^(p+q-1) J_m(s)*t^m,
J_m(s) = sum_(i+j=m+1) [j*a_i'(s)*b_j(s)-i*a_i(s)*b_j'(s)],
J_0(s)=kappa in C*,      J_m(s)=0 for every 1<=m<=p+q-1.
```

So the tested system is not a zero-J control or a finite-prefix condition:
all `H` rows for both outputs and all Jacobian rows constrain the same
finite `P,Q`, with nonzero constant `kappa`. Polynomial termination is
explicit in `p,q`; no bound on them is inferred from a search cutoff.
After lawful target shears, the reviewed source-degree adapter also requires
`p=d*h`, `q=d*k`, `gcd(h,k)=1`, `h,k>=2`, and
`gcd(d,deg(r))>=3` for the common leading factor `r(s)`; these constraints
belong to this same array and are not used to normalize `beta`.

## Finding and exact gap

The chart equations supply no new source-complete elimination in this
branch. Exact-J's already known top-residue consequence removes the
`s^(n-1)` coefficient of `beta` after the lawful source shear, but the
remaining coefficients of `beta` enter every lower `H` row. Neither that
reduction nor the divisor ledger

```text
Cl(Y)=Z[M_1],    [C0]=[M_1],    [K_Y]=(e-1)[M_1]
```
conflicts with the equations above. It does not prove that the complete
different cannot equal `(e-1)M_1`: the exact Keller equation only says its
support avoids `U`, which in the singleton case is consistent with that
boundary divisor. The class-zero interior-different normalization family
from the prior packet is ineligible as a source falsifier because its
Jacobian is not constant; no conclusion is transferred from it.

The precise unresolved implication is to derive a uniform contradiction
from these complete same-pair `H` and `J` systems plus the actual endpoint
and chart-admission conditions for every `e>=3`, every remaining admitted
`beta`, and every allowed finite pair of degrees `p,q`; alternatively,
produce one complete array satisfying all those conditions with
`kappa!=0` and actual singleton source markings. Nothing in this check
establishes that such a pair exists. A fixed `n=3,beta=s` exclusion, a finite
prefix, or data from a different pair would not settle this branch.

For `W16_SCOPE_ASSEMBLY`, this leaves the `r=1,q=1,e>=3` arm uncovered; it
does not imply `r>=2` and cannot be moved to any `q>1` arm. For
`W16_INTEGRALITY`, it supplies neither a literal-`R` integral reciprocal
nor a chart exclusion. The source field, the actual missing-prime marking,
and all finite chart endpoints remain attached to the open question.

## Inputs retained

- `scripts/proof_context.py job W16_REFILL/boundary-prime-count/single-prime-chart-class`
- `research/jobs/W16/chart-coverage/general-n/result.md` and its independent review
- `research/jobs/W16_REFILL/boundary-prime-count/single-prime-chart-class/continuation-codex-luna-20260926/result.md`
- `research/jobs/W16_REFILL/boundary-prime-count/single-prime-chart-class/continuation-singleton-support-codex-20260926/result.md`
- `research/coord-20260926/connector-global-bridges/architecture-fallbacks.md`, sections A, E, F

This is a scoped block, not decisive mathematics or a promotion claim. Fresh
independent Luna review is required before any decisive source conclusion.
