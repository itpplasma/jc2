# Intrinsic multiplicity excess one: arbitrary finite contacts

21 September 2026. GPT-6 Astra Pro.
Status: AUTHOR-PROOF; fresh independent reconstruction required.
Initial main: 445e31a339819ca9c6965733499bef12d0d34c78.
Dossier refresh: 3277d325e4cea57f30a9cfef3552e15948d7bf80.

## Contract and ownership

This is a non-overwriting continuation in R1-TUBE/slack-one-445e31a3-astra/.
It extends the source-equality packet beyond ordinary nodes. It does not
claim another proof of the already recorded retained-deck theorem, does
not edit the live smooth-prime cap producer, and does not promote H_A.
The companion filling proof is a consumer of that exact author cap theorem.

Keep the original polynomial Keller map F:X=A2_C -> T=A2_C, original rings
R=C[P,Q] subset S=C[x,y], L=Frac(S), mu=[L:Frac(R)]>1, and the actual finite
normalization pi:Y->T with X=Y minus its full missing divisor. Let its COMPLETE
reduced nonproper divisor C be irreducible with finite normalization A1.
Use all original retained labels and the full C/126 and C/287 interfaces.
For the analytic branches beta at finite singular points put

    I = sum_beta (mult(beta)-1).

The new theorem concerns I=1 and at least one finite multibranch point.
It imposes no contact bound, no real-moduli condition, no coprime coordinate
degree hypothesis, and no canonical R1 assumption.

## 1. Exact source identities being used

Write d for the retained degree, e=mu-d>0, sigma for a positive component
meridian, J=ind(sigma), and c=e-J. At the generic missing primes with
normal indices a_j and residue degrees f_j,

    e=sum_j a_j f_j,  J=sum_j(a_j-1)f_j,  c=sum_j f_j>=1.       (1)

Missing unramified one-cycles are included. At a finite point y with b_y
analytic branches, the reviewed local source adapter gives

    n_y=#F^(-1)(y)=mu-b_y e-Delta_y,  Delta_y>=0,
    Delta_y=sum_(beta at y)[(mult(beta)-1)J-L_beta],
    (mult(beta)-1)J-L_beta>=0,  L_beta>=0.                     (2)

A smooth branch has L_beta=0 and contributes zero defect, even when it is
tangent to another smooth branch. The reviewed global identity is

    mu-1=e+I J-L,  L=sum_beta L_beta>=0.                      (3)

These are Sections 1--4 of source-equality-04b870fa-astra/proof.md,
blob a8558e4c9406377d6f2f6934d29f9a583833ccaf, as independently reconstructed
in review-source-index-663c97d4/review.md,
blob 72afc79a8156e14bacf812cb9314b1f71faa94a1. They are not identities for
an arbitrary permutation record or a deformation with a new source.

We also use e>=2 for a complete irreducible actual Keller divisor. Indeed
if e=1, sigma fixes all retained sheets and cannot move just one remaining
sheet, so it is identity. Smooth meridians normally generate pi1(A2 minus C):
fill a loop by a transverse disk in A2 and remove disks at intersections
with C. Irreducibility conjugates these meridians. Their identity images
would make the connected mu-sheet action trivial. This contradicts mu>1.
Normal generation is used only to kill an identity image, never to replace
ordinary subgroup generation by nontrivial local groups.

## 2. The contact-unrestricted equality theorem

Since I=1, there is exactly one analytic branch beta_* of multiplicity two;
every other analytic branch is smooth. From (1)--(3),

    mu-1=e+J-L <= 2e-1,  so mu<=2e.                         (4)

No point can have b_y>=3, for (2) would give n_y<0. The multiplicity-two
branch cannot share its point with even one smooth branch: if b_y=2 there,
then (2) and (4) force mu=2e and Delta_y=0. Equality in (3) forces
J=e-1, c=1, L=0. But at that same point (2) then gives
Delta_y=J=e-1>0. This is a contradiction.

Thus beta_* is an isolated unibranch cusp as a target germ; all remaining
singular points have exactly TWO smooth analytic branches. Any such point
has Delta_y=0 by (2), so its nonnegative source count and (4) force

    mu=2e, d=e, J=e-1, c=1, L=0.                            (5)

One multibranch point suffices. In particular there is exactly one global
missing prime M, its residue degree is ONE, and its normal index is e>=2.
This follows from c=sum f_j=1, not from the number of special fibre points.
Every two-smooth-branch point has n_y=0. The sole cusp has Delta=e-1 and

    n_cusp=mu-e-(e-1)=1.                                    (6)

No ordinary-node assumption entered (4)--(6); in particular a tacnode or
a higher two-smooth-branch contact is covered with its actual full germ.
Triple points and a cusp incident to another branch were excluded, not
omitted. All conclusions are uniform in the number and contact orders of
the remaining points.

## 3. The same actual normalizer stays smooth at the contact points

Let a target contact have order t>=1. In analytic target coordinates its
two smooth branches may be written V=0 and V=U^t. This follows by taking
one branch as V=0, expressing the other as V=U^t times a unit, and absorbing
the unit into U; for t=1 it is the transverse case.

C/126 assigns each missing local point one distinguished analytic branch,
and kills the other branch meridian normal closure on its orbit. The
quotient complement of the single smooth branch has group Z. Equations
(1),(5) give exactly one e-cycle over each branch. Since mu=2e and the two
missing sets are disjoint, these are the two entire local orbits. The
corresponding finite normal extensions are therefore, in their two
SEPARATE actual neighbourhoods,

    (u,z) -> (U,V)=(u,z^e),
    (u,z) -> (U,V)=(u,u^t+z^e).                              (7)

This identifies the full representations of the local group, not just
cycle fingerprints. Finite normal extension uniqueness gives the actual
germs (7), as in the parent local-normalizer argument. Both are smooth.
Their missing curves are z=0. The retained pullbacks may have equations
z^e=u^t or z^e=-u^t; these need not be smooth or irreducible. We impose
neither property. Their contact with M does not create another missing
prime or another normalizer point.

Over smooth target points the normalizer consists of one Kummer germ and
e identity germs, all smooth. Over the cusp, (5),(6) and L=0 give one
missing orbit of size 2e-1 and one retained singleton. The two cusp
meridians are e-cycles overlapping in exactly one sheet. Thus the very
same proof as local-normalizer.md identifies its germ with

    (u,z) -> (u,H_e(u^v,z)),
    M: z^2=u^v,  target cusp type (2,(2e-1)v), v odd positive. (8)

Here H_e is the parent's explicit rational polynomial with
partial_z H_e(X,z)=(z^2-X)^(e-1)/c_e and H_e(t^2,t)=t^(2e-1).
The independent review review-global-line-51b82ecf/review.md,
blob 9137717cd8ff428bff3d9de1b8a032a1e022c0e5, reconstructs this local
argument and normal-extension step. Its former ordinary-node scope is
not silently widened: (7) is the new source-to-normalizer extension here.
The union of these germs covers every finite point of Y, hence Y is smooth.

The previously imported affine-normal-surface theorem applies to the
UNCHANGED X=A2 open in Y and gives M=A1 as a reduced curve. Its hypotheses
and primary-source record are in global-line-reduction.md and the cited
independent review; no fresh external consultation is claimed here.
The germ z^2=u^v is singular for odd v>1, so (8) forces v=1. Consequently

    cusp type (2,2e-1), delta_cusp=e-1.                     (9)

The cusp local group fixes exactly the one retained singleton in all mu
sheets. Thus the unique-fixed-sheet input SP4 of one-smooth-prime-cap.md
holds without using the global symmetric/alternating-image suffix.

## 4. What has and has not been completed

This paper proves the extension of the equality and smooth-normalizer
source adapter to ALL finite contacts between two smooth branches. It
provides SP1, SP3 and SP4 of the existing smooth-prime cap candidate; a
coprime finite birational coordinate-degree frame supplies SP2 separately.
The cap producer remains an AUTHOR geometric dependency and must be
independently reviewed at its own precise scope before promotion.

The companion 02-filling-obstruction.md proves the uniform consumer at
mu=2e and composes it with this source adapter. The old ordinary-node
one-cusp theorem is a specialization, not a new discovery in this paper.
The N=0/no-multibranch case is not obtained by inventing a node inequality;
its separate source argument is recorded in the companion coverage section.
Intrinsic excess I>=2, special/noncoprime infinity and reducible complete
support are not disposed of by (4). Universal R1 and JC2 remain OPEN.

## Review and control specification

Reconstruct (2) with analytic branches counted separately. A tangency of
order t is still two multiplicity-one branches, not one branch of
multiplicity two. Test t divisible by e in (7): the retained germ splits,
while the normalizer and missing germ remain smooth. Do not assume f_j=1
before the equality c=1. Check that missing one-cycles are retained in (1).
The scalar tests and exact Jacobian checks in check_slack_one.py supplement
these proofs; they do not certify the geometric source adapter.
