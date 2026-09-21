# Nodal collars and one based section meridian

21 September 2026. AUTHOR repair; independent geometric review required.
Consumer: section 3 of frozen E6 quartic producer f55c4a0d946444db1c2e549d233309a8e70bdfdbd835c79d47de1ca54f306306.

## Relative collar lemma

Consider a proper holomorphic family of compact curves over a disk Delta,
smooth except for finitely many ordinary nodes in the central fibre.
Assume a marked smooth section at infinity and a second smooth section b
avoiding it and all node neighbourhoods. Remove a sufficiently small
collar of the infinity section. Fix disjoint local node polydisks with
coordinates uv=epsilon (with the nonzero local base scalings absorbed).
The remaining compact family of surfaces with boundary is a proper
submersion over the WHOLE disk, including its centre, after smoothing
corners. Near a node its two boundary ends can be chosen as |u|=rho and
|v|=rho with epsilon small.

Let epsilon0 be a regular reference value. Choose based paths in this
remaining fibre from b(epsilon0) to any selected ends of the node annuli.
Then these paths extend across Delta through the remaining family.
Choose endpoint sections on a |v|=rho end of the form

    e(epsilon)=(epsilon/v0,v0),  |v0|=rho,

or the symmetric formula at the other end. The path extensions can be
chosen with precisely these endpoints and b as their starting section.
Indeed a smooth bundle over a contractible disk admits a trivialization;
adjust it by an isotopy in disjoint endpoint collars and at b to match
these sections, and carry the chosen paths through that trivialization.

Let s be the loop traced by b around a positive circle about zero. The
square traced by any extended path has boundary expressing s as the
corresponding conjugated endpoint loop. On the displayed endpoint section,
u=epsilon/v0 winds positively and v is fixed: its loop is a positive
normal meridian of the u=0 branch of the central divisor. Consequently,
when based by the chosen path, this first branch meridian is LITERALLY s,
not just a conjugate of s with an unspecified conjugator.

If q is the positively oriented local u-circle in the smooth node annulus
and the chosen end is the u-small end, the standard local relation is

    q=m_u m_v^(-1),  m_u=s,  m_v=q^(-1)s.

The statement holds simultaneously for every chosen path whose endpoint
side and q orientation agree with this convention. Paths need not be
pairwise disjoint for this equality; when they are drawn in one fixed
face, their based free words and ribbon insertion computations remain
those of that face. No conjugacy argument from irreducibility replaces
the square homotopy.

## Application to the frozen quartic frame

The quartic producer section 1 supplies the proper projective family and
smooth infinity section for every finite parameter. Its section 3 gives
an analytic section b at x=-R over a disk containing both critical values;
choose R large and the infinity collar smaller so this section is in the
remaining compact family. Apply the lemma separately over small disks
about -c and +c, using the distinguished real paths from the common
reference value zero to identify reference fibres.

The six selected beta-face tails in section 4 lie outside the chosen thin
collars of every vanishing core, except for their short final approach to
the selected side of that core. Shrink the collars so their interiors
avoid these finitely many tails. The tails end at midpoints away from all
intersections. Truncate each final approach at the appropriate collar end.
The definition 'tail on the left' and the selected core orientation fix
the u-small side in the local node model. The endpoint sections and path
extensions in the lemma therefore use exactly these tails and signs.

This yields the common s for all three oval-node first meridians and the
common t for all three saddle-node first meridians. Returning along the
distinguished base paths gives the same based loops and the same chosen
section lifts as the producer. Changing a horizontal trivialization while
keeping these paths fixed changes only its representative isotopy, not
these based meridian equalities.

## Review boundary

This repairs only the common-section-meridian inference. It does not
independently certify the producer's real-double picture, selected ribbon
rotation, raw insertion table or source support theorem. A reviewer must
check that the actual six specified face tails meet the lemma's collar
and orientation hypotheses; an abstract E6 incidence graph alone cannot
supply them. The proper family and smooth infinity section are essential
here and are not assumed for arbitrary polynomial pencils.
