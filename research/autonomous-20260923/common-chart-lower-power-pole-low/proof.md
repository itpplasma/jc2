# An original lower edge forces a denominator-one admission condition

23 September 2026. AUTHOR-PROOF; fresh independent Luna review required.
Owner: g44_full_top_completion_low. Base: eff35648780164e1d81ac1471d2f6f152e49bf92.
No authoritative state is changed.

## Result and source contract

Let P,Q be the ACTUAL outputs of a plane Keller pair in the exact original
common TD/T source S=C[f,u]. Retain the actual integer divisor valuation
nu=ord_E1, its pole nu(P)=-2, and the chart expression

 f=z^-1, u=z^3 L-z^5 beta(z^-1), deg beta<=4,

where res(L) is transcendental. Put X=f+lambda,Y=u, with any constant
lambda. Assume d=deg_Y P=2g and deg_Y Q=3g, and the ordinary degree ratio
is 2:3, as supplied by TD/T. These are the same original outputs in the
same source frame, not a standard predecessor reached by an untracked
nonlinear automorphism.

Suppose eta=(-a,b), with coprime positive integers a,b and b>3a, is a
GENUINE edge direction of P and its starting vertices are

 st_eta(P)=(6g,2g), st_eta(Q)=(9g,3g).                 (A)

Here start is the endpoint with largest first-coordinate minus
second-coordinate, as in GGV17. Then necessarily

 t=(b-a)/(b-3a) is a positive integer, and g divides t. (B)

Consequently **no such source with g>=4 can have eta=(-1,4)**: t=3
and g cannot divide 3. Likewise eta=(-1,5) gives t=2 and is impossible
for g>=3; eta=(-1,k), k>=6, fails integrality already.

More explicitly, primitivity gives gcd(a,b-3a)=1, and integrality of
t=1+2a/(b-3a) forces b-3a to divide 2. The only surviving normals are

 b=3a+1 with g | (2a+1), or
 b=3a+2 with a odd and g | (a+1).

In particular any such edge with a<(g-1)/2 is excluded.

This is an all-degree exclusion of a clearly defined original-edge
subclass. In particular it excludes that subclass at every admitted
common-chart d>=24. It does NOT prove that every admitted chart has (A),
that its edge is (-1,4), or that its ordinary degrees are (4d,6d).
The already reviewed d22/G44 source does satisfy (A) with eta=(-1,4).
No GGHV census, G44-specific binomial face, upper-edge root, beta4=0,
or entire reciprocal-polynomiality conclusion is required by this proof.

## Primary source and reused reviewed input

GGV, arXiv:1401.1784v3, Theorem 2.6 and Remark 2.5 (printed p8),
Proposition 7.3 and Corollary 7.4 (printed p41), read directly in
`../gghv-per-pair-scope-repair-low/sources/1401.1784v3.pdf`.
The latter corollary uses degree and Y-degree ratios m:n, normalized
common start (A,B), B<A, and the ACTUAL Theorem 2.6 auxiliary F with
st(F)=(p/q)(A,B), reduced positive p/q. It gives qm-th powers in L(l)
at every direction in the specified connected positive-support interval.
We use m=2,n=3,l=1.

The reviewed finite-support and same-valuation arguments in
`research/connector-20260923/g44-e1-return-obstruction/power-pole-filter.md`
and `research/autonomous-20260923/claude-g44-e1-return-luna-review/review-power-pole.md`
are reconstructed below on a larger interval. The same certificate-transfer
mechanism was reviewed in the G44 polynomial-consumer packet, section 1.
No claim is made that its G44-specific conclusions hold in all degrees.

## 1. The original polynomial auxiliary fixes the denominator

The eta weight of P is 2g(b-3a)>0, and eta has positive coordinate sum.
Theorem 2.6 gives a POLYNOMIAL eta-homogeneous F of weight b-a,
[F,ell_eta(P)]=ell_eta(P), together with its certificate G0 in C[P,Q]
and identities (2.7),(5). Its start is either aligned with (6g,2g)
or equal to (1,1).

The latter alternative is impossible. A polynomial monomial X^i Y^j
of weight b-a satisfies ai=b(j-1)+a. Nonnegativity rules out j=0,
so j>=1; at j=1 it has i=1. Along this homogeneous line, i-j grows
strictly with j because b>a. Thus if the starting endpoint is (1,1),
F is a scalar multiple of XY. Remark 2.5 then forces ell_eta(P) to be
a monomial, since eta is not (1,-1), contrary to eta being genuine.

Therefore st_eta(F)=(3t,t) with t>0. Its weight gives
 t(b-3a)=b-a.
Since F is polynomial, t is an integer. Relative to the normalized
common start (3g,g), its factor is t/g. Reduced to p/q, its denominator
is q=g/gcd(g,t). This is the actual certified auxiliary, not an arbitrary
solution of a Laurent differential equation.

## 2. Remove the actual E1 centre, preserving the entire certificate

Write beta(f)=sum beta_j f^j. Direct expansion at infinity in X=f+lambda
has first two terms

 Y=c1 X^-1+c2 X^-2+X^-3 (L-beta2-2lambda beta3-lambda^2 beta4)+O(X^-4),
 c1=-beta4, c2=-(beta3+lambda beta4).

This is only used to compute the valuation of rational functions; no
finite-jet-to-polynomiality inference is made. Define the ACTUAL source
function Z=Y-c1 X^-1-c2 X^-2. Then

 nu(X)=-1, nu(Z)=3,
 res(X^3 Z)=res(L)-beta2-2lambda beta3-lambda^2 beta4,

and this residue is transcendental. Define a Laurent automorphism by
X->X, Y->Y+c1 X^-1+c2 X^-2, and let H,K be the transformed P,Q.
Upon evaluation of its second indeterminate at Z, H=P and K=Q as
functions in the original source field. In particular nu(H)=-2.
The automorphism has Jacobian one and stays in the INTEGRAL Laurent
ring C[X,X^-1,Y], with no fractional exponents.

Both correction weights a,2a are less than b. Hence the automorphism
preserves the eta initial form of EVERY nonzero Laurent polynomial.
In particular it preserves the initial forms of P,Q and the actual
certificate G0 and all its iterated brackets Gi. Identity (2.7) therefore
supplies exactly the same F and endpoint to the transformed pair; the
bracket identities and statement (5) persist as well. We do not appeal
to existence of some unrelated transformed Laurent auxiliary.
The correction has ordinary degree below 1, so the ordinary degrees and
Y-degrees are unchanged. All Corollary 7.4 hypotheses now hold for H,K
with l=1, m=2,n=3, normalized start (3g,g), and the q of section 1.

## 3. Positive interval and the last edge

Set T=(6g,2g), omega=(1,-3). T is the start of the eta edge and is the
unique maximizing vertex just after eta when rotating toward omega in
the decreasing direction order used by Proposition 7.3. Explicitly,
all other eta-face points have the form T-k(b,a), k>0; their omega
values are -k(b-3a)<0. Thus perturbing eta toward omega selects T.
Finite support ensures that off-face points stay below for a sufficiently
small perturbation. No uniqueness at (1,-2) is assumed or needed. It is present
in Supp(H), and omega(T)=0. At eta its value is 2g(b-3a)>0.
Every strictly intervening direction is a positive linear combination
of eta and omega, with a positive eta coefficient, so its value on T
is positive.

The actual E1 is monomial on the whole integral Laurent ring in X,Z:
for every nonzero H, nu(H)=-v_omega(H). Indeed the sum of terms of a
fixed omega weight, after factoring out X to that weight, has a nonzero
polynomial in X^3 Z as residue. Its transcendental residue prevents
cancellation. Consequently v_omega(H)=2>0. Thus the support remains
strictly positive on the ENTIRE closed angular interval eta to omega.
Every genuine edge there is within Proposition 7.3's connected positive
interval and receives Corollary 7.4's (2q)-th-power conclusion.

A finite support polygon has finitely many crossed edges. Since T is
initially the unique maximizer but has terminal value zero whereas the
actual terminal maximum is two, there is a last crossed edge strictly
after eta and at or before omega. Its initial form is a (2q)-th power
in C[X,X^-1,Y], so every endpoint lies in (2q)Z^2. If the last crossing
is before omega, its winning endpoint continues to realize the terminal
maximum. If it is exactly at omega, either endpoint realizes that maximum.
Therefore 2q divides v_omega(H)=2, so q=1. By section 1 this is precisely
g|t, proving (B).

This argument does not require omega itself to be an edge. Nor does it
use positivity beyond omega, a formal inverse, an affine interpretation
of the Laurent source, or polynomiality under reciprocal substitution.
Its dimension-two content is the polynomial Jacobian auxiliary theorem
and its Newton-edge propagation, used on the actual plane source.

## 4. Closest controls and missing universal producer

The former bracket-x face control lacks this original E1/certificate
contract. The following elementary control also shows why degree, edge,
and actual pole data alone cannot replace the Keller mate:

 H=X^(3d)Y^d+X^(3d-4)Y^(d-1)+X^2, d>=4,
 X=z^-1, Y=z^3 L, res(L) transcendental.

It has degree 4d, Y-degree d, genuine eta=(-1,4) edge with start
(3d,d), and actual pole two. Its terminal crossing cannot satisfy the
required high-power conclusion, since its terminal maximum is supplied
by (2,0). This is NOT a Keller control: no constant-Jacobian mate or
certificate propagation is asserted. It defeats only attempts to infer
the propagation from the numerical chart data by itself.

The exact TD/T contract currently supplies g and G, with 16<=G<=4g+1.
It does not generally supply ordinary degrees (8g,12g), the specific
original starting vertex (6g,2g), or this eta edge. Even degrees alone do
not determine a face: X^(3d)Y^d+X^2 has the same ordinary/Y degrees and
actual pole two but no eta=(-1,4) edge. No theorem here supplies a Keller
mate for either control. These controls mark the omitted producer;
they do not refute an actual Keller-specific universal producer.

Thus the removed G44-specific hypotheses are the exact binomial edge
shape, fixed degree22, upper-root calculation, beta4=0, and reciprocal
polynomiality. The surviving new producer obligation is (A) on the
original source (or another edge satisfying q>1). Its universality remains
OPEN, not refuted. No arbitrary row-8c admission or JC2 conclusion follows.
