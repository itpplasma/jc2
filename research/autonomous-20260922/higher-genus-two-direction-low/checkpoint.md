# Two higher-genus directions: Low checkpoint

22 September 2026. AUTHOR-ANALYSIS, no independent review or promotion.
Observed source revision `c0543bc10febd93180a422ae7bdc968cfc4346c0`.
Origin fetched; shared staged and untracked work preserved.

## Exact question and result

On the original plane Keller source, can two transverse polynomial target
coordinates both retain positive genus after lawful target-coordinate
minimization? The reviewed identity is

    R_U = mu + 2 g_U + k_U - 2.

The sought producer is either an incompatibility between the two actual
fibrations, including their complete polar families, or a strictly descending
target automorphism reaching an excluded class. **Neither producer is proved
here.** Two explicit controls isolate the additional information required.
They are not synthetic Keller sources and cannot refute the full producer.

Read dossier: PLAN, frontier tree and exact directional proof/review in
`universal-two-map-geometry-max`, the rational-fibre literature audit, and
`docs/control-normalization.md`. The classical elliptic exclusion is used
only at its recorded all-fibres-irreducible scope. No irreducibility property
is transported through an arbitrary target shear.

## Original-plane control: two nonsingular genus-two polynomials

On the same A2 set

    u=x+x^2 y^5,       v=y+y^2 x^5.

Both are submersions. For example, `u_y=5x^2 y^4` can vanish only at
`x=0` or `y=0`, where `u_x=1`; the other assertion is symmetric.
For `c!=0` the u-fibre has function field

    C(x,y),   y^5=(c-x)/x^2.

The rational function on the right has orders -2, 1, 1 at `0,c,infinity`.
It is not a fifth power, so this is a connected degree-five cyclic cover
of P1. Each of those three places is totally ramified and no other place
ramifies. Riemann--Hurwitz gives

    2g-2 = -10+3(5-1)=2,    g=2.

The same holds for the v-fibration. Thus simultaneous nonsingular
positive-genus fibrations on the original A2 are possible. Rationality of
the common ambient surface is insufficient to rule them out.

This control deliberately fails precisely the strong coupled hypotheses.
Its Jacobian is

    Jac(u,v)=1+2xy^5+2x^5y-21x^6y^6,

which is nonconstant. On a general u-fibre the points above `x=0` and
`x=infinity` have respective valuations

    (ord x,ord y)=(5,-2), (-5,1).

At the first point v has order -2 (its second term has order 21);
at the second it has order -23. These are exactly two v-polar ends.
There are no other missing points: the affine fibre has x nonzero, and
its sole points outside the x-chart lie above zero and infinity.
At `u=0` there are two disjoint smooth components:

    x=0,             xy^5=-1.

On the first `v=y` has one pole; on the second, parametrized by y in Gm,
`v=y-y^-23` has two poles. The total polar count jumps from two to three.
Consequently the actual Keller exterior-cover constancy theorem excludes
this control. A proof using that constancy together with both fibrations
could survive; no extension across its boundary is supplied here.

## Strict elementary degree descent is not formal

For an actual finite normalizer put `w_i=(e_i-1)f_i` and write each
ramified image normalization as `(a_i(t),b_i(t))` in the current target
coordinates. A triangular target change `(U,V)->(U,V-h(U))` changes

    R_V=sum_i w_i deg b_i

to `sum_i w_i deg(b_i-h(a_i))` and leaves R_U fixed.
Any strict decrease requires a positive-weight component with
`deg b_i = (deg h)(deg a_i)` and cancellation of leading coefficients.
Moreover increases on other components may outweigh that cancellation.
This is an exact necessary condition, not a sufficient descent criterion.

A single immersive polynomially parametrized curve already prevents an
automatic elementary descent:

    a=t^7, b=t^11+t.

Its parametrization is immersive, since a' vanishes only at zero, where
b'=1. Its degree sum is 18. Replacing b by b-h(a) cannot lower 11:
for degree h=1 the result has degree 11, and for degree h>=2 it has
degree 7 deg h>11. Replacing a by a-h(b) cannot lower 7 either.
No invertible linear change lowers the degree sum: at least one output
retains degree 11 and the other has degree at least 7.
This is only a curve-degree control, not finite-cover or source data.
It refutes the inference that two polynomial normalizations alone force
an immediate degree-decreasing elementary move. It does not refute a
descent allowing intermediate increases, or a theorem using actual-source
restrictions on these curves.

## Precise Max handoff

The first unresolved bridge is: **use the same source A2 and the complete
Keller polar families in both directions to force either incompatible
positive-genus monodromy or a cancellable ramification-degree configuration
with net strict decrease.** Individual genus formulas, ambient rationality,
and polynomially normalized branch curves do not supply that bridge.

The control above is genuinely a surface/curve calculation; it makes no
dimension-free assertion excluding the repository's C3 normalization
control. The source-volume/coframe argument alone remains invalid in that
control. No universal theorem, new exclusion of an actual Keller class,
finite cutoff, historical novelty, or independent review is claimed.
No authority files, formal files, commits, or pushes were changed.
