# Independent audit of the two three-polar controls

22 September 2026. Fresh Astra Low review; no escalation.

VERDICT: PASS.

REVIEWED SCOPE: Both explicit complex degree-three finite-normalization
models in `../obstruction.md`, including their special fibres, exhaustive
polar sections, retained étale opens and complete removed-image supports.
The first has a non-Gorenstein triple fibre; the second is smooth with
`Pic(Y)=Z H` and `K_Y=H` of infinite order. Neither is an original plane
Keller source. The displayed exclusion of a Keller plane in the first
model also passes.

FIRST BAD BRIDGE: none.

## Frozen inputs and method

Observed HEAD and review base:
`bcf9628d1b4e1b447a943d7a2cd02c7f06d7ccc3`.
Independently recomputed SHA-256:

```text
obstruction.md
61e90303c1f443c33b490f050282ddc8e9e46401359824f7fd7a1ff0f2ac86c9
/tmp/jc2-rational-three-polar-model.patch
cbb071df396c8593bf4a5a23b52b4c80f44c4058fa852b0b18f384a2c7025b9a
```

The older author-base line in the document is provenance, not the review
freeze. I read the current plan/context, carrier contract, polar-section
proof and its scoped review, the source-section review, and the canonical
consumer in `docs/finite-boundary-carrier.md`. The two models are checked
directly below; no computation or novelty audit is claimed. The elementary
calculations provide an independent reconstruction without a duplicate
checker. No authoritative file or Git index was changed.

## Quotient model

The diagonal action is free off the origin and its invariant ring is the
third Veronese subring, hence normal. The cubics have no common nonzero
zero: on the three roots of `u`, `v` is respectively `t^3`, `s^3`, or
`2s^3`. The homogeneous parameter ideal is therefore irrelevant-primary,
which makes the polynomial ring finite over `C[u,v]`. Its invariant
subring is finite too. The origin is singular (embedding dimension four),
and all other points are smooth because the quotient there is étale.

The invariant field is `C(r,t^3)=C(r,u)`. In homogeneous coordinates
`r=R/T`, the rational function is

```text
v=u(R^3+T^3)/(RT(R-T)).
```

Over `C(u)` numerator and denominator are coprime degree-three forms, so
the field extension has degree three. Normality and finiteness identify
the invariant ring with the entire integral closure, not an intermediate
affine chart.

For a scheme-theoretic check of the special fibre, put
`A=s^3,B=s^2t,C=st^2,D=t^3`. Then `u=B-C`. Taking invariants commutes
with this quotient in characteristic zero, and the squarefree polynomial
`st(s-t)` gives reducedness. With `B=C`, put
`a=A-B,b=D-B,c=B`. The Veronese relations become exactly
`ab=ac=bc=0`. Thus the completed local ring is the stated ordinary
three-axis ring. The normalization quotient has dimension two, and the
nonzerodivisor `a+b+c` gives `C[a,b]/(a,b)^2`, with two-dimensional socle.
The Gorenstein/nonzerodivisor criterion applies; see
[Stacks 0BJJ](https://stacks.math.columbia.edu/tag/0BJJ), whose statement
and proof were checked. Completing the three axes by distinct points
gives three projective lines with Euler characteristic `3-2=1`.

There is also a direct algebraic check of the infinity filling, independent
of the analytic covering argument. On the target chart `w=1/v`, consider

```text
w u (R^3+T^3) - RT(R-T)=0
```

in `P1_[R:T] x A2_(u,w)`. No fibre polynomial vanishes identically, so
this projective map has finite fibres and is finite. Near `w=0` the
three roots `0,1,infinity` are simple for every `u`; the map is étale
there, with three disjoint sections and simple poles. In fact this chart
is smooth: on the equation `R^3+T^3` cannot vanish, and if both partials
in `u,w` vanish then `u=w=0`, where the root derivative is nonzero.
It has the same field and so is the normal infinity chart. Gluing it to
the invariant-ring chart proves exhaustiveness and leaves the vertex
and all special-fibre components intact.

Direct differentiation gives the stated `J`. It has weight four, so
`J^3` is invariant. On the quotient smooth locus the finite map is étale
exactly where `J` is nonzero. On the three zero-fibre rays its values are
nonzero generically (respectively `-3t^4,-3s^4,6s^4`). Its homogeneous
zero lines meet none of those directions. Each therefore maps onto a
line `v=lambda u`, with `u` nonconstant. These account for the entire
removed image, including the origin. All nonzero fibres meet the étale
open densely as well. Flatness over `C[u]` follows from torsion-freeness.

Finally, an original Keller plane retained in this model would lie in
the smooth quotient locus. Pulling back the finite étale degree-three
cover gives a trivial cover of complex affine two-space; a component
supplies a dominant lift `(s,t)`. The polynomial chain rule then forces
the nonconstant polynomial `J(s,t)` to be a unit. Dominance makes
substitution injective, contradicting that assertion. This excludes only
this explicit quotient model as an actual source normalizer.

## Smooth model

At the three candidate basepoints the respective pole residues are
`u`, `u-1`, and `u-2`. The remaining terms are regular locally, including
at infinity after `s=1/t`. Consequently the local expression is exactly
`tau/s+h`, with indeterminacy ideal `(tau,s)`. In the chart `tau=sq`,
the resolved function is `q+h(sq,s)`. In the chart `s=tau z`, its inverse
is `z/(1+z h(tau,tau z))` near `z=0`. The latter has derivative one in
`z` along the strict polar section. These charts resolve every basepoint
and prove that no exceptional curve is an additional polar component.
They also prove étaleness along all three polar sections, including their
intersection points with exceptional curves.

At `u=0,1,2`, the strict fibre retains exactly the other two distinct
simple poles, hence has degree two. The exceptional curve has affine
coordinate `q`, and `v=q+h(0,0)` has degree one. Each fibre is reduced:
locally its equation is `sq=0` on the first blowup chart. The two
components meet transversely once. At every other parameter the map has
three simple poles and degree three. These checks include all parameter
levels and rule out contracted components. Properness over the target
follows from projectivity over `A1_u` and the closed graph. The finite
fibre criterion therefore applies; see
[Stacks 02LS](https://stacks.math.columbia.edu/tag/02LS), whose statement
and proof were checked. Thus `rho` is finite of degree three, and its
normal affine finite chart is the full target normalization.

On each smooth part of a fibre component, `u` is a base coordinate.
The degree-one, two or three characteristic-zero rational map has
nonzero derivative generically, so the étale open meets every component.
The nonétale locus is closed in the proper family and disjoint from the
polar sections. It has finite intersection with every fibre, hence is
finite over `u`. Its entire image is therefore finite over `u`; no
vertical omitted component has been overlooked. The nodes themselves
are allowed in that nonétale locus.

For the divisor calculation, the projective bundle gives `Pic(S)=Z H`,
and each of the three blowups adds an independent exceptional class.
Removing the strict polar sections imposes precisely `H-E_i=0` in
the divisor localization sequence. All schemes here are regular, so
Weil class groups equal Picard groups. The quotient of the free group
on `H,E_inf,E_0,E_1` by these three primitive independent relations is
`Z H`, with no torsion relation. The blowup formula gives
`K_Z=-2H+sum E_i`, hence `K_Y=H`. Whole `u`-fibres are principal and
cannot represent this nonzero class even rationally.

REPLACEMENT ARGUMENT: none required. The explicit infinity equation above
is an independent verification of the first model's filling assertion.

CONDITIONAL SUFFIX THAT SURVIVES: The degree-three marked genus-zero
embedding remains compatible with these controls. Non-Gorenstein fibres
prevent assuming a dualizing line globally, while the smooth control
prevents deducing canonical torsion from this geometric interface alone.

UNNECESSARY DEPENDENCIES: The quotient control's sections can be checked
by the explicit finite infinity chart; neither model requires a general
classification of rational fibrations or a new actual-source theorem.

NON-CLAIMS: No original Keller pair, unrestricted JC2 result, blanket
exclusion of `(g,k)=(0,3)`, classification of three-polar families, or
contradiction to the original-plane canonical consumer. A smooth ambient
normalizer and exhaustive retained-open geometry are insufficient for
canonical torsion; the original-plane embedding remains additional data.
The two-dimensional curve models assert no higher-dimensional inversion
principle and do not exclude the existing three-dimensional control.

REOPENING CONDITION: A changed model or a concrete defect in these
calculations; a positive torsion theorem needs additional actual-source
information absent from the smooth control.
