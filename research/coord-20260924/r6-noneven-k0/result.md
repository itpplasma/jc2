# K=0 boundary of the non-even special (4,6) family

24 September 2026. AUTHOR-PROOF / EXACT-COMPUTATION-SCOPED; independent
review requested. This is the theorem and proof packet for Luna review.

## Claim and carrier

Set

    p_h=t^4-(4h/3)t^3-2t^2+4ht,
    q_hv=t^6-2ht^5+(-3+2h^2/3)t^4
          +(v+10h/3)t^3+(3-4h^2/3)t^2-3vt,
    K=-4h^3-126h+27v.

On the divisor K=0, put v=(4h^3+126h)/27 and C_h=image(p_h,q_hv).
Retain the nondegenerate conditions from the reviewed two-parameter
non-even-family theorem, except for K!=0:

1. h is outside {0,+/-1,+/-3} and B A_- A_+ !=0;
2. no finite multibranch point projects to one of the three critical values
   of p_h;
3. every finite multibranch point has exactly two smooth analytic branches.

For every such h, pi_1(C^2 minus C_h)=Z, with its positive meridian as
generator. Consequently C_h cannot be the complete irreducible nonproper
divisor of a noninvertible original plane Keller map, by the reviewed
original-plane abelian-image transfer consumer. This is conditional on
actual source realization; the curve calculation neither asserts nor
constructs such a source.

The carrier is the one-dimensional K=0 boundary inside the explicit
non-even special-cancellation family in
`research/coord-20260924/r6-next-i2-carrier/proof.md`. The result is not a
class theorem for all R6 curves or JC2.

## Exact parameter strata and admissibility

After substituting K=0,

    B=(8h/3)(9-h^2),
    A_-=(4/3)(h+3)^2(7h+3),
    A_+=(4/3)(h-3)^2(7h-3).

Thus B!=0 follows from h not in {0,+/-3}; A_-A_+!=0 additionally removes
h=+/-3/7. The three critical values remain distinct under the retained
h condition. The K=0 residual has t^9 coefficient zero and

    [t^8](q^2-p^3)=-(4h^4-108h^2-81)/27,
    [t^7](q^2-p^3)=(8h/81)(2h^4-72h^2-243).

Consequently its degree is eight except when

    h^2=(27+9*sqrt(10))/2 or h^2=(27-9*sqrt(10))/2.

Each equation gives two h values, all four admissible. Exact gcd checks show
the degree-drop polynomial in u=h^2 is coprime to
`u`, `u-1`, `u-9`, `49u-9`, `4u-9`, `49u-729`, `13u+27`, and `43u-3`;
these are exactly the squared h-loci excluded below. It is also coprime to
the t^7 coefficient polynomial in u. Hence the residual has degree exactly
seven at all four points and never drops below seven on the retained locus.
These four points are handled by the same affine-complement proof as the
degree-eight stratum; the degree change only concerns the projective end
expression q^2-p^3.

Here is the complete critical-collision audit. Write

    L_-=8h+3x+3, L_+=-8h+3x+3, L_f=h^4-6h^2+3x,
    H|K=0=(-256/27)h^2(h-3)^4(h+3)^4 C(h,x),

where C has x-degree three and leading coefficient 59049. Exact resultants
are

    Res_x(C,L_-)=576(2h-3)(7h+3)h^2(7h+27)^2(h-3)^3,
    Res_x(C,L_+)=-576(2h+3)(7h-3)h^2(7h-27)^2(h+3)^3,
    Res_x(C,L_f)=9(h-3)^3(h+3)^3(13h^2+27)(43h^2-3)^2.

The discriminant in x of the full reduced-root polynomial
`N=L_- L_+ L_f H|K=0` is exactly

    const * (2h-3)^2(2h+3)^2(7h-3)^2(7h+3)^2
      (h-1)^6(h+1)^6(7h-27)^7(7h+27)^7 h^34
      (h-3)^61(h+3)^61(13h^2+27)^2(43h^2-3)^4,

with nonzero constant `-21267647932558653966460912964485513216/3`.
Every zero is excluded by the retained conditions:

| Parameter locus | Exact reason excluded |
|---|---|
| h=0,+/-1,+/-3 | retained distinct-critical-value / B condition |
| h=+/-3/7 | A_-A_+=0 |
| h=+/-3/2 or +/-27/7 | C meets a cusp critical-value line L_- or L_+ |
| 13h^2+27=0 or 43h^2-3=0 | C meets the fold critical-value line L_f |

Thus the admissible parameter set is exactly the complex h-line minus this
finite set, and is path-connected. On it, the six roots of N are distinct.
The exact discriminant identity

    disc_y F_h = -(256/3^37) L_-^3 L_+^3 L_f (H|K=0)^2,
    F_h=Res_t(p_h(t)-x,q_h(t)-y,t),

has fixed x-degree 13: two cusp roots of multiplicity 3, one fold root of
multiplicity 1, and three node roots of multiplicity 2. No contacts occur
on the admissible K=0 locus, so condition 3 is automatic there. At each C
root, the p-fibre is unramified and the discriminant order is exactly two,
which gives one ordinary node. The roots avoid all three critical lines by
the displayed resultants and condition 2. The two cusp determinants are
nonzero by A_-A_+!=0; the h critical point is a smooth fold by B!=0. These
account for every finite singularity for every admissible h.

## Exact anchor and marked complement

Use h=1/2, v=127/54. Then

    p=t^4-(2/3)t^3-2t^2+2t,
    q=t^6-t^5-(17/6)t^4+(217/54)t^3+(8/3)t^2-(127/18)t,
    q^2-p^3=(t^2/2916)(11637t^6-37566t^5-14147t^4
                  +132426t^3-74634t^2-133056t+145161).

The residual degree is eight with leading coefficient 431/108.
Exact derivatives give gcd(p',q')=(t-1)(t+1), A_-=637/6,
A_+=25/6, B=35/3. The two common critical points are ordinary A2 cusps
at x=-7/3 and x=1/3; h gives a smooth fold at x=23/48. The resultant has
(deg_x,deg_y)=(6,4), and

    disc_y(F)=const*(48x-23)*(3x-1)^3*(3x+7)^3
                   *(944784x^3+4722948x^2+12493927x-683409)^2.

Its reduced discriminant is squarefree of degree six. The cubic roots are
three distinct values away from the critical lines; at each, an unramified
fibre has one simple double point, hence an ordinary node. This lists all
finite singularities: two cusps, three nodes, and one smooth fold.

Certified Sirocco x-projection braids give the full affine van Kampen
presentation `<m | >`, so the anchor complement group is Z, not merely a
group with abelianization Z. The separate Artin/GAP reconstruction from
the saved braids also gives one generator and no relators. The independent
y-projection computation returns Z as corroboration. Logs are regenerated
by `research/coord-20260924/r6-noneven-k0/replay.sh`.

## Universal marked transport on K=0

The reviewed Lemma LC (bb5 R6(c) class statement, section 1) says: for a
connected complex parameter space, a polynomial F(s,x,y) monic of fixed
degree in y, and a y-discriminant of fixed x-degree with a fixed number of
distinct roots, the full affine Zariski--van Kampen presentation is locally
constant. Its proof transports a fixed external lasso system and fibre
meridians, not just abelianization. The independent Opus review passes this
lemma with scope.

Apply it to the connected admissible h-line above. Each F_h is monic of
y-degree four; its discriminant degree is 13 and it has six distinct roots.
The exact anchor h=1/2 lies in this locus. Therefore every admissible K=0
member has the anchor's full affine complement group Z. This separates the
exact finite braid computation at one rational anchor from the universal
marked transport argument. Since C_h is irreducible and its positive
meridians are conjugate, in the cyclic group every positive meridian equals
the generator. This is the marked source-consumer input.

## Infinity audit on every admissible stratum

The map from P1 is represented in the z=1/t chart by

    [X:Y:Z]=[z^6 p_h(1/z):z^6 q_h(1/z):z^6].

It has no base point; the unique point at infinity has the single
normalization preimage z=0. There Y(0)=1, ord_z(X/Y)=2, and
ord_z(Z/Y)=6, so the infinity branch has multiplicity two. The nonzero
resultant discriminant shows that the generic four points of a p-fibre have
distinct q-values, hence the parametrization is birational for every
admissible h. The projective curve therefore has degree six. Its arithmetic
genus is 10. The two finite A2 cusps and three finite nodes contribute
finite delta 5, so the unique infinity branch has delta 5. A unibranch
multiplicity-two plane branch with delta 5 has Puiseux pair (2,11).

This genus argument applies both to the degree-eight residual stratum and
to all four degree-seven residual points. Thus no end-level or
source-boundary exception is hidden at the residual degree-drop roots.

## Actual-source consumer and closest controls

If C_h were the complete irreducible nonproper divisor of an original plane
Keller map, its source monodromy would be a transitive action of the cyclic
complement group. The reviewed abelian-image transfer consumer in the Q4
marked-quotient proof/review supplies a fixed sheet for a positive target
meridian from an affine retained source component. That meridian generates
Z; its action is therefore trivial, and transitivity forces source degree
one, contradicting noninvertibility. This uses the original Keller source;
no cover of C_h is asserted to come from a second Keller map, and no
missing prime or cap is manufactured.

The uniform cusp ceiling for birational (4,6) curves excludes a **finite**
branch of type (2,N), odd N>=11; its actual-source composition is for I=1.
Our (2,11) branch is at infinity and C_h has two finite ordinary cusps
(I=2), so that theorem does not apply. The reviewed even-projection I=2
family is also a different carrier: it is h=0, whose K=0 point is v=0 and
is not this birational h=1/2 curve. Neither older control closes this
non-even boundary.

Exact sources, reviewed dependencies, hashes, logs, and the patch digest are
pinned in `freeze.json`. The theorem's first remaining gate is independent
review. No authoritative file or status was changed.
