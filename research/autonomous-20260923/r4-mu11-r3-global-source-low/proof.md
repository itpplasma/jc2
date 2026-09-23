# R4 degree eleven: exclusion of vertical degree three by the actual source

23 September 2026. AUTHOR-PROOF; fresh independent review required.
Owner: r4_mu11_r3_global_source_low. Exact base and input hashes: freeze.json.

## Theorem and exact carrier

Let F be an actual plane Keller map of field degree mu=11 with a missing
prime E having (normal index,residue degree)=(3,2). In the reviewed R1/R2
polynomial target coordinates (x,y), its complete nonproper set is

    D union D',       D={x^2=y^3},

and its full finite normalization has exactly two missing primes: E over
D and E' over D' with (e',f')=(2,1). Write the polynomial normalization
of D' as s -> (p(s),q(s)) and set r=deg q.

**Theorem.** r=3 is impossible. Combining this with the unchanged reviewed
vertical-orbit bound, every surviving degree-eleven carrier has r>=4.
There is no restriction on deg p, contacts, self-intersections, or the
individual branch smoothness of D'. No assertion is made for mu>=12.

The removed restriction is VOB's r<=2 threshold. The additional input is
the reviewed exclusion of a rational generic source fibre with exactly
two mate-polar ends, on the original A2, for every polynomial target
coordinate. It is not the classical rational/all-fibres-irreducible
criterion. No generic-direction substitution is made.

## 1. Source-to-directional-ramification adapter

Use source coordinates (a,b) to distinguish them from target (x,y), and set

    u=y o F,       v=x o F.

The earlier target automorphism putting D into cusp form, followed by this
swap, is a polynomial target automorphism. Thus (u,v) is a Keller pair on
the unchanged original source X=A2_(a,b), with the same field degree 11
and same full finite normalizer Y. The Jacobian may change by a nonzero
constant, which is allowed.

The normalization t -> (t^3,t^2) of D gives

    deg(y|D^nu)=2.

The other projection has degree r by its definition. For r=3 both are
finite and nonconstant: the polynomial normalization is finite over the
coordinate line, and so is its intermediate image curve. They exhaust
the complete nonproper support by reviewed R1. In particular there are
no hidden vertical components or unramified missing primes to omit.

Every ramification prime lies outside X because F is etale there.
Therefore the two listed primes are also the complete ramification list
of pi:Y->A2. In the notation of the reviewed every-coordinate theorem,

    R_y = sum_i (e_i-1) f_i deg(y|C_i^nu)
        = (3-1)*2*2 + (2-1)*1*r
        = 8+r.                                             (1)

The degrees in this formula are degrees over y, not total degrees, normal
indices, or the generic local degree ef. Both missing primes are counted.
Fixed sheets have zero ramification contribution; they are retained in
the full degree mu=11, not removed from the curve cover.

At r=3, (1) gives R_y=11=mu. The reviewed theorem
C_20260922_TWO_POLAR_SOURCE_EXCLUSION, with both its source-interface and
conic-suffix reviews, says that a noninvertible original plane Keller pair
has R_U>=mu+1 in **every** polynomial target-coordinate direction U.
Our map is noninvertible since its field degree is eleven. The direction
U=y satisfies the theorem's exact scope. Hence 11>=12, a contradiction.
This proves the theorem.

## 2. The full eleven-sheet curve calculation

Here is an independent reconstruction of the geometric entrance to the
same reviewed consumer; it also records what the local orbit control
misses. It is not needed in addition to the direct application above.

Take a generic small regular value y=c. The pullback B_c in Y is a smooth
connected affine curve finite of degree eleven over the x-line. Genericity
avoids singularities of Y, singular or mutual points of D and D', and
critical values of their normalization projections. Smoothness follows
from transverse base change of the local tame maps at the remaining
branch points. For connectedness one may use reviewed VOB Lemma 1: the
five meridians of the generic vertical fibre generate the whole complement
group, whose actual degree-eleven monodromy is transitive. Filling the
finite branch points preserves connectedness.

The two D punctures have permutations of type 3^2 1^5. The three D'
punctures have one transposition and nine fixed sheets each. These are
based images of one geometric fibre basis, as in VOB Lemmas 1 and 2;
no independently conjugated generator has been substituted. The finite
ramification of the curve is consequently

    2*[2*(3-1)] + 3*(2-1) = 11.

Let Bbar_c be its smooth projective completion, with genus g, and let k
be the number of points over x=infinity. Their ramification contribution
is 11-k, since the sum of their positive local degrees is eleven.
Riemann--Hurwitz now gives

    2g-2 = -22 + 11 + (11-k),       2g+k=2.

Since k>=1, g is a nonnegative integer, and k is a positive integer, the
only possibility is g=0,k=2. The affine generic fibre of u on the original
X is an open subset of this SAME Bbar_c, so its compactification has genus
zero and its actual mate v has exactly these two poles.

There are also seven finite-v omitted points: each of the two D points
has two E points, and each of the three D' points has one E' point. Thus
one removes four plus three missing points as well as the two polar points
from P1. The original generic source fibre is P1 minus nine points, with
Euler characteristic -7. This also follows from the source fibre count
11-(2*6+3*2)=-7. It is not P1 minus two points. All five fixed sheets of a
D-meridian, and all nine fixed sheets of a D'-meridian, have been counted.

The argument does not need the bare cusp braid relation in the whole
complement, so it remains valid when D' passes through the cusp.

## 3. Why this is a genuinely global source contradiction

The two-polar theorem does not assert that rationality alone gives
inversion. Its reviewed actual-source construction is as follows.
Normalize A1_u times P1_v in the original source function field. Complete
support finiteness over u produces two exhaustive disjoint smooth polar
sections. Every special-fibre component meets the original plane and a
polar section, so the fibres are reduced connected conics, smooth or two
lines. The section divisor produces the global finite-normalizer equation

    Y = Spec C[u,xi,eta]/(xi eta-h(u)),       h!=0.

On its smooth locus the canonical form du wedge dxi/xi is nowhere zero.
Its restriction to the WHOLE original plane is a constant multiple of
da wedge db, because a nowhere-zero polynomial function on A2 is a
constant. The actual polynomial mate v is in this normalizer ring. Its
Keller equation would make it a slice of the Euler derivation

    D(u)=0,       D(xi)=xi,       D(eta)=-eta.

But the image of D has zero Laurent constant coefficient, and cannot
contain a nonzero constant. These source and conic steps are the precise
unchanged statements covered by the two cited independent reviews.

The local r=3 control has two 3^2 cusp permutations on eight sheets and
three transpositions connecting the other sheets; it remains a valid
transitive abstract action. This theorem does not refute that action.
It proves that any full actual-source realization of it in the present
carrier would enter the forbidden two-polar class. No full complement
presentation needs to be guessed or computed before using that global
obstruction.

The closest geometric control is the reviewed punctured Laurent surface
with xi eta=1 and v=xi+eta. There the volume factor xi-eta is a nonconstant
unit after deleting its zero set. It cannot be a unit on the whole
original A2. The full-plane unit step is exactly what is missing from
this nonplane control. A local cap lattice or S3 collar filling alone
also does not supply it; no such lattice is substituted for the source.

The decisive dimension-two step is the proper curve family with two
marked points, its conic equation, and the surface volume form. Fibres
of a three-dimensional Keller map are surfaces; the genus and two-point
component bound do not apply. This theorem does not exclude the
three-dimensional control or settle unrestricted JC2.

## 4. Evidence, scope, and provenance

The proof is an exact actual-source adapter to an existing reviewed
universal directional theorem. No bounded search, CAS experiment,
complement presentation, or new literature theorem is load-bearing.
The arithmetic is displayed in full; no verifier matching the patch is
being called a mathematical test. A fresh review should reconstruct the
normalization/projection degrees, the complete ramification list, and
applicability of both scopes of the two-polar theorem.

Source proofs and reviews read and frozen:

- research/coord-20260922/bb6-r4-f2-smallest/proof.md, corrected R1/R2 only;
  research/coord-20260922/bl1-review-bb6-r4f2-r1r2/review.md.
- research/autonomous-20260923/r4-vertical-orbit-bound-low/proof.md and
  review-luna/review.md, especially actual finite-map carrier and Lemmas 1/2.
- research/autonomous-20260923/r4-r3-local-orbit-low/proof.md, exact control.
- research/autonomous-20260922/universal-two-map-geometry-max/
  01-directional-ramification-bound.md and review-astra/review.md.
- research/autonomous-20260922/two-polar-source-sections/proof.md,
  review-astra/review.md, continuation-max.md,
  review-source-astra/review.md, review-conic-astra/review.md.

The Orevkov smooth-branch adapter and smooth-cap/peripheral packets were
read for compatibility, but are unnecessary dependencies: no branch
smoothness or cap-twist assumption is added. The classical rational-fibre
literature audit was checked to avoid the invalid rationality-only shortcut.
The stronger one-rational-component preprint arXiv:0801.4138 is withdrawn
according to its primary arXiv record (checked 23 September 2026), and is
not used. No literature novelty is claimed.

Only this worker packet is written. Authoritative files, Git index,
commits, and remote branches are unchanged. R4 mu=11 r>=4, mu>=12, and
unrestricted JC2 remain open after this proposed closure.
