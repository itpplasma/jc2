# R8-8: sourced two-column lifting and the full b=8, Q=1 exclusion

AUTHOR PROOF, awaiting independent review. Work over an algebraically closed
characteristic-zero field, with the ENTIRE unmarked R4 envelope (8.1)-(8.2)
and an actual nonzero-source profile; every coefficient zero stratum is
retained. The general lifting theorem applies to every admissible label.
The exclusion theorem is specifically
(b,a,c,e,P,Q,K,L,m,n)=(8,2,5,1,5,1,3,8,5,13), with source
J(F,G)=chi*(r+sigma*v+tau)^6, chi*sigma!=0, and ARBITRARY tau, including zero.
No additional literal-descent marks are needed: exclusion of the larger
unmarked system excludes its marked subsets. The all-K/all-Q mission is OPEN.

## Working packet and dependencies

TERMINAL CLAIM: exclude all K>=3 R4 completions, uniformly in Q.
ESTABLISHED: reviewed R4 sections 5-8; the R8 exact gauge slice and complete
bounded kernel on this worker branch (AUTHOR PROOF, not promoted).
FIRST GAP addressed: turn the complete tangent producer into a sourced
nonlinear elimination without losing complementary equations or zero strata.
FALSIFIER: a full polynomial completion at the stated fixed label; a discarded
coefficient outside the recorded compatibility ideal; a nonunit profile pivot.
FORBIDDEN: infer all Q from cases; injectivity implies inconsistency; a tangent
integrates; fixing tau!=0 removes tau=0; a generic profile represents all roots.
CHECK: checks/check_r8_alpha1_b8_q1.py, with helper
checks/r8_alpha1_exact_arithmetic.py. Every source and face identity is computed
from definitions; no Groebner basis or floating-point arithmetic is used.

References, all under research/general-pq-carry-20260911/:
- r4-alpha1-residual-emptiness-gpt-6-astra-pro-20260914.md, sections 5-8;
- r6-alpha1-completion-gpt-6-astra-pro-20260915.md, Theorem 1;
- r8-alpha1-gauge-slice-gpt-6-astra-pro-20260916.md, sections 2-3;
- r8-alpha1-complete-kernel-gpt-6-astra-pro-20260916.md, Theorem 4;
- r8-alpha1-centralizer-rank-gpt-6-astra-pro-20260916.md, Theorem 5.
The last two were already on the branch at entry and are NOT reproved here.
The sourced construction below does not depend on the unpushed quadratic-module
followup. No assertion about all-Q CI, MR, or a C_d dictionary is made.

## 1. Exact sourced lifting with at most two residual columns

Use R=bQ+P, s=b-2, rho(r)=R, rho(v)=-Q, and
P(m+n)=R(s+1)-Q. Write F0,G0 for the fixed face, with
J(F0,G0)=chi*r^s. Coefficients have deficits

    wt(f_ih)=Pm-R*i+Q*h, wt(g_ih)=Pn-R*i+Q*h,
    wt(sigma)=R+Q, wt(tau)=R.

At deficit w>0, suppose all lower components have been reconstructed, with
EVERY compatibility equation retained. The complete Jacobian equation is

    L_w(deltaF,deltaG)=f_w,
    L_w=J(deltaF,G0)+J(F0,deltaG),                          (1)

where f_w is the source component minus the full sum of brackets of previous
components whose deficits add to w. No row prefix is asserted sufficient
without a contradiction from its actual equations.

**Theorem 1 (sourced two-column reduction).** The entire bounded solution
problem (1) is equivalent to an affine system with at most TWO unknowns,
after triangular elimination by nonzero integer pivots. All complementary
coefficient equations must be retained. If profile-dependent pivots in the
two-column system are not units, their rank strata must be retained too.
The statement includes zero and negative Euler weights and both e strata.

Proof. Set I=integral f_w dr, with zero r-integration constant. The form
omega=deltaF*dG0-deltaG*dF0 satisfies d omega=f_w dr wedge dv. Thus

    omega=I dv+dH,
    deltaF=(F0_r I+J(F0,H))/(chi*r^s),
    deltaG=(G0_r I+J(G0,H))/(chi*r^s).                     (2)

Conversely (2) satisfies (1) as a rational identity, by differentiation.
A polynomial closed one-form has a polynomial primitive: integrate its
r coefficient at v=0, then its v coefficient; closedness checks both
partial derivatives. Therefore every bounded solution is obtained this way.
H is unique modulo constants and may be chosen homogeneous of weight
Omega=P(m+n)-w. No division by Omega is used.

The complete coefficient bounds imply

    deg_r H <= m+n-1, deg_v H <= b(m+n)-1.                 (3)

Indeed omega_r has r degree at most m+n-2. Both omega_v and I have v degree
at most b(m+n)-2; the source is smaller. Integrating gives (3). Constants
are removed, including in the Omega=0 case.

Enumerate every r^j v^h in (3) with R*j-Q*h=Omega, in decreasing h. Its
highest transverse contribution to F0_r I+J(F0,H) has coefficient

    m*(h-b*j), at r^(m+j-1) v^(bm+h-1).                  (4)

For h>0 this is forbidden by deg_v deltaF<bm. When h!=bj, its cancellation
fixes H_jh uniquely with the nonzero INTEGER divisor m*(h-bj). Lower face
terms have lower v degree, so this elimination is triangular. At most one
positive-h index has h=bj, and at most one has h=0. Only their two
coefficients can remain free. This is the inhomogeneous counterpart of
Theorem 4 of the complete-kernel note, not an assumption about generic rank.

Test EVERY coefficient of both numerators in (2) for divisibility by r^s,
for the r and v upper bounds, and for the exact target-gauge slice. These
are affine equations in the at most two remaining coefficients; their
matrix depends only on the face. The lower support bound follows from the
prescribed homogeneous deficit. Conversely satisfying all these tests gives
precisely a bounded polynomial solution of (1). This proves equivalence.
After solving a two-column pivot, removing a forbidden term is justified
only modulo its retained compatibility equation, not as a literal deletion.
Induction in w gives exact reconstruction modulo the full retained ideal. QED.

This theorem compresses the actual nonlinear problem, not just its tangent
space. It does NOT assert that a resulting compatibility ideal is a unit
ideal. The fixed-label certificate below supplies that missing assertion in
one complete sector.

## 2. All profiles at b=8, Q=1; justified normalizations

The face is

    F0=r^5 v^40+x1 r^4 v^27+x2 r^3 v^14+x3 r^2 v,
    G0=sum_(j=0)^8 beta_j r^(13-j) v^(104-13j),
    beta_j=[u^j](1+x1 u+x2 u^2+x3 u^3)^(13/5),
    beta9=beta10=0, chi=275 beta11!=0.                    (5)

Epsilon is removed by the two target rescalings already specified in the
quadratic-module followup, or directly by F -> epsilon^-m F and
G -> epsilon^-n G with x_h -> epsilon^(-hQ)x_h. This is an equivalence
with an invertible epsilon parameter, not a normalization of a profile root.

One may set x1=1, but only after checking x1=0. More generally, for either
K=3 family, 2<nu=n/m<8/3. If x1=0 and x3!=0, the two gap equations read

    0=binom(nu,3)*x3^3+4 binom(nu,4)*x2^3*x3,
    0=binom(nu,5)*x2^5+6 binom(nu,4)*x2^2*x3^2.

The first forces x2!=0 and x3^2=-(nu-3)x2^3. The second then has nonzero
factor x2^5*nu*(nu-1)*(nu-2)*(nu-3)/120 times (86-29nu). It would require
nu=86/29>8/3. Thus x1!=0; no zero middle stratum was silently removed.

Choose zeta with zeta^P=x1 and substitute
r -> zeta^-b r, v -> zeta v. The top t=rv^b is unchanged and x_h becomes
zeta^(-Ph)x_h. The source parameters become

    chi -> zeta^-C chi, sigma -> zeta^(b+1) sigma,
    tau -> zeta^b tau, C=b(b-1)-1.

Every support and top row is preserved. Sigma stays nonzero and tau=0 stays
zero. We do NOT subsequently set tau=1. The certificate even keeps sigma as
a variable, avoiding a second normalization.

Put x=x2,z=x3 after x1=1. Clearing nonzero rational constants in beta9,beta10
gives the following exact polynomials:

    f9 = 43750*x^4-125000*x^3*z-70000*x^3+262500*x^2*z
         +35700*x^2-375000*x*z^2-105000*x*z-7480*x
         +312500*z^3+87500*z^2+11900*z+561;
    f10 = 218750*x^5-1312500*x^4+4375000*x^3*z+1487500*x^3
         -4687500*x^2*z^2-5250000*x^2*z-654500*x^2
         +6562500*x*z^2+1785000*x*z+126225*x
         -3125000*z^3-1312500*z^2-187000*z-8976.             (6)

The exact resultant E(x), primitive with positive leading coefficient, is
squarefree of degree 15. The last nonconstant subresultant is a(x)z+b(x),
and gcd(a,E)=1. Thus EVERY common zero of (6) has z=Z(x)=-b/a modulo E.
Conversely substitution gives f9=f10=0 modulo E. The checker recomputes (6),
the subresultants, the gcd, and this converse from binomial expansion.
These determinant/Euclidean operations are not a Groebner basis calculation.
The linear-subresultant consequence follows from its polynomial combination
of the two input rows; the nonzero constant leading z coefficients cause
no degree-loss exception.

Consequently computations may be made in the ENTIRE finite etale algebra

    A=Q[x]/(E), z=Z(x),                                   (7)

without asserting that E is irreducible or selecting one root. For arithmetic
only use theta=983150*x: its transformed monic polynomial is integral.
The inverse of every coefficient used below is verified in (7). All 15
roots and every possible component are therefore retained. E(0)!=0 checks
x2=0 explicitly. Full face differentiation verifies (5) in (7).

## 3. Exact finite sourced calculation and four necessary equations

Use the R8 gauge slice F_00=0 and G_00=G_(5,40)=G_(10,80)=0. It preserves
all ties and the full source; four target-gauge parameters can be restored.
Theorem 1 applied to every weight 1..43 gives seven free parameters at
weights 5,10,12,20,25,30,35. There is exactly one retained compatibility at
each of 39,40,41,42,43 and none at earlier weights.

For a checkable normalization of those parameters take these actual G
coefficients, in the same order:

    p=G_(12,96), q=G_(12,101), H=G_(12,103), u=G_(11,98),
    V=G_(11,103), W0=G_(10,95), Z0=G_(10,100).             (8)

The conversion from the Hamiltonian parameters to (8) is triangular with
unit pivots in (7). Its inverse and all original coefficient bounds are
checked exactly. Let E39,...,E43 denote the reconstructed compatibility
polynomials, normalized as in the accompanying JSON evidence.

Here is the compact, decisive output. There are units c_*,d_* in A and
coefficients a_*,b_* in A such that

    E40=S^2 H-h0 S T^2,
    E41=p H^3+c_* S^2 T,
    E42=H Wbar+d_* S^3,
    E43=T Wbar+a_* S p H^2+b_* T^2 p H,                  (9)

where S=sigma,T=tau and Wbar is a POLYNOMIAL in the seven parameters
and S,T. In particular defining Wbar=(E42-d_*S^3)/H is exact polynomial
division, not localization at H. No value of q,u,V,W0,Z0 is discarded.
The exact identities in A are

    h0=19426628/461681,
    alpha=a_*c_*/d_*=-230463618/20622277,
    beta=b_*c_*/d_*=353727426360/3504200761.               (10)

The checker independently differentiates the rational lifts BEFORE forbidden
terms are removed and checks (1) coefficient by coefficient. Every removed
coefficient is verified to belong to the retained compatibility ideal at
that weight. It then checks the complete identities (9), not just the shown
coefficients. In particular all nuisance terms cancel in
H E43-T E42. This is an exact characteristic-zero calculation on (7), not
interpolation from modular experiments.

Define P0=p/c_* and W=Wbar/d_*. Every completion gives a solution of

    f0=S^2 H-h0 S T^2=0,
    f1=P0 H^3+S^2 T=0,
    f2=H W+S^3=0,
    f3=T W+alpha S P0 H^2+beta T^2 P0 H=0.                (11)

All roots are covered since c_*,d_* are units. Surjectivity onto arbitrary
P0,W is neither asserted nor needed: (11) is a necessary system, and its
whole nonzero-S locus is empty. E39 is retained during reconstruction but
is not needed by the final four-equation obstruction.

## 4. A polynomial certificate that keeps every translation stratum

**Lemma 2.** For any nonzero rational h0 and alpha,beta with

delta=1+alpha+beta/h0 != 0, the four polynomials in (11) satisfy S^8 in
(f0,f1,f2,f3). No inversion of T,H,P0 or W is used.

Proof. Direct polynomial expansion gives

    L=S H f3-S T f2-(alpha+beta/h0)S^2 f1
                         +(beta/h0)P0 H^2 f0
     =-delta S^4 T,

    delta S^8=delta S^5 f2-delta S^3 W f0+h0 T W L.       (12)

These two displayed identities are the complete cofactor certificate. QED.

For (10), exactly

    delta=-200375112761/25766741947 !=0.                 (13)

**Theorem 3 (full fixed-sector exclusion).** The entire unmarked R4 completion
system at b=8,P=5,Q=1,m=5,n=13 has NO solution with chi*sigma!=0, for any
tau, any nonzero epsilon, and any profile root. In particular it has no
solution for the original source r+v+alpha at ANY alpha.

Proof. The support/gauge/profile normalizations preserve every solution.
Sections 2-3 give (11) for any such solution. Equations (12)-(13) force
S^8=0, contradicting S=sigma!=0. Restoring the gauge, epsilon and x1 scaling
cannot create a solution. This excludes all zero and nonzero translation
strata simultaneously, not by assuming a generic nonzero translation. QED.

## 5. Validation, limitations and the remaining mission

The standalone Python/SymPy checker recomputes the all-root algebra, every
sourced block through 43, all discarded-coefficient ideal memberships,
the coordinate reconstruction, the unit inverses and both cofactor identities.
All arithmetic is rational or exact in (7). The shared-denominator helper
uses Python integers and SymPy Euclidean inversion; no compiled helper is
required. The exact JSON annex records the complete five rows and profile
polynomials, so it can be independently replayed without trusting a prose
transcription. Run from repository root:

    python3 research/general-pq-carry-20260911/checks/check_r8_alpha1_b8_q1.py

Optional --write-certificate PATH regenerates the full UTF-8 evidence.
Final standalone validation: 978 exact checks in 16.629 seconds.
No repository-wide gate or independent referee pass has been run here.

Preliminary modular reconnaissance at Q=3 exhibits the same four-equation
mechanism after polynomial regrouping of nuisance parameters. This is NOT a
characteristic-zero Q=3 proof, nor a uniform-Q identity. The first gap is now:
prove the necessary map to (11), with a nonzero delta, for every remaining Q
and every other K>=3 label, or construct a different complete obstruction.
Theorems 1 and 3 do not supply that uniform map. The b=4 K=3 type, b=8 Q>1,
and K>=4 remain unexcluded by this delivery. Neither CI nor MR is claimed.

## Controls and prediction audit

Executed from definitions: triangular automorphism (Jacobian 1), zero-Jacobian
compositions, and Abhyankar's C=r^2 v(v+1)^3,D=r v(v+1), with J(C,D)=C.
None has the required full nonzero sixth-power source and profile. Also the
translated core F=(r+v+1)^2 v,G=(r+v+1)^5 has exactly the sixth-power source
but fails the required tops/ties; it prevents a source-only overclaim.
The archived f+alpha*w, Max finite-row, (32,48) and extreme-row coefficient
lists were NOT replayed. They are hypothesis audits: this proof uses the
specific complete b=8,(5,13) support and every coefficient at each processed
weight, never local descent assumptions or acceptance by a row prefix.
A prefix is used only to produce the explicit contradiction (12).

Exploratory arithmetic failures: naive full-row exact elimination and naive
rational coefficient arithmetic exceeded the time cap and were abandoned;
an initial scalar-string coercion was fixed. Shared-denominator integer
arithmetic reduced the exact replay to well under 60 seconds. These are
implementation failures, not evidence for emptiness. A speculative attempt
to force an early Q=3 kernel variable to vanish failed: those extra rows were
multiples of an existing equation, and that inference was discarded. The
final fixed-sector proof uses none of these failed steps or modular guesses.
