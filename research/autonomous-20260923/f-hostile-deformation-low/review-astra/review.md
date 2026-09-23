# Independent review: quadratic retained deformations

23 September 2026. **VERDICT: PASS — INDEPENDENT-PASS-WITH-SCOPE.**

Reviewed input: `proof.md`, frozen against base
`7e9f1db64f242a8872d14a2663e8136d46a5027a` by `frozen.patch`, SHA256
`6b01cc7516a783c5a2156775cf88b4281d7dd247cb56fcc681206164de585708`.
I verified the digest and exact equality between the added file in that
patch and the reviewed proof. This review is independent of its author.

**Reviewed scope.** On the literal complex surface
`S: z²−1=4x²w`, every `F=x p(z)+h(z)+w²q(z)` under the stated hypotheses
(`p` nonzero squarefree, degree at most four, `p(±1)≠0`; `q≠0`, degree at
most two; `deg h≥5`) has a critical point with `x≠0`, hence no regular
mate with nonzero constant bracket. **First bad bridge: none.**

## Reconstruction and component coverage

The surface is smooth: simultaneous vanishing of the gradient of its
defining equation would give `z=0` and `x=0`, contradicting the equation.
Its `x≠0` chart is exactly `C* × C` with coordinates `(x,z)`. Substituting
`w=(z²−1)/(4x²)` gives the asserted derivatives with
`t=(z²−1)²q/16`. Thus an actual simultaneous zero of `F_x,G=F_z` is
sufficient, without any compactification-to-source assumption.

The polar equation is `p x⁵−4t=0`. Its components comprise the horizontal
curve after cancelling `gcd(p,t)` and vertical lines at common roots.
Since `p(±1)≠0`, these roots come only from `q`.
For a shared simple root, the vertical equation for `G=0` is precisely
`p'(r)x⁵+h'(r)x⁴+t'(r)=0`; its nonzero leading and constant coefficients
give a nonzero solution. At a shared double root, the vertical equation
is `p'(r)x+h'(r)=0`: it gives an actual solution if `h'(r)≠0`, and none
if `h'(r)=0`. The proof does not need that component in the latter case;
its horizontal argument still works. These are all vertical components.

At `z=1`, `ord(4t/p)=2+ord_1(q)` lies in `{2,3,4}`. Consequently
`X⁵−4t/p` is irreducible over `C(z)` (the field contains fifth roots of
unity, and five is prime). Its normalization is one connected degree-five
cover. The vertical factors do not change this function-field assertion.

At an unshared zero of `t` of multiplicity `k∈{1,2,3,4}`, the orders in
the proof show that only `t'/x⁴` has negative valuation. At an unshared
simple zero of `p`, only `xp'` has negative valuation. There is therefore
no cancellation in either case. At a shared double root, the order of
`4t/p` is one, so the unique place has `ord(z−r)=5`, `ord(x)=1`.
Independently using `t'/x⁴=xpt'/(4t)` gives
`G=h'(r)+(3p'(r)/2)x+O(x⁵)` in the completed local ring.
The coefficient is nonzero. This place contributes either no zero or
exactly one zero, as asserted. There can be at most one such place.
Every remaining finite place has `x` finite and nonzero, and the chart
map produces a genuine finite point of `S`.

At infinity, writing `l=deg p`, `T=4+deg q`, and `e=−ord(z)`, each
nonzero non-`h'` term has pole order at most
`((T+4l)/5−1)e≤17e/5`. Since `h'` has pole order `(d−1)e≥4e`, it cannot
cancel. This includes `l=0` and `T=l`. The degree-five cover has
`Σe=5`, including the possibly split infinity fibre. Hence the pole
divisor of `G` has degree at least `5(d−1)≥20`. Equality of zero and pole
degrees on the smooth complete curve leaves at least 19 zero orders in
the actual chart after the only possible omitted zero is removed.
This multiplicity statement need not mean 19 distinct critical points.

## Independent behavioral controls and applicability

An explicit ambient-gradient test avoids the polar valuation argument:
take `p=q=1`, `h=z⁵`. For any `α` with `α⁵=1/4`, the point
`(x,w,z)=(α,−1/(4α²),0)` lies on `S`. There
`dF=(1,2w,0)` and `dH=(−8xw,−4x²,0)` for `H=z²−1−4x²w`.
Their only potentially nonzero minor is
`−4x²+16xw²=0`. Thus it is an actual critical point by an independent
exact calculation. This checks one admissible behavior, not universality.

The closest hostile `q=0` control was independently reconstructed and
compared with the predecessor proof and scoped review. For
`f=1+(z²−1)²/16`, `h'=z²f`, the roots of `f` are simple and away from
`0,±1`. Thus `F_x=f=0` forces `F_z=xf'≠0` on `x≠0`.
On `x=0`, the original expression `x+x⁵w²+h(z)` gives `dF=dx`
on the surface, also nonzero. It is genuinely critical-free. The new
proof uses `q≠0` essentially; its degree-five horizontal cover disappears
at `q=0`.

The retained restrictions are exactly `h(±1)+w²q(±1)`, quadratic only
when their corresponding `q(±1)` is nonzero. The conclusion about a
regular bracket mate follows directly from `dF=0`, which annihilates
the bracket with every regular function at that point. No prior
mixed-rectangle exclusion is a dependency of this argument.

**Replacement argument:** none required. **Conditional suffix:** none;
the theorem passes unconditionally at the stated surface scope.
**Non-claims:** no arbitrary-Keller-pair adapter, no unrestricted JC2
resolution, no exclusion of all surface submersions, and no broad novelty
claim under coordinate changes. The two-dimensional polar-curve proof
does not assert a dimension-free inversion principle.
**Reopening condition:** changed degree/root hypotheses, a changed
carrier or bracket application, or a concrete defect in this argument.
