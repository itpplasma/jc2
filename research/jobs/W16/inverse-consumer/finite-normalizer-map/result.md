# Chart reciprocal does not descend to the full common normalization

25 September 2026. Scoped geometric obstruction to transferring chart-ring
regularity/integrality to the literal target ring. It does not close W16.
The exact reviewed source-admission, common-frame, and retained-pole results
are used with their stated hypotheses; no chart is identified with the
source when its field is larger.

## Statement

Let an actual hypothetical plane Keller source have source ring
`S=C[x,y]`, literal target ring `R=C[P,Q]`, and a finite nonempty set of
actual missing primes. Use the reviewed common linear source frame and common
Kummer normalization. Write `L=lcm(q_i)`, `z^L=x`, and
`r_i=L/q_i`. For the `i`th admitted chart in the normalization of the common
field, the chart morphism is an open immersion

```text
U_i=Spec C[t,c_i] -> Yhat,   u_i=t^r_i,
```

and on its overlap with the source open `Spec C[z,y]` the gluing is
`t=z^(-1)`, so

```text
u_i = z^(-r_i),        u_i^(q_i)=z^(-L)=1/x.
```
The retained source line `z=0` is present in `Yhat|_X=Spec C[z,y]`, but is
outside the chart open `U_i`. The rational function `u_i` has pole order
`r_i` along this retained line. Consequently `u_i` is regular on the admitted
chart but not a global regular function on `Yhat`; the chart ring is the ring
of an open, not the global integral closure ring.

In particular, no implication from “`u_i` is polynomial on the chart” to
“`u_i` is integral over literal `R`” follows from the finite-normalization
construction. Indeed, if that integrality held, then `u_i^(q_i)=1/x` would
be integral over `R` and hence over `S`; since `S` is normal and
`1/x in Frac(S)`, this would force `1/x in S`, impossible. This is the
reviewed uniform conditional consumer, now seen on the common normalization
as the omitted retained divisor where the chart reciprocal has its pole.

This is an obstruction to the proposed transfer mechanism, not a proof that
no hypothetical source exists: for any such source the chart reciprocal is
necessarily nonintegral over `R`. A source-side all-order exclusion would
need different information forcing an impossible condition (or excluding the
admitted source data directly); chart regularity and global normalization
alone cannot supply the integrality premise.

## Proof and exact scope

The common-frame theorem gives one linear source coordinate with pole at
every actual missing prime, compatible roots `w_i=z^(L/q_i)`, and the
normalization `Yhat` of the actual normalizer in `K_source(z)`. Over the
source open it is `Spec C[z,y]`; each admitted chart lifts to an open
`Spec C[t,c_i]` with `u_i=t^r_i`, and the overlap substitution is
`t=z^(-1)`. These claims include singular quotient points and all actual
primes; `K_cover` is the common extension field and is not silently replaced
by `K_source`. The displayed pole is computed entirely on the source open,
where `z=0` is a prime divisor. Thus it is unaffected by the possible
quotient points on omitted boundary charts.

For the direct nonintegrality check, `u_i^(q_i)=1/x` lies in
`K_source=Frac(S)`. If `u_i` satisfied a monic equation over `R`, its power
would be integral over `R`; because `R subset S`, it would be integral over
`S`. Normality of `S` would put that power in `S`, contradicting
`1/x notin C[x,y]`. This preserves the distinction between source and cover
fields and uses the literal embedding `R subset S`.

## Retired substitute and controls

The reviewed finite-derivation-module proposal cannot replace the missing
producer. For an actual exact-J pair, the two derivations preserving `R`
include one transverse to the retained divisor; its iterates on `1/x` have
valuations tending to minus infinity. No finite `R`-module containing the
reciprocal can be stable under both. This retires that finite-module route,
not integrality itself.

The reviewed `q=1,n=3,beta=s` polynomial arbitrary-jet family belongs to the
exact source/chart intersection and matches any fixed finite boundary jet,
but its full source Jacobian is nonconstant; it is not an exact-J source
control. The rational full-Jacobian pole model is not source-polynomial and
cannot be spliced with that family. The abstract chart-only pair
`A=c, B=u^2/2` makes `u` integral over `C[A,B]`, but its source pullback is
not polynomial, so it is not an admitted chart. These controls prevent
replacing whole-source exact equations by finite jets or chart-only
integrality.

## Disposition

Precise first gap: the common finite normalization covers the source and
admitted charts by distinct opens. It puts chart coordinates in local rings;
it does not put the chart reciprocal in the global normalization, because
that reciprocal has a pole on the retained source line. The direct literal
integrality condition is actually impossible under the hypothetical-source
hypotheses. No graph, queue, PLAN, promotion, commit, or push change is made.
