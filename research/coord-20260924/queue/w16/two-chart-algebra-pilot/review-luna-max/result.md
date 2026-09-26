# Independent Luna Max review: W16 two-chart algebra pilot

24 September 2026. Fresh independent proof reconstruction against the frozen
package. No authoritative graph or plan state was read for promotion or changed.

## Verdict

**PASS, with exact scope below.** I found no unsupported bridge in the
all-degree same-field intersection criterion, either pair-only conductor
vanishing, the `beta(s)=s` intersection induction, the q=1 chart Jacobian
transfer, or the selected-chart conditional `mu>1` argument.

## Frozen object and review separation

- Package base: `c059980ccebd4c56385a883ba0ee5628e7b0a032`.
- Candidate `result.md` SHA-256: `2cbb9272dfadf3ca7923d70f2f5c51206fcdc5785a76df0e3ec120949d24d4b2`.
- Candidate result-only uncommitted patch SHA-256:
  `36a2a90b9609f8b598fedbe4175cf9137ecdf31df9d621c0cf64e10fe3b35996`.
- Candidate package patch SHA-256, excluding `freeze.json`:
  `52b11f486fc595226478f329f6b5e354ee74045275e2c1f0f222e27944f6763d`.
- I reproduced the result and result-only patch hashes, every listed package
  payload-file hash, and the combined package patch hash. I also checked the
  frozen cited inputs against their recorded revisions and hashes.

The earlier `review-control/audit.md` is a scoped audit of the concrete
`q=1,n=3,beta=s` control; it does not cover the newly stated arbitrary-beta
formula. The earlier target-relative audit is likewise scoped to
`q=1,n=3,beta=s` and its ordinary target conductor and conditional
actual-source argument. I rederived the arbitrary-beta claims below rather
than treating either earlier audit as their verification. No separate child
or fallback review was obtained; this is the independent Luna review.

## Reviewed mathematical claims

### General q=1 intersection and Hasse criterion

The substitution is a birational change of generators in the common field:
`u=s^(-1)` and `c=s^n*t+beta(s)`, with inverse
`s=u^(-1)`, `t=s^(-n)(c-beta(s))`. Thus `u,c` are algebraically independent,
and each `G` has a unique finite expansion `sum_j p_j(u)c^j`.

Expanding each `c^j=(s^n t+beta(s))^j` shows that its coefficient of `t^ell`
is exactly

`a_ell(s)=s^(n*ell) sum_(j>=ell) binom(j,ell) p_j(1/s) beta(s)^(j-ell)`.

Each `a_ell` lies in `C[s,s^(-1)]`. The source expression belongs to
`C[s,t]` precisely when every coefficient of its polynomial-in-`t`
expansion belongs to `C[s]`. This proves the claimed equality for all
`G`, with only finitely many tests `0<=ell<=deg_c(G)` for each individual
`G`; it is not a jet cutoff. By the defining Hasse identity
`G(u,c+z)=sum_ell G_c^[ell](u,c) z^ell`, the coefficient is exactly
`s^(n*ell)G_c^[ell](1/s,beta(s))`.

The substitution has `t`-degree one with nonzero coefficient `s^n`, so a
nonzero polynomial of `c`-degree `d` has source `t`-degree exactly `d`.
Its top coefficient is `s^(nd)p_d(1/s)`. This is a nonzero Laurent
polynomial; because the element is also in `S`, it is in `C[s]`, and its
largest possible exponent is `nd`. Hence `deg_s(a_d)<=nd` and
`ord_s(a_d)>=0`, as claimed. No degree or beta-degree bound is missing.

### Pair-only conductors

Let nonzero `f in I` have common `t`/`c` degree `d` and top coefficient
`a_d(s)`. If `f*S` were contained in `I`, then in particular every
`s^k f` would be in `I`. Its `t`-degree remains `d`, while its top
coefficient has degree `deg_s(a_d)+k`; for sufficiently large `k` this
exceeds the necessary bound `nd`, contradiction.

If `f*T` were contained in `I`, then every `u^k f` would be in `I`. Its top
source coefficient is `s^(-k)a_d(s)`, which has negative `s`-order for
`k>ord_s(a_d)` and so is not in `C[s]`. This contradicts membership in
`S`. These arguments include `d=0` (then a nonzero common element is a
constant), and prove both conductors vanish for every `n>=2` and every
polynomial `beta` in the stated class. They concern only the pair `S,T`;
they do not identify either conductor with `(R:I)`.

### Explicit `beta=s` intersection

For `beta=s`, the displayed generators lie in both rings because
`s^r t=u^(n-r)c-u^(n-r-1)` for `0<=r<n`, and `c=s^n t+s` is in both.
For the reverse inclusion, each monomial `s^r` in the leading coefficient,
where `0<=r<=nd`, is realized by the proposed degree-`d` expression:
write `r=nk+delta`, `0<=delta<n`; if `k<d`, its top coefficient is
`s^(nk+delta)=s^r`, and if `k=d`, the range forces `r=nd`, supplied by
`c^d`. The exponent `d-k-1` is nonnegative in the first case. Subtracting
these expressions removes the whole top coefficient without leaving the
claimed generated ring, then strictly lowers the `t`-degree. At degree zero,
`C[s] intersect C[s^(-1)]=C`. The induction proves the equality in all
degrees for every `n>=2`.

### Actual-source q=1 chart Jacobian

On the dense overlap the chart map is
`theta(c,u)=(s,t)=(u^(-1),u^n(c-beta(1/u)))`. Direct differentiation gives
`J_(c,u)(s,t)=u^(n-2)`. For source outputs `P,Q`, the chain rule gives
`J_(c,u)(P o theta,Q o theta)=u^(n-2)J_(s,t)(P,Q) o theta`.
In an admitted actual chart, regularity of `P,Q` on `V` and the whole-chart
morphism imply their pullbacks are in `T`; the actual Keller identity thus
gives the full polynomial identity `kappa*u^(n-2)`, not only its boundary
jet. Since `n=e+1` when `q=1`, this is `kappa*u^(e-1)`; at the selected
`n=3` chart it is `kappa*u`. The order/sign matches the candidate's
`(c,u)` convention.

### Conditional `mu>1` and ordinary target conductor

For the selected actual chart `q=1,n=3,beta=s`, the exact intersection is
`I=C[t,st,s^2t,c]`, so `Frac(I)=C(s,t)` (use `s=(st)/t`) and `I` is
proper in `S`, since `s=1/u` is not in `T`. If an actual Keller map here had
`mu=1`, its nonzero constant Jacobian makes it dominant etale and birational;
it is quasi-finite, so Zariski's Main Theorem over the normal target makes it
an open immersion. A proper open subset of `A2` cannot be isomorphic to
`A2`: a curve in the complement gives a nonconstant unit on the open set,
while a codimension-two complement has the same global functions by
Hartogs, forcing an affine open immersion with identical coordinate rings
to be an isomorphism. Thus `mu=1` would give an automorphism, hence `R=S`,
contradicting `R subset I proper subset S`. Therefore every hypothetical
actual Keller chart in this selected class has `mu>1`.

If nonzero `r in R` satisfied `rI subset R`, then each `i in I` would equal
`(ri)/r` in `Frac(R)`, forcing `Frac(I)=Frac(R)`. This contradicts
`mu>1`, so the ordinary target-relative conductor `(R:I)` is zero. This
argument is conditional on an admitted actual chart; it does not assert
existence of a nonautomorphic Keller pair.

## First bad bridge, surviving suffix, and non-claims

First bad bridge in the reviewed scope: **none**. The package's next
implication, from the admitted actual chart, exact monomial Jacobian, and
`A,B in I` to integrality of `u` over the literal `C[A,B]`, is not proved
by these claims and remains open. The two pair-only conductor vanishings and
the ordinary target-relative conductor vanishing do not prove such
integrality. The independent concrete control and target-relative audits
remain limited to their stated `n=3,beta=s` scopes; neither is evidence for
the arbitrary-beta theorem beyond this review.

No conclusion is made for `q>1`, no arbitrary-beta actual-source
integrality theorem or degree exclusion is supplied, and no actual Keller
pair in the selected class is asserted to exist. The unrestricted JC2
consumer remains open.
