# A relative framed comparison in the original source

22 September 2026. Astra author/repair packet. **AUTHOR-PROOF; independent
reconstruction required.** Source freeze: `b5fa1b0a858a4ee63ffeeafbbfd7fbed67a96b32`.
No authoritative status is changed. This proves a proposed adapter for
`C_20260922_SI_CHART_TRACE_IDENTITY`; it does not compute Bridge B.

## 0. Exact task and supplied objects

The ORIGINAL source is `X=Spec C[x,y]`. Use the actual smooth surface `Y`
containing it and the marked compactification from Theorem S, Section 1:

    V smooth projective, B=V\Y, D=B union Mbar=V\X,
    Mbar=P1, Mbar intersect B one transverse point,
    W_Y=V\int N(B), Delta=Mbar intersect W_Y,
    W_X=W_Y\int N_Delta=V\int N(D).

`D` is the FULL reduced SNC boundary. `N_Delta` is the actual normal disk
bundle over the disk `Delta`, agreeing with the marked infinity corner.
The fixed source orientation is the complex orientation. We consume the
reviewed construction, not an abstract claim that some boundary is `S3`.
Write `S_pl=partial W_X` with its orientation as the boundary of `W_X`.

The corrected BGV chart near a finite compact disk in `M` is

    x=u^(-q),  y=u^N(c-beta(1/u)),  N=q+e,
    beta(w) in w C[w], q>=1.

For `q>1`, this chart is first on the selected cyclic-cover component. Its
map to `Y` is unramified along that component and restricts to an isomorphism
on it. Consequently, over any fixed compact disk in that component, a
sufficiently small analytic tube maps biholomorphically to its image in `Y`.
We use THAT tube, not the globally branched cyclic cover. The marked
complex normal coordinate on it is `u`.

Choose two nearby distinct finite values `c_0,c_1` in this disk, and a
slightly larger closed disk `J` containing the straight segment between
them. Put

    Gamma_i={c=c_i, 0<|u|<epsilon}, i=0,1.

These are germs of two ends in the same original plane. Let `C_i` be their
reduced algebraic closures in `X`; the Laurent parameterization, with
`t=1/u`, is

    x=t^q, y=c_i t^(-N)-sum b_k t^(k-N).

Keep every end of both `C_i`. Denote the particular `u=0` end by `(i,*)`.
The circles `K_i^R` are the `(i,*)` components of `C_i intersect S_R`, where
`S_R={|x|^2+|y|^2=R^2}` and `R` is sufficiently large. The two normal fibre
circles of `N_Delta` over `c_i` in `S_pl` are `F_i`.

**Claim F.** There is an orientation-preserving ambient isotopy in `X`
carrying `S_R` to `S_pl` and carrying `K_i^R` to `F_i` for `i=0,1`, with
the following additional properties:

1. It transports the links of ALL ends of `C_0 union C_1`, preserving
   component/end labels. The assertion about `F_0,F_1` is the restriction
   to the two marked ends, not an identification of the entire link with
   a two-component link.
2. On the full marked tube over `J`, its level-set transport changes only
   the positive radial coordinate `|u|`; it keeps `c` and `arg u` fixed.
   It therefore carries the normal strip from `c_0` to `c_1`, together
   with a thickening of that strip. The product normal framing is preserved.
3. The construction is the identity sufficiently close to `D`, when viewed
   on a common compactification; the marked `u=0` germ is fixed.

Here and below changing sufficiently small tubular radii or a monotone
corner rounding in the already constructed cap means transporting that
same disk bundle and its markings. It is not a new filling choice.

The proof uses the explicit logarithmic level method already present in
`03-marked-collar-repair.md`, but now for the FULL source boundary and with
the whole marked normal strip retained. It does not import a Durfee or
Neumann relative-neighbourhood theorem.

## 1. Permitted plumbing representatives and the marked product

We first make the harmless neighborhood choices explicit. A Hermitian norm
on each boundary component's normal bundle, chosen in product charts at
crossings, gives positive radial variables `r_j`. Away from crossings, a
tube boundary is `r_j=epsilon_j(base)`. At a crossing it is an arc in the
two positive radial variables, times the two angular circles. The rounded
arc is chosen transverse to simultaneous radial contraction. In logarithmic
variables `v_j=-log r_j`, this is the familiar monotone rounding of the two
disk-bundle faces.

Changing the positive radii is an isotopy along their normal rays. At a
crossing, two such monotone arcs can be parameterized on the rays of a
common radial field; interpolate their radial parameters, keeping both
angles fixed. Do this relative to the collars where the arcs join the
single-component pieces. These constructions agree under the normal-bundle
transition maps, because a Hermitian normal ray and its angle are intrinsic
once the local trivialization is fixed. Interpolation of the defining
Hermitian norms handles different choices of norms. Thus the choices can
be made relative to every product patch already prescribed by the cap.

In particular choose the finite product patch over `J` to be the above
`(c,u)` chart. We do not interpolate this frame with the prescribed frame
on the infinity collar: their transition is defined on an annulus and may
have nonzero winding. Instead use the following relative metric lemma.
For the actual complex normal line bundle over `Delta`, start with the
Hermitian metric prescribed near `partial Delta`. On the smaller patch over
`J`, multiply it by the positive smooth ratio which makes the norm of the
canonical divisor section equal to `const*|u|`; set this multiplier equal to
one near the boundary collar and interpolate its real logarithm with a
partition of unity. Positive functions have no phase or winding. Hence the
complex normal line, its boundary transition and the cap slope are unchanged,
while the local product strip over `J` is measured in the honest `u` frame.
After shrinking, the associated tubular embeddings are joined relative to
the boundary collar by radial isotopy extension. No global frame agreeing
with both prescribed local frames is asserted or needed.

It is therefore permissible to use a logarithmic plumbing representative
of the same marked `N(D)`. If `s_D` is the effective divisor section of
`D`, choose its smooth Hermitian metric and put

    H_pl=-log ||s_D||^2.

Choose the metric so that on the marked finite patch

    H_pl=-2 log|u|+constant.

For a sufficiently large level `L_pl`, `N(D)={H_pl>=L_pl}` is a rounded
plumbing neighborhood: at a crossing its radial equation is
`v_1+v_2=constant` up to a smooth small perturbation, and it joins the
normal-circle bundles on the smooth component pieces. The radial-arc
construction just given identifies it with the original monotone rounded
plumbing, carrying the cap, its ordered fibre circles and the normal strip.
It may be taken fixed on any common prescribed product subcollar. Thus it
suffices to prove Claim F with

    S_pl={H_pl=L_pl}, W_X={H_pl<=L_pl}.

This is a choice/transport of the actual compact core in Theorem S, not a
deduction of its diffeomorphism type from its boundary. If an externally
fixed representative is required, compose at the end with the inverse of
this explicit radial plumbing isotopy.

## 2. One common compactification; no infinity places discarded

Resolve the identity rational map `V --> P2_source` by point blowups in
the full boundary, and also resolve the boundary intersections of the
strict transforms of `C_0 union C_1`. Let

    p:Z->V, j:Z->P2_source, E=Z\X.

Both maps are the identity on `X`. Every exceptional curve is retained in
`E`. Resolve until every end of `C_0 union C_1` meets `E` transversely at a
smooth point of `E`, and different ends have distinct such points. This
is ordinary embedded resolution at the finitely many boundary points;
singularities or intersections in `X` are not modified. If other finitely
many source curves are required to stay marked, include their infinity
ends in this same resolution and tangency construction.
Shrink the boundary neighborhood to avoid the finite singular/intersection
sets in `X`, so only the separated smooth ends occur in its flow region.

No blowup is needed over the chosen finite patch of `M`. Indeed, set

    h=max({q} union {k-N:b_k!=0}).

Multiplying `[x:y:1]` by `u^h` gives three holomorphic functions there.
At `u=0`, either the first equals `1` (`h=q`) or the second has a fixed
nonzero leading coefficient (`h>q`). Hence the rational map has no
indeterminacy there. The curves already meet `M` transversely at the two
distinct marked points. The construction can thus leave the full tube
over `J` unchanged.

On `P2_source`, with homogeneous coordinates `[X:Y:Z_0]`, equip
`O(1)` with its standard Hermitian metric. Its infinity section satisfies

    ||Z_0||^2=1/(1+|x|^2+|y|^2) on X.

Consequently the exact round exhaustion pulled to `Z` is

    H_rd=-log ||j^*Z_0||^2=log(1+|x|^2+|y|^2).

On `Z` the other exhaustion is literally

    H_pl=p^*(-log ||s_D||^2)=-log ||p^*s_D||^2,

with the pulled-back metric. Its restriction to `X` is unchanged. The
divisor of `j^*Z_0` is supported on ALL of `E`, with strictly positive
integer coefficients. Choose the common resolution relative to `X`, so
every center lies over the source line at infinity. Equivalently, for any
component `E_0` of `E`, its divisorial valuation gives a pole to at least
one of `x,y`: if both valuations were nonnegative, it would have a center in
`Spec C[x,y]=X`, contradicting that its center on `Z` lies in `E`. Thus every
`E_0` maps into the source line at infinity, its order in `j^*Z_0` is
positive, and `j^{-1}(A2_source)=X`. Likewise `p^{-1}(D)=E`, so `p^*s_D`
has strictly positive multiplicity on every component of `E`, including all
exceptional curves introduced later.
Thus in every SNC chart of `Z`, with boundary coordinates `z_1,...,z_l`,
`l=1` or `2`, the two exhaustions have the exact forms

    H_pl=-2 sum b_j log|z_j|+g_pl,
    H_rd=-2 sum a_j log|z_j|+g_rd,
    a_j>0, b_j>0,

where the `g` are smooth. The coefficient lists need not agree. Unlike the
older same-principal-part comparison, the next construction does not
assume their difference extends smoothly to the boundary.

All additional ends of the two Laurent curves are now present as separate
marked transverse axes. Their existence is not inferred from the chosen
`u=0` parameter germ and none is deleted.

## 3. A common field preserving the entire marked strip

There is a smooth real field `V` on a sufficiently small punctured
neighborhood of `E` such that

    dH_pl(V)>0, dH_rd(V)>0.

Here is its construction, including the relative conditions.

At a crossing use `-sum r_j partial_(r_j)` in a smaller bidisk; at an
unmarked smooth boundary point use `-r partial_r`. On either exhaustion
its derivative is the strictly positive sum of twice the relevant divisor
coefficients, plus a smooth error that tends to zero as the normal radii
do. Hence both derivatives are positive after shrinking the charts.

At a marked curve-end point choose coordinates with `E={z=0}` and that
strict transform `{w=0}`. Use `-|z| partial_(|z|)` while fixing `w`.
This field is tangent to the curve end and has the same two positivity
properties. Around the chosen finite patch of `M`, use EXACTLY

    V_*=-|u| partial_(|u|), dc(V_*)=0, d(arg u)(V_*)=0.

The round exhaustion has leading radial order `2h>0` there, uniformly on
the compact disk `J`; this also follows from its positive divisor
coefficient on `M`. Thus `V_*` has the two required positive derivatives.
Choose the other patches away from a smaller neighborhood of the marked
ends and away from the full tube over `J`.

A finite partition of unity now glues the local fields. Positivity is
preserved because it is a convex linear condition on the field. Tangency
to each marked curve is also linear. Arrange that the partition weight of
the prescribed `V_*` is one on the smaller tube over `J`. The resulting
`V` is exactly `V_*` there. In particular it preserves not only the two
curves but every intermediate `c` in the disk, and both normal angles.

The need for the FULL divisor is visible in this step. If a boundary
component is dropped, the corresponding coefficient can be zero and the
simultaneous positive radial field need not follow. An abstract equality
of boundary three-manifolds supplies none of these coefficients or axes.

## 4. The level-set isotopy, with its support and endpoints

Choose `L_pl` and `L_rd=log(1+R^2)` sufficiently large that the two level
sets lie in the preceding punctured neighborhood. Define

    G_s=(1-s)(H_pl-L_pl)+s(H_rd-L_rd), 0<=s<=1.

All zero levels of `G_s` stay in a compact subset of that punctured
neighborhood, uniformly in `s`. To check both parts: outside a fixed
small boundary neighborhood the two `H` are bounded above, so choose both
levels above those bounds. Approaching any point of `E`, both `H` tend to
positive infinity, and so does their minimum; hence `G_s>0` on a still
smaller neighborhood for all `s`. The zero levels lie between these two
neighborhoods. There are no zeros in the compact interior or in the
omitted still-smaller boundary neighborhood.

For each fixed `s`, along every integral orbit of `V` in this shell,

    d/dt G_s=(1-s)dH_pl(V)+s dH_rd(V)>0.

Thus the orbit crosses the `s`-level at most once. If it runs from the
region where both normalized exhaustions are negative to the region
where both are positive, the crossing exists and is unique. On any
closed subannulus containing the zero-level family the positive
derivatives have a positive minimum, so an orbit cannot stop or remain
trapped there. In particular, on every fixed `(c,arg u)` normal ray in
the marked tube, the two uniform endpoint signs and this strict
monotonicity give exactly one crossing for every `s`.

On a neighborhood of this compact family of zero levels put

    Z_s=-(H_rd-L_rd-H_pl+L_pl) V / dG_s(V).

The denominator is strictly positive. Multiply by a cutoff which is one
on a neighborhood of every zero level and supported in a compact subset
of `X` where both radial inequalities hold. Its time-dependent flow
`Phi_s` exists for `0<=s<=1`, is an ambient isotopy of `X`, and is the
identity outside that compact subset. Differentiation along a zero-level
trajectory gives

    d/ds G_s(Phi_s(p))=partial_s G_s+dG_s(Z_s)=0.

ODE uniqueness and the same computation for the reverse flow prove

    Phi_s({G_0=0})={G_s=0}.

This is equality of the ENTIRE zero sets. Indeed a point on any proposed
additional component at time `s` has a backward trajectory for the full
time interval, because the cutoff field is compactly supported. The
trajectory stays on the moving zero sets, where the cutoff is one, and
ends on `{G_0=0}`. Thus it was already in the displayed image. No assertion
about connectedness of a numerical boundary graph is used to rule out
extra level components.

The cutoff can be zero sufficiently close to `E`; the isotopy consequently
extends as the identity on a neighborhood of `E` in `Z`. It is isotopic
to the identity in the original plane, so preserves its orientation.
It carries the compact side of the first sphere to the compact side of
the second, and therefore preserves their boundary orientations as well.

All fields are tangent to every marked algebraic end. They carry its
intersection with one level to its intersection with the next, preserving
the end label. On the marked tube over `J`, `Z_s` is a real scalar multiple
of `-|u| partial_(|u|)`. Thus the transport fixes `c` and `arg u` exactly.
Every fibre `c=constant` intersects each level in a single radial graph
over `arg u`, by the positive radial derivative. It follows that `Phi_1`
carries the two product normal circles and their thickened strip to the
two marked round circles and their corresponding strip. Taking the inverse
flow, and composing with Section 1's radial plumbing comparison if needed,
proves Claim F.

## 5. Framing, orientation, and the exact consumer

The parallel circle used for the handle framing is obtained by moving
the normal disk basepoint from `c_0` toward `c_1`. This is part of the actual
attaching solid torus `Delta times S1_normal`, not an independently chosen
push-off. Since the entire strip and a thickening are transported by the
same flow with `c,arg u` fixed, no integer normal twist is inserted. Hence

    lk_(S_R)(K_0^R,K_1^R)=lk_(S_pl)(F_0,F_1)=n_actual.

Orienting the fibre circles by positive `arg u` is compatible at both
endpoints. The usual positive closed-braid convention in the chart uses
`t=1/u`, so it reverses BOTH component orientations. Linking is unchanged
when both orientations are reversed. Thus this harmless orientation change
does not alter the diagonal contribution `-N` or the off-diagonal writhe
in the reviewed round-chart calculation. No mirror of the ambient source
sphere has been taken.

The Chern number already belongs to the actual cap generator
`Sigma=Seifert surface union normal disk`, with `[M].Sigma=1`; our isotopy
does not construct a replacement `Y` or alter that class. The conditional
round-chart calculation can therefore be consumed on this actual trace:

    n_actual=w(beta_M)-q-e,
    n_actual+|<c1(TY),Sigma>|=sl(beta_M)-1.

The consumer is the relative-framing dependency of
`C_20260922_SI_CHART_TRACE_IDENTITY`. With its separately reviewed contact
adapter, this transfers the chart inequality to the stated actual cap.
It does not produce that cap for a source outside the inherited contract,
does not compute an iterated-knot branched cover and does not give Bridge
B's end-side value of `n+e`.

## 6. Exact hostile controls and review boundary

**Extra-place control.** Consider the explicit smooth affine surface

    Y={a d=b(b-1)} subset A3,
    X=A2_(x,y) -> Y,
    a=y, b=xy+1, d=x^2 y+x.

Its complement is the single line `M={a=b=0}`. The normal chart is

    a=u^2 c-u, b=u c, d=c,
    x=u^(-1), y=u^2 c-u.

For verification, the quadric's three gradient coordinates cannot vanish
on it: `a=d=0,b=1/2` violates its equation. Off `M` the displayed plane
map has inverse `y=a`, `x=(b-1)/a` on `a!=0` and `x=d/b` on `b!=0`;
these formulas agree by the quadric relation. Thus this is an actual
smooth affine extension of the whole polynomial plane.

Thus `q=1,N=2,beta(w)=w`. For `c=1,2` the complete curves in `X` are
`x^2 y+x=c`; each is `C*`, with one end at `x=infinity` and another at
`x=0,y=infinity`. The full round link has FOUR components. The two marked
`u=0` circles form only a two-component sublink. Any proposed map from the
entire reduced union's link to just `F_0 union F_1` fails component count.
Claim F retains the other two ends. For its marked pair the difference
of the graph functions is `-x^(-2)`, so the braid linking is `-2`, as
the round-chart formula with `w=0,N=2` requires. This is a source-surface
control, not a Keller example.

**Framing mutation.** Keeping the first knot but replacing its chosen
push-off longitude by `ell+j meridian` changes the linking by `j`, even
though the first unframed knot has not changed. Such a replacement is
excluded here because the full normal strip, its angular coordinate and
its thickening travel through one ambient flow. An endpoint unframed-knot
identification would not suffice.

**Missing-boundary mutation.** Replacing `D=V\X` by `B=V\Y` loses the
positive source-infinity pole along `M`. The resulting level is an end
of `Y`, not the source sphere. Claim F explicitly uses the full `D` at
the two positive-coefficient and common-vector-field steps.

Fresh review must check: Section 1's permissible marked plumbing choices;
the avoidance of the finite normal patch during the common resolution;
positivity for both possibly different divisor coefficient systems;
the compact support of the interpolating-level flow; the whole-strip
condition rather than two independent curve isotopies; and both-component
orientation reversal in the braid convention. No numerical computation
can certify those steps. No full gate, Lean proof, independent review,
mathematical promotion or publication is claimed by this worker.

No new source class is excluded. All supplied Theorem-S geometry is used
at its literal marked source/cap scope. Singular normalizers, multiple
primes, higher residue degree and a missing special-infinity cap entrance
are not admitted by this adapter. Universal coverage and Bridge B remain
separate open implications.
