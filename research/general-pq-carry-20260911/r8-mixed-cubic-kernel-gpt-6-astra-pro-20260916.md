# R8-4: the complete mixed cubic kernel has one scalar sign

**Hypotheses and scope.** Work over characteristic zero, with integer d>=4,
theta=+sqrt(d/3) OR -sqrt(d/3), a=1/(4(1-2theta)), and the corrected
normalized GGV high-row construction. This note specializes m=mu3=0 ONLY
for the cubic-response calculation. The indices r,s,t range independently
over 1,...,d-2. Free coefficients may be arbitrary complex numbers.
Every new assertion is **AUTHOR PROOF, unreviewed**. Positivity below
concerns scalar kernel coefficients at the two real embeddings, NOT the
values of polynomials on arbitrary complex inputs. The full bc!=0 target
and the full B16 target remain OPEN.

    TERMINAL CLAIM: exclude full corrected GGV solutions with bc!=0,
      every d>=4, both leading roots and both m strata.
    ESTABLISHED: [A] exact descending construction with scalar unit pivots;
      [CI] Section 2 formula (2) for the cubic kernel and positivity when
      two indices agree. Neither input proves positivity for all triples.
    NEW CLAIM: N_rst>0 for every triple, at BOTH roots, with an explicit
      numerator minimum on the entire real index cube.
    FIRST GAP: mixed cubic positivity does not control the higher ordinary
      degree parts of a residual row, or cancellation at complex inputs.
    FALSIFIER: one nonpositive kernel in the stated index cube, a failure
      of the original-square coefficient identity, or an unproved use of
      positivity for complex free coefficients.
    CHECK: check_r8_mixed_cubic_kernel.py; symbolic independent-square
      coefficient extraction, exact corner certificates, <55 seconds.

Mathematical inputs were read through worker head
a952daca6f275bfaf4fef5284782fb40c78fb299; subsequent commits on this
branch are strategy/worklog records and do not change the formulas used here.
Main read: 4a7add6104d021c2f2f3b0e903f66d15096b56c9.
References relative to research/general-pq-carry-20260911:
[A] r3-resj-uniform-gpt-6-astra-pro-A-20260914.md, Theorem 2.
[CI] r8-ci-regular-sequence-gpt-6-astra-pro-20260916.md, Section 2,
     on worker/r8-ci-regular-sequence-gpt-6-astra-pro-20260916;
     blob 4733401ef485c21a4771e199adc95482aab8a3bf.
This extends [CI]'s Theorem 2; its repeated-index theorem and growing
regular prefix are cited, not reclaimed here.

## 1. Formula computed from the defining square

Put n=d-2, C=12theta^2-6theta, k=6-8d, D_e=(2k+4e)a-3.
For Q(z)=1+sum p_r z^r, the source-free high-row expression is

    k L^2 + 4 z L L' - 3 L Q^2 + 3 Q^4/8.                 (1)

It comes directly from the original square with A=y^(2d)L(1/y),
q=y^d Q(1/y), before the b-source enters. The first two ordinary-degree
responses, with ORDERED sums, are

    ell_r=(6a-3/2)/D_r,
    M_rs=-((k+2(r+s))ell_r ell_s-3a-3(ell_r+ell_s)+9/4)/D_(r+s).

The mixed cubic kernel, already constructed in [CI], is

    N_rst=(2/3)(k+2(r+s+t))
               *(ell_r M_st+ell_s M_rt+ell_t M_rs)
          -(ell_r+ell_s+ell_t)-2(M_rs+M_rt+M_st)+3/2.       (2)

For an independent verification introduce three formal variables X,Y,Z,
with Euler weights r,s,t. Substitute Q=1+X+Y+Z and
L=a+ell_r X+ell_s Y+ell_t Z+2M_rs XY+2M_rt XZ+2M_st YZ into
6(L-Q^2/4)^2-4L(2dL-Euler(L)). Its XYZ coefficient is exactly 6N_rst.
Thus (2) is a coefficient calculation, not a fitted formula. On the
residual cubic window [CI] specifies precisely why the b-source and all
other source terms have larger ordinary degree; that scope is unchanged.

Write e1=r+s+t, e2=rs+rt+st, e3=rst. Define

    H = 3456theta^6-6912theta^5+5184theta^4-1728theta^3+216theta^2
        +(-288theta^4+480theta^3-264theta^2+48theta)e1
        +(2-4theta)(e1^2+e2)+e1 e2-e3.                   (3)

Substitution and clearing the displayed denominators gives the identity

    N_rst = 3rst H /
      (2(C-r)(C-s)(C-t)(C-r-s)(C-r-t)(C-s-t)).           (4)

This identity is valid as a rational identity in theta,r,s,t. No degree
specialization is used to prove it.

## 2. A monotonicity certificate on the whole index cube

**Theorem 1.** For every real r,s,t in [1,3theta^2-2] and either
|theta|>=1, H is strictly decreasing in EACH index. Its minimum is

    H(n,n,n)=8(3theta^2-3theta+2)^2(15theta^2-12theta+1)>0. (5)

In particular (4) is strictly positive for every admissible integer triple,
at BOTH leading roots, including the rational split degrees d=3h^2.

Proof. By symmetry it suffices to differentiate in r. Put w=s+t. Then

    partial_r H = J(r,w)
      = -288theta^4+480theta^3-264theta^2+48theta
        +w^2+(6-12theta)w+2r(w+2-4theta).                (6)

The allowed rectangle is 1<=r<=n, 2<=w<=2n. J is affine in r and
convex in w. For each fixed r its maximum is at a w endpoint; each
resulting affine function has its maximum at an r endpoint. Consequently
its maximum on the entire rectangle is at one of four corners. The
NEGATIVES of those four values are

    -J(1,2)=8(6theta^2-7theta+3)(6theta^2-3theta-1),
    -J(1,2n)=4(3theta-1)(21theta^3-27theta^2+13theta-3),
    -J(n,2)=8theta(3theta-1)(12theta^2-15theta+5),
    -J(n,2n)=8theta(9theta-7)(3theta^2-3theta+2).         (7)

Each is strictly positive on theta>=1 and theta<=-1. A finite symbolic
certificate of these eight half-line assertions is obtained by substituting
theta=1+u and theta=-1-u: in every resulting polynomial all coefficients
are nonnegative and its constant is positive (32 and 1024 respectively).
This proves J<0 on the rectangle, not merely at integer samples. Symmetry
gives strict decrease in all three variables. Direct substitution proves
(5); the same two shifts certify its strict positivity.

Finally C-2n=6theta^2-6theta+4>0 and C-n>0 on both half-lines.
Every denominator factor in (4) is therefore positive throughout the
cube, as is rst. Equations (4)-(5) prove the theorem. QED.

An explicit useful uniform lower bound at a fixed d is

    N_rst >= 12rst(3theta^2-3theta+2)^2(15theta^2-12theta+1)/C^6.

Indeed H is at least its minimum and each of the six denominator factors
is at most C. No bound on a free complex coefficient follows from this.

## 3. A valid cone consequence, and its exact limitation

**Corollary 2.** For u_r>=0 real, let
C_e(u)=sum_(r+s+t=e) N_rst u_r u_s u_t, with ORDERED triples.
Then C_e(u)>0 if and only if e is a sum of three active indices; otherwise
C_e(u)=0. More generally, if p_r=h^r u_r for h!=0 complex, then
C_e(p)=h^e C_e(u), so the same nonvanishing assertion holds.

Proof. Every summand has the strictly positive scalar coefficient of
Theorem 1 and a nonnegative real product. A product is strictly positive
exactly on an active triple. Weight homogeneity extracts h^e. QED.

This is a theorem about the CUBIC homogeneous forms, not the full rows.
A full row may contain higher ordinary-degree terms, and those have not
been shown to share this sign. Even a polynomial with all positive
coefficients can vanish at complex inputs (1+i^2=0). Thus this corollary
cannot by itself close the bc!=0 sector or the remaining CI prefix.

## First gap

To turn the sign mechanism into an actual full-system exclusion, prove
compatible sign or quantitative domination of ALL higher ordinary-degree
terms of a load-bearing residual, with the actual final b pivot retained.
The exploratory coefficient-cone candidate uses Q=1-sum u_r z^r with
u_r>=0; its initial full-tail tests were through d=7. The companion
`r8-bc-angular-cone-gpt-6-astra-pro-20260916.md` supplies exact finite
certificates at d=9,...,18, still not an all-degree proof.
No all-degree claim for those tails is included in Theorem 1 or Corollary 2.
The general m!=0 stratum and unrestricted complex phases remain open.

## Controls and execution record

The checker re-derives (2) from the original square, proves (4), (6), (7)
and (5) by symbolic identities, verifies both half-line sign certificates,
and specializes to the already proved repeated-index formula. Final replay:
30 PASS, 0 FAIL, 0.547 s. An initial inefficient duplicate rational
simplification exceeded the runtime budget and was replaced by the exact
coefficient-template identity; it supplied no mathematical evidence.

Prediction failure in reconnaissance: the first tested cone p_r>=0 in
Q=1+sum p_r z^r does NOT make E4 coefficientwise negative. Already d=4,
its p1^12,p1^10*p2,...,p2^6 coefficients alternate signs at BOTH roots.
Changing all p_r to -u_r makes the tested tails sign-coherent through d=7;
that observation is evidence only. Individual noncommutative word lifts
also fail positivity: at d=12,theta=2, the word (1,2,1) has response
-1611/14660800. Averaging over permutations is essential; wordwise
positivity is not silently assumed in the theorem above.

The triangular automorphism, composition and Abhyankar brackets are
executed and equal 1,0,C respectively. They are not instances of the
normalized source problem; this lemma imposes no perfect-power condition.
The completion, finite-row, (32,48) and extreme-row controls remain
scope-only: no map from them to the GGV system is asserted or executed.
Every parameter-zero stratum is retained in the algebraic calculation.
This note restricts to m=0 explicitly; it does not discard m!=0 from the
terminal target. No rational Groebner computation, independent referee
approval, or repository-wide gate is claimed.
