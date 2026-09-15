# R7 H10: a quadratic-source child excludes the third family

15 September 2026. GPT-6 Astra Pro.
**AUTHOR PROOF** of Theorems 1--2 below; no independent review yet.
**Terminal H10 OPEN:** families A and B remain; family C is excluded here.
Branch: `worker/r7-h10-endpoint-finite-systems-gpt-6-astra-pro-20260915`.
Initial base: main `62278980268ee769e6295d32f57037064457132f`.
Reconciled main: `fffe81c42990494ba9bfc780da13f3b6f2531c8b`.
Only this new worker note and its new checker are changed.

## Working packet

TERMINAL CLAIM: the reviewed H10 exact system (18) is empty for every
coprime 2<=m<n in EACH family A: n=4m-1, B: 2n=5m-1, C: n=3m-1.
The fixed calibrations are (2,5), (2,7), (3,7), not a universal proof.
ESTABLISHED: R6 H10 Theorems 1--3, at the (H1)--(H3) scope of its
Opus review: both homogeneous windows plus descent and one source scalar
are equivalent to the COMPLETE Keller identity. H9 Theorem 7 and the
secondary graph at the reviewed abstract H5-shape scope (C).
FIRST GAP ADDRESSED: the missing proof, not assumed true, that the
(3,5)->(2,3) common edge creates a child requiring n=m+1.
FIRST REMAINING GAP: common-coefficient, nonzero-source incompatibility
on A and B; neither (2,7) nor (3,7) is decided in this checkpoint.
FALSIFIER: a regular complete quadratic-source germ contradicting
Theorem 1; a missed child/zero stratum; a supported C-family solution.
FORBIDDEN: importing the failed H10 two-family assertion as a theorem;
finite sampling proves all m; sparse local models exhaust global lifts;
dropping negative modes; local regularity equals polynomial descent;
forcing independent endpoint germs to be the same global pair.
CHECK: `check_r7_h10_endpoint_finite_systems.py`; exact characteristic-zero
face/source derivatives, integer lattices, complete chart chain rules,
negative-mode tests, and nonzero-source hostile controls. No Groebner basis.

## 0. Frozen input and scope

Read AGENTS.md, PLAN.md, docs/target.md, packets/preamble.md; H9 sections
9--12 and controller-uniform/reviews/r3-h9-universal-pole-lemma-astra-opus-3.md;
R6 H10 main, -global-source and -first-source-jets notes and its review
controller-uniform/reviews/r6-h10-two-endpoints-astra-opus.md;
H5 r3-h5-decide-23-gpt-6-astra-pro-20260914.md sections 1--5 and 8--9;
the H10 failure report r3-h10-universal-endgame-astra-opus-5-FAIL.md.
That failure report is NOT evidence for the claim repaired here.

Current R6/R7 tips were compared against the initial main: 65468c3,
ea604a7, 81c24d5, 4644493, 438ea65, 72b3751, fa57824, 9feb6ed,
917cd1f, 09237c9, 4a61636, 5428875. R6 H10 Sol 81c24d5 supplies exact
local A/B models and only a SPARSE obstruction; R6 H10 Astra 4644493
has normalization/family labels. R7 H9 4a61636 has a contact-index
argument and complete contact controls. The special contact argument
needed below is proved independently in full, not promoted by citation.
The new main changes concern mixed-moment/Res_j lanes, not H10's gap.

For h=m,n, the exact system uses x=u*t^2, y=t^-1 and

    Q_h=sum_(ell=-3h)^(6h) P_(h,ell)(u)*t^ell,
    P_(h,ell)=u^q(u-1)^v sum_(r=0)^D a_(h,ell,r)(u-1)^r,
    q=max(0,ceil(ell/2)), v=max(0,3ell-3h),
    D=6h+2ell-q-v.

Its full top face is [u^3(u-1)^15]^h; its full infinity face fixes
 a_D=[z^ell]K_c^h, K_c=(z-c)^6(z-4c)^3/z^3. For ell>=h the finite
face fixes a_0=[z^ell]H^h, with the SAME H and c for both h. Every
unfixed coefficient may be zero. Let s=m+n, E=3s-2, I=6s+1. Keep all
Laurent-z coefficients of the homogeneous windows r<E and r<I, the
source scalar [delta^E z^0]O_delta=kappa, and c*kappa!=0.
R6 Theorem 3 reconstructs J_xy=kappa identically from precisely these
conditions. It is not permissible to assert that reconstruction for
independent germs or for the rational hidden-defect control.

## 1. Degree-one simple roots with a quadratic source

**Theorem 1 (necessary consecutive-index condition).** Let 2<=m<n be
coprime and F,G belong to C[[eta]]((T^-1)), with finite upper T-degrees
m,n, respectively, and

    F=A(eta)^m*T^m + lower T powers,
    G=c0*A(eta)^n*T^n + lower T powers,
    ord_0 A=1, c0!=0,
    J_(eta,T)(F,G)=c(eta)*T^2 + lower T powers,
    c(0)!=0.                                             (1)

All coefficients, including all lower source coefficients, are regular
at eta=0. Then n=m+1. No lower support bound or rational-mode truncation
is imposed. The conclusion is NECESSARY, not a sufficiency assertion.

*Proof.* Put s=m+n>=5 and use pole weight wt(T)=w, wt(eta)=-1.
For sufficiently large w the top vertices are (T-degree, eta-order)
(m,m) and (n,n). Set

    w_*=(s-1)/(s-3)>1.                                    (2)

There can be no first break above w_*. At a putative first break w=b/a,
a,b coprime positive, the initial pole degrees are mD,nD with D=b-a>0.
Their sum exceeds the source-adjusted weight 3b-a, since
s(b-a)-(3b-a)=(s-3)b-(s-1)a>0. Thus the leading bracket vanishes.
The full angular faces f,g obey m*f*g'-n*f'*g=0. Coprimality and
factorization give f=alpha*h^m,g=beta*h^n with h polynomial of degree
one: their highest T-degrees are m and n. Each face monomial has
positive T-degree, because its pole weight is positive and its eta-order
is nonnegative. Hence h is divisible by z. A degree-one h divisible by
z is a monomial, so neither face can break. Contradiction.

This argument includes a putative break of only one member: commuting
with the other monomial again forces both faces to be monomials.
Only finitely many positive T-indices occur. A first break, if present,
is therefore attained; unrestricted negative modes cannot expose a
positive-weight face. It follows that the initial vertices persist to
w_*, where the full angular bracket MUST supply the nonzero source.

Write g0=gcd(s-1,2). The primitive normal and pole degree there are

    a=(s-3)/g0, b=(s-1)/g0, D=b-a=2/g0,
    s*D=3*b-a, b>=2.                                    (3)

Use the original integral eta,T exponent lattice at this weight. Let
k,l be the least eta-orders in the two faces. Within one face all
eta-orders are congruent modulo b, since -a*k+b*i is fixed and
 gcd(a,b)=1. If k+l>=2, every bracket term is divisible by eta. If
k=l=0, each nonzero eta derivative has order at least b-1>=1, with
the same consequence. Both contradict the eta^0*T^2 source. Therefore
k+l=1. The lowest monomials have positive T-exponents i,j; their
bracket coefficient k*j-i*l is nonzero. In particular i+j=3.

If (k,l)=(1,0), the weight equations are b*i-a=mD, b*j=nD.
The first implies gcd(mD,b)=1, hence gcd(D,b)=1; the second then gives
b|n. If (k,l)=(0,1), the symmetric argument gives b|m. Thus in either
case b divides m or n. This uses actual least nonzero monomials, not a
generic nonvanishing choice of an unknown coefficient.

If s is even, g0=1 and b=s-1>n>m, impossible. If s is odd, g0=2 and
b=(s-1)/2. Then m<=b<n<=2b-1. Consequently b cannot divide n, and
b|m forces m=b. Hence n=m+1. QED.

The proof uses the ACTUAL full bracket both before and at source
contact. No common-power assertion is made at contact itself. Every
fractional commuting mode of the earlier pole analysis may remain:
none was subtracted, declared polynomial, or assigned a new mark here.

## 2. The complete child at the third-family edge

**Theorem 2 (uniform C-family exclusion).** Under the exact H5-shaped
hypotheses of R6's system (18), for every m>=2 with n=3m-1 there is no
solution with c*kappa!=0. In particular the complete marked (2,5)
calibration is empty in characteristic zero.

*Proof.* A solution reconstructs a genuine descended polynomial pair
with J_xy=kappa by R6 Theorem 3. Apply the reviewed H9 primary and
secondary classification to this SAME pair. H9 excludes multiplicities
two and three. A multiplicity-four root can only exit on n=4m-1,
which does not intersect n=3m-1 for m>=2. A multiplicity-five root
cannot take the direct exit 2n=5m-1 either: its intersection with the
C family would force m=1. The degree-six primary face, simple at zero
with at most four distinct roots, has a repeated nonzero root.
Therefore the actual secondary path must be the C route

    (3,5) -> (2,3), (a,b)=(1,2), D=1,                    (4)

before the source-contact exit at (2,3). This is the only incoming
edge to that vertex in H9 section 11.2. The secondary common root is
necessarily h_2(z)=alpha*z^2*(z-gamma), alpha*gamma!=0: its degree is
three, least exponent two, and the sole nonzero-root partition is (1).

Write eta for the local coefficient variable and T for its spectral
variable BEFORE (4). The actual pair has leading degrees 3m,3n and
a linear source c(eta)*T+lower, c(0)!=0. Make the COMPLETE substitution

    eta=tau^-1, T=z*tau^2.                               (5)

Its determinant in ordered variables (z,tau) is +1. The edge (4)
therefore gives transformed leading terms

    tau^m*h_2(z)^m,  c1*tau^n*h_2(z)^n,
    transformed source = c(0)*z*tau^2 + lower tau powers. (6)

Nonzero leading scalar factors do not matter. At z=gamma!=0 the
common coefficient has a SIMPLE zero, since h_2'(gamma)=alpha*gamma^2.
The source coefficient is a unit there. Every transformed coefficient
is regular at gamma. Indeed a term eta^k T^i becomes z^i tau^(2i-k);
for any fixed tau power only finitely many old i contribute, since
k>=0 and i has a finite upper bound. These coefficients are Laurent
polynomials in z, hence regular at a NONZERO gamma. The same argument
keeps every negative i and all lower source terms; no new descent
condition has been placed on a commuting subtraction.

Thus, after recentering z=gamma+xi, (6) is exactly Theorem 1 with
spectral variable tau and coefficient variable xi. It forces n=m+1.
Together with n=3m-1 this gives 2(m-1)=0, contradicting m>=2. QED.

This proof supplies the missing child definition, source transformation
and integral-lattice test in the rejected H10 inner-recursion checkpoint.
It does NOT use that checkpoint as an input. Nor does it exclude C's
isolated sourced angular contact at (2,3): that contact is soluble, but
its required preceding edge also has the nonzero-root child (6).

The initial calibration (2,5) is decided by this conceptual theorem,
not by presenting a Groebner input or extrapolating a finite scan. Its
entire G, negative block, both full faces, common H,c, windows, source
scalar and all zero strata are unchanged. Additional marked constraints
can only restrict the class already contradicted; no generic assumption
was added. H5 (2,3) remains the separate reviewed calibration.

## 3. Checks and execution record

Predictions are recorded in the checker's header. Its independent
critical-face oracle builds the exposed integral monomials and the
eta^0*T^2 bracket slots directly; it tests 1,432 coprime pairs, plus
literal symbolic derivatives at eight pairs including (2,5),(3,8).
This is a regression for the all-parameter proof, not that proof.
The child chain rule is rederived on 36 pairs of monomials, including
negative modes. The edge and source transformations are differentiated,
not inferred from a renamed N(D,A,r) state. Exact full source controls
at (2,3),(2,5),(2,7) have respectively source degrees 2,3,4.

Final run: 2,969 checks PASS in 0.691 s, Python/SymPy, hard 45-second
cap. A test-loop error initially included the leading monomial (k,i)=(0,1)
in the list of LOWER linear-source monomials; removing that single
misclassified input repaired the test. The predicted mathematics did
not change. No rational Groebner computation, independent author/referee
review or repository-wide gate is claimed. Integration remains for the
controller under AGENTS.md.

## First gap

The terminal theorem is OPEN on A: n=4m-1 and B: 2n=5m-1. Their
smallest cases (2,7),(3,7) are not decided here. Unlike C, their direct
source-contact exits need not traverse (4); Theorem 1 cannot be applied
to an unconstructed child. Mixed-order fully supported completions must
still be excluded, with the SAME global coefficients at both ends.

## Controls

The exact (2,3) germ F=(eta*T)^2+T, G=(eta*T)^3+(3/2)*eta*T^2 has
J=-(3/2)*T^2 and survives Theorem 1. Increasing the source degree to
three or four admits the analogous (2,5) and (2,7) germs, so p=2
cannot be weakened. The original H9 full C-contact controls at m=2,3,4
are recomputed and survive: they have normalized parent vertex (2,3),
not (3,5), and their lowest G row is non-descending at a toric origin.

Triangular automorphisms have J=1 but not the theorem's marked leading
hypotheses. The Abhyankar pair has nonconstant source, outside (1).
Jacobian-zero compositions fail the unit source. The rational hidden
defect (u-1)^4*t/u^7 passes both windows but fails polynomial descent;
our theorem invokes R6 only for descended polynomial pairs. The legacy
completion, finite-row, near-Keller and extreme-row fixtures were not
rerun: no inference here is made from their insufficient prefixes.
Both quadratic A-face roots and every B zero-coefficient stratum remain.
