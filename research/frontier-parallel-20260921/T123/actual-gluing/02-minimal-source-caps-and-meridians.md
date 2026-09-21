# Minimal plane-source caps and exact linear-plumbing meridians

21 September 2026. Independent T123 lane; AUTHOR-PROOF, pending review.
Source dossier: jc2@d2a1f20c3f8511f538c3c4c9e21bf158384bd9dd.
Refresh before writing: 8e1d079d76b85a3739109e0c79409a6c04ed9920;
parallel line-slice and rigid-configuration changes leave these inputs unchanged.
Consumer: actual source-end gluing, not the already closed braid families.
No universal JC2 exclusion is asserted.

## 1. The stronger source premise used here

Start from an ACTUAL hypothetical polynomial Keller map with source A2.
Resolve its extension to P2_target on a surface S obtained by point
blowups over the source line at infinity. There are morphisms

    S -> P2_source,       phi:S -> P2_target,

and the reduced source boundary E is a rational SNC tree. Components
are of type 1 (map onto target infinity), 2 (map to an infinity point),
3 (map onto a finite target curve), or 4 (map to a finite point).

Use a relatively minimal such resolution: no final exceptional curve
of type 2 or 4 remains. The exact classical input is Borisov, On the
Stein factorization of resolutions of Jacobian self-maps of P2,
Definition 2.4 and Propositions 2.10--2.11, printed p.8:

    every finite arm beyond a type-3 component is a linear chain
    of type-4 components.

The infinity components form a connected subtree. Connectedness may be
proved by the nef-big/Hodge-index argument in the earlier T123 branch
packet rather than by a generic-to-special connectedness assertion.
Every type-3 component attaches to that subtree once. A cycle is
impossible; finite arms do not join distinct type-3 components.

Thus a finite arm, rooted at its type-3 curve M, has the form

    infinity -- M -- E_1 -- ... -- E_s.                   (1)

All curves here are smooth rational curves on S. This statement concerns
the resolved pair, not smoothness of the missing prime on the finite
normalization. Its finite singularities and exceptional curves are kept.
The tail weights can be written -b_i, with b_i>=2 after eliminating
contractible type-4 (-1) curves. The root weight is -b_0.

These minimal-resolution premises do NOT follow just from an abstract
finite passport, nor from a rational-homology-sphere plumbing matrix.
They use the actual plane source. For a bare reconstructed surface they
must be supplied separately; no Ramanujam reverse implication is assumed.

## 2. Relative cap identification

Take the actual large target sphere and link exterior E_K as in C/65,
and let M_tilde be its finite cover. Choose the large radius beyond all
finite singular values and the images of all type-4 curves. Over the
smooth ends of the target divisor, finite normal covers have their
ordinary cyclic transverse models; each connected inverse image of a
small solid-torus neighborhood of the link is a solid torus.

Use the pullback target-infinity level for N_infinity, and add plumbing
tubes around the finite arms, leaving a collar over E_K unchanged. The
relative neighborhood construction of C/65 then has the following more
specific description on this minimal source model.

* Over a retained end, nothing from the finite missing boundary is
  added. Its complementary piece is the genuine normal-disc tube of
  that retained end. Its compressing meridian is the retained normal
  circle, with transverse ramification one.
* Over a missing end, truncate its type-3 curve at the one infinity
  puncture. The complementary piece is its normal-circle bundle,
  plumbed to the WHOLE finite tail in (1), with the outer collar carried
  to the actual lifted boundary torus.

Here is why this is a relative identification, rather than a filling
chosen by its homology. Tubes about distinct finite arms can be chosen
disjoint away from infinity, because those arms are disjoint. Their
finite parts lie over a bounded target set. Near the single infinity
attachment each pair of boundary axes has a crossing chart; the annulus
between the pullback outer level and a standard plumbing cut is a
product collar. Rounding corners away from the protected E_K collar
identifies the two cuts. Type-4 pieces remain on the finite-arm side.
Retained curves meeting M at finite points are not deleted components;
they create no extra boundary puncture in this normal-circle piece.
Over the target link tube these choices exhaust the complementary
pieces: every connected cyclic normal-cover tube is labelled retained
or missing, and the missing one is extended by precisely its arm.

This is a new source application of C/65, not a claim that C/65's earlier
review already checked minimality or these caps. A fresh review must
check the relative collars and exhaustivity on the actual resolved map.

## 3. The cap is a solid torus, but its meridian is not arbitrary

The root M has one outer boundary and at most one finite-tail neighbor.
Its punctured base is a disc when s=0, or an annulus when s>0. Every
intermediate E_i has annular base, and the terminal E_s has disc base.
The corresponding circle bundles are, respectively, solid tori or
T2 x I. Plumbing across the internal tori attaches these product collars
successively to the terminal solid torus. Hence the whole rooted cap is
a solid torus. Euler weights change its OUTER marking, not this conclusion.

This proves the solid-torus statement for the actual caps under Section
2's minimal-source identification. It does not identify a singular
missing prime with a smooth disc, replace its resolution by that disc,
or assign target zero-framing. Those were the invalid shortcuts in C/58.

## 4. Compute the primitive cap meridian

Fix the oriented plumbing meridians h_0,...,h_s of M,E_1,...,E_s, and
an outer section d in the following EXPLICIT sign convention:

    d + h_1 - b_0 h_0 = 0,
    h_(i-1) - b_i h_i + h_(i+1) = 0,
    h_(s-1) - b_s h_s = 0.                             (2)

The first equation is d-b_0 h_0=0 when s=0. These equations specify the
boundary basis; an export using different meridian orientations needs
its unimodular change of basis, not a silent sign identification.

For s>0 put

    alpha=det tridiag(b_1,...,b_s; offdiagonal -1),
    beta =det tridiag(b_2,...,b_s; offdiagonal -1).

The empty determinant is one. For s=0 put alpha=1, beta=0. The usual
continuant recurrence gives alpha>beta>=0 and gcd(alpha,beta)=1.
Set

    c=b_0 alpha-beta.

Solving (2) backward from h_s gives a generator g of H_1(cap)=Z with

    h_0=alpha*g,       h_1=beta*g,       d=c*g.

Consequently the primitive compressing meridian is

    lambda_cap = alpha*d - c*h_0.                       (3)

Primitivity follows from gcd(alpha,c)=1. This is not an inference that
H_1=Z makes an arbitrary cap solid: the topology was proved in Section
3. On a solid torus the primitive kernel of boundary H_1 -> H_1(cap)
is exactly its disc-bounding meridian. This identifies the actual slope.

An independent arithmetic description is alpha/beta=[b_1,...,b_s]^-
when s>0. The determinant recurrence and this continued-fraction route
provide distinct implementations of the displayed integer calculation.

## 5. Transport into the actual exterior and target bases

Supply the ACTUAL collar isomorphism from Section 2. If its integer
matrix U sends the ordered cap basis (d,h_0) to an exterior basis
(d_j,h), the exterior slope is

    (a_j,t_j)^T = U * (alpha,-c)^T,       det U=+/-1.     (4)

A meridian cycle length or a residue degree does not determine U.
Equation (4) supplies the precise input required by packet 01's actual
two-cone test. Its first coordinate is the intersection with the regular
fibre, up to sign. A nonregular slope or a failed final determinant is
an actual T3 obstruction when these source markings have been exported.

For a target boundary basis (m,ell), one may instead give the map of
covering lattices

    h_0 |-> e*m,       d |-> v*m + f*ell,                (5)

with signed f and det of absolute value e*|f|. Then

    lambda_cap |-> (alpha*v-c*e)*m + alpha*f*ell.        (6)

The longitudinal residue multiplicity f remains; it is not Chau's
coordinate multiplier m'. The integer v includes the real framing
information. Changing the section d and the collar matrix consistently
leaves the primitive subgroup (3) invariant. Dropping v or replacing it
by an unproved target longitude is not permitted.

## 6. Applicability to special infinity and higher singularities

The linear-cap calculation itself makes no restriction on Puiseux pairs
of the target, on finite singularity types, or on component count. It
works whenever the minimal plane-source and relative cap identification
above are available. The lifted exterior may be a multi-piece graph
manifold rather than Seifert; formula (6) is still a boundary-torus word.

For such an ACTUAL finite cover, attaching all these solid tori and the
retained normal discs gives the presentation

    pi_1(Z_can) = pi_1(M_tilde) / << all actual cap meridians >>.      (7)

No unknown complementary three-manifold is being substituted in (7).
The remaining work is to obtain the marked covering lattice/collar data
from the actual resolved map and then force (7) nontrivial, or force an
incompatible Euler/source condition, whenever mu>1. Formula (7) alone
is not such a forcing theorem. A sphere recognition test on finitely many
exported records is not coverage of all Keller maps.

## 7. Provenance and verification boundary

Borisov's primary PDF was read and visually checked at printed pp.4,6,8,
including augmented canonical labels, boundary types, minimality and
Proposition 2.11:
https://people.math.binghamton.edu/borisov/documents/papers/ampleramification.pdf
The tail-shape statement is CLASSICAL-IMPORTED; the relative cap consumer
and its source marking require fresh applicability review. No universal
version for arbitrary normal finite covers is asserted.

The exact meridian calculation is proved in (2)--(3). A companion checker
checks it against continued fractions, integral presentations and signed
unimodular transports. That checker does not verify the existence of a
minimal Keller source, the source-to-cap topology, or the actual U,v,f.

Status proposed for integration: AUTHOR-PROOF, pending independent
source/collar and sign review. The universal source-forcing node remains
OPEN. No Lean replay or repository-wide gate is claimed.
