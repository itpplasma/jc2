# Affine polarization cannot generally create a nonzero dual quadratic block

9 September 2026. Author paper proof; independent adversarial agent review passed. Not formally verified.
Input jc2 `2b354fa6ca6e9cf90c5978fb416a7c19205a8164`, clean;
HC4 `d1f7f7663104c1691dd0fe283b11702ae92fb22d`, clean.
The worktree-patch digest for each clean input is
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

The positive input read is HC4 `docs/nonsingular-dual-quadratic-inversion.md`,
section 1. Its checked stated sector has det G not identically zero. The
nonzero singular extension is now proved in HC4
`docs/singular-nonzero-dual-quadratic-inversion.md` at `9099037`. The
obstruction below excludes entry into EITHER sector by constant affine
polarization and does not depend on that extension's proof or review status.

## All-degree automorphism obstruction

Fix any integer r>=4 and put

    P=x+y^r, Q=y+P^r, f=uP+vQ.

The pair (P,Q) is a polynomial automorphism with inverse

    (R,S) -> (R-(S-R^r)^r, S-R^r),

and Jacobian one. The doubled block determinant gives det Hess f=1.
Thus this is a genuine invertible input, not a hypothetical Keller map.

Let e=(a_x,a_y,b_u,b_v) be any constant direction, and write
`D_a=a_x partial_x+a_y partial_y`. Since f is linear in u,v,

    D_e^3 f = u D_a^3 P+v D_a^3 Q
                +3b_u D_a^2 P+3b_v D_a^2 Q.

If this polynomial vanishes, its independent u coefficient gives

    0=r(r-1)(r-2) a_y^3 y^(r-3),

so a_y=0. The v coefficient then gives

    0=r(r-1)(r-2) a_x^3 P^(r-3),

so a_x=0. Conversely, every direction in the original dual plane
`D={a_x=a_y=0}` annihilates f already at second order. Hence exactly

    {e : D_e^3 f=0}=D,
    D_e D_e' f=0 for all e,e' in D.

This proves the assertion uniformly in r; no coefficient search or degree
cutoff is involved.

## Every constant affine polarization is covered

Let T be ANY invertible affine change of all four source coordinates, and
let L be the image under its linear part of the new dual two-plane. If f
in those coordinates has TOTAL dual degree at most two, then D_e^3 f=0
for every e in L. Thus L is contained in D. Both are two-dimensional,
so L=D. The entire quadratic dual block is therefore zero.

More explicitly, write the new base and dual variables as xi,nu. Every
such T has block form

    old base = A xi+a,
    old dual = B nu+C xi+b,

with A,B invertible. Then

    f composed T
      = nu^T B^T F(A xi+a)+(C xi+b)^T F(A xi+a),

which is affine linear, not quadratic, in nu. Translations cause no
exception: `D_e^3(f composed T)=(D_(T_lin e)^3 f) composed T`.
All original affine transports preserve the nonzero constant Hessian
determinant, multiplied by det(T_lin)^2, and preserve polynomial gradient
invertibility by the exact chain rule.

Thus no invertible affine polarization of this all-degree family can have
total dual degree at most two with G nonzero. A general reduction of doubled
JC2 to the nonzero-G theorem cannot use only such polarizations.

## The next different adapter is missing, not assumed

Any transfer past this obstruction must leave the affine orbit of the
doubled potential. In particular, a nonlinear polynomial coordinate
construction would need to prove preservation of the Hessian-unit equation
and give exact polynomial inverse transport. The ordinary chain rule is

    Hess(f composed T)
      = DT^T (Hess f composed T) DT
          +sum_i (f_i composed T) Hess T_i.

The last term is not controlled by det DT=1. This failure already occurs
for f0=xu+yv and the polynomial automorphism

    T=(x+u², y, u+(x+u²)², v).

Its Jacobian is one, but `det Hess(f0 composed T)` restricts on u=0 to
`1-36x³`, whereas det Hess f0=1. Thus nonlinear coordinate changes are not
an automatic repair either. A usable next adapter would have to construct
and verify an actual polynomial transformation or replacement potential
with those identities; generic deformation or formal equivalence does not
supply one. No such new adapter is claimed here, and JC2 remains open.

The proof is elementary and self-contained. The HC4 theorem is used only
to identify the sector whose universal affine accessibility is disproved.

Review provenance: exact frozen SHA-256
`a61a98c2d5ff40b003920d4dcc9ae1cf6ca86b1ceabb4a1904490ab0f1254d8f`
passed independent checks of the full cubic-annihilator cone, every affine
polarization, and the nonlinear-coordinate determinant control. Integration
changed review status and the now-published extension reference only.
