# R9-02: refutation of the surjective-etale cusp lemma used by the normalization fallback

Status: **PROVED HERE counterexample.** This packet blocks a false import from the live R10-01 normalization lane. It does not refute the correct normalization-as-etale-base-change theorem.

## Targeted inference

The live normalization fallback asserted the following general lemma for a connected affine curve `X` with an etale map

`pi:X -> A^1_s`:

> If `pi(X)=A^1`, then the compactified finite map `pibar:Xbar -> P^1_s` has degree one, hence `X=A^1`.

Its proof silently replaced

`pi is etale on X`

by

`pibar has no finite ramification`.

That replacement is false: a finite ramification point of `pibar` may lie in the deleted boundary while another unramified point over the same finite target value remains in `X`. The target value is then still in `pi(X)`.

## Explicit counterexample

Let

`X = P^1_z \ {infinity,1,-1} = Spec C[z,1/(z^2-1)]`

and define

`pi(z)=z^3-3z`.

Then `X` is connected and

`dpi/dz=3(z^2-1)`

is a unit in `O(X)`. Hence `pi:X -> A^1` is etale.

It is also surjective. For a target value `a`, roots of

`z^3-3z-a=0`

exist over `C`. A root can be deleted only if it is `1` or `-1`. The only target values at those critical points are

`pi(1)=-2`, `pi(-1)=2`.

At the exceptional values the complete factorizations are

`z^3-3z+2=(z-1)^2(z+2)`,

`z^3-3z-2=(z+1)^2(z-2)`.

Thus `a=-2` still has the allowed preimage `z=-2`, and `a=2` still has the allowed preimage `z=2`. Every other value has no deleted critical root at all. Therefore

`pi(X)=A^1`.

Nevertheless the compactification

`pibar:P^1_z -> P^1_s`

has degree three, ramification index two at the deleted finite points `z=1,-1`, and ramification index three at infinity. In particular it is not an isomorphism.

Riemann-Hurwitz checks exactly:

`(2-1)+(2-1)+(3-1)=4=2*3-2`.

## Consequence for the live normalization route

The normalization theorem saying that the global defect normalization is etale over `A^1_s` at all affine points remains compatible with this counterexample. What fails is the later conclusion that a terminal infinity point forces a finite omitted cusp value.

A boundary point with `ord_p(s)<0` and another regular source coordinate with positive order at that infinity point does NOT imply `pi(X)` omits a finite value, because finite ramification can be hidden at other deleted boundary points while finite target values retain unramified affine sheets.

Therefore the following downstream claims cannot be used without an additional sheet-completeness theorem:

- `pi(X)=A^1 => degree(pi)=1`;
- every terminal positive contact forces a nonconstant unit `s-a`;
- every terminal contact forces a finite asymptotic value on the same cusp.

A valid repair would have to prove, from the complete marked H6 source rather than from etaleness alone, that **every** point above each finite target value remains affine (or an equivalent finite-properness statement). That is essentially the missing nonproperness control and cannot be assumed.

## Route decision

**PIVOT back to fallback B / exact all-row incidence.** Keep the correct global cusp normalization as a structural interpretation, but do not use surjectivity/omitted-value claims. The next action is to seek a coefficient or residue obstruction which uses the complete marked source rows rather than topological surjectivity of an etale open curve.
