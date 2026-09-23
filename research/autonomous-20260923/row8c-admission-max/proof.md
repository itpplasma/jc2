# An intrinsic adjacent-coordinate entrance to the row-8c E/M chart

23 September 2026. AUTHOR-PROOF, awaiting fresh independent Luna review.
Owner: row8c_admission_astra_max. No authoritative status or previous
proof is changed. This is a scoped source-admission theorem, not a
universal row-8c producer.

## Exact implication

Let S be a smooth projective SNC completion of the ORIGINAL source
X=Spec C[x,y], obtained by boundary point blowups of P2. Write D=S-X
for the full reduced boundary. Let M be a
smooth rational (-1)-curve which is a leaf of D, and let E be its unique
neighbour. Put omega=dx wedge dy. Assume ord_M(omega)=2.

Let F=(P,Q) be an actual polynomial Keller pair on X, and assume

    v_M(P), v_M(Q) >= 0,     v_E(P)=-2, v_E(Q)=-3.            (K)

In the intended finite-normalizer application M is the same marked
missing prime: regularity in (K) comes from its actual target map.
We do not replace the original plane by a normalizer or by a rational
chart. The assertions below also specify exactly which parts need F.

**Theorem A (intrinsic coordinate entrance).** Suppose there is a GLOBAL
polynomial coordinate f of X with v_E(f)=-1. Then there is a global
polynomial complement u, a polynomial beta of degree at most four, and
ell in C*, for which the SAME E and M have the exact charts

    x'=f, y'=f^5 u+beta(f),
    E: f=z^-1, y'=Lambda z^-2,
    M: Lambda=ell+zw,
    u=(ell f^2-beta(f))/f^5+f^-4 w.                         (EM)

Both P and Q, after the last substitution, belong to C[z,w]. For every
nonzero R in C[f,u] and integer p>=0,

    v_E(R)>=-p  ==>  deg_(f,u) R <= p+4 deg_u R.             (DT)

Thus (K) gives deg P<=2+4 deg_u P and deg Q<=3+4 deg_u Q.
No assumption on E^2, its full valence, any E2/E3/N component, or
contraction of branches at E is required. Only the regularity part of
(K), not the Jacobian equation or the two numerical poles, is needed
for (EM). The numerical poles enter the two final degree bounds.

**Theorem B (monomial adjacent divisor).** In the same original-source
setting, suppose E is monomial in some global polynomial coordinates
(x0,y0): its value on every nonzero polynomial is the minimum of its
monomial values. Then (K) and the Keller equation FORCE the coordinate
entrance in Theorem A. More precisely, after swapping these coordinates,

    v_E(x0)=-m, v_E(y0)=m+2,  m a positive odd integer.

Every m>=3 forces F to be a polynomial automorphism by injection on the
complete source line y0=0, and hence is incompatible with the regular
missing prime M in (K). Therefore m=1, and f=x0 supplies Theorem A.

In particular, the reviewed hostile adjacent valuation (-3,5) has no
Keller upgrade retaining its marked E poles (2,3) and regularity at M,
with no degree bound on either output. This is a statement about all
possible Keller outputs on that carrier, not just its displayed
dependent pair G^2,G^3.

Original carrier: C[x,y]=O(X) throughout. Information beyond the closest
control: the NONZERO constant Jacobian on a COMPLETE source coordinate
line, together with the adjacent E pole budget which the Low regularity
test had omitted. The removed geometric hypotheses in A are E^2=-1 and
full valence two. The consumer is the reviewed E1 pole-degree transfer.
The full TD/T d>=22 and NQ h_N>=19 consumers still need their additional
E2/N and proportional-degree entrances; neither is supplied here.

## 1. Canonical order at the adjacent divisor

The divisor of omega is supported on D. Adjunction on the (-1)-leaf M
therefore gives

    -2 + ord_E(omega) = K_S.M = -1,

so ord_E(omega)=1. This uses the full boundary incidence at M only.
It does not use or infer any valence statement at E.

## 2. A global pole-one coordinate gives the exact E valuation

Assume f is the coordinate in Theorem A, and choose a polynomial
complement u0. The affine forms df wedge du0 and omega differ by a
nonzero scalar. Set z=1/f. Since v_E(z)=1, z is a uniformizer at the
generic point of E. Choose a rational parameter t on E and a lift to
the local function field. In its completion write

    u0=sum_(j>=j0) c_j(t) z^j,  c_j(t) in C(t).

At a general smooth point of E, z and t are local parameters. Hence

    df wedge du0=-z^-2 (partial_t u0) dz wedge dt.

Its order is one. Thus the first nonconstant coefficient c_j(t) occurs
at j=3; the coefficients below it are constants, and c_3(t) is
transcendental over C. Subtract the finite polynomial in f supplied by
the terms j<=0, obtaining a GLOBAL complement u. Write a=c_1, b=c_2,
with missing coefficients taken as zero. The exact polynomial

    lambda=f^3 u-a f^2-b f                                   (1)

has v_E(lambda)=0 and transcendental residue. Consequently
C(f,u)=C(z,lambda), and E is the Gaussian valuation on this latter
rational field: for Laurent polynomials in z with coefficients in
C[lambda], the least z exponent survives because the residue of lambda
is transcendental. In particular, lambda generates the residue field
C(E). This last conclusion follows from the equality of rational
function fields, not an assumed degree-one map from E to a new curve.

The same elementary Laurent-expansion argument is independently
reviewed in the short-stub packet. Its proof after coordinate production
uses exactly v_E(f)=-1 and ord_E(omega)=1. We have stated the weaker
entrance explicitly; no pencil, section or side-branch contraction is
being inferred from it.

## 3. The free point creating the SAME M

Contract M on the SOURCE only. This gives a smooth surface S0, and
p=image(M) is a smooth point of E with no other boundary component
through it, because M was a boundary leaf. This local operation is
used to identify the valuation of M when we reverse the blowup. We do
not assert that the target morphism descends: it generally does not,
since the missing curve maps nonconstantly.

The affine open X is unchanged. Near p, the rational functions f,u and
lambda have no polar divisors except possibly E. Here v_E(f)=-1,
v_E(u)>=1 and v_E(lambda)=0. In particular u is regular and vanishes
along E, and lambda is regular. If a local equation e for E is chosen,
write f=e^-1 h with h regular near p. If h vanished at p, the exceptional
valuation of the blowup would satisfy v_M(f)>=0 and v_M(u)>=1.
Since C[f,u]=O(X), this would give the valuation a centre in X. Its
centre on S is M, disjoint from X, contradicting uniqueness of centres
on a separated variety. Thus h is a unit at p.

It follows that z=1/f is a regular local equation for E at p. Equation
(1) gives the EXACT rational identity

    u=a z+b z^2+z^3 lambda,
    df wedge du=-z dz wedge dlambda.                       (2)

The divisor of df wedge du has coefficient one along E and no other
component through p. Thus dz wedge dlambda is a unit at p. Therefore
(z,lambda-l), where l=lambda(p), are local parameters at p. They also
give a birational map to A2, since they generate C(f,u), so after
shrinking near p they are actual algebraic coordinates there.

Reverse the contraction by blowing up p. In the chart containing the
whole affine part M minus E,

    lambda=l+zw,
    u=a z+b z^2+l z^3+z^4 w.                              (3)

This is the same M, with all its original divisorial valuations, not
another divisor with order two. Choose a constant tau such that
ell=l+tau is nonzero, and put

    Lambda=lambda+tau,
    beta(f)=-a f^4-b f^3+tau f^2,
    y'=f^5 u+beta(f)=f^2 Lambda.

Equations (EM) follow. The beta has degree at most four and its
construction involved only a polynomial shear of the original global
complement u0. No Laurent source-coordinate change was made.

Substitution of (3) in any polynomial R(f,u) is a finite Laurent
polynomial in z,w. If v_M(R)>=0, every coefficient of a negative
z-power vanishes identically as a polynomial in w. Thus R belongs to
C[z,w] in this chart. Apply this to P and Q using (K). This proves
joint same-M regularity on all of its affine part, not merely a finite
formal jet.

## 4. The degree estimate on the original plane

For R in C[f,u], substitute

    u=f^-3 lambda+a f^-1+b f^-2.

The result has the form sum_(j=0)^r b_j(f) lambda^j, where
r=deg_u R and b_j are Laurent polynomials. Transcendence of the residue
of lambda shows that v_E(R)>=-p implies that every f exponent in every
b_j is at most p. Substitute (1) back. A term f^i lambda^j produces
only Laurent monomials whose total f,u degree is at most i+4j:
the three terms in lambda have total degrees 4,2,1. Hence all terms
have total degree at most p+4r. The final expression is the original
polynomial R, so cancellation of negative f exponents cannot create
a larger total degree. This proves (DT).

The bound is measured in the normalized global source coordinates
(f,u). It is not silently transferred to a previously chosen total
degree or to a target automorphism frame.

## 5. The Keller-specific forcing in the monomial sector

Suppose E is monomial in global coordinates (x0,y0), with weights
(alpha,beta). Because its valuation is normalized, gcd(alpha,beta)=1:
all rational functions would otherwise have value in a proper
subgroup of Z. At least one weight is negative; if both were
nonnegative, the valuation would have a centre in X, impossible for
the boundary divisor E.

For a primitive monomial valuation the affine volume-form order is

    ord_E(dx0 wedge dy0)=alpha+beta-1.                       (4)

For clarity, choose integers r,s with alpha*s-beta*r=1. The monomial
field chart x0=t^alpha c^r, y0=t^beta c^s has determinant one; direct
differentiation gives a nonzero monomial times
t^(alpha+beta-1) dt wedge dc. This proves (4), including opposite-sign
weights. Section 1 gives alpha+beta=2. Therefore, after swapping,

    (alpha,beta)=(-m,m+2),   m>=1, gcd(m,2)=1.

Assume m>=3. If P(x0,0) contained a term c x0^i with i>=1,
monomiality would give v_E(P)<=-mi<=-3, contrary to v_E(P)=-2.
Thus P(x0,0) is constant, with the zero restriction included. Restrict
the nonzero constant Jacobian to the complete line y0=0:

    -P_y0(x0,0) Q_x0(x0,0)=kappa in C*.                     (5)

Both factors are polynomials in C[x0], so both are nonzero constants.
Consequently Q(x0,0) is affine of degree one. F is injective on the
entire source line y0=0.

The already reviewed Gwozdziewicz line theorem applies in its exact
characteristic-zero plane scope and makes F a polynomial automorphism.
An automorphism cannot satisfy joint regularity at the boundary
valuation M: its polynomial inverse would express x0,y0 as polynomials
in the M-regular P,Q, again giving M a centre in X. This contradicts
its actual boundary centre. Thus m>=3 is excluded.

The remaining m=1 gives the GLOBAL coordinate f=x0 with v_E(f)=-1.
Theorem A now supplies the exact E/M chart and degree bounds. There is
no bound on deg P, deg Q, or either mate degree in this argument.

This step imports no new unverified literature theorem. The exact
primary source is Gwozdziewicz, Injectivity on One Line, arXiv
alg-geom/9305008v1 (19 May 1993), Theorem 1.1, page 1; its full two-page
text and the prior independent source/adapter review were read here.
The cached source and reviewed adapter are pinned with this packet.

## 6. The hostile model and the precise new unresolved bridge

The reviewed short-stub obstruction has adjacent monomial E with
weights (-3,5), omega order one, and M obtained by a free blowup.
Its dependent pair G^2,G^3 has E poles (2,3) and regularity at M. It
fails (5) because its Jacobian is zero. Theorem B excludes every
nonzero-constant-Jacobian replacement pair satisfying those same
marked pole bounds, not just this particular dependent choice.

The Low counterterms

    H_i=x^i (x^5 y^3-1)^(3i)

are regular at M and restrict nonconstantly to y=0. They have E pole
3i, however, because x^5 y^3-1 is a nonzero rational function on E.
Thus they refute the old regularity-only implication but do not refute
the adjacent-pole argument above. This explicitly identifies the extra
actual-source datum used by the new theorem.

The newer `row8c-twoform-boundary-low/proof.md` control is compatible
with this conclusion too. Its exact pair is formal on M, while each
global polynomial approximant has a nonconstant Jacobian. In fact its
approximants lie in C[G,H], with G=x^2 y(x^5 y^3-1) and H=x^3 y^2,
so both outputs restrict to constants on y=0 and their global Jacobian
vanishes on that line. It is precisely the global identity (5), not
any finite order of approximation at M, that this packet uses. No
assertion that the approximants fail the E pole budget is needed.

It would still be invalid to infer the entrance of A from the two
canonical orders and boundedness of some coordinate alone. For an
exact control, start with the monomial divisor D0 having

    x=a^-3 b^-2, y=a^4 b^3, dx wedge dy=-da wedge db,
    T=x^3 y^2=a^-1, B=x^4 y^3=b.

This divisor is extracted by boundary point blowups of the original
plane (in t=1/x,z=y/x its primitive ray is (3,7)). Blow up its free
point b=1, writing b=1+ac. Its exceptional divisor E has volume order
one and v_E(x)=-3,v_E(y)=4, but E is NOT monomial in these coordinates.
Blow up the free point c=l, writing c=l+aw. The new M is a (-1) leaf
of volume order two, and its adjacent E has self-intersection -2 and
full valence two. The polynomial

    G=T*(T*(B-1)-l)

is exactly a^-1(c-l)=w in the M chart. It has E pole one and retained
degree one. Thus G^2,G^3 have all the displayed volume, regularity and
(2,3) output pole/retained-degree data.

For both E and M, x has pole three and y is bounded. The reviewed
coordinate-pole divisibility lemma therefore says that every polar
polynomial coordinate has pole divisible by three. In particular the
entrance in A fails. This control has zero Jacobian and no finite
Keller normalizer or row-8c cable; it is NOT an actual-source
countermodel. Its role is only to prevent the unproved inference
"kappa_E=1 plus a bounded coordinate implies a monomial E or a
pole-one coordinate". The Keller-specific nonmonomial case remains
a genuinely missing producer.

The next distinct mathematical checkpoint is therefore: use the full
joint Keller/finite-normalizer/cable data to force a global coordinate
of E-pole one for an arbitrary nonmonomial E, or produce a different
complete source-line inversion consumer there. A local pole semigroup,
joint regularity without the Jacobian, and an abstract boundary chain
do not establish that implication. No equivalence with JC2 or no-go
for all such stronger mechanisms is claimed.

## 7. Consumer scope, dimensional boundary and review request

This packet supplies the E/M part of the marked global bb2 chart once
its intrinsic coordinate entrance is met, and proves that entrance in
the monomial adjacent-divisor sector. It supplies no E2 identity
v_E2=-deg_u, no monomial N valuation (4,-19), no TD proportionality,
and no arbitrary cable-to-algebraic-boundary identification. Therefore
it does not move the reviewed d>=22 or h_N>=19 residual floors and
does not admit arbitrary row 8c into either complete contract.

It also does not claim that the original resolved target morphism
descends through contraction of M. The contraction is a temporary
SOURCE calculation reversed to recover the same marked valuation.

Dimension two enters twice: adjunction and blowdown on a smooth
surface, and the line-injectivity theorem for a plane Keller map.
The three-dimensional control in docs/control-normalization.md is
itself injective on x=y=0 and is noninvertible; hence the inversion
step in Section 5 cannot be generalized dimension-free. This packet
makes no assertion contradicting that control.

No finite search is load-bearing. The proofs are exact; the displayed
control identities can be differentiated and substituted directly.
The independent review should separately check: the Laurent residue
argument; the same-M source blowdown and centre argument; the marked
beta normalization; the monomial canonical-order formula; and the
complete-line use of the actual Keller equation. It must retain the
explicit missing E2/N and arbitrary-nonmonomial producers.

Evidence: AUTHOR-PROOF. First gap for universal admission: precisely
the producer described at the end of Section 6. Existing short-stub,
NQ/TD and common-chart reviews remain unchanged conditional consumers.
