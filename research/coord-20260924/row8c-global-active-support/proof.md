# A global positive-xy missing-prime capacity identity

2026-09-24. AUTHOR-PROOF; independent review required.
Owner: row8c_actual_adapter. No global exhaustion or row-8c exclusion.

## 1. Exact theorem on the original polynomial plane

Let (P,Q) be an actual polynomial Keller pair on X=A2_(x,y), and Y the
normalization of the target in C(x,y), containing this same X as its
actual open subset. Put t=xy and B=x^3y^2, so

    dx wedge dy = -dt wedge dB/B.

For the finite monomial support of P define

    n_plus = max({0} union {i-j : [x^i y^j]P != 0}),
    n_minus = min({0} union {i-j : [x^i y^j]P != 0}),
    W(P) = n_plus-n_minus,
    A(P) = deg P(x,0) + deg P(0,y),
    C(P) = W(P)-A(P).

The degree of a constant restriction, including zero, is defined as zero.
For every actual missing prime Z of Y let

    a_Z = v_Z(xy),
    delta_P(Z) = f_Z n_P(image Z),

where n_P=0 when P is constant on the image. All divisorial valuations
are normalized. Then the following identity retains ALL missing primes,
including index-one omissions:

    C(P) = sum_(Z missing, a_Z>0) a_Z delta_P(Z).            (CAP)

In particular C(P)>=0. The sum is finite. Primes with constant P contribute
zero; no assertion that they are absent is made. No bound on Q-degree or
on original support is assumed.

This is a global capacity statement for one sign of one rational function,
not a census of every missing prime. It includes every original boundary
centre at which xy tends to zero, not just the D0 centre B=1.

## 2. Degree of xy on a generic P fibre

Substitute y=c/x, with generic c!=0. The equation P(x,c/x)=lambda is a
Laurent polynomial in x over C(c,lambda); its exponent range is exactly
[n_minus,n_plus]. For a fixed exponent n, its coefficient is
sum_(i-j=n) p_ij c^j, with different j, hence not identically zero.
The independent scalar lambda supplies exponent zero if needed. After
multiplying by x^(-n_minus), the resulting polynomial has degree W(P)
and nonzero constant coefficient. Its roots in C* count W(P), with
multiplicity. Thus the sum of degrees of t on the normalized projective
components of a generic fibre P=lambda is W(P).

There is no component on which t is identically constant for generic
lambda. Indeed such a component would be xy=c (c!=0), or an axis if c=0.
Constancy on xy=c forces all nonzero Laurent coefficients above to vanish
at c; there are only finitely many such c unless P belongs to C[xy].
The latter is impossible for a Keller first coordinate: dP vanishes at
(0,0). Axis-constant values also form a finite exceptional set. We choose
lambda outside all these values. W(P)>0 follows as well.

This degree calculation does not require connectedness of the generic
P fibre. All counts may be summed over its smooth projective components.
Generic smoothness here also follows directly from the Keller condition.

## 3. Every boundary zero of xy is an actual finite-target prime

Choose a smooth projective completion S obtained by boundary blowups of
the original P2, resolving the rational functions P,Q,t simultaneously and
making the boundary a normal-crossing divisor. X itself is unchanged.
Choose lambda generically so its completed P fibre meets horizontal
boundary components only at general smooth points, transversely, and avoids
boundary crossings and all P-constant boundary components.

Let C be a boundary component horizontal for P with a=v_C(t)>0. At its
generic point choose a transverse parameter z and a tangential coordinate.
Write t=z^a U and B=z^b V with U,V units and b any integer. The identity
above gives

    ord_C(dx wedge dy) >= a-1 >= 0.                       (1)

Explicitly, expanding dt wedge dB/B gives a term of order a-1,
possibly zero, and terms of higher order. Cancellation increases the
order; it cannot invalidate the lower bound. This is a valuation statement
about the actual rational functions and survives every further blowup.

If Q had a pole of order q>0 at C, write Q=z^(-q)H and
P=p_0(w)+O(z) with p_0 nonconstant. In dP wedge dQ the leading
order is exactly -q-1, with nonzero coefficient proportional to
q H(0,w) p_0'(w). Characteristic zero ensures the derivative is nonzero.
The Keller identity contradicts (1). Therefore Q is finite along C.

Both P and Q are finite there and P is nonconstant. Resolve both maps and
use their Stein factorization: the affine-target part of the finite normal
middle surface is exactly Y. The curve C is not contracted in its
birational map to Y because its target image is a curve. Normality gives
an isomorphism at the generic point of its image prime Z, preserving
valuation and residue field.

This Z is missing, rather than retained. The chosen S dominates the
ORIGINAL P2 by blowups outside X, so the centre of v_C on that P2 lies
at infinity. If its generic image in Y belonged to X, both original
functions x,y would be regular in its valuation ring; its centre on P2
would then be in the affine chart X. This contradicts the centre just
specified. Thus C supplies an actual missing prime of the same Y.
Conversely every missing Z with a_Z>0 and delta_P(Z)>0 has a strict
transform among these horizontal boundary components on a sufficiently
high common resolution. It cannot occur inside X. This proves the exact
dictionary, with neither retained primes nor Q-polar punctures added.

## 4. Zero divisor accounting

On the smooth completed generic P fibre, each such C meets the fibre in
exactly delta_P(Z) points: this is the degree of P on the projective
normalization of the same prime. The residue factor f_Z is included.
At each point transversality gives zero order a_Z for t. Hence its total
boundary-zero contribution is a_Z delta_P(Z).

The affine zeros are precisely x=0 or y=0. Choose lambda different from
P(0,0), from constant axis restrictions, and from the finitely many
critical values of each nonconstant restricted polynomial. The roots of
P(0,y)=lambda and P(x,0)=lambda are then disjoint and simple. They number
exactly deg P(0,y) and deg P(x,0). Equivalently these are the intersection
multiplicities with the two axes; choosing generic lambda makes every
such multiplicity one. Thus their total is A(P).

There are no other zeros: the generic fibre avoids crossings and constant
boundary components, and every remaining boundary zero was treated in
Section 3. The degree of the zero divisor of t is its mapping degree
W(P). Subtracting the affine contribution proves (CAP).

## 5. Application to the actual split first-free source

Retain the reviewed split face and complete same-coordinate active
projection hypothesis n_P(W)>=2. Its two first exceptional primes M0,M1
have a_Mi=1, f_Mi=1 and n_P(image Mi)=2. Therefore

    C(P) = 4 + sum_(Z!=M0,M1, a_Z>0) a_Z f_Z n_P(image Z).
                                                               (2)

In particular C(P)>=4. Every further ramified missing prime with a_Z>0
contributes at least two. This uses the complete active projection bound:
its image is active, and its a_Z and f_Z are positive integers. Unramified
omissions remain in the sum and can consume additional capacity.
Consequently the number of further positive-t ramified missing primes is
at most floor((C(P)-4)/2).

If C(P)<=5, every further ACTIVE IMAGE component has all its ramified
missing primes at a_Z<=0. Indeed a further active component has at least
one ramified missing prime in the actual finite normalizer; it differs
from both split images and its positive-a contribution would be >=2.
When the split images are distinct, the reviewed third-active-component
application thus forces at least one ramified missing prime with a_Z<=0.
This is a placement constraint, not an impossibility theorem.

If the additional exact D0-leading data are retained,

    P=t^-6 B^6(B-1)^4 + higher t layers,
    Q=t^-9 const*B^9(B-1)^6 + higher t layers,

then any missing prime with a_Z>0 and v_Z(B)=0 has residue B=1:
otherwise its leading P term has uniquely negative valuation -6a_Z.
The reviewed D0 vector (4,6) exhausts that centre by M0,M1. Hence EVERY
additional positive-t missing prime must have v_Z(B)!=0. This last
conclusion needs those entire D0 pole/leading data, not merely the E face.
Other boundary sectors are not eliminated.

## 6. Falsifiers, controls, and limits

The first decisive falsifier was a boundary zero of xy with P nonconstant
and Q polar; the exact volume inequality rules it out. A second was an
unaccounted retained boundary prime; its original-P2 centre rules it out.
Axis crossings, repeated roots and P-constant components are handled by
one generic fibre, not dropped after counting.

The closest reviewed multichart control has

    S=x(1-B)+(x^2 y)^3(B-1)^2,
    P_N=S^2-y+y^N, N>=2.

Its x-y exponent maximum is 10, minimum -N, and its two axis degrees are
2 and N. Thus C(P_N)=8 for every N. The control has no Keller mate
(its critical point is reviewed), so it does not realize (CAP) as actual
Keller prime data. It nevertheless shows that the local support constraints
and fixed D0/E/M data do not force capacity four, or even at most five.
This is why (2) cannot presently eliminate additional active components.

No finite-jet inference is used. No compatible ORIGINAL Keller source is
constructed. No assertion is made that a_Z<=0 primes are impossible, or
that arbitrary active components are supplied by positive-t primes.
A next useful original-source checkpoint is a bound C(P)<=5 together with
an independent exclusion of ramified missing primes having v_Z(xy)<=0;
either follows from the currently reviewed three-chart support data.

## Sources and provenance

- Exact original polynomial chart, support and closest control:
  research/autonomous-20260923/row8c-multichart-support-low/{proof.md,
  review-luna/review.md}.
- Same-normalizer dicritical dictionary and two-form pole test:
  research/autonomous-20260923/row8c-index-placement-max/{proof.md,
  application.md,review-astra/review.md}.
- Distinct-image consumer:
  research/coord-20260924/row8c-actual-adapter/proof.md and its review.

The argument is specific to generic plane-curve fibres and the original
coordinate-axis divisor. It makes no dimension-free inversion claim.
No new literature is imported. The optional exact calibration below is
scoped computation, not a substitute for the theorem proof. Exact base,
candidate patch digest and dependency hashes are in freeze.json.

## Exact finite-representative calibration

The literal split leading face alone does not specify a whole polynomial P.
For the finite GI10-repaired representative displayed in
research/autonomous-20260923/campaign_row8c_alllayer/proof.md, including its
-y term, exact expansion in ORIGINAL x,y gives

    n_plus=10, n_minus=-1, W=11,
    deg P(x,0)=2, deg P(0,y)=1, C(P)=8.

The lower axis terms are P(x,0)=x^2-L_0 x and P(0,y)=-y.
Thus the split primes use four of eight units and leave capacity four:
at the level of this necessary ledger, up to two further positive-t
ramified primes with P-degree two are permitted. This finite representative
is not established to possess a Keller mate. For an actual completion,
all additional original-polynomial layers must be included before using C.
There is no justified extrapolation from this finite value to that completion.

check.py expands that exact rational-coefficient polynomial and the nearest
support controls in original coordinates. As an independent behavioural
calibration it uses the automorphism coordinate P=y+(x+y^2)^3: on P=1,
y=1-u^3, x=u-(1-u^3)^2, so t has nine simple affine zeros and no boundary
zeros. This verifies W=9=3+6 and catches an omitted axis contribution.
The checked support-control examples N=2,20,41 have C=8; the uniform
formula follows from Section 6. The script ran under timeout 120, exit 0;
results are in check-results.json. These checks do not verify a hypothetical
Keller source, discover a missing prime, or prove the universal dictionary.
