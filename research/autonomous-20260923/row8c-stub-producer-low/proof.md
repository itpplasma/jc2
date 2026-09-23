# A retained-line coordinate-pole obstruction to short-stub production

23 September 2026. AUTHOR-PROOF, awaiting fresh independent review.
Owner: row8c_stub_producer_low. Base: 53cf1978c801f8b4d43b9276d4b0f0bab1cd9a12.

## Exact claim and scope

There is a smooth boundary-blowup completion S of the ORIGINAL plane
X=Spec C[x,y], with full SNC boundary D and a (-1) leaf M, such that:

* Y=S minus (D minus M) is smooth, Y minus X=M° is A1;
* ord_M(dx wedge dy)=2;
* there is G in O(Y) with G|M° a coordinate, so P=G²,Q=G³ have
  retained degrees (2,3), and have pole orders (2,3) on M's neighbour E;
* every polynomial coordinate H of X having a pole at M has pole order
  divisible by three. In fact the coordinate valuation set is exactly
  {0,5} union {-3d:d>=1}.

Consequently no smooth completion of the same X retaining the SAME
normalized divisorial valuation M can have the full short stub
M(-1) leaf--E1(-1) full valence two--E2. This excludes existence after
arbitrary boundary modifications preserving M, not merely literal presence
in one unnecessarily blown-up resolution.

This retires only the implication from the displayed source-geometric,
volume and two-output degree/pole hypotheses to stub production.
It does NOT retire actual row-8c admission: no finite Keller normalizer,
constant nonzero Jacobian, cable covering, marked lifted fibre, (N)/(1,9)
continuant, or target corner correction u^7 w^3 is supplied. In particular
P³=Q². It is not a countermodel to any theorem assuming the full row-8c
cable contract. The (b1) TD theorem itself already assumes the full twig
in its setting and thus supplies no independent upstream producer.

Consumer: C_20260923_ROW8C_SHORT_STUB_COORDINATE_E1_BOUND. Its pencil
f has v_M(f)=-1 as well as v_E1(f)=-1 because its infinity fibre is the
reduced divisor M+E1. The coordinate-pole obstruction prevents this input.
First cheap falsifier: test the intrinsic coordinate poles of a retained
line with volume order two, before attempting relative graph contractions.
No three-dimensional argument is used.

## 1. Actual blowup construction

At [1:0:0] of P2 use t=1/x,z=y/x. The line at infinity is t=0;
z=0 is the closure of the affine line y=0. Successively extract the
primitive rays in (v(t),v(z)):

    A=(1,1), B=(1,2), C=(1,3), D0=(2,5), E=(3,8).

These are ordinary point blowups: first t=z=0, then A meets the strict
transform of z=0, then B meets that transform, then B meets C, then
C meets D0. Every centre is on the boundary; no affine point is changed.
The first three are blowups involving the nonboundary curve z=0, which
is retained as a curve, NOT included in the reduced boundary D.

Near the generic point of E, a unimodular monomial chart is

    t=a³ b, z=a⁸ b³, x=a^-3 b^-1, y=a⁵ b².

The exponent determinant is 9-8=1. Here b ranges over C*, and E={a=0}.
In particular x^5 y^3=b. Blow up the free point a=0,b=1, with chart
b=1+a c. Denote its exceptional curve by M. It is a (-1) leaf, meeting
only the strict transform of E; its complement of that point has
coordinate c and is the entire M°=A1. E was the latest exceptional curve,
so its weight changes from -1 to -2; it now has neighbours C,D0,M.
Thus it has full boundary valence three, not two.

The resulting full boundary is a tree with weights

    L(0)--A(-2)--B(-3)--D0(-2)--E(-2)--C(-3),
                                      |
                                     M(-1).

Its construction already proves X=S minus D is the original A2. The
boundary intersection matrix has determinant +1 and signature (1,6),
also checked independently below. Its boundary at infinity is the usual
S3 because all modifications took place over the original line at infinity.

## 2. Differential and regular outputs

Direct differentiation in the (a,b) chart gives

    dx wedge dy = -a da wedge db.

Hence kappa_E=1. In the blowup chart b=1+a c this becomes

    dx wedge dy = -a² da wedge dc,

so kappa_M=2. Both normalized valuations have v(x)=-3,v(y)=5,
while v_E(b-1)=0 and v_M(b-1)=1. In particular they are different
valuations despite agreeing on x and y.

Define the polynomial

    G=x²y(x^5 y^3-1).

Since x²y=a^-1, G=a^-1(b-1)=c exactly in the M chart. Thus G is
regular on X and all of M°; equivalently it has no codimension-one pole
in the smooth Y and hence is regular on Y. Its E order is -1, and
G|M°=c. The outputs G²,G³ therefore have the stated degrees and poles.
Their Jacobian is identically zero, so there is no claimed ramification
index e=3 of a finite target map. Volume order two alone is not such a map.

As an additional distinction, ALL polynomial valuations at M fill Z:
v(x)=-3,v(y)=5, and each integer is -3i+5j for nonnegative i,j
(add (5,3) to any integral solution). In particular x²y has pole one,
but is not a polynomial coordinate. A polynomial-pole-semigroup test
would miss the obstruction completely.

## 3. Coordinate-pole divisibility lemma

Let v be any valuation of C(x,y), trivial on C, with v(x)=-m<0
and v(y)>=0. Every polynomial coordinate H either is bounded, in which
case H=lambda y+mu, lambda nonzero, or has a pole whose order is a
positive multiple of m.

Proof. Use Jung generation over C in exactly the already reviewed scope
of research/autonomous-20260922/submersion-all-words-max/proof.md,
section 'A coordinate bounded along an escaping branch', and its
review-astra/review.md. We reproduce the word argument, adding its
numerical consequence rather than applying it to a possibly noninvertible
Keller pair. Put

    Etri={(x,y)->(a x+R(y),b y+c):ab!=0}, tau(x,y)=(y,x).

Any polynomial automorphism completing H admits a word

    e_l tau e_(l-1) tau ... tau e_0.

Take one with the fewest swaps. Every interior R_i has degree >=2,
since otherwise tau e_i tau is affine and elementary matrix elimination
writes it as an Etri element or Etri tau Etri, reducing the swaps.
After e_0 the first coordinate has pole m, and the second is an affine
function of y, hence bounded. For l=0 the assertion holds. For l=1,
after the swap the final first coordinate is bounded if R_l is constant
(and is affine in y), and otherwise has pole (deg R_l)m; the other
coordinate has pole m.

For l>=2, the first interior nonlinear factor gives pole orders
(d_1 m,m), d_1>=2. Inductively, a pair of pole orders r>s>0,
both multiples of m, becomes (d r,r) after a swap and an interior
factor of degree d>=2. There is no cancellation because dr>s.
After the last swap the final factor either leaves orders (s,r),
if its polynomial is constant, or gives (d r,r), d>=1; again dr>s.
Thus every final pole is a multiple of m, and no bounded coordinate
appears in this case. This proves the lemma for both output coordinates
of every automorphism.

For our v_M, m=3 and v(y)=5. Bounded coordinates lambda y+mu have
order 5 if mu=0 and 0 otherwise. The pole -3d is attained by the
coordinate y+x^d for each d>=1. Hence the claimed exact set follows.
The argument uses polynomial AUTOMORPHISMS only to classify coordinates;
it does not assume that a Keller pair is an automorphism.

## 4. Intrinsic nonproduction and the surviving gap

Suppose a boundary modification preserving X and the valuation v_M
produced the full short stub with this M. The reviewed short-stub theorem
then gives a polynomial coordinate f whose infinity fibre is M+E1,
so v_M(f)=-1. Section 3 forbids this. The obstruction is independent of
how many other boundary components are contracted or created and does
not depend on target descent.

Information absent relative to the genuine row-8c carrier is decisive:
the control has no finite map or compatible nonzero-Jacobian correction,
and its neighbour has weight -2 and three branches. Thus a real producer
must use cable/valuation information beyond retained degrees (2,3),
adjacent poles (2,3), kappa_M=2, and the original-A2 source interface.
No evidence here says whether that extra information forces coordinate
pole one. The previously reviewed short-stub coordinate and E1 estimate
remain intact as a conditional suffix.

This is a dimension-two obstruction using boundary curve blowups and
Jung generation, not an inversion argument. It gives no claim for the
three-variable normalization control in docs/control-normalization.md.
