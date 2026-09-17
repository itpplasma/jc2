# R12-09. Marked monodromy beyond the Euler dimension

Date/base/branch: as in `01-exact-euler-corrections.md`.
Evidence: AUTHOR PROOF of the stated local models and conditional consumers;
OPEN global attachment problem. This is not a second status dashboard.
Checker: `check_euler_pencil.py`.

## 1. Keep two different coverings distinct

Let A be the normalization of the target polynomial ring in C(x,y). The
finite map `Spec A -> A2_target` contains the étale source as an open subset,
by Zariski's main theorem. At a general smooth point of a nonproperness
component S_i, a boundary sheet has transverse ramification index e_E and
residue degree f_E along S_i. Ordinary affine sheets are unramified. Counting
local degrees in the finite normalization gives

    w_i = sum_{E over S_i, missing from source} e_E*f_E.           (22)

This rederives the generic sheet-loss identity without assigning the full
geometric degree to the affine part of a nonproper fibre. A local meridian of
S_i has f_E cycles of length e_E for this boundary contribution. Some e_E may
be 1: an unramified BUT MISSING sheet is still missing. Do not delete it.

The polynomial normalization `nu_i:A1->S_i` of note 01 is a DIFFERENT map. Its
contact orders with pencil members are not the e_E in (22). The following
calculation retains both integers independently.

## 2. A complete local contact block

At a general smooth point of S_i the finite normalization locally has cyclic
form `(u,v)->(u^e,v)` on one boundary sheet, with boundary u=0 deleted from the
source. A target-pencil contact of order k>=2 gives, after analytic changes
and multiplication by a unit, the model

    Y_t = {(u,v): u^e+v^k=t, u != 0}.                             (23)

For a smooth transverse intersection k=1 the correction is zero; the same
formulas below include this case with an empty character list. At an actual
singular point of S, (23) is NOT asserted to model all branches simultaneously.
Its scalar contribution remains the explicit zeta term of note 01; the
higher local representation there must be computed from its actual resolution.

For t!=0 the projection to v is a finite unramified e-sheet cover of A1 minus
the k roots of v^k=t. Therefore

    chi(Y_t)=e*(1-k).

For t=0 there are gcd(e,k) components, each C*, obtained by factoring the
binomial and normalizing in the torus. Thus

    chi(Y_0)=0,  chi(Y_0)-chi(Y_t)=e*(k-1).                       (24)

For simple tangency k=2 the contribution is e, not e-1. The difference is
exactly the boundary-puncture correction. Summing (24) with f_E repetitions
and using (22) recovers `w_i*(k-1)` in the smooth-target part of (13).

This is also a hostile control against a local escape-exclusion argument:
`partial(u^e+v^k)/partial u=e*u^(e-1)` never vanishes on u!=0, even though
(24) is positive. Affine nonsingularity does not forbid these blocks.

## 3. The full finite-order character, not only its dimension

A monodromy representative for (23) is

    M(u,v)=(zeta_e*u,zeta_k*v),

of order dividing lcm(e,k). Define the equivariant VIRTUAL Euler defect

    V_(e,k)=sum_j (-1)^j[H_c^j(Y_0)]
             -sum_j (-1)^j[H_c^j(Y_1)].                          (25)

We do not identify (25) with an injected summand of a global H1, nor assume
that variation/attachment maps vanish. This distinction matters when Y_0 is
disconnected. The following character computation is exact regardless.

For every integer a, the fixed locus of M^a on Y_0 has Euler characteristic
zero: it is empty unless both rotations are trivial, and in that case it is
a union of C*. On Y_1 its fixed-locus Euler characteristic is

    0           if e does not divide a;
    e           if e divides a and k does not divide a;
    e*(1-k)     if e and k both divide a.

The finite-order Euler Lefschetz formula consequently gives

    tr(M^a on V_(e,k))
       = e*[e divides a]*(k*[k divides a]-1).                    (26)

This is the character of the actual representation

    regular(C_e) tensor augmentation(C_k),

restricted to the common cyclic monodromy. Its eigenvalue multiset is

    { zeta_e^j*zeta_k^l : 0<=j<e, 1<=l<k }.                      (27)

Writing h=gcd(e,k), L=lcm(e,k), its characteristic polynomial is

    H_(e,k)(T)=(T^L-1)^h/(T^e-1),                              (28)

a polynomial of degree e*(k-1). For k=2 this reduces to

    H_(e,2)(T)=T^e-(-1)^e.                                     (29)

Equations (26)-(28) follow either by summing roots of unity or from the
integral permutation matrix on e letters tensored with the cyclic action on
the sum-zero lattice in Z^k. The checker compares these independent models.

Thus equal scalar weight does not determine monodromy. At a simple tangency,
one missing 2-cycle has polynomial `T^2-1`, whereas two missing unramified
sheets have `(T+1)^2`. Both have Euler weight 2. This is a genuine marked
refinement of the scalar budget, not another rewriting of Sigma.

## 4. The Keller volume mark in this model

Since the target volume form in cyclic coordinates is, up to a unit,
`d(u^e) wedge dv`, its pullback has divisor order e-1 along the missing
boundary u=0. For a Keller map this is also the order of the original source
form `dx wedge dy`, because `dP wedge dQ=kappa dx wedge dy`.
Consequently the local e-cycle blocks must be accompanied by the canonical
boundary mark

    ord_E(dx wedge dy)=e_E-1.                                  (30)

This is the same generic identity recorded in Fable 08, section 5, here with
the original finite-normalization sheet index distinguished from target-curve
contact k. We have not assumed that local canonical marks can be chosen
independently on a resolution of A2.

A terminal obstruction would have to use that all blocks (27), the singular
corrections zeta_z, the opposite infinity boundary, and the marks (30) occur
on ONE global surface with source exactly A2. The model (23) lives on
C* x C, not on A2. It is a local realizability control, not a counterexample
to the requested theorem. Local blocks alone cannot disprove that global
surface condition.

## 5. A polynomial submersion with strictly negative generic Euler invariant

Consider

    f(x,y)=x+x^2*y^2.

It has no critical point. An exact certificate is

    (1-2*x*y^2)*f_x + 2*y^3*f_y = 1.                            (31)

On f=t with t!=0 set z=xy. There is an explicit isomorphism

    z -> (x,y)=(t-z^2, z/(t-z^2)),
    C minus {sqrt(t),-sqrt(t)} -> f^{-1}(t).

Thus every generic fibre is connected and has chi=-1. At t=0 the disjoint
components are `{x=0}`=A1 and `{1+x*y^2=0}`=C*, giving chi=1. The correction is
2, all at infinity, and 0 is the only atypical value.

There is an independent Milnor oracle. Its degree-4 homogenized fibre is

    X*Z^3 + X^2*Y^2 - t*Z^4 = 0.

At `[1:0:0]` the local equation is `Y^2+Z^3-t*Z^4`, with Milnor number 2.
At `[0:1:0]`, after replacing X by X-Z^3/2, it is

    X^2 - Z^6/4 - t*Z^4.

The local Milnor number is 3 for t!=0 and 5 at t=0. Their difference is 2,
matching the explicit affine-fibre Euler calculation. A global Jacobian
quotient without localization must not be substituted for this local Milnor
calculation: it can include unrelated critical points of the equation.

This example REFUTES the statement that a polynomial submersion cannot have
negative generic Euler characteristic. It also refutes the weaker use of
"connected fibres" when that phrase actually means GENERICALLY connected.
It does NOT refute a statement requiring EVERY fibre to be connected, since
its zero fibre is disconnected. No such stronger classification is assumed.
By note 01, Theorem 7.1, f cannot be a member of a Keller pair: its zero fibre
has an A1 component. Hence it is a correct falsifier for the overgeneralized
submersion argument, not for a Keller-specific theorem.

## 6. A concrete global-sheet control, outside Keller scope

The degree-3 map `(z,u)->(u,-z^3-u*z)` has Jacobian `3*z^2+u` up to sign.
Its discriminant is the cuspidal curve `4*u^3+27*v^2=0` and its general smooth
branch meridian is a transposition. It realizes nontrivial cusp sheet
monodromy in a genuine finite polynomial map, but the affine ramification
curve prevents it from being Keller. Deleting that curve produces an étale
open source, not A2: its coordinate ring has the nonconstant unit
`3*z^2+u`. Thus replacing the source by an unspecified smooth affine surface
would lose a load-bearing hypothesis. This is a control for the global
attachment problem, not proposed evidence of a Keller counterexample.

## 7. Attempts and remaining obligation

The first scalar Euler route was not stopped at a compatible identity. It
was refined successively by: the singular point correction zeta_z; source
base-point sections and generic irreducibility; the full genus/dual-graph
identity; transverse sheet indices and contact orders; the full cyclic
character (27); and the canonical volume mark (30).

The attempts do NOT supply an implication from those marks to the existence
of a linear combination with at most one atypical value. Nor do they prove
that all local characters inject independently into global fibre cohomology.
The missing attachment theorem is mathematical, not an implementation detail.

The exact sufficient output for this lane remains either:
(a) produce an A1 component of one affine line preimage; or
(b) prove some l o F has at most one atypical value or nonnegative generic
Euler characteristic; or
(c) use the GLOBAL monodromy/volume attachment to rule out every configuration
satisfying note 01 (13), (17), (19)-(21), and this note (22), (27), (30).
No such output is claimed. H9/H10 and unrestricted JC2 remain OPEN.
