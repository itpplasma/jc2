# Independent proof audit — fixed quartic core and E6 specialization repair

VERDICT: PASS (scoped, conditional on the cited ordinary-quartic and
ordinary outside-pair inputs)

## REVIEWED SCOPE:

I independently audited the frozen repair of candidate §3: the scaled
quartic core, uniform Rouché bounds, isolation of all local projection
events, annulus/boundary compression, relative pair isotopy and literal
root homotopy, the local quotient map, and the global van Kampen pushout
kernel.  This is distinct from my earlier §5 peripheral review.  I did not
re-review the seed root theorem, the stratum proof in §§1--2, or the
degree-raising argument in §4 except to assess consumption of this lemma.

## FROZEN INPUTS:

Repair packet `/tmp/astra-e6-local-core-repair.md`:
`3a7668c5a667c1637c455e49ccfd394c32d1c3a531f92f115d3ddbfbe979d3c9`.
Original candidate:
`/tmp/astra-general-first-e6-geometry.md`, SHA-256
`382294a17197a323dfdba5e3a1f18bb600e55681f8234165eb4ded4ae407b2c6`.
Earlier root review:
`/tmp/luna-review-general-e6-root.md`, SHA-256
`58ba738a12dde384cb0dc815b0e52c499cf4a50787df076a360a184a9dfee868`.
The cited C/79 and C/82 blobs are respectively
`7fab57a8065db0b3129bbbdad901c3d3dc65a8ece27d78997dc76a69b4d59ac7` and
`0be9d1f82b8d7d30bbb9795eeae2070739e6406f33785eaf71e1f6c15c48f99b`.
No repository state was changed.

## FIRST BAD BRIDGE:

None in the repaired local-topology argument.  The prior first gap was the
unsupported inference from a scaling limit and a singularity ledger to a
marked local B4 complement.  The repair supplies the missing fixed core,
boundary collars, uniform no-event annulus, and root-map-relative isotopy.

## ALGEBRA AND QUANTITATIVE CONTROLS:

With `eta=lambda^2`, `z=lambda w`, `a=lambda^3 A`, and `b=lambda^4 B`,

    F_lambda=w^4+w^2+E_lambda(w),

converges with all needed derivatives on fixed w-discs.  On
`K={|A|<=10,|B|<=100}`, the stated Rouché bounds are strict:

    16+40+100+1 < 256,
    4+10+1 < 32,
    8+10+1 < 256.

Thus there are four small roots and exactly three relevant critical roots,
all critical roots lying in `|w|<2`; their discriminant B-values satisfy
`|B|<55`, leaving the `|B|>=75` collar divisor-free.

I independently reproduced the packet's exact controls:

    disc_w(w^4+w^2+Aw+B)
      = -27A^4+144A^2B-4A^2+256B^3-128B^2+16B,
    Res_B(D,D_B)=2^24 A^2(27A^2+8)^3.

For `F=w^4+xi*w^2+theta*w`, the divided differences are

    T1=4(s^2-p)+2xi,   T2=-s.

At `xi=0` the only unordered off-diagonal solution is `(s,p)=(0,1/2)`;
the two cusp parameters are `w=+-i/sqrt(6)`.  The limiting node and cusp
values are distinct.  The implicit-function and compactness argument then
gives exactly two ordinary cusps and one ordinary node for small lambda,
with no other local solutions.

## UNIFORM OUTER CONTROL:

The fixed original bidisc estimates are valid: Rouché on `|z|=r` gives four
roots in the local root disc, and Rouché on `|z|=r/3` and `|z|=r` gives
exactly three local critical points, with all their B-values `< beta/2`.
The separately chosen disjoint simple-root discs outside the local disc
exclude any nonlocal double-root branch from the small target bidisc.

For the intervening annulus, put `rho=|a|^(1/3)`,
`theta=a/|a|`, and `xi=eta/rho^2`.  When
`|a|>=10|lambda|^3`, `|xi|<1/4`.  The scaled critical equation tends
uniformly to

    4u^3+2xi*u+theta=0.

Its repeated-root condition is `27theta^2+8xi^3=0`, impossible on this
compact set.  If two critical values coincided, the displayed T1,T2
equations would give `s=0,p=xi/2`, making the common derivative equal to
`theta`, also impossible.  Compactness gives positive root and critical-
value separation; the higher terms preserve half that separation after
shrinking r.  Hence the asserted bound

    |b_i-b_j| >= c |a|^(4/3)

is uniform in eta and a.  This excludes every projection event outside the
scaled core.  The two Rouché counts for `f_eta''` and `disc_z(q_eta)`,
combined with the two cusp and two node parameters already inside the core,
exclude an additional local event between core and boundary.

The elementary radial compression lemma is applicable: the annulus has no
projection event, all punctures stay in a smaller b-disc, and the b-face is
divisor-free.  It gives

    K_lambda\D_eta  ~  U\D_eta,

with the same four-root map throughout.  This is the missing compact-to-
outer-core bridge; it is not a singularity-count argument.

## CORE ROOT MAP AND COLLAR MARKING:

For `lambda=0`, `f_0=w^4+w^2` has

    q(t,w)=w^2+2tw+3t^2+1,
    H(t)=(12t^2+2)(-8t^2-4),

so the cited ordinary-quartic theorem applies literally.  The compression
above identifies its full complement with the fixed K-core, and inclusion
of a root disc into C induces the usual B4 isomorphism.  The relative
horizontal-field construction on K gives a pair isotopy and an isotopy of
the literal four-root maps, with the A-face collar fixed after the stated
collar straightening.  Therefore the nearby local map

    (nu_eta)_*: pi1(U\D_eta) -> B4

is an isomorphism for every sufficiently small nonzero eta, with its actual
boundary marking.  No global root injectivity is used here.

The outer collar has no projection event through eta=0 and is disjoint from
the discriminant on the b-face.  Its relative pair trivialization gives

    (nu_0)_* (j_0)_* = (nu_eta)_* (j_eta)_*.

A generic punctured b-fibre surjects onto the nearby local group by the
provided projection/Zariski--van Kampen argument; since the nearby root map
is B4, the E6 local map `ell=(nu_0)_*` is onto.  Defining

    q=(nu_eta)_*^{-1} ell

then gives `ker q=ker ell` and, by injectivity of the nearby map, the exact
boundary identity `q(j_0)_*= (j_eta)_*`.  This is the required marked local
specialization map, not merely an abstract quotient.

## GLOBAL VAN KAMPEN KERNEL:

The reviewed finite/infinity charts provide a common outside pair and can
be patched to agree with the outer collar field.  With
`A=pi1(outside)`, `H=pi1(collar)`, and local groups `L_0,L_eta`, ordinary
van Kampen gives the pushouts

    G_0=A *_H L_0,       G_eta=A *_H L_eta.

The identity on A and q on L0 respect H, so the induced specialization is
surjective and the universal property gives exactly

    ker(G_0 -> G_eta)
      = normal_closure_G0(image(ker ell -> G_0)).

No boundary-map injectivity is assumed.  The E6 local group is generated by
the three generic-fibre meridians; since their images generate B4, a finite
presentation of B4 on those images supplies a finite normal generating set
for `ker ell`.  The extra `n-4` roots are single-valued on U and the outside
pair homotopy supplies the complete marked root identity

    nu_0^global = nu_eta^global o sp.

Thus no global injectivity has been smuggled into the local kernel argument.

## ASSESSMENT OF THE FULL ROOT ADAPTER:

Alongside the prior review's accepted §§1--2 and §4 conditional analysis,
this repair closes the former §3 first gap.  The resulting §§1--4 adapter is
therefore PASS at the stated conditional scope: it may feed the degree-
raising proof once the literal ordinary-quartic C/79 input, the reviewed
outside finite/infinity transport, and the actual degree-five root seed
required by §4 are supplied.  This does not promote the seed, the global
root theorem, or the independent peripheral §5 claim.

## REPLACEMENT ARGUMENT:

None required in the reviewed scope.  For maximum explicitness, the line
excluding nonlocal discriminant branches should be read as using the fixed
disjoint simple-root discs plus continuity of all roots of the fixed-degree
polynomial; this supplies the small-neighbourhood exclusion of an outside
double-root branch.

## NON-CLAIMS:

No claim is made about the degree-five seed, global root injectivity without
that seed, the peripheral centralizer theorem of §5, Euler/source adapters,
or unrestricted JC2.  Finite symbolic controls do not independently prove
the cited classical ordinary-quartic theorem or the C/79/C/82 outside
pair transport.

## REOPENING CONDITION:

Reopen if the ordinary-quartic marked theorem or outside pair charts change,
if nonlocal critical branches are not excluded in the chosen U, if the
annulus loses uniform separation, or if the collar root homotopy is not
based compatibly.  Under the frozen inputs, the repair has no remaining
load-bearing local gap.
