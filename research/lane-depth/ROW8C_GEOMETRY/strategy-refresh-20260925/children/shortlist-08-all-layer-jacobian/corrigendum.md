# Corrigendum: the residue projection is only the origin Jacobian

25 September 2026. This corrects the proposed all-layer reading of (R) in
`result.md`. The source cone was incompletely imposed there: the asserted
term `(R_k)` for every `k>=2` used `k+2m>=0` but omitted `k+3m>=0`.
The equation (K), the two transported chart identities (J_i)/(T_i), and the
exact shortlist-01 control calculation remain valid. The claimed
high-positive-layer consequence does not.

## Full integer constraint

A summand of (R) is nonzero only if both source monomials lie in the cone:
\[
k+2m\ge0,\quad k+3m\ge0,\quad
(1-k)-2m\ge0,\quad(1-k)-3m\ge0. \tag{C_R}
\]
For `k>=1`, the first two inequalities give
`m>=ceil(-k/3)=-floor(k/3)`; the last two give
`m<=floor((1-k)/2)=-ceil((k-1)/2)`. (The divisions by 3 in the
upper pair are weaker.) An integer exists only if
`floor(k/3)>=ceil((k-1)/2)`. This holds for `k=1,3` and fails for every
`k>=2` other than 3: for `k>=4`, `k/3<(k-1)/2`. At `k=1`, the sole value
is `m=0`, whose weight in (R) vanishes. At `k=3`, the sole value is
`m=-1`.

For `k<=0`, put `r=-k>=0`. The first pair gives
`m>=ceil(r/2)`; the second pair gives `m<=floor((r+1)/3)`. An integer
exists only when `ceil(r/2)<=floor((r+1)/3)`, which holds for `r=0,2`
and fails for every `r>=1` other than 2 (for `r>2`, `r/2>(r+1)/3`). At
`r=0`, `m=0` contributes zero; at `r=2`, `m=1`.

Thus the complete, nonzero support of (R) is exactly
\[
 a_{-2,1}b_{3,-1}-a_{3,-1}b_{-2,1}=1. \tag{R_corr}
\]
Since `t^-2 D=x` and `t^3D^-1=y`, this is just
\[
 [x]P\,[y]Q-[y]P\,[x]Q=1,
\]
the constant coefficient of `J_xy(P,Q)=1`, equivalently the Jacobian at
the source origin. The positive layer is only `k=3`, which is the `y`
coefficient and appears by transverse order three at both centers. No
arbitrarily high layer survives. Consequently (R_corr) is a finite local
jet consequence, not the requested all-layer conservation law.

## Disposition

Keep the exact Laurent identity (K), its two chart transports, and the
shortlist-01 hostile control: its left side of (R_corr) is zero, in
agreement with `J(0,0)=0`, whereas an exact Keller pair requires one. The
control still cannot imply anything about exact-J factor valuations.

The attempted scalar projection supplies no new source-global constraint
beyond the already known coefficient tower. The archived unbounded-support
family still shows that support and prescribed finite jets alone do not
bound positive layers, but it fails exact J at a critical point. The reviewed
source-jet sequence realizes every finite chart order with source
polynomials, but no single exact Keller pair. Neither is a control satisfying
(K), so neither is a no-go for a stronger exact-J theorem.

**Corrected status:** no new all-layer theorem and no exact-J no-go. The first
checkpoint has identified that this coefficient projection collapses to the
known origin Jacobian; a different invariant would be required to constrain
the shortlist-01 signed factor ledger.
