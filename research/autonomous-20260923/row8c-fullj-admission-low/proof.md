# Root-prime coordinate contact and extraction budgets

23 September 2026. AUTHOR-PROOF; independent review required.
Owner: row8c_fullj_admission. No universal admission or exclusion is claimed.

## Exact source implication

Use the original plane Keller pair and finite normalizer of the reviewed
root-to-missing-prime theorem, with t=xy, B=x^(m+1)y^m, m>=1.
Let Z be ANY actual missing prime centered at p=(t=0,B=d), d nonzero,
on the smooth toric predecessor. Let e be its ramification index over
its finite target curve, and put a=v_Z(t), b=v_Z(B-d). Both are positive
integers. Let L be the number of point blowups in the minimal successive
center sequence extracting this valuation above p (including p).
Then

    v_Z(x)=-ma,   v_Z(y)=(m+1)a,
    e >= a+b,    e >= L+1.                         (1)

In particular gcd(-v_Z(x),v_Z(y))=a<=e-1 and L<=e-1.
If e=2, Z is exactly the first ordinary blowup at p, with a=b=1.
Consequently both complete output expansions satisfy

    ord_d(a_k)>=max(0,-k), ord_d(b_k)>=max(0,-k)     (2)

for P=sum t^k a_k(B), Q=sum t^k b_k(B), and their first-blowup
restrictions cannot both be constant. Thus an actual index-two root
prime intrinsically supplies the geometric FIRST premise; a claim of
index two cannot be separated from these all-layer conditions.

The carrier is C[x,y], not its local torus. The extra source information
is the FULL constant Jacobian, used to identify the actual finite-map
index with the discrepancy of the original volume form. The consumer
is prime placement and finite-index boundary extraction. Its first
checkpoint is an independently supplied index or coordinate-contact
bound on the SAME prime. This theorem supplies no such upper bound.

## Proof

The original identity dx wedge dy=-dt wedge dB/B makes the source form
a unit at p. At a generic smooth point of the divisor Z on a resolution,
choose uniformizer z and tangential coordinate w. Write t=z^a A and
B-d=z^b C with A,C units. Differentiation gives

 dt wedge d(B-d)=z^(a+b-1)[a A dz wedge dC
                         -b C dz wedge dA+z dA wedge dC].

All coefficients in brackets are regular at the generic point.
Therefore the order k of the source two-form is at least a+b-1.
At the generic finite target image, separability of the residue map
and the normal ramification index give k=e-1, because the target
volume form is a unit and the full Keller scalar is constant nonzero.
This proves the first inequality. The coordinate formulas follow
from x=B/t^m and y=t^(m+1)/B with B a unit at this center.

For the extraction bound, blow up successive centers of the valuation
until it is a divisor. The first exceptional has form order one.
Each later center lies on the immediately preceding exceptional.
A free blowup raises its order by one. At a crossing with an earlier
exceptional of order k' >=1, the new order is k+k'+1, again at least
k+1. A crossing with the strict transform of t=0 or B-d=0 is harmless:
those curves have form order zero, so the same lower bound holds.
There are no negative-order form divisors in this neighborhood.
Induction gives k>=L, hence e>=L+1. If e=2, L=1 and Z is the ordinary
first exceptional, proving the asserted uniqueness independently of
any selected global resolution's extra blowups.

On that first exceptional put B=d+tz. Each Laurent coefficient is
regular near d. Its Taylor expansion shows that a term t^k a_k(B)
can create a negative power t^j only when the Taylor order i has
k+i=j<0. For fixed j, distinct k give distinct powers z^i, so they
cannot cancel. Nonnegative valuation is therefore exactly (2),
separately for each output. Z has a curve image by its definition as
an actual missing prime over a target curve; hence its two output
restrictions are not simultaneously constant. No leading-layer
multiplicity hypothesis has replaced (2).

## Sharp local control: full local volume does not force FIRST

For every n>=1 take smooth local coordinates (t,u) at the origin and
rational functions

    P=u/t^n, Q=t^(n+1)/(n+1).

Their exact differential is dP wedge dQ=-dt wedge du, a unit. The
origin is a genuine projective base point: [u:t^(2n+1)/(n+1):t^n]
has no common factor and vanishes there. After n blowups at successive
centers u=t^j z_j, its last exceptional has

    u=t^n z, P=z, Q=t^(n+1)/(n+1).

It maps to the affine line Q=0 with residue degree one and index n+1.
There is no earlier affine dicritical: at stage j<n, P=t^(j-n)z_j
has a pole at its generic exceptional point. The field extension
C(t,u)/C(P,Q) has degree n+1, and the normalization over the affine
target is C[P,t], Q=t^(n+1)/(n+1); its unique prime over Q=0 is t=0.
Thus this is the unique finite-image valuation centered at the origin.
It has (a,b,L,e)=(1,n,n,n+1), equality in both inequalities in (1).

This retires precisely: genuine base point plus unit pulled-back
volume form implies an index-two affine dicritical. It also retires
any uniform upper bound on index or extraction length derived from
those local premises. These functions are NOT polynomials on the
original source A2: the pole t^-n is essential. They do not refute a
full ORIGINAL-POLYNOMIAL-Jacobian producer of FIRST or admission.
The original-plane root controls with nonconstant Jacobian cannot
invalidate (1), since their form order is not tied to e-1.

## Relation to the live frontier

The earlier placement certificate already proved (2) as a criterion
and already left FIRST and PLACE open. We do not claim those as new.
The additions are the same-prime coordinate-contact/extraction budgets,
the converse e=2 implies FIRST, and the arbitrary-index local unit-form
control. These are elementary refinements, not a new row8c exclusion.
The GI8--GI10 repairs remain finite necessary tests, and the nodal
conductor aggregate remains redundant. Neither is promoted or reopened.
A fixed cap index bounds extraction length here but does not identify
its attachment in the actual JSJ decomposition or bound the count of
other primes. Q54 still admits index 36; it is not contradicted.

The decisive two-dimensional step is the equality between divisorial
ramification and the order of a pulled-back TWO-form at a curve image,
combined with successive point extraction on a smooth surface. This
statement does not assert an inversion principle in any dimension and
cannot invert the three-dimensional control.

Remaining producer: original polynomiality plus full J must bound or
locate an actual root prime, or force a pole-one coordinate. No such
producer is obtained here. Status remains AUTHOR-PROOF, not reviewed.
