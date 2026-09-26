# Independent review: pure-beta two-ended descent

26 September 2026. Consumer: `W16_SCOPE_ASSEMBLY`. Verdict: **PASS WITH SCOPE**.
The author proof establishes the stated source-ring normal form, proportional
extreme degrees and all-half-circle support proportionality, and the legal
simultaneous descent of divisible extreme powers. Its terminal
`theta=k/h`, `h,k>=2` case remains open exactly as stated. This is not a W16 or
JC2 proof.

## Independent reconstruction

Write the source polynomial ring as `C[X,Y]` and `z=XY^n`. Splitting a source
polynomial by the weight `nu=ni-j` gives components `X^aY^bR(z)`, with
`a=max(0,ceil(nu/n))`, `b=na-nu`. On replacing `X` by `X'=X-Y^-n`, a
component becomes `Y^-nu z^a R(z)` and `z=1+X'Y^n`. Polynomiality requires
the Taylor coefficients of `z^aR(z)` through order `a-1` to vanish when
`nu>0`; distinct `nu` cannot cancel because `nu=nj-k` is recovered from each
monomial `X'^jY^k`. Since `z` is a unit at 1, this is exactly
`(z-1)^a | R`. For `nu<=0` there is no condition. Thus the displayed finite
normal form is both necessary and sufficient, and each term is `B^aY^bf(z)`.
The hypersurface relation follows from `Y^nB=z(z-1)` and is injective after
localizing at `Y`; the quotient is a domain. The intersection of the two
polynomial rings is integrally closed in their common fraction field. Hence
if a source polynomial `H` has `H^m` in the intersection, then `H` is integral
over it and belongs to it. No UFD assertion about the generated ring is used.

For the actual chart, `X=(-1)^n x`, `Y=y`, so `z=(1-u^nc)^n`; its first
nonconstant term is a nonzero multiple of `u^nc`. In each normal-form weight
piece the least `u`-order is `-nu+n j`, with `j` the Taylor order at `z=1`.
At a tied order distinct weights give distinct powers of the transcendental
`c`; cancellation cannot enlarge the intersection. This verifies the stated
pure-beta chart adapter at `e=1`, while leaving other chart types outside its
scope.

For the homogeneous obstruction, evaluating a nonzero constant bracket at
the origin forces an `X` linear term and a `Y` linear term, so the two weights
are `n` and `-1`. Up to order the components are `F=Y f(z)`, `G=B g(z)`.
Direct differentiation gives the stated bracket
`(1-2z)fg-z(z-1)(fg'+nf'g)`. Its top coefficient is
`-(2+deg(g)+n deg(f))*lc(f)lc(g)`, so it cannot be a nonzero constant. Thus
the homogeneous constant-bracket exception is excluded for every `n`.

The Jacobian has weight shift `-(n-1)`. If the lower extreme weights summed
to more than `n-1`, no constant bracket term could occur; equality would
leave a forbidden homogeneous constant-bracket pair. Therefore the lower
components commute. The same argument at the upper extremes gives commuting
top components. Contracting `dF wedge dG=0` with
`nX d_X-Y d_Y` gives `nu F dG=mu G dF`: zero weight paired with a nonzero
weight would force the zero-weight polynomial to be constant, and opposite
signs would make a positive product of powers constant. The nonzero
Jacobian at the origin supplies a `-1` component in one output and an `n`
component in the other. Applying the sign restriction at each extreme forces
both lower weights negative and both upper weights positive. This justifies
both sign claims; centering excludes constant extreme components.

At any weight `v=(r,s)` with `r+ns>0`, each output has positive `v`-degree:
for nonnegative coordinates use its positive X and Y degrees; for `s<0` use
a positive `w`-weight monomial, and for `r<0` use a negative one. Also
`d_v(P)+d_v(Q)>r+s`: the nonzero Jacobian at the origin gives an X-linear
term in one output and a Y-linear term in the other. The normal form makes
the former `X R(z)` with `(z-1)|R` and `R(0)!=0`, so it has a monomial
`X^(j+1)Y^(nj)` for some `j>=1`, whose `v`-degree is strictly greater than
`r`; the other output has degree at least `s`. The strict inequality ensures
the highest-weight bracket component must vanish under the full constant
Jacobian. On each open interval between support-tie rays, each leading part
is a monomial; zero bracket makes their exponent vectors collinear. Positive
degrees make the proportionality positive. The degree ratio is constant on
each interval and continuity glues the finitely many intervals and tie rays.
At `w` and `-w` the degrees remain positive by the two-sided sign result, so
continuity reaches both endpoints and yields the same `theta` at both
extremes.

For integer `theta=k`, the top relation licenses `Q <- Q-cP^k`, a target
triangular automorphism. It preserves source membership, literal `C[P,Q]`,
centering and the nonzero Jacobian. The upper degree drops, while the lower
degree cannot drop because `l(Q)=k l(P)`; applying all-half-circle
proportionality to the new pair shows that a stationary lower end would
contradict the strictly smaller upper ratio. Thus both ends improve. The
reciprocal integer case is symmetric. Since both outputs retain opposite-sign
extremes, the positive integer sum of their widths strictly decreases at each
step. Termination gives reduced positive rational `theta=k/h` with `h,k>=2`.
At each end the source-polynomial UFD gives the powers `H_+^h,H_+^k` and
`H_-^h,H_-^k`; normality places both roots in `I_n`. Neither equality of the
two roots nor equality of the constants at the two ends follows, and no
fractional-exponent shear is licensed.

## Hostile controls and boundary

The controls are correctly separated from admissible pairs: `(Y,B)` has
nonconstant bracket `1-2z`; the proposed top cancellation control does not
have constant Jacobian; `(X,Y)` lies outside the source intersection; and
the common-power pair with `J=0` cannot instantiate the nonzero-J theorem.
They test the roles of source membership, both signs, and the full Jacobian.
The bounds for `Q^h-cP^k` are necessary estimates only. The proof leaves the
terminal nondividing case unresolved, does not identify `H_+` with `H_-`, and
does not transfer an earlier Euler barrier through the shears. No graph node
or parent result is promoted by this review.
