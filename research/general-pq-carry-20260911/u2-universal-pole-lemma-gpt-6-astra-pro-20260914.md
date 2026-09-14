# U2: polynomial-digit pole lemma; the marked-Laurent extension remains open

Reviewed 14 September (Claude Opus, independent, own oracle of 38 random instances from the definitions over 5 (m,n) pairs and all three faces; log `controller-uniform/reviews/u2-astra-opusreview.md`): CONDITIONAL-PASS under the normalized shifted d=4 chart inputs (H1)-(H3) with the literal descent conditions for F, gcd(m,n) = 1, n > m >= 2, the audited root projection transported through the shear, and the reviewed cone reduction with its r_A = infinity repair: sections 1-4 are a complete proof of Lemma P and of deg_r F = m for every coprime 1 < m < n at the chart scope (Lemma 1's free module and shear transport, the weight-preserving division, the resonant-kernel removal with every eta_p retained, the coprime no-gap lemma, the identification of the weight-lambda(n+l) part of R_l with P_{n+l}(delta) mod M, the strict separation of lower and kernel modes, the three squarefree faces); non-blocking: Theorem 2 should state wt(A) <= D explicitly. This is the second, independent proof of Lemma P (the first: `h2i-rcollapse-family-astra-20260914.md`, complete-resonance subtraction and the ODE (S)); the marked-Laurent extension (H9) stays OPEN with the obstructions the note names. Status after review: PROVED HERE at scope.

14 September 2026. GPT-6 Astra Pro. **OPEN** for the universal marked-Laurent
terminal claim. **AUTHOR PROOF**, unreviewed, for the weighted polynomial-digit
pole lemma and uniform d=4 r-collapse under the audited chart inputs
(sections 1--4), consuming the reviewed Opus cone reduction. This is not
an independent review, a status promotion, an equality-order endgame or B>20.

## Working packet

TERMINAL CLAIM: U2's collapse statement for every marked corner and coprime
1<m<n, including the stated deg_z F=deg_z H^m and its intended d=4 instance
deg_r F=m. Section 5 separates these inequivalent degree statements. The
load-bearing polynomial obligation is Lemma P of the d=4 cone reduction.
ESTABLISHED: the audited d=4 root-projection/descent theorem at its scope;
the shifted root shape; the reviewed Opus cone reduction, sections 2--3;
the m=3 squarefree weights; H5/H6 only at
their stated, unreviewed scopes. No collapsed endgame is used.
FIRST GAP: extension of the polynomial-digit lemma to the marked Laurent
system: negative endpoint modes, nonpositive digit valuations and the
noncoprime effective root indices must be handled. Literal atlas z-degree
is not the sheared d=4 degree (section 5).
FALSIFIER: a retained lower/negative kernel canceling the critical digit;
a pole introduced in an A-adic digit; a valid pair satisfying all hypotheses
of Theorem 2. A local composition is not a full Keller counterexample.
FORBIDDEN INFERENCES: a truncated highest root mode = actual G; ignoring
kernel constants; finite cases = universal proof; coefficient-field
polynomiality = descent; the literal atlas degree = adapted collapse.
CHECK: `check_u2_universal_pole_lemma.py`; exact predictions precede tests.

## 0. Provenance and access

Initial input: `chris@f4a7170e6306b43710bd112899dd394e81ff406e`.
Delivery inputs refreshed at `chris@f1b81e9f108b15945a242693c8a9b94db95e2123`.
Read AGENTS, the shared preamble, U2/U1 packets, target, main PLAN, and:
`uniform-chart-reduction-and-n5-witness.md` section 1 and Complete remainder
structure; `m3-weighted-collapse-and-pole-endgame.md` sections 2,3,3b;
`controller-uniform/reviews/h2i-m5n7-sonnet.md`;
`h3-uniform-corner-residual-opus-20260914.md` sections 1--4;
`../../docs/audits/b16-two-route-audit-20260914.md` section 8.
H6 was read on `worker/h6-uniform-coverage-astra-20260914`, sections 3--7,
blob `b61a3dc12760f9f39e32505fcd60358862cefddd`; H5 on
`worker/h5-laurent-d6-astra-20260914`, sections 1--4,
blob `063e5a905b458b126afaab3fdacec6fdd78d756f`.
The initially absent `h2i-rcollapse-family-opus-20260914.md` landed during
this run: sections 1--4 and `controller-uniform/reviews/h2i-family-opus.md`
were then read at the refreshed pin (note blob
`340cd12c06a6bd8882ac63af2c48a6eda7853099`). The infinity-stratum repair is
present. Only the proved sections 2--3 are consumed; Lemma P is proved below,
not imported. At the final check the U1 worker branch existed but still had
no delivery commit/file; no U1 result is assumed.
Direct git cloning failed (GitHub DNS); delivery uses Git data objects
through the authorized connector. No repository-wide gate is claimed.

## 1. Polynomial A-adic digits, uniformly in m

Use the shifted d=4 coordinates and put

    t=rw, u=w(1+rw), v=w^2(1+rw), S=C[r,t,u,v].

This is the audited polynomial descent ring at c=1. Its slice description
also proves this equality directly: nonnegative slices are r^ell times
polynomials in t; an even negative slice is v^k times a polynomial in t,
and an odd negative slice is u v^k times a polynomial in t.
The shear w_old=w+r preserves S in BOTH directions: the images of t,u,v are

    t+r^2,  u+2rt+r+r^3,  v+3ru+(3r^2-1)t+r^2+r^4.

For the inverse put c=-r in the direct identities
`t -> t+rc`, `u -> u+2ct+c+rc^2`,
`v -> v+3cu+(-c/r+3c^2)t+c^2+rc^3`;
the coefficients are polynomial because c/r=-1. Thus no untransported descent assumption is
hidden in use of the shifted ring.

The complete shifted root has the form

    A=-v+a u+B1(r)t+B0(r),
    B1=br+d, B0=er^3+fr^2+gr+h.

**Lemma 1.** S is a free C[r,A]-module with basis 1,t,u. In particular every
F in S has a unique expansion sum_j D_j(r,w) A^j with polynomial digits
D_j=U_j(r)+V_j(r)t+W_j(r)u, deg_w D_j<3.

Proof. S=C[r,A,t,u], and direct multiplication gives

    t^2=-t+ru,
    tu=r(B0-A)+rB1 t+ra u,
    u^2=(1+ar)(B0-A)+(B0-A+arB1)t+(a+a^2r+rB1)u.

These identities prove spanning, with no division by r. For independence,
work over C(r). The w-degrees of A^j, t A^j, u A^j are respectively
3j,3j+1,3j+2, with nonzero leading coefficients; their highest terms cannot
cancel. Independence over C[r,A] follows by injection. QED.

Since P1=A and deg_w(F-A^m)<=3m-4, its expansion is necessarily

    F=A^m+sum_(d=2)^m D_d A^(m-d), deg_w D_d<3.             (1)

Every D_d is polynomial, for every zero stratum and every m. This is the
extra algebra needed before a uniform principal-pole argument; it does
not follow from fraction-field division alone.

## 2. A weighted pole theorem with all lower modes and kernels retained

Here the spectral degree b0 need not be three. Give r,w positive integer
weights a0,b0w. Suppose A is polynomial of w-degree b0, weight D, and under
r=z^a0, w=z^b0w y its leading form is z^D M(y), where M is squarefree of
degree b0. Suppose (1) holds with polynomial digits of w-degree <b0, and

    L_d=wt(D_d)<dD  (omit zero digits),
    G=[sum_(k=0)^n c_k F^(k/m)]_+, c_n=1, gcd(m,n)=1.

Here m>=2, n>m, the c_k are complex constants, and the branch has leading
term A^k. Projection is at w=infinity; no lower c_k is removed.
Assume wt J(F,G)<=S0.
If the digits are not all constants, set lambda=max_d L_d/d>0.

**Theorem 2.** These hypotheses are inconsistent whenever

    D+(n+m-1)lambda > S0+a0+b0w.                           (2)

If all digits are constants, G belongs to C[A] and J(F,G)=0.

### 2.1 Exact division and the weight filtration

All coefficients below lie in C(r). The hypothesis deg M=deg_w A means
that the leading w-term attains weight D; this is essential.
Ordinary division by A in C(r)[w] does not raise weight: a quotient lowers
weight by D and a remainder does not increase it. Indeed the leading
w-term of A has weight D, and each step of long division subtracts a
multiple of A whose other monomials have no greater weight than the term
being canceled. This also holds for rational coefficients in r, using
their degree at infinity.

Consequently every formal root combination has a unique proper tail

    T=sum_(ell>=1) R_ell/A^ell, deg_w R_ell<b0.              (3)

For a mode F^(k/m), expand A^k(1+sum D_d/A^d)^(k/m) and divide complete
numerators by A before taking weights. If a numerator originally belongs
to A^(-ell') and its quotient contributes at A^(-ell), ell' >= ell,
its weight is at most

    lambda(k+ell')-(ell'-ell)D
      =lambda(k+ell)-(ell'-ell)(D-lambda).                 (4)

For each fixed ell only finitely many binomial terms contribute: with
multiplicities j_d the numerator has w-degree <=(b0-1)sum j_d, whereas
its initial A-exponent is k-sum d j_d. To reach -ell requires
sum(d-(b0-1)/b0)j_d <= k+ell. Each coefficient on the left is positive.
Thus (3) is an exact formal construction, not a truncation assumption.
Since lambda<D, only finitely many terms can occur above any fixed weight.

The weight of (3) is exactly max_ell(wt R_ell-ell D). At a fixed weight,
if a finite sum of leading digits divided by M^ell vanished, multiply by
the largest denominator power and reduce modulo M. The last numerator
has degree <b0 and must be zero; descend in ell. Thus no hidden cancellation
between different denominator orders changes this maximum.

### 2.2 Remove, rather than discard, every resonant kernel

Set Q=sum c_k F^(k/m), T=Q-G and q*=S0+a0+b0w-mD.
Suppose T has leading weight q>q*, with proper rational coefficient R(y).
Direct chain-rule differentiation gives the leading bracket coefficient

    (m/a0) M^(m-1)(D M R'-q M'R).                          (5)

It must vanish because J(F,T)=-J(F,G). Squarefreeness implies that every
nonzero rational solution is R=C M^(q/D): compare logarithmic residues
at the simple roots of M, then at every other point. Hence q/D is an
integer; properness makes it -p for an integer p>=1.
Subtract C F^(-p/m) from T and from Q. Its polynomial w-part is zero,
so G and its bracket are unchanged. This strictly decreases the leading
weight. The weights are integers, and only finitely many exceed q*;
therefore finitely many such subtractions give

    T*=Q*-G, wt T*<=q*, Q*=Q+sum_(p>=1) eta_p F^(-p/m).      (6)

All eta_p are retained constants. This is the exact treatment of the
resonances that invalidates simply declaring every proper coefficient zero.

### 2.3 The critical digit and the finite no-gap argument

Let delta_d(y) be the leading angular coefficient of D_d if L_d=d lambda,
and zero otherwise. Choose a root alpha of M where not all delta_d vanish;
such a root exists because a nonzero delta_d has degree <deg M and M has
distinct roots. Define the monic depressed polynomial

    f_alpha(s)=s^m+sum_(d=2)^m delta_d(alpha)s^(m-d).

It is not s^m. Some coefficient a_ell=[s^(-ell)]f_alpha^(n/m),
1<=ell<=m-1, is nonzero. Here is the full no-gap proof: if all vanished,
p=[f_alpha^(n/m)]_+ would have tail O(s^-m), and the polynomial
m f_alpha p'-n f_alpha' p would also have degree <=-1, so would be zero.
Then p^m=f_alpha^n; coprimality forces f_alpha to be the m-th power of a
monic linear polynomial. Depression forces that polynomial to be s,
a contradiction.

Consider this ell in (3) for Q*. By (4), contributions reduced from a
higher denominator order have STRICTLY lower weight than lambda(n+ell).
Every lower positive or negative mode also has strictly lower weight,
because lambda>0 and its index k<n. Thus the leading remainder at that
weight, evaluated at alpha, is precisely a_ell: it is obtained by taking
the saturated digits in the defining binomial expansion and reducing
modulo M. In particular

    wt R_ell=lambda(n+ell),
    wt T* >= lambda(n+ell)-ell D
           >= lambda(n+m-1)-(m-1)D > q*,

where the last inequality is (2). This contradicts (6). If all D_d are
constants, the formal powers are scalar Laurent series in A; their
nonnegative powers give G in C[A], proving the final assertion. QED.

## 3. Uniform d=4 squarefree-face Lemma P

Assume the actual shifted descended d=4 normal form, and a cone cut has
established wt(F-A^m)<mD at one of the following weights. Then Lemma 1 and
uniqueness of division imply L_d<dD: at the largest candidate weight,
the leading expansion in powers of the degree-three M cannot cancel.
The complete source is J=-kappa(r+w), with kappa nonzero and weight a0.

    (a0,b0w)   D    M(y)                     nonzero branch
    (3,2)      9    e-y^3                    e != 0
    (2,1)      5    b*y-y^3   (e=0)          b != 0
    (3,1)      6    f-y^3     (e=b=0)        f != 0

Each displayed M is squarefree. Constant digits would give J=0, so the
actual nonzero source forces lambda>0. As nonconstant digits are
polynomials in positive-weight variables, lambda>=min(a0,b0w)/m.
Since n>=m+1, n+m-1>=2m. Inequality (2) is equivalent here to

    (n+m-1)lambda > a0-2b0w.

The right sides are -1,0,1; the lower bound on the left is respectively
4,2,2. Thus all three nonzero branches are excluded, uniformly in EVERY
coprime 1<m<n, not merely (5,7) or (7,10). No endgame hypothesis is used.

## 4. Consumer: uniform d=4 r-collapse, AUTHOR PROOF at the chart scope

The reviewed Opus Theorem 3.1 gives wt E<mD at (3,2) if e!=0. Section 3
excludes that branch. With e=0 its same theorem gives the strict bound
at (2,1) if b!=0, excluding b. With e=b=0 it gives the bound at (3,1) if
f!=0, excluding f. These are exhaustive successive zero/nonzero cases;
no genericity, finite cut table or positive-coefficient saturation is used.
Finally its repaired infinity stratum gives deg_r E<=m. Now A is linear
in r, so deg_r F<=m; the unique nonzero w^(3m) term (-r)^m attains equality.
Thus deg_r F=m for EVERY coprime 1<m<n under the audited descended d=4
chart and complete high-row hypotheses, including every family member
(2j+1,3j+1). The converse of Opus Corollary 3.2 and all collapsed endgames
are unnecessary here. The new step is section 2, not a new proof of the cuts.

**Necessary correction to the shorthand formulation of Lemma P.** Its
phrase "no nonconstant E with a tail of weight <=-D" is false when detached
from the full nonzero-source hypothesis. Take A=-rw^3-w^2+r^3 and

    F=A^5+A^3,
    G=A^7+(7/5)A^5+(7/25)A^3-(7/125)A.

Here E=A^3 is nonconstant, wt_(3,2)E=27<45, deg_r F=15, J=0, and the
tail of F^(7/5) starts (14/625)A^-1, of weight -D=-9. All A-digits are
constant. Theorem 2 retains this entire composition stratum and excludes
it ONLY through kappa!=0. It proves the needed full-source Lemma P, not
that stronger equation-free sentence. Likewise it does not prove the
unneeded bound wt E>jD/2; the smaller digit bound and kernel subtraction
replace that proposed route entirely.

## 5. Why this is not yet the universal marked-Laurent pole lemma

**Coordinate obstruction.** H6's literal map x=z w^(rho-1), y=w^-h preserves
x-exponents. The required nonzero original top monomial gives

    deg_z F=mU, deg_z H^m=m(r0+hL)=mu.

Thus the literal equality in U2 is equivalent to U=u; at the d=4 top corner
it merely says 4m=4m, without using the Jacobian. It is not deg_r F=m after
the root-coordinate shift and w_old=w+r. At H5 the cubic cover similarly
has literal degrees 18m and 18m. A generalized collapse invariant must
specify the adapted coordinate and the transported marked image first.
A shear of a genuine Laurent polynomial may introduce (w+r)^-h, which
is not in C[r,w,w^-1]; H6 section 4 already separates these chart issues.
No realizability assertion about a hypothetical U>u corner is made here.

**Effective-index obstruction, already at H5 (m,n)=(2,3).** H5 section 2's actual
high modes are F^(k/(3m)), with highest index 3n. Their effective degrees
are 6 and 9, not 2 and 3. The no-gap implication needed in section 2.3
is false for these indices: for any c!=0,

    f(s)=(s^3+c)^2, g(s)=(s^3+c)^3=f(s)^(9/6)

have ALL negative coefficients zero, although f!=s^6. Coprimality of
(m,n) does not imply coprimality of (3m,3n). This is an exact local
compositional control, NOT a solution of H5's full nonzero-Keller system.
It cannot be removed by checking more negative coefficients.

**Marked-tail obstruction.** H5 sections 3--4 have G=Q_+ + G_- with nonzero endpoint
modes. Hence Q-G=(Q-Q_+)-G_-, rather than the tail used in Theorem 2.
The extra endpoint block must enter the critical-digit comparison.
Laurent digits may also have nonpositive weight, so (4)'s lower-mode
separation cannot be asserted without a new valuation bound. Clearing
poles adds the Euler terms in H5 (6), not the bracket assumed above.

## 6. Computation and review record

Predictions P1--P10 are written in the checker before their tests. The
263 checks passed in 7.113 s under SymPy 1.14.0. No mathematical output
differed from a recorded prediction. An initial harness edit omitted the
new tests from main; that invocation was correctly counted as only 162
checks, then fixed and rerun. There was no failed mathematical assertion.
The final suite reconstructs the critical A-digits from the original
coefficients of F(w) by a differential recurrence and repeated multiplication
by COMPLETE A. It does not use (4) to compute those digits. At (5,7),(7,10)
it checks all three faces, every lower index from -(m-1) to n-1 and a
mixed-digit stratum; separate binomial convolutions and direct Wronskians
check the no-gap windows. H5 is checked from both literal maps, both
prescribed faces and the exact (6,9) identity, not from an assumed collapse.
These regressions are not the universal proof and not an independent
mathematical review. Sections 1--4 require hostile review before promotion.

## First gap

Universal U2 remains OPEN: construct an adapted marked filtration in which
the endpoint block is controlled and the effective-index composition above
is either excluded by the full nonzero source/descent or replaced by a
valid no-gap statement. The first failed transfer is section 2.3's
coprime no-gap implication at H5's effective (6,9), alongside the literal
versus adapted degree mismatch. The d=4 Lemma P and its cone-cut consumer
are AUTHOR PROOF at the audited chart scope; independent review is pending.
No fully marked, nonzero-Keller noncollapsed pair is exhibited.

## Controls

- Completion F=r^8+alpha*w, G=r^9+(9/8)alpha*r*w has the exact linear
  source but fails the descent divisor and H^m top form. Max's finite-row
  family likewise has a missing required top coefficient and nonzero later
  rows. Neither qualifies for Lemma 1 plus the Opus cut input.
- The descended n=5 witness has J=5r^2/8, not the full source. Its retained
  R2=r^2 is computed, not set to zero. The (32,48) near-Keller definition
  gives J11=486r^4 and J2(0)=-1683/8; the extreme-row definition has
  J2(0)=36(9tau-5), nonzero at BOTH roots of 6tau^2-5tau+324. These all
  fail the complete source equation actually used, not an invented cusp test.
- Jacobian-zero compositions, including nonconstant E above and the m=3
  nonzero A^-2 kernel, remain valid until kappa!=0 is invoked. Kernel
  subtraction in (6) retains rather than deletes their constants.
- P=x+y^16, Q=y+P^2 has J=1, not zero, but lacks the required normalized
  coprime chart data. Abhyankar's C=x^2*y*(y+1)^3, D=x*y*(y+1) has J=C,
  not the required low-weight source. The perfect-power inference used
  from the cone cut visibly needs that source, the top forms and gcd(m,n)=1.
- H5's f=(s^3+c)^2 is the exact effective-index falsifier. It defeats an
  unqualified Laurent extension of the no-gap step, not a full marked
  Keller system. The negative block and original polynomial support are
  never declared solved by this local identity.
