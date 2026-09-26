# Author audit: ramified actual-prime selector

26 September 2026. Scope: author-level audit only for
`W16_SCOPE_ASSEMBLY / all-prime-adapter-coverage`. This memo does not accept
or promote the candidate; independent Luna review remains required.

Audited input: `ramified-prime-selector-20260926.md`, exact commit
`cc5fcbcb7a65b50cbbd8ca4016f63cc1037a729e`, SHA-256
`db87a85522ce90795c9643b8782fd63f9195733035c9d2db8f4dd133f30b6e1c`.

## Purity selector

The source-global implication is sound under the stated normalizer
construction. Since `J(P,Q)=kappa!=0`, `P,Q` are algebraically independent,
the source map is dominant and etale, hence quasi-finite. Zariski's Main
Theorem supplies the finite normalizer `Y=Spec(A)` of the target in
`L=C(x,y)` with the original `X=A2` embedded as an open. The coordinate ring
`A` is a domain, so `Y` is integral and connected; `pi:Y->T=A2` is finite
dominant and generically separable (characteristic zero). At every height-one
point of `Y`, its local ring is a DVR.

If `pi` is unramified at all height-one points, purity applies pointwise:
for each `y in Y`, `O_(Y,y)` is normal, `O_(T,pi(y))` is regular, `pi` is
quasi-finite, and the local dimensions agree because `pi` is finite
dominant. The codimension-one specializations are unramified by assumption.
Thus `pi` is etale everywhere. The cited Stacks Project Lemma 58.21.4
(tag 0BMB) has precisely these local hypotheses. A finite etale cover of
complex `A2` is a disjoint union of copies of `A2` because
`pi_1^et(A2_C)=1`; integrality of `Y` makes this cover connected, so its
degree `mu=[L:K]` is one. The independently reviewed terminal consumer
`UFC_MU_ONE_TERMINAL_INVERSE` applies to this same original Keller map:
generic degree one implies injectivity and then Ax–Grothendieck gives a
polynomial automorphism. Therefore a non-automorphism forces failure of
unramifiedness at some height-one point of `Y`.

That point is outside `X`, since `pi|X=F` is etale. At a height-one point
the residue-field extension is separable in characteristic zero; for the
finite map of DVRs, failure of unramifiedness is exactly normal ramification
index `e_M>1`. This produces at least one actual ramified missing prime,
without assuming a boundary component count, residue-degree restriction,
smoothness of all of `Y`, or a chart parameter. The chain does not use
properness of `F`; finiteness is asserted only for `pi`.

## Chart ramification adapter

For an admitted chart map `lambda:Spec C[u,c]->Y` whose generic divisor
`u=0` dominates the chosen `M`, let `s` be its DVR ramification index. The
map is generically finite; both tangential residue extensions are finite
separable in characteristic zero. At the generic points, choose normal
uniformizers `t` at `M` and `v` at its image curve in `T`. Locally
`t o lambda` is a unit times `u^s`; separability makes the tangential
differential nonzero generically. Hence the Jacobian divisor of `lambda`
has order `s-1`. The finite map `pi` has Jacobian order `e_M-1` at `M`,
since its residue extension is separable. Pulling this divisor back and
using the determinant chain rule gives

```text
ord_(u=0) Jac(pi o lambda)
  = (s-1) + s*(e_M-1) = s*e_M-1.
```

The admitted source-coordinate chart formula is
`Jac_(u,c)(P o lambda,Q o lambda)=-q_chart*kappa*u^(e_chart-1)`;
its order is `e_chart-1`, so `e_chart=s*e_M`. In the usual chart
substitution this `e_chart` is the BGV chart exponent named `e`. It is not
the source Euler delay `ell`, the actual-normalizer ramification `e_M`, the
chart-map index `s`, the Kummer exponent `q_chart`, the residue degree `f`,
or the singular stabilizer `g`.

Consequently the selected actual prime has `e_chart>=2`. An `e_chart=1`
chart forces both `s=e_M=1`; the reverse implication need not hold unless
`s=1`. In particular one must not claim that every chart with
`e_chart>=2` lies over a ramified `M`. The candidate states this direction
correctly. The adapter requires the actual whole-chart morphism to `Y` and
generic separability along both divisors; both follow from the admitted
chart in the reviewed source-coverage result plus characteristic zero, but
should remain explicit in any independent review.

## First missing bridge and disposition

No gap was found in the source-global selector under its stated
Zariski-main/purity hypotheses, nor in its use of the reviewed degree-one
suffix. The chart order formula is valid with the generic-finite,
separable-residue hypotheses made explicit above. This supplies a legitimate
existential entrance into the sector `e_chart>=2`; it does not force
`q_chart=1`, `e_chart=2`, a beta profile, or any delay condition.

The first remaining mathematical gap is the uniform exclusion (or another
contradiction consumer) for the same-source actual records selected in the
ramified sector. Existing `e_chart=1` work is not a prerequisite to this
route. Preserve every companion prime in any joint argument and keep
`K_source`, `K_cover`, `e_M`, `s`, and `e_chart` distinct. No W16 or JC2
conclusion follows until the ramified-sector consumer is proved and
independently reviewed.
