# R8-1: a uniform regular prefix and a monomial-CI obstruction

**Hypotheses and scope.** Characteristic zero, d>=4, the EXACT corrected
normalized GGV descending construction of R5 sections 1-3 and 8, including
q'(0)=0, BOTH leading roots and EVERY free-parameter stratum. Put
R=K[q1,...,q_(d-2),c], wt(q_r)=r, wt(c)=d, and
J_d=(R_(2d),...,R_(3d-2)). The terminal CI_d assertion is **OPEN**.
Theorems 1-4 and the explicitly stated corollaries are **AUTHOR PROOF**,
unreviewed. In particular Theorem 3 proves only the first
max(2,floor((d-1)/3)) rows regular, NOT all d-1 rows.

Branch: worker/r8-ci-regular-sequence-gpt-6-astra-pro-20260916.
Initial base: 5d318ba7f4a2e9122596464bc1573449ae78a9a3.
Reconciled main: 4a98d94ac3fbdbed7f4b4995c687e3870386e9bc.
The suffix follows the assigned packet, not an assertion about wall time.

    TERMINAL CLAIM: CI_d, every d>=4, both roots, every zero stratum.
    ESTABLISHED: R5 unit descending construction and monic c-quadratic;
      R5/R6 Opus reviews; R3 Route A Theorem 2; T9 variable-powers 4,7;
      R7 finite-colength, prefix-model and two-layer degeneration notes.
    FIRST GAP: the remaining rows after the regular prefix of Theorem 3
      must cut the ACTUAL quotient down to dimension zero uniformly.
    FALSIFIER: a non-origin common zero of the full prefix; a vanished
      claimed cubic unit; failure of a highest-support stratum calculation.
    FORBIDDEN INFERENCES: construction pivots imply residual regularity;
      generic or finite Hilbert data imply CI; raw initials equal the full
      initial ideal; fraction-field rank gives polynomial membership;
      a complex variable is positive because a scalar coefficient is.
    CHECK: check_r8_ci_regular_sequence.py; original-square oracle,
      exact symbolic identities, both-root modular checks; no Groebner bases.

## 0. Inputs, ownership and the d=4 calibration

The connector initially listed four R7 workers and no R8 CI worker. No
handoff on main named CI. The finite-colength branch was one commit ahead
and its `r7-prefix-model-astra-20260915.md` is read and cited: Proposition 1
proves CONDITIONALLY on CI_d that topweight=2d^2-3d and b^(d-1) is in J_d,
and that CI alone suffices for B16 WITHOUT MR. Proposition 2 supplies a
d=5 characteristic-zero certificate. Neither is reclaimed here.
The new `controller-uniform/reviews/r7-resj-structure-lanes-opus.md`, read
at reconciled main, promotes formal structure at its scope, not CI_d.

For d=4, `r7-finite-colength-astra-20260915.md`, Proposition 2, gives
R8,R9,R10 regular in Q(w)[q1,q2,c], w^2=12, lambda=-(3+2w)/52,
by specified nonzero minors spanning weights 21..24 at both embeddings.
Consequently the explicit instance requested in the packet is

    H_(R/J_4)=(1-t^8)(1-t^9)(1-t^10)/((1-t)(1-t^2)(1-t^4)),
    length(R/J_4)=90,    socle weight=20.                         (0)

The full ideal I_4 instead has length 66 and top weight 14; they are not
interchanged. The checker multiplies (0) exactly and checks the defining
rows; it does not advertise another full d=4 certificate.

## 1. Even a completed monomial-CI degeneration is impossible at d=5

**Theorem 1.** Let a homogeneous complete intersection in a polynomial
ring of positive weights w_1,...,w_n have generator degrees e_1,...,e_n.
A zero-dimensional monomial complete-intersection initial ideal, under
ANY monomial order, requires a bijection matching each w_i to a divisible
e_j. This remains necessary after weight-preserving coordinate changes.

Proof. A zero-dimensional monomial ideal contains a power of each
variable. A monomial dividing such a power is itself pure, so a monomial
CI with n minimal generators must be (z_1^N1,...,z_n^Nn). Its weighted
Hilbert numerator is prod(1-t^(N_i*w_i)); preservation of homogeneous
standard-monomial dimensions makes it equal to prod(1-t^e_i). These
finite multisets of exponents are equal: after cancelling common factors,
the smallest unmatched exponent has unequal coefficients on the two sides.
Hence the asserted matching is necessary. QED.

At d=5 the weights are 1,2,3,5 and the degrees 10,11,12,13. Both 11 and
13 demand the only weight-1 variable. There is no matching. Thus route
(a), read literally as a monomial CI of these weighted degrees, is
impossible even with polynomial row combinations and Buchberger completion.
This strengthens R7 degeneration Proposition 1 in a different direction;
that proposition already excludes the RAW rows under every order.
It does NOT refute CI_5, nor a non-CI monomial initial ideal, nor a
nonmonomial CI degeneration. At d=4 the only matching is (9,10,8) for
(q1,q2,c); d=6 admits a matching. No positive CI conclusion follows.

## 2. Exact cubic response from the defining equation

Write n=d-2, theta^2=d/3, lambda=1/(4(1-2theta)), k=6-8d,
P=12theta^2-6theta, and D_r=(2k+4r)lambda-3. The field factors at
BOTH signs of theta are used. Distinguish NATURAL weight from ORDINARY
total degree, which assigns degree one to every q_r and c.
On c=0 set Q(t)=1+sum_(r=1)^n q_r t^r and
L(t)=lambda+sum a_r t^r. The degree-one and degree-two responses are

    [L]_1 = sum_r l_r q_r t^r,
    [L]_2 = sum_(r,s) M_rs q_r q_s t^(r+s),
    l_r=(6lambda-3/2)/D_r = -3theta/(P-r),
    M_rs=-((k+2(r+s))l_r l_s-3lambda-3(l_r+l_s)+9/4)/D_(r+s). (1)

The sums over indices are ORDERED. Both r and s are at most n, so
r+s<=2d-4 and every pivot in (1) is within R5's proved unit range.

For 2d+1<=e<=3d-2 let C_e be the ordinary-degree-three part of R_e
AFTER c=0. Then

    C_e=sum_(r+s+t=e) N_rst q_r q_s q_t,
    N_rst=(2/3)(k+2e)(l_r M_st+l_s M_rt+l_t M_rs)
           -(l_r+l_s+l_t)-2(M_rs+M_rt+M_st)+3/2.              (2)

**Derivation, not an interpolated formula.** In the original square
error E, the c=0 nonsource part at t^e is
(k+2e)[t^e]L^2-3[t^e]LQ^2+(3/8)[t^e]Q^4. Its degree-one
coefficient gives l_r; its degree-two coefficient gives M_rs, proving
(1). At e>=2d+1 the missing coefficient a_e is zero by polynomiality.
The degree-three terms are 2(k+2e)L_1 L_2-3L_1 U^2-6L_2 U+(3/2)U^3,
where U=Q-1. Symmetrizing gives (2). The b terms cannot contribute:
on c=0, b has weight 2d-1 and degree at least three; here its multiplier
has positive degree since e-(2d-1)>=2. The mu0 term is only at y^3,
outside the window, and mu1=0. Thus no source term was silently dropped.

**Theorem 2 (all d>=4, both roots).** For every 1<=r,t<=d-2 the
repeated-index kernel N_rrt of (2) is strictly positive at BOTH real
embeddings theta=+-sqrt(d/3), in particular a unit of the root algebra.
This is positivity of a SCALAR, not of any complex free parameter.

Put

    H(r,t)=-r^2-rt-12r theta^2+16r theta-5r+(2theta-1)t
           +144theta^4-216theta^3+108theta^2-18theta.

Substitution into (1)-(2), with a common denominator, gives exactly

    N_rrt=3r^2 t H(r,t) /
      (2(P/2-r)(P-r)^2(P-t)(P-r-t)),                       (3)
    N_rrr=3r^3(r+12theta^2-12theta+3) /
      (2(6theta^2-3theta-r)(P-r)^3).                       (4)

The checker verifies these rational identities symbolically, before
specializing d, from (1)-(2), not by fitting numerical coefficients.

Proof of positivity. The denominator factors in (3) are positive:
P/2-r>=d+2-3theta>0 and P-r-t>=2d+4-6theta>0; the other factors
are larger. These inequalities hold at both signs with d>=4.
H is concave in r and affine in t. Its minimum on the rectangle
1<=r,t<=d-2 is therefore at a corner. The four corner values are

    H(1,1)=8(3theta^2-3theta+1)(6theta^2-3theta-1),
    H(1,d-2)=2(3theta-1)(24theta^3-27theta^2+6theta+1),
    H(d-2,1)=(3theta-1)*(33theta^3-45theta^2+27theta-7),
    H(d-2,d-2)=2(3theta^2-3theta+2)(15theta^2-12theta+1).    (5)

Every value is positive for theta>=1 and theta<=-1. One elementary
verification is to substitute theta=1+u and theta=-1-u: in all eight
expanded polynomials every coefficient is nonnegative and the constant
coefficient is positive. The actual roots satisfy |theta|>1. Equations
(3)-(5) prove the assertion for EVERY integer d>=4, including the split
quadratic algebras. They are not finite-d extrapolations. QED.

## 3. A growing regular prefix for the ACTUAL GGV rows

**Theorem 3 (AUTHOR PROOF, uniform partial CI).** Put

    h_d=max(2,floor((d-1)/3)).

For every d>=4, the h_d rows R_(2d),...,R_(2d+h_d-1) form a regular
sequence at both roots, in the unsaturated ring K[q1,...,q_n,c]. Thus
all corresponding prefix Koszul complexes are exact. No conclusion
about the remaining d-1-h_d rows is included.

We first prove h=floor((d-1)/3); for d=4,5,6 this is one row, already
regular because R5 gives its nonzero c^2 coefficient eta_d. Suppose
d>=7, put a=floor(2d/3) and m=n-a=h-1>=1.
For each 1<=r<=m the cubics C_(2d+1),...,C_(2d+r) have height r in
K[q1,...,q_n]. Here is an exhaustive support-stratum proof.

For nonzero q let s be its largest nonzero index; q=0 is retained.
If 3s<=2d, all these cubics vanish and the union of such strata has
dimension a. If 2d+1<=3s<=2d+r, the retained row C_(3s) on that
stratum is exactly N_sss q_s^3, nonzero by (4): the stratum is empty.
If 3s>2d+r, set i_j=2d+j-2s for 1<=j<=r. Then
5<=i_1<...<i_r<s. Weight support alone gives

    C_(2d+j)|_(q_(s+1)=...=q_n=0)
       =3 N_(s,s,i_j) q_s^2 q_(i_j)
         + polynomial in q_(i_j+1),...,q_s.               (6)

Indeed an index below i_j cannot sum to 2d+j with two indices <=s;
if the index i_j occurs, the other two must BOTH equal s. Its
coefficient is nonzero by Theorem 2. On this named stratum q_s is
invertible. Solve j=r,r-1,...,1, obtaining an affine graph over
s-r free coordinates with q_s nonzero, of dimension s-r. This is
legitimate STRATUMWISE elimination; no stratum is removed globally.
The finite union has dimension at most max(a,n-r)=n-r. Krull's height
bound for r equations gives the reverse inequality. Thus the height is
r. Polynomial rings are Cohen-Macaulay, so these cubics are a regular
sequence (Stacks Project, Section 10.104, Lemmas 10.104.2 and 10.104.7).

Now restore c. The lowest ordinary-degree form of R_(2d) is exactly
eta_d c^2: every other quadratic monomial has natural weight <2d.
For j<=m, R_(2d+j) has no degree below three; write H_j for its cubic
part. Modulo c, H_j is C_(2d+j). Therefore

    height(c^2,H_1,...,H_r)=1+height(C_(2d+1),...,C_(2d+r))=r+1.

These initial forms are a regular sequence. This is an ORDINARY
initial-form argument, NOT the natural grading which leaves I_d fixed.
They lift to a regular sequence of the actual rows at the origin:
inductively, if an initial form is a nonzerodivisor in the associated
graded quotient, multiplication by its lift preserves orders and is
injective, and the associated graded of the new quotient is the previous
one modulo that initial form. The adic filtration of each Noetherian
local quotient is separated, so a nonzero element has finite order.
This proves the filtered lifting claim without assuming a flatness
conclusion for an unspecified degeneration.
Finally every actual row is naturally weighted homogeneous. A nonzero
graded annihilator cannot vanish on localization at the homogeneous
maximal ideal: a multiplier with nonzero constant term cannot kill its
lowest nonzero homogeneous component. Regularity thus holds globally.
This proves the uniform h=floor((d-1)/3) assertion.

For completeness, the first two actual rows at d=4,5,6 are coprime.
This is already consistent with the stronger upstream finite CI results;
a small independent check closes these base cases without importing a
large computation. R_(2d) is monic in c up to the unit eta_d, so it has
no nonconstant factor in K[q] alone. Specialize q1=1 and every other
q_r=0. The Sylvester resultants in c of R_(2d),R_(2d+1), modulo 30071,
are respectively

    d=4, tau=14122,15949: 3462,15227;
    d=5, tau=3131,26940: 29009,11297;
    d=6, tau=715,29356: 15505,11813.                        (7)

Every denominator is checked invertible and both polynomials have
c-degree two at the specialization. Nonzero reduction proves the
resultant polynomial over K[q] is nonzero. Gauss's lemma and monicity
then give coprimality in K[q,c], hence a regular pair in that UFD.
The root fields at these three d are nonsplit; both embeddings are
nevertheless tested. This proves h_d as stated. QED.

## 4. The precise obstruction to extending the cubic proof

**Theorem 4.** At every d>=7 and both roots,

    radical(C_(2d+1),...,C_(3d-2))=(q_(a+1),...,q_n),
    a=floor(2d/3).                                       (8)

Proof. Every cubic in the window vanishes when only indices <=a survive,
because their sum is at most 3a<=2d. Conversely, if s>a is the largest
nonzero index, then 2d+1<=3s<=3d-6. The included C_(3s) reduces to
N_sss q_s^3, which is nonzero. Hence no such point exists. This proves
the zero-locus statement over an algebraic closure and hence (8). QED.

In particular the c-free CUBIC equations leave dimension a, not zero.
They cannot be substituted for the full row system. Higher-order initial
forms of polynomial combinations may still cut the surviving subspace;
(8) does NOT describe the full initial ideal of J_d. The latter distinction
is the same discipline required by the raw-row hostile controls.

## 5. Checks and prediction accounting

`python3 check_r8_ci_regular_sequence.py`: **109 PASS, 0 FAIL, 0.813 s**
in this sandbox, hard cap 58 s. The independent equation oracle multiplies
the ORIGINAL square in y and differentiates A, then verifies high/low
rows, the natural weights, and every stated cubic identity. At d=4,5,6
ALL free coefficients remain polynomial variables and both roots are used.
At d=7,8,9,10,12,13 only indices >=5 plus c are needed for the complete
c-free cubic window: any smaller index with two indices <=d-2 has total
weight <=2d. Both roots are checked, including the split d=12 algebra.
Finite tests regress the symbolic proof; they do not supply its quantifier.

Predictions P1-P6 in the checker all matched. The first integrated version
hit the tool's 45-second cap while simplifying a deeply nested symbolic
rational expression; factoring the intermediate kernel expressions made
the identical checks complete in under one second. No mathematical formula
or prediction was changed. The packet's literal monomial-CI architecture
is refuted by Theorem 1, not silently replaced by a positive claim.

## First gap

Prove the remaining d-1-h_d actual rows are successive nonzerodivisors,
or directly prove J_d has no non-origin common zero. Theorem 4 identifies
why the present cubic argument stops: its entire c-free window leaves a
positive-dimensional lower-index subspace. No uniform induction for the
higher ordinary-degree corrections or for d -> d-1 is established here.
CI_d, B16 and unrestricted JC2 are NOT marked closed.

## Controls

No free variable is globally inverted. The q_s!=0 uses in (6) are paired
with every complementary support stratum, including q=0. Setting c=0 in
(1)-(2) computes an initial-form restriction only; the lifting argument
restores c and retains BOTH mu3 strata, including discriminant-zero points.
Both leading roots are retained throughout, not selected numerically.
The actual full error is used in the checker; omitted low/high rows are
verified identically zero, not dropped because a finite prefix looked good.

The checker directly retains the d=3 family q=y^3+c,A=-q^2/4; Abhyankar's
J(C,D)=C; Jacobian-zero compositions; and triangular automorphisms with
J=1. The completion f+alpha*w, Max finite-row family, (32,48) near-Keller
and extreme-row controls are NOT newly mapped into this GGV system or
recomputed: their upstream chart exclusions remain the cited R5/R6 review
scope. No descent, coverage, or leading-perfect-power inference is used.
No repository-wide gate or independent referee was run. Integration and
promotion remain the controller's responsibility.
