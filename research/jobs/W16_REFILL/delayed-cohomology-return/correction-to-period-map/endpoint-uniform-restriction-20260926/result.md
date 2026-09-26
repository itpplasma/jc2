# Endpoint and residue methods leave the three-root period coordinate

**Scoped mechanism no-go.** Consumer: `W16_INTEGRALITY`. Capsule:
`W16_REFILL/delayed-cohomology-return/correction-to-period-map`.

## Scope and result

Keep the selected unchanged `q_chart=1` source pair in
`I=C[s,t] intersect C[u,c]`, `u=1/s`, `c=s^3*t+s`; all finite arrays for
`B^2-A^3=z^(4d)G`; fixed `kappa!=0`; both literal membership conditions; and
the nonpower `M=3d`, `d>=4`, `A0=R^2`, `B0=R^3` profile. On each distinct-root
stratum with `n=2` or `3`, the complete first-return class is represented by

    omega = T*((p-1)*a^2/(2*p^2)-b/p) ds,
    a=A1/A0, b=A2/A0, T^d=R,

and a correction `H=Delta A2` changes it by the exact linear map

    H |--> [-T*H/(p*R^2) ds].

The character-T meromorphic exactness quotient has dimension `n-1`. The
reciprocal-chart endpoint `u=0` forces the displayed differential to be
regular at every point above infinity, eliminating its one-dimensional
infinity-residue coordinate. The remaining zero-infinity quotient has
dimension `n-2`: it vanishes for two roots and is one-dimensional for three.
Thus the two-root return gives no obstruction. In the three-root case, pole
and residue tests at the marked finite roots plus both source endpoints yield
no further uniform restriction on the remaining period coordinate.

## Why the endpoints do not supply another separator

The `u=0` membership rows `H_(p-1)` and `H_(p-2)` give
`a=p/s^2+O(s^-3)` and `b=binom(p,2)/s^4+O(s^-5)`. Their leading terms
cancel in `(p-1)*a^2/(2*p^2)-b/p`; with `T=O(s^3)`, `omega=O(s^-2)ds` at
every infinity point. This is the exact endpoint cancellation.

At the source endpoint `s=0`, `P,Q` and every permitted finite correction
are polynomials in the same ring `I`. No additional pole or boundary
condition is introduced there. The existing lifts `L_r(f)` lie in `I` and
remain polynomial after `s=1/u, t=u^3*c-u^2`; hence the correction has both
literal endpoints, with no deleted chart tail. Finite poles of `T/R` above
roots of `R` are already included in the full quotient. A residue-only
argument cannot exhaust it: the reviewed positive-genus three-root control
contains a nonzero everywhere-regular differential, so it has no residues
but is not exact.

More concretely, for `d=4`, `R=s*(s-5)^2*(s-2)^9`, the class represented by
`omega_hol=U ds/[s(s-5)(s-2)]`, `U^4=R`, is nonzero and regular on the
complete curve. A polynomial `S` of degree at most six, with an explicit
membership lift in `I`, represents this class modulo an exact form. This
demonstrates why retaining all poles and residues still leaves a possible
period; it is not a full Keller pair.

## Full-system boundary and next falsifier

The exact map above is the correction map with the lower rows frozen. The
complete power-plus-membership correction directions span the three-root
coordinate, but their explicit common-polynomial realization has `J=0`.
The first Jacobian row therefore excludes that particular family from the
required `kappa!=0` locus. It does not constrain all other arrays. The image
of the finite same-array locus satisfying every power row, every Jacobian
row, both endpoint memberships, and `kappa!=0` remains undetermined. No
claim transfers to `q>1`, a cover field, or universal chart admission.

The precise next falsifier is the scalar image of that nonzero-J finite locus:
either exhibit a same-source finite family with nonzero scalar image, or prove
an exact full-row relation forcing every admissible correction to miss the
class. A tangent rank, the zero-J family, residues alone, or the known Xi
transport poles do not decide this.

## Verification

Ran the capsule's exact correction-map verifier:

    timeout 120 python3 research/jobs/W16_REFILL/delayed-cohomology-return/correction-to-period-map/astra-xhigh-20260926T013522Z/verify.py

It passed the rational residue/quotient controls, positive-genus regular
nonexact control, literal source and reciprocal-chart lifts, zero-J family,
and endpoint cancellation/mutation checks. These are checks of the stated
mechanism; they do not compute the nonzero-J image. Decisive new mathematics
would still require fresh independent Luna review before controller
promotion.
