# R8-8 lemma 4: the entire bounded homological kernel, at every weight

AUTHOR PROOF, awaiting independent review. Work in characteristic zero, at ANY admissible R4 label and ANY actual profile, with all tied coefficients (including zeros) fixed. Put R=bQ+P, s=b-2, N=K+L, t=rv^b, u=r^(-Q)v^(-R), and normalize the nonzero epsilon by scaling the two target coordinates. Assume F0=t^m A(u), G0=t^n B(u), A(0)=B(0)=1, deg(A)=K, deg(B)=L, B=A^(n/m) modulo u^N, and J(F0,G0)=chi*r^s with chi!=0. Thus PN=b(b-1)-1 and P(m+n)=R(s+1)-Q. Variations obey the ENTIRE untied envelope (8.1): r-degree <m,<n, v-degree <bm,<bn, positive coefficient deficit. Both e strata and every middle-zero/profile-root stratum are included. No nonlinear completion-emptiness or residual CI/MR theorem is asserted here.

## Working packet and relation to earlier lanes

TERMINAL CLAIM: emptiness of the complete alpha=1 system for K>=3, all Q.
ESTABLISHED: reviewed R4 profile/envelope; R6's closed-form Hamiltonian description; the R8 gauge-slice theorem on this branch.
FIRST GAP addressed here: R7 classifies non-P-divisible kernels, but the unclassified P-divisible blocks carry genuine mixed compensators. A source-only projection is not faithful.
FALSIFIER: a bounded tangent not produced below, especially one at the Euler-resonant weight or involving cancellation between two individually nonpolynomial candidates.
FORBIDDEN: remove a candidate before testing its linear combinations; use a generic middle coefficient; conclude nonlinear solvability from a tangent; omit a complementary row after elimination.
CHECK: checks/check_r8_alpha1_complete_kernel.py, independent full coefficient matrices and direct derivatives; no Groebner basis.

The non-P part of the result recovers the already recorded R7 monomial-Hamiltonian theorem. The new part is the COMPLETE producer, including P-divisible weights, their collisions with monomial modes, the zero-weight primitive case, and an explicit two-column polynomiality test. No source-congruence restriction is used.

## 1. The finite producer

For each integer 1<=i<m+n define

    q_i = floor((b*i-1)/R),
    H_i = t^i * sum_{h=0}^{q_i} [u^h]A(u)^(i/m) * u^h.    (1)

The cutoff is STRICT: h<b*i/R. These are polynomials in r,v; their highest-v monomial is t^i, and every monomial has positive v degree. Also define

    M_p=r^p,                    1<=p<=s.                  (2)

Give H_i coefficient deficit w_i=P(m+n-i), and M_p deficit w_p=P(m+n)-Rp. These numbers are positive. At a given weight w there are at most two candidates: at most one H_i and at most one M_p.

For that weight form the candidate vector space V_w. Compute the two polynomial brackets {F0,H},{G0,H} for H in V_w and retain exactly the subspace

    T_w={H in V_w: [r^I v^h]{F0,H}=[r^I v^h]{G0,H}=0
                    for every 0<=I<s and every h}.       (3)

This is a homogeneous linear test with at most TWO columns. All rows in (3) are retained. In particular combinations must be tested before either candidate is rejected; a negative-power term from one can cancel the corresponding term from the other.

**Theorem 4.** The full bounded linearized-Jacobian kernel at coefficient deficit w>0 is exactly

    { ( {F0,H}/(chi*r^s), {G0,H}/(chi*r^s) ) : H in T_w }. (4)

The map in (4) is injective. There is no kernel at w>=P(m+n), INCLUDING the Euler-resonant value w=P(m+n). Every weight has kernel dimension at most two. Thus the total raw tangent dimension is at most

    (m+n-1)+s = m+n+b-3.                                  (5)

This is a characteristic-zero all-label/all-Q theorem. The finite modular checks below are regressions, not its proof.

## 2. Proof: polynomial primitives and the highest transverse row

Let (delta F,delta G) be a bounded kernel vector. The polynomial one-form

    omega=delta F*dG0-delta G*dF0

is closed. It has a polynomial primitive H, unique up to constants: integrate its dr coefficient on v=0, then its dv coefficient from 0 to v. Closedness verifies both derivatives. Solving the two equations omega=dH gives exactly (4).

For the weight rho(r)=R,rho(v)=-Q, the form omega has weight

    Omega=P(m+n)-w.

Choose H homogeneous of this weight, after subtracting its constant if necessary. This statement also holds at Omega=0: differentiation respects the weight decomposition. It does NOT require division by Omega.

Suppose the highest-v term of H is h0*r^j*v^h, h0!=0. It is unique because H is homogeneous and R,Q are positive. The highest-v term of {F0,H}/(chi*r^s), if its coefficient is nonzero, is

    (m*h0/chi)*(h-b*j) * r^(m+j-s-1)*v^(bm+h-1).         (6)

If h>0, the v exponent violates the complete bm-1 bound, so h=bj. Then j>0 and Omega=Pj>0. If h=0, homogeneity says H is a single monomial r^p, p>0, of weight Rp>0. Consequently a nonconstant primitive always has Omega>0. This proves the asserted absence for w>=P(m+n), without the gap of dividing by a zero Euler weight.

In the monomial case, (6) with h=0 has r-degree m+p-s-1. The r-degree bound forces p<=s. Thus H is one of (2), subject to the exact divisibility test (3).

In the other case write i=j=Omega/P. Since w>0, 1<=i<m+n. All monomials of H lie on its weight lattice, so

    H=t^i T(u),     deg T <= floor(b*i/R).                (7)

No negative index is possible, since it would have greater v degree than t^i. Polynomiality of H bounds the index by both i/Q and bi/R; the latter is smaller since R>bQ.

## 3. Proof: the truncated root, the equality collision, and all upper bounds

Direct differentiation yields

    {F0,t^i T(u)} = P*t^(m+i)/(rv) * u*(i A'T-m A T'),
    {G0,t^i T(u)} = P*t^(n+i)/(rv) * u*(i B'T-n B T').    (8)

The coefficient indexed by k in either numerator has v exponent b(d+i)-kR-1 after division by r^s, for d=m,n. To respect v-degree <=bd-1, every numerator coefficient with

    1<=k<b*i/R

must vanish. The first equation is a triangular recurrence with nonzero integer denominators mk. Its unique solution through those indices is

    T_h=T_0*[u^h]A(u)^(i/m),       0<=h<b*i/R.             (9)

If bi/R is not an integer, (7) leaves no other coefficient: H is a scalar multiple of H_i. If bi/R=q is integral, the equality coefficient T_q is unrestricted by the upper-v bound and gives

    t^i u^q = r^(i-qQ) = r^(Pi/R).                        (10)

Here R divides i, because gcd(b,R)=gcd(b,P)=1. Thus (10) is precisely an M_p candidate, not a missing resonance or a generic-profile exception.

The G recurrence is automatic for the same truncation. Indeed

    b*i/R < b*(m+n)/R = N+1/R,

and i<=m+n-1 improves this to bi/R<=N-(b-1)/R<N. Therefore every index constrained in (9) is <N. Since B=A^(n/m) modulo u^N, one has B^(i/n)=A^(i/m) modulo u^N, so the same coefficients satisfy the G recurrence. This uses the full prescribed profile gap, not an extrapolated coefficient pattern.

For a surviving numerator term k>=ceil(bi/R),

    i-kQ <= Pi/R < P(m+n)/R = s+1-Q/R < s+1.

The integer on the left is therefore <=s. Its r exponent d+i-kQ-s-1 is <=d-1, proving BOTH upper-r bounds. In the pure M_p case these bounds follow from p<=s. All lower-v exponents are nonnegative before division, since the brackets are polynomial and division is by r^s only.

The only remaining polynomiality condition is thus divisibility of both brackets by r^s, exactly (3). Once this holds, homogeneity at positive deficit w gives every lower valuation bound in (8.1) and fixes every tied coefficient, including tied zeros. Conversely every H retained by (3) has all these bounds and its closed-form identity gives delta J=0. A zero pair would imply dH=0, hence H constant, impossible for the positive-weight nonconstant candidates. This proves (4), injectivity and the dimension bounds. QED.

## 4. Gauge fixing and the e=1 refinement

Let q=floor((n-1)/m). The exact gauge-slice theorem already proved on this branch removes q+2 independent directions, not an arbitrary normalization. They are represented by H=G0 (constant translation of F) and by H=F0^(j+1)/(j+1), 0<=j<=q (target shears of G, with an immaterial sign). Differentiating that polynomial product decomposition gives the exact reduction in tangent dimension. Hence the sliced kernel dimension is at most

    m+n+b-q-5.                                          (11)

At e=1, R6's Theorem 3 says H belongs to C[F0]+r^c C[r,v]. In particular a pure M_p gives a polynomial pair exactly for c<=p<=s; there are a=s-c+1 such p. At a collision with p<c, its low-r bracket is nonzero, so imposing (3) removes at least one dimension from the two candidates. Thus only these a monomials can add a dimension beyond the m+n-1 H_i candidates. The improved raw bound is m+n+a-1 and the slice bound is

    m+n+a-q-3.                                          (12)

No assertion that either bound is sharp is made.

One important collision occurs at i=n for e=1: n=(c/P)R, so the candidate space contains BOTH G0 and r^c. The former is the constant-F gauge; the latter is the genuine bounded shape mode from R6. Eliminating the gauge does NOT eliminate the shape mode. This explicitly explains the two-dimensional raw block seen at weight Pm in both K=3 calibrations.

## 5. Exact checker and scope

The checker produces EVERY untied monomial column of the full linearized Jacobian directly from (8.1), at EVERY occurring weight, and compares its matrix kernel with (1)-(4). All profile equations and the entire monomial face Jacobian are recomputed first. The prime 1009 exceeds b(m+n) in the fixtures, avoiding the high-degree Frobenius artifacts that would occur in a full-weight check at a too-small prime.

Observed finite regressions:

    b=4,Q=2: 862 columns, 160 weights, raw kernel 22, slice 18;
    b=8,Q=1: 1135 columns, 168 weights, raw kernel 11, slice 7;
    b=8,Q=3: 4649 columns, 838 weights, raw kernel 26, slice 22.

A mirrored e=0 face is checked as an additional kernel calibration, not advertised as an oriented m<n target label. Both exact rational b=3 roots are controls only. The direct Abhyankar, zero-Jacobian and triangular-automorphism controls are included. Archived f+alpha*w, finite-row and (32,48) coefficient fixtures are hypothesis audits, not replays: this theorem is a linearized statement with the complete bounds, and does not accept any pair by a finite prefix or replace literal descent.

Initial run: 2963 exact checks in 0.508 seconds. No mathematical prediction failed. An exploratory search found no normalized F_1009 profile at b=8,Q=4; that case was not reported as empty and is not a fixture.

**Remaining gap:** (4) gives every possible compensator direction, not its nonlinear integrability or obstruction. The full coefficient equations, including all complementary compatibility rows after block elimination, still have to exclude sigma=tau=1. No residual-unit, CI/MR, B16 dictionary, or completion-emptiness claim follows from the kernel dimensions alone.
