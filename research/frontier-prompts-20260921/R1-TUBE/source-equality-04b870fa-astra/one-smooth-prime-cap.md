# The actual cap for one smooth missing prime

21 September 2026. GPT-6 Astra Pro.
Status: AUTHOR-PROOF CANDIDATE. Fresh independent geometric review required.
This reconstructs a source-to-cap producer in a narrower smooth setting;
it does not import the unreviewed general finite-tail/corner producer.
No shared proof status or unrestricted JC2 claim is promoted.

## 0. Exact contract, change, and review boundary

Fix the ORIGINAL Keller map F:X=A2 -> A2, its finite normalization
pi:Y -> A2, and the given open immersion X -> Y. Assume:

(SP1) Y is smooth and Y minus X is exactly one reduced curve M isomorphic
      to A1. There are no isolated omissions.
(SP2) The complete nonproper divisor C is irreducible. Its finite birational
      polynomial normalization (p(t),q(t)) has degrees 2<=r<s, gcd(r,s)=1.
(SP3) M -> C has normalized residue degree one and normal index e>=2.
      Put d=mu-e, where mu is the ORIGINAL field/cover degree.
(SP4) The actual connected complement action has a subgroup whose set of
      common fixed sheets is exactly one point.

CLAIM SC: the actual infinity exterior cover has fibre degree one. Its d
retained boundary tori have their actual meridian fillings, and its one
missing boundary torus has actual primitive cap slope

    lambda = a*m_M-h,     a=(r+s-1)/e in Z_(>0).          (SC)

Here m_M is the primitive lift of the positive target meridian to its
length-e cycle and h is the lift of the positive target Seifert fibre.
Filling these SAME tori by these SAME caps gives the original source-end
S3. No tail numerator is postulated: it is one because the construction
uses the original SMOOTH Y and the disk in its actual M, not a resolution
with newly introduced finite exceptional curves.

Main was refreshed to 37e23a38e83f21f4c302f2c9d589a3ea1e486f56 before this
proof checkpoint. The incoming independent review
../review-global-line-51b82ecf/review.md, blob
9137717cd8ff428bff3d9de1b8a032a1e022c0e5, passes the precise equality/v=1
application and audits the local normalizer. It does NOT review this new
cap construction. This directory's proof.md, local-normalizer.md and
global-line-reduction.md retain blobs a8558e4c9406377d6f2f6934d29f9a583833ccaf,
cd9bb273768f1a657691c8fcca858b40a0bf8102, and
f45135d96a8eb8c921cbe779a37d6ff9f3c587cf.

The new load-bearing issue for review is the relative end/cap construction
in Sections 2--3 and its framing in Sections 5--6. These are ARGUMENTS below,
not hidden supplied hypotheses. The general singular-tail version remains
outside scope. The transfer/determinant consumer belongs in the companion
one-smooth-prime-exclusion.md and is credited there to T123/07.

## 1. Target exterior and trivial fibre action

The actual link of C at sufficiently large radius is the positive (r,s)
torus knot. The marking needed here can be specified directly. Choose the
normalization parameter near infinity so that

    q=u^(-s),   p=u^(-r) A0(u),   A0(0)!=0.

For small nonzero u and small eta, the map

    (u,eta) |-> (u^(-r)(A0(u)+eta),u^(-s))               (1.1)

is an embedded annular tube. Equality of second coordinates gives
u2=zeta*u1, zeta^s=1. For zeta!=1, the leading first-coordinate difference
contains A0(0)(1-zeta^(-r))!=0. A uniform positive minimum over this finite
root set and sufficiently small errors prove injectivity. The differential
is nonsingular away from u=0.

Choose a positive homogeneous target exhaustion equal to |Q|^2 in a cone
about [0:1:0], and to the ordinary squared norm away from a slightly larger
cone, with a smooth interpolation. Its large levels are star-shaped S3s.
The tube (1.1) lies on a level with |u| constant after restricting its radial
parameter. Replacing A0(u) by A0(0) through that same root-separation bound
is an isotopy of embedded solid tori in this fixed S3; extend its velocity
field over a collar and then the compact sphere. At the constant endpoint
the positive weighted circle action has weights (r,s). Transport its
Seifert fibration back by this isotopy. Its regular fibre h_t is literally
one negative u-turn at constant eta in (1.1). The positive eta-circle is
the complex normal meridian m. In the exterior E,

    [h_t]=r*s*[m] in H1(E;Z).                            (1.2)

The sign is fixed by the positive weighted action. Two nearby monomial
orbits have linking r*s: their complex branches have intersection length
r*s. Isotopy transports this sign along with the tube, rather than changing
a longitude independently.

For clarity E -> A2 minus C surjects on pi_1. One elementary proof uses a
generic linear projection with the equation of C monic in the other
coordinate. Outside finitely many base values its complement is a bundle
of punctured affine lines. A continuous section, chosen above the root
bounds in that coordinate, extends over the entire base. Van Kampen then
kills all base loops when the exceptional fibres are restored, so one
ordinary fibre generates the global complement group. Choose that fibre
at a first coordinate of arbitrarily large modulus: all its generators
are in the outer region. The outer region retracts to a large link
complement. Indeed on the normalization end the radial derivative is
nonzero by the leading polynomial terms; extend its outward vector field
tangentially to the curve to the ambient annuli, preserving positivity of
the radial derivative. Its flow identifies successive exterior collars.
The link complement retracts to E. This proves the claimed actual-inclusion
surjectivity, not merely a presentation with isomorphic abstract groups.

Let Gamma be the actual transitive permutation image. By SP4, a central
element of Gamma must preserve the unique common fixed point of the
specified subgroup. It fixes that point and therefore every point, by
transitivity and centrality. Thus Z(Gamma)=1. The regular fibre is central
in pi_1(E); the surjectivity just proved makes its image central in Gamma.
Consequently rho(h_t)=1. All lifts of a regular fibre go once around it,
so the exterior cover has fibre degree one.

The peripheral torus has basis (m,h_t): h_t has longitudinal winding one.
Its image is therefore generated by rho(m), which by SP1--SP3 consists of
one e-cycle and d fixed sheets. There are exactly d+1 actual lifted boundary
tori. Their lattices are generated by (m_j,h), with m_j mapping to m on
a retained torus and to m^e on the missing torus. No residue degree of an
unrelated fibration is identified with e.

## 2. A compactification that does NOT create finite tails

Choose a smooth projective compactification S of the original smooth Y.
Resolve only OUTSIDE Y so that the extension pi_bar:S -> P2_target is a
morphism, B=S minus Y is a simple-normal-crossing divisor, and the closure
Mbar is a smooth P1 meeting B transversally at exactly one point. This is
possible because M=A1 has exactly one normalization end and is already
smooth inside Y. Also resolve the ends of the other components of pi^-1(C)
outside Y, so that they meet B transversally and separately. Their finite
singularities and intersections with M are not resolved or changed.

One has pi_bar^-1(A2_target)=Y. To check the possibly delicate inclusion,
if a boundary point had finite target image, approach it by a sequence in
Y. The image sequence is contained in a compact subset of A2, whereas
pi:Y -> A2 is finite and hence proper. Its inverse image is compact in Y,
contradicting convergence to a point of S minus Y. Thus every component
of B has positive multiplicity in pi_bar^*(L_infinity).

The boundary of a regular plumbing neighborhood of B+Mbar is S3: this is
a smooth SNC compactification of the ORIGINAL X=A2. More explicitly, take
a common smooth resolution of S and P2_source, using their identity on X.
The birational morphisms factor into point blowups with centres outside X.
Such a blowup, with the full reduced boundary transformed, does not change
the oriented boundary of its regular neighborhood: it changes the interior
of a small four-ball in the neighborhood and is an isomorphism on its
outer boundary. Thus compare with the neighborhood of the source line at
infinity, whose boundary is S3. The comparison is used only to identify the
end; all intersection and framing calculations below stay on S. In
particular we do not require S -> P2_source to be a morphism and do not
infer a sign for Mbar^2 from a minimal exceptional configuration.

The classical birational factorization statement used here was read in
Stacks Project, Section 54.17, Lemmas 54.17.1--2, tag 0C5Q:
https://stacks.math.columbia.edu/tag/0C5Q
Compactification and embedded resolution over C are the usual surface
resolution inputs; all extra modifications in the chosen S are outside Y.
The local blowup observation explains why their end comparison is relative
to the original open plane, rather than an assumed S3 filling of a passport.

## 3. The finite-map cross-section and the actual solid cap

A sufficiently large target level pulls back to a smooth cross-section of
the end of Y. Off pi^-1(C), pi is etale. Along the missing end, its restriction
to M is the finite normalization map of degree one, and that end is transverse
to the target level. Thus the pullback level is also smooth there.

Its identification with a plumbing cross-section of B can be made relative
to all the marked curve ends. Locally at B, the pullback of the target
infinity section is a unit times a product of powers of the SNC boundary
coordinates, all powers positive by Section 2. The logarithm of a target
exhaustion consequently has the form

    -2*sum_i a_i log|u_i| + a smooth bounded term, a_i>0.

Near each boundary stratum, inward radial vector fields in its u_i have
positive derivative on this function and on the analogous plumbing
exhaustion. Patch them with a partition of unity; take the neighborhood
sufficiently small so that the bounded terms do not change positivity.
At a marked curve end its local equation is w=0 and the vector field is
chosen tangent to w=0. Interpolating the exhaustions and following this
transverse vector field identifies their large levels and the marked
links. Near Mbar's end use the exact Q-coordinate of Section 4; there the
target level is already |u|=constant, so the identification fixes the
angular coordinate framing. This proves the required relative collar for
the fixed original map, not equisingular transport through a parameter
family of unrelated maps.

Remove disjoint tubular neighborhoods of pi^-1(C) from this actual
cross-section. The remaining piece is the actual connected finite cover
of E from Section 1. Restoring the d retained neighborhoods fills the d
retained tori along m_j: pi is etale on X, and their longitudinal degree
and meridian index are both one by Section 1.

The remaining torus surrounds the actual end of M. In S, the part of Mbar
outside its one disk in the neighborhood of B is a closed disk. Its normal
disk bundle is D2 times D2, even if this disk is knotted in a compact core
of Y. Adding its neighborhood to that of B removes the torus's S1 times
D2 piece and inserts D2 times S1. This is one solid-torus cap, and the
resulting boundary is the S3 of Section 2. The cap is not guessed from a
homology determinant.

Retained curves can meet M at finite points and can have ends inside this
cap. They are NOT removed from the filled source S3. Their presence does
not turn the disk's normal neighborhood into an annulus or alter its
meridian. We assert only a decomposition of the entire source-end
manifold; no extension of pi as a finite map over the solid cap is claimed.

## 4. Exact corner and volume form on that same S

Let E0 be the unique B-component meeting Mbar. Set

    Mbar^2=-b,  b an integer (no positivity assumption).

Use SNC coordinates (u0,w) at their intersection, with E0={u0=0} and
Mbar={w=0}. The target image is [0:1:0]. The numerator of Q is a unit
there and the pulled-back target line at infinity is supported just on
E0 in this chart. The pole order of Q along E0 is therefore its pole order
on Mbar, namely s, by the residue-degree-one hypothesis. Absorb a local
holomorphic unit root into u0 and call the resulting coordinate u. Then

    Q=u^(-s),   P(u,0)=u^(-r) A0(u).                    (4.1)

Let omega=pi^*(dP_target wedge dQ_target)=kappa dx wedge dy on X.
Its rational divisor on S is supported on B+Mbar and its Mbar coefficient
is e-1. In this chart it has the exact form

    u^A w^(e-1) V(u,w) du wedge dw,   V a unit.           (4.2)

An extra nonunit factor would have a divisor outside the listed axes;
there is no isolated zero of a holomorphic function in a smooth surface
that could invalidate this unit assertion. Differentiating (4.1),
integrating (4.2) in w, and taking an eth root of the resulting unit gives
an analytic coordinate preserving both axes in which

    P=u^(-r)(A0(u)+u^k w^e),    k=A+r+s+1.              (4.3)

This formula initially allows any integer k. None of the unit changes has
winding: on a small polydisk a holomorphic unit has a logarithm.

Adjunction on the smooth P1 Mbar gives K_S*Mbar=b-2. Since no other
boundary component meets it, (4.2) gives

    -(e-1)b+A=b-2,
    A=e*b-2,
    k=e*b+r+s-1.                                        (4.4)

No finite-tail adjacency or ambient Picard-rank simplification is used.

## 5. The actual cap meridian and its sign

Let h0 be the positive w-circle and d0 the positive u-circle at the corner.
The target tube coordinate is eta=u^k w^e. The positive regular target
fibre is one negative u-turn at constant eta, so its lift is

    h=(k/e)*h0-d0.                                      (5.1)

By Section 1 it closes after this one turn, hence e divides k.
The normal circle h0 is m_M, the primitive lift of m^e.

A trivialization of the normal bundle of Mbar over its complementary
finite disk has transition w_finite=u^b w at the boundary, up to a unit
with zero winding; its degree is Mbar^2=-b. The curve with that normal
coordinate constant bounds the disk in the ACTUAL solid cap. Its primitive
unoriented kernel slope is therefore

    lambda=d0-b*h0.                                     (5.2)

Either global sign gives the same meridian kernel. Substituting (5.1) and
(4.4), with L=r+s, yields

    lambda=(k/e-b)*m_M-h=((L-1)/e)*m_M-h.                (5.3)

Thus a=(L-1)/e is a positive integer, and gcd(a,1)=1 makes the slope
primitive. In particular a<L. This fixes the relative sign, not just the
absolute order of an exceptional fibre.

A useful internal covariance check is a blowup of Mbar's infinity crossing:
then b'=b+1, A'=A+e, k'=k+e and d0'=d0+h0. Both lambda and a are unchanged.
This verifies that a change of source corner is not silently changing the
physical cap slope. The checker tests this and sign mutations explicitly.

## 6. Application to the one-bad equality source

For the node-plus-one-multiplicity-two source, proof.md Sections 5--7 and
local-normalizer.md give mu=2e, one residue-one missing prime, a smooth
whole Y, and one local orbit of size 2e-1 together with one actual-source
singleton. Since e>=2, the transitive non-singleton orbit has no common
fixed sheet. Its local group has exactly the singleton as its common fixed
set, proving SP4 without using the claimed global S_(2e)/A_(2e) suffix.
The affine missing-line theorem gives SP1 with M=A1, as audited by the
incoming review. Hence after imposing SP2's coprime degree frame, all
hypotheses of this producer come from the SAME original equality source.

This does not cover special/nonprimitive infinity, reducible target support,
a singular Y, several missing primes, or the unrestricted R1 stratum. It
uses no N=0 node inequality. The N=0 target is treated independently in
node-free-exclusion.md.

## 7. Required audit and controls

The first fresh review must check, in order: existence of S without finite
modifications of Y; the properness argument pi_bar^-1(A2)=Y; the relative
logarithmic collar; the disk-cap surgery with finite retained intersections
left inside the cap; the line-bundle framing sign; and the adjunction
calculation. A failure in any of those withdraws SC and its exclusion
consumer. Do not mark a universal source producer proved merely because
the following arithmetic checks pass.

The global-control.md surfaces have an open A2 and a smooth missing line,
but their supplied finite pair has affine critical points. Thus (4.2) for
that ORIGINAL pair has additional zero divisors; (4.4) is not a permissible
calculation for it. This prevents smoothness/exactness alone being consumed
as SC. The local H_e maps have degree 2e-1, not 2e, and their complements
of the critical curve are not the required original affine plane.

Prior T123 actual-gluing/05, blob ccb73dd05f505f69ea034acf1068367c3ab0d731,
is credited for the compatible target tube and corner strategy. Its
general cap/source premises are not invoked as a theorem here. The narrow
smooth compactification and disk construction above are intended to replace
that application gap, and remain an author candidate until fresh review.
