# Independent Astra Low audit

22 September 2026. Fresh reviewer; author proof not edited.

VERDICT: PASS

REVIEWED SCOPE: Over C, with c=1/4, p,q arbitrary polynomials,
r>=2 and n>=1 integers, put u=p(x)-c x^-2 and v=x+q(u).
Then u+u^r v^n=A x^k+B for A nonzero and k a nonzero integer
if and only if p=q=0 and n belongs to {2r,2r-2}.
Consequently precisely these members of the displayed two-shear family
F=U+U^r V^n are submersions on x²w=v(v-1), and their restriction
to each retained line is w. The coefficient of U^r V^n is exactly one.

FIRST BAD BRIDGE: none.

## Frozen provenance

Author source base: c7307765403ec04acf50539f8a392af6524b4509.
Review base HEAD: bd4c254e5d3f308c486f79cba26493db8985df54.
Origin fetched before review write. Candidate checkpoint.md SHA-256:
806fb15804ec40f207c3e7c9eb853ca2812cf19e8605aede861c77ea3b4cbc10.
The candidate is untracked at the review base. Its exact new-file binary
patch, generated from repository root by
`git diff --no-index --binary -- /dev/null research/autonomous-20260922/submersion-automorphism-seed-low/checkpoint.md`,
has SHA-256 bc5042d1b909f633756bdc556ff71cee9307f1ae7b401de383121c735ee695f2.
The expected diff exit code is 1. This specifies the frozen patch without
adding a second copy of its contents.

Dependency surface-submersion-boundary-low/proof.md SHA-256:
8eaefe63d3f523abc9b1b7900dc154dd905addbd8dc7656354df73c430765245.
Its review-astra/review.md SHA-256:
2a4ecc1227b8086d5f3db40ffaed5168bff27ae3e7defe11777a9cbed588dfaf.
Only its unrestricted double-cover criterion is needed, not its
quadratic-in-x theorem or computational evidence.

## Independent reconstruction

EVIDENCE: The following is an all-degree argument; no bounded computation
is used as proof. Write lo and hi for extreme Laurent exponents of a
nonzero Laurent polynomial. Extreme product coefficients cannot cancel
internally, since the extreme exponent in a product is obtained uniquely
from extreme factors.

1. The surface is smooth. In z=2v-1 coordinates its equation is
z²=1+4x²w. The projection to (x,w) is etale off z=0; at z=0 its
tangent image equals the tangent line of the smooth branch curve.
Projection is surjective. Thus a plane nonsingular F is a surface
submersion exactly when its branch restriction has nowhere-vanishing
derivative on C*. A nonzero Laurent polynomial without C* roots is
a unit, hence a single monomial. A Laurent derivative has no x^-1
coefficient, so integrating a unit derivative gives precisely A x^k+B
with k nonzero. Constant and zero branch restrictions fail this criterion.
For H(U,V)=U+U^r V^n, H_V=n U^r V^(n-1). If n=1 a critical
point would require U=0, where H_U=1. If n>=2 it requires U=0
or V=0, again with H_U=1. The two triangular coordinate changes
are polynomial automorphisms. This verifies application of the criterion.

2. Suppose deg p=a>=1 and q is constant. If q is a nonzero constant,
lo(u^r v^n)=-2r<-2 and hi(u^r v^n)=ra+n>a. Both survive in R.
If q=0, its high exponent is again ra+n; its low exponent is n-2r.
If that is below -2 it survives; if above -2, the additive u supplies
-coefficient c at -2; if equal to -2 the coefficient is -c+(-c)^r.
It cannot vanish since |(-c)^r|<c for r>=2. Thus positive and
negative powers coexist. This also covers every possible cancellation
among intermediate terms.

3. Suppose deg p=a>=1 and deg q=d>=1. The low exponent of v is
-2d, so R has the uncancelled low exponent E=-2r-2dn<-2.
Unless leading cancellation occurs in x+q(u), hi(v)=max(1,ad)>0,
and hi(u^r v^n)>a, supplying a positive exponent. Cancellation
requires ad=1, hence a=d=1. Write u=alpha x+b-c x^-2 and
q(t)=-t/alpha+e. Then v=h+(c/alpha)x^-2, h=e-b/alpha.
For h nonzero the product's high exponent is r>1 and survives.
For h=0 it is r-2n. To remove all positive powers it must equal
1 and its coefficient must be -alpha; otherwise either that highest
positive term or the additive alpha x survives alongside E. Thus
r=2n+1>=3, and under the necessary coefficient cancellation,

u^r v^n=-alpha x (1+(b/alpha)x^-1-(c/alpha)x^-3)^r.

If b is nonzero its x^-1 coefficient is -binom(r,2)b²/alpha,
which the additive u cannot cancel. Its exponent is distinct from E.
If b=0 the x^-2 coefficient of R is rc-c=(r-1)c, again nonzero
and distinct from E. This explicitly checks both constant-term cases
in the unique leading-cancellation branch.

4. If p is a nonzero constant, hi(u)=0 and hi(v)=1 for every q:
q(u) has no positive powers. The product's high exponent n>0
survives. For deg q=d>=1 its low exponent is -2r-2dn; for
nonzero constant q it is -2r. These are below -2. For q=0 the
three comparisons of n-2r with -2 in step 2 apply unchanged.
Thus a negative power survives in all cases, even if q(p)=0.
The zero polynomial p is excluded from this step and treated next.

5. If p=0 and q is nonzero, let d=deg q>=0 and h=q(-c x^-2).
Substitution is injective, so h is nonzero with low exponent -2d.
Expand (-c)^r x^-2r sum_j binom(n,j)x^j h^(n-j).
For summand j its low exponent is E+j(1+2d), where E=-2r-2dn.
All h exponents are even. Therefore the lowest odd exponent comes
uniquely from j=1 and equals O=E+(1+2d)
=-2r-2d(n-1)+1<=-3. Its coefficient is nonzero in characteristic
zero. The even exponent E<=-4 also has nonzero coefficient, uniquely
from j=0. Neither is -2, so additive u cancels neither. This covers
n=1, d=0, missing constant terms of q, and arbitrary internal gaps.
It also excludes constant or identically zero R.

6. If p=q=0, R=-c x^-2+(-c)^r x^(n-2r). The first term has
nonzero coefficient. There is exactly one nonconstant exponent
precisely when n-2r is 0 or -2. In the latter case the combined
coefficient is nonzero by the strict magnitude inequality in step 2.
This proves both necessity and sufficiency, not only an obstruction.
Both allowed n are positive. Since x^n vanishes at x=0,
F=w+w^r x^n restricts to w on each retained line.

REPLACEMENT ARGUMENT: none needed.

CONDITIONAL SUFFIX THAT SURVIVES: A separately justified retained-line
mate obstruction may consume degree one to rule out a bracket-one pair
containing this F. No mate theorem is required for the classification
proved here.

UNNECESSARY DEPENDENCIES: No degree cutoff, CAS search, classification
of plane submersions, quadratic-in-x bound, Keller-source transfer,
or external literature is needed.

NON-CLAIMS: This does not settle the unrestricted submersion proposal,
classify arbitrary automorphism words or initial linear frames, or solve
JC2. Arbitrary nonzero scaling and translation of the entire output
preserve the result. Changing the relative coefficient of U^r V^n
is not covered: the noncancellation -c+(-c)^r uses its normalization.
There is no dimension-free inversion argument and no claim about the
three-dimensional hostile control. Proof validity and dependency scope
pass; novelty and formal implementation are not certified.

REOPENING CONDITION: A changed relative coefficient, branch constant,
automorphism orientation or word, or carrier requires a fresh argument.
The unresolved general automorphism extension can proceed conditionally
without altering this exact classification.
