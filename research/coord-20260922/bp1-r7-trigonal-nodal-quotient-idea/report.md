# Trigonal pivot: remove arbitrary smooth-branch contacts by a marked quotient

24 September 2026. **PROPOSAL / CONDITIONAL, not an R7 closure.**
Source base: `ef77dcf055aff0aba66da8d315bf4ddb1cf5f5a6`.
No authoritative state is changed. The uniform coefficient-space lemma
below is OPEN; the fixed-cusp nodal deformation is not assumed to exist.

## Exact target and original carrier

Prove that no original-plane Keller source has exactly one active branch
component W with normalization projection degree three. The intended proof
uses the existing full-complement theorem for two cusps plus nodes, after
passing the ORIGINAL source action through a marked nodal quotient. It
would cover all generic meridian profiles and all q-degrees in this sole-
active sector. Higher projection degree and multiple active components
would still need separate arguments.

## Source-pinned admission to the proposed geometric class

At the source base, use
`research/coord-20260922/bm2-r7v-sole-active-r3-mu7/proof.md`, section 2,
and `review-opus/review.md` (the reviewed general CB argument, not just SA7).
Together with its MG and saturated-support dependencies, CB gives:

- The two critical normalization parameters of the cubic projection are
  distinct; their image germs are isolated unibranch (2,n) cusps, n odd.
- A smooth vertical tangency is impossible by the meridian/transitivity
  bound. An extra branch at a critical endpoint is impossible because all
  three strands then enter one multibranch point and its branch-separated
  local group cannot be the transitive global image.
- The same three-strand argument excludes every finite triple point.
  Away from the two critical parameters, each individual branch is smooth.
  Thus remaining nonordinary points can only be contacts of two smooth
  branches, possibly of arbitrarily high order.

Normalize the first coordinate to `p=t^3+t^2`. Subtract polynomial powers
of p from q until its degree s is not divisible by three. If s<3, MG in
that target-coordinate frame excludes the source; otherwise s>3 and
gcd(3,s)=1. Hence infinity has the coprime type needed by the nodal theorem.
These admission steps should be reconstructed explicitly in a final proof.

## Existing consumers and the removed hypothesis

1. `research/coord-20260922/bp1-ff-trigonal-unbounded/proof.md` and its
   `review-luna-max/review.md`: two isolated A_even critical images, coprime
   (3,s), all other finite singularities ordinary nodes. Its full marked
   group frame gives D_FF<=0 for every transitive finite action.
2. `research/frontier-global-20260920/C/258-complex-two-cusp-trigonal-deformation.md`
   and `259-luna-review-complex-trigonal-deformation.md`: the fixed cusp-jet
   affine coefficient space, and marked complex-to-real transport INSIDE
   its nonempty nodal open set. They do not prove that this open set is
   nonempty when the starting curve has higher contacts.
3. `research/autonomous-20260923/r7-trigonal-degree11-low/proof.md`, section
   4, and `review-astra/review.md`: at each classified A3 parameter,
   `G_near=G_special/<<[r,s]>>`, preserving one full fibre frame and both
   cusp subgroup images. This is reviewed only at that exact degree bound.
4. `research/connector-20260923/multi-active-saturation/{proof.md,review-luna/review.md}`:
   actual branch meridians at arbitrary smooth-branch contacts commute;
   such contacts have zero defect. On the original source the only defects
   are the two cusp defects, so D_FF=1+u>0.

The proposed extension removes the degree bound and the restriction to
ordinary residual nodes / the four classified A3 exceptions. It retains
actual-source branch commutation and the complete marked complement.

## First missing bridge: a nearby nodal member with the same cusp jets

Fix the actual cusp orders `A_(2a), A_(2b)` at `t=0,-2/3`. Let L be the
linear space of degree-at-most-s polynomials whose odd transverse
coefficients below orders `2a+1,2b+1` vanish, respectively. Keep the leading
coefficient, the two first nonzero odd coefficients, and endpoint separation
nonzero. The original q satisfies these open conditions.

Need to prove: within this SAME degree and jet space, arbitrarily near the
original q there is a member with all remaining singularities ordinary
nodes. A general appeal to Bertini does not prove this: the restricted
linear series might have a forced repeated collision factor.

There is a concrete univariate test. Write uniquely

    q(t)=A(p(t))+t*B(p(t))+t^2*C(p(t)).

For two distinct parameters t,z with p(t)=p(z), set u=t+z. Then
`tz=u(u+1)`, `x=p(t)=-u(u+1)^2`, and the divided difference is

    H_q(u)=(q(t)-q(z))/(t-z)
          =B(-u(u+1)^2)+u*C(-u(u+1)^2).

The prescribed cusp jets force `u^a*(3u+4)^b` to divide H_q. Define the
residual collision space V by dividing it out. The exact source has no
extra endpoint branch, so its residual polynomial is nonzero at u=-1 and
u=-1/3. Its exact cusp orders keep the residual nonzero at u=0,-4/3.

**Uniform algebraic checkpoint:** prove that the gcd of a basis of V has
no repeated factor. In characteristic zero this would give a squarefree
generic member of V away from its base points, by the pencil argument.
The other required nonvanishing / no-triple conditions are already open
and nonempty at the original source. This is a proposed route to nodal
nonemptiness, not a proved assertion for every (s,a,b).

The cheapest falsifier is an admissible fixed jet space for which this gcd
has a repeated root away from the endpoints. Search the first degrees
beyond eleven and unequal cusp orders before attempting a uniform proof.
Such a result would retire this deformation producer, not the source
exclusion or the existing conditional quotient.

## Second bridge: preserve the full marked action through every contact

If the nodal perturbation exists, choose disjoint x-disks around all original
contacts. Each contact has two unramified graph branches and the third
puncture stays outside a transported pair disk. A contact of order m has
local braid sigma^(2m); its nodal splitting has m sigma^2 braids in that
same pair disk. The same external connector must be used for all of them.

Establish the full-group quotient obtained by imposing all corresponding
commutators, with identity on the common F3 generators. Verify that outside
these disks all braid relation subgroups and both cusp subgroup images are
preserved. The actual source action factors through this quotient because
its branch factors commute. Apply the reviewed nodal FF theorem to that
unchanged action, and the saturated identity to the ORIGINAL source.

## Closest hostile controls and scope

The local Artin-four action `r=(12),s=(13)(24)` passes a tacnode relation
but fails commutation; it blocks removing the actual-source premise. The
qn1 raw cusp words and the N1/F_s neighbourhood models in the unbounded FF
packet block replacing the full marked quotient by abstract local groups
or independently chosen connectors. Fixed degree is needed to retain the
infinity marking; increasing degree to obtain interpolation freedom is not
an allowed shortcut. The plane pencil, curve normalization and saturated
plane-boundary identity are absent from the C3 control. No general JC2
claim follows, even if this complete sole-active trigonal sector closes.
