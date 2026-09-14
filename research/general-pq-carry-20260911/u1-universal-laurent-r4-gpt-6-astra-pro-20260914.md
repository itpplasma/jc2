# U1: two-ended root projections, rank strata, and complete Laurent moments

Reviewed 14 September (Claude Opus, independent, Fraction-based oracles from the definitions, all PASS; log `controller-uniform/reviews/u1-astra-opusreview.md`): CONDITIONAL-PASS: (H1) the AUTHOR PROOF at exactly its stated scope, the finite rank-stratified equivalence (4)+(8)+(9) with every mark retained, an explicit finite union of systems, not a closed count of endpoint constants per corner; (H2) the stronger corner-only two-projection form (6) with its closed pivot count is CONDITIONAL on an opposite-endpoint type per corner (ell = -a < 0 with A_- and its divisor data), which H6's (5)-(7) do not supply, as the controls K1 = R0 + y^4 and K2 = R0 + x y^8 in the same d=4 marked support prove (D_- = 4m and m); (H3) the d=4 dictionary conditional on the audited shifted-descent bridge; (H4) the H5 dictionary inherits H5's p = 4m -> 6m support hypothesis; sections 1-7 PROVED at those scopes; section 6's all-(m,n) pivot proof closes the first gap of the H5 review (the all-n rank claim there). Status after review: PROVED HERE at scope (H1); the corner-only form CONDITIONAL (H2).

14 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF** for the finite
rank-stratified normal form below. **CONDITIONAL** for the stronger
corner-only, two-root-projection version of U1: the opposite-endpoint
hypotheses in section 3 must be supplied. This distinction is essential.
No residual emptiness, pole lemma, r-collapse, or JC2 proof is claimed.

## Working packet

TERMINAL CLAIM: eliminate the high rows and negative block of every marked
H6 system, retaining all coefficient strata, and give an equivalent complete
finite residual system; identify exactly the additional hypotheses needed
for H5's homogeneous two-ended projection form and its closed pivot count.
ESTABLISHED: the literal marked chart and faces in H6 sections 2,3,6;
H5 sections 1--5 at its two-face scope; the audited polynomial high-row
and residue statements cited in section 7. The algebra used is reproved here.
FIRST GAP: the starting face alone does not fix the opposite valuation or
its leading coefficient, nor put its low block below the Keller source.
FALSIFIER: an omitted rational kernel, a low source row discarded as
homogeneous, a residual invisible to the proposed moments, or a lost mark.
FORBIDDEN INFERENCES: rational/Laurent membership = source descent; constant
rank from a generic minor; root-kernel denominator = spectral degree;
projections commute with a toric substitution; a fixed-corner test is universal.
CHECK: `check_u1_universal_laurent_r4.py`; source monomials and derivatives,
independent finite powers, exact pivot minors, residue pairings and controls.
Predictions are frozen in its header before its first execution.

## 1. An explicit spectral chart on the marked atlas

Use H6's labels: primitive normal (rho,-h), rho>h>=1, starting endpoint
(r0,s0), r0>s0>=0, face multiplicities e_i, and nonzero distinct lambda_i.
Put W=rho*r0-h*s0, and retain EVERY mark of H6 (5), all faces and bounds.
Besides H6's coordinates, introduce z=u*t, w=t. Then

    x=u*t^rho, y=t^(-h), (a,b) -> (a, rho*a-h*b),
    J_(u,t)(F,G)=-h*kappa*t^e, e=rho-h-1.                  (1)

The exponent map is injective; its inverse requires a>=0 and
b=(rho*a-j)/h to be a nonnegative integer, as well as the transported
rectangle and every other source inequality. These are retained, not
inferred from deck invariance. The determinant in (1) follows by direct
differentiation. The intermediate change has determinant t, so (1) is
exactly t times H6 (6), not a replacement of its multiplier by a constant.

Normalize the nonzero face scalars by target scalings, tracking kappa.
The full face (7) of H6 becomes

    F=A(u)*t^s + lower powers, A=R(u)^m, s=m*W,
    R=u^r0 product_i (u^h-lambda_i)^e_i, deg_t G=n*W.       (2)

In particular W>=rho, hence e<=s-2. This makes the HIGH rows homogeneous.
All lower exponents are bounded by the FINITE marked source support.
No claim about the sign of the lowest exponent follows from (2).

## 2. Complete high-row theorem, with the correct root denominator

Let K=C(u). More generally let F in K[t,t^-1] have degree s>0 and top A.
Define D=gcd(s,{ord_xi A: xi in P^1(C)}), v=s/D, and choose B^D=A in K.
If A is constant, D=s. Define T_k=[F^(k/D)]_{t>=0,infinity}, k>=0.
Then, for every finite Laurent G,

    [t^j]J(F,G)=0 for j>=s-1
      iff G_+=sum_(k=0)^floor(deg_bound(G)/v) c_k T_k, c_k in C. (3)

Proof. The omitted tail of each root begins at t^-1, so its bracket with
F has degree <=s-2. The same holds for any G_-. Conversely the highest
remaining d(u)t^j in G_+ contributes j*A'*d-s*A*d' to row s+j-1.
A nonzero rational solution satisfies d^s/A^j in C*. Taking orders at all
places proves v divides j. Conversely every such solution is c*B^(j/v).
Subtract that multiple of T_(j/v) and descend in j, including j=0.
This finite induction proves both completeness and uniqueness. It uses
no assertion that a projected coefficient is polynomial in u. QED.

For (2), distinct nonzero lambda_i and characteristic zero give

    gamma=gcd(W,r0,e_1,...,e_l), D=m*gamma, v=W/gamma,
    G_+=sum_(k=0)^(n*gamma) c_k [F^(k/(m*gamma))]_+,
    c_(n*gamma)=1.                                         (4)

This is the requested Nm with N=gamma, in this explicitly named chart.
It is NOT the deck degree h. The perfect power in (2) is a face INPUT;
we do not infer it from an eigen-Jacobian or from vanishing selected rows.
All lower constants, including compositions, remain. Polynomial/marked
membership and both face prescriptions for the entire sum remain equations.

Finite arithmetic: write F=A*t^s*U(t^-1), U(0)=1. For q rational,
U^q=sum b_l X^l is uniquely computed to any finite L by

    b_0=1, l*b_l=sum_(i=1)^l (((q+1)i-l) U_i b_(l-i)).       (5)

This is the coefficient identity U*(U^q)'=q*U'*(U^q). Equivalently use the
finite binomial sum in the nilpotent ring K[X]/(X^(L+1)). T_k needs only
L=v*k. Laurent F changes the length of U, not this proof or cutoff.

## 3. What the opposite endpoint does, and does not, supply

Suppose ell=ord_t F=-a<0, A_-=[t^-a]F nonzero. Set
D_-=gcd(a,{ord_xi A_-}), delta=a/D_-, choose B_-^D_-=A_-, and put
N_k=[F^(k/D_-)]_{t<0,zero}. For an allowed lower bound -b of G,

    rows j<-a-1 vanish iff
    G_-=sum_(k=1)^floor(b/delta) d_k N_k, d_k in C.          (6)

Proof. Each omitted nonnegative series has bracket valuation >=-a-1.
For a lowest term d*t^j, j<0, the coefficient in row j-a-1 is
j*A_-'*d+a*A_-*d'. Its rational kernel exists exactly when delta divides
-j, and then is C*B_-^(-j/delta). Subtract the corresponding N_k and
ascend through the finite negative exponents. Distinct lowest exponents
prove independence. This is a proof for every A_-, including repeated roots.
The number before marked constraints is floor(b/delta), not a universal
multiple of n. Every negative mark and every prescribed face still applies.

If ell=0 and F_0 is nonconstant, the lowest negative G term instead has
coefficient j*F_0'*d in row j-1. Thus G_-=0. If F_0 is constant, subtract
that constant from F for the LOW analysis; the bracket and high-row space
are unchanged. Now ell>0 is possible. Rows below ell-1 can contain the
source t^e, and (6) must not be applied as a homogeneous equation there.
Section 4 handles this case without a new hypothesis or an integration guess.

Already the d=4 starting-face envelope permits R0=x(x*y^4-1)^3 and
K_1=R0+y^4, K_2=R0+x*y^8. Both have the same top, strict strip and starting
face. In the spectral chart x=u*t^4,y=t^-1 their lowest terms are t^-4
and u*t^-4. For F=K_i^m, a=4m, D_- is respectively 4m and m. The pairs
(K_i^m,K_i^n) have J=0: they are controls for the HOMOGENEOUS endpoint
claim, not Keller counterexamples. They refute determining D_- from the
starting face alone. Also R0^m has no negative t powers at all. For actual
d=4 Keller pairs the audited shifted-descent bridge is an additional input.
Beyond d=4 the same issue occurs at (5,20): R0=x(x*y^5-1)^4 with added
y^10 or x*y^15 has respectively constant or u-leading bottom at t^-10.

## 4. Exact finite elimination on all strata (including a low source)

Here is an unconditional replacement when a corner-only endpoint type is
unavailable. This is a finite rank-stratified algebraic normal form, NOT a
claim of rank invariance. It keeps the low compatibility equations.

Let ell be the actual lowest exponent after the constant subtraction just
specified. It has only finitely many possibilities in the marked support.
Each ell-stratum sets lower rows to zero and splits by the first nonzero
coefficient of F_ell; constant/nonconstant F_0 is likewise an exact split.
Write G_-=g_fixed+sum_(q,j) x_(q,j) u^q t^j, using exactly the unfixed
negative marked monomials, including zero coefficients. Let d be their count.
Collect the coefficients of rows t^k with k<ell-1 of J(F,G_-); G_+ cannot
contribute there. For F=sum f_(p,i)u^p t^i, the matrix entry contributed
by one F monomial to column (q,j) is

    M_F[(p+q-1,i+j-1),(q,j)] += (p*j-i*q)*f_(p,i).          (7)

The right side b is -h*kappa*t^e-J(F,g_fixed) on those rows. The row set
includes the source slot, even if the left side has no monomial there.
Thus a zero row with nonzero forcing makes this stratum empty immediately.
This construction is also valid for ell=0 without subtracting a nonconstant.

For each rank r choose the lexicographically first nonzero r-minor M[I,J].
The stratum has that minor nonzero and all (r+1)-minors zero (and earlier
r-minors zero). For rank zero the equations read x=C and b=0. With free constants C
indexed by columns outside J, put, by the adjugate formula,

    x_J=M[I,J]^-1 (b_I-M[I,J^c] C),
    0=b_K-M[K,J] M[I,J]^-1 b_I, K outside I.               (8)

All entries are explicit finite functions of the marked corner and F data;
there are d-r endpoint constants on this stratum. The pivot block determinant
is the denominator; equivalently Gaussian pivots are ratios of successive
nonzero pivot minors after row/column permutations. No zero stratum is lost.
The omitted C terms in the second equation vanish by rank r. This follows
also directly by expanding each (r+1)-minor along its last row and column.
Conversely (8) solves ALL low equations. This proves exact elimination for
fixed F, with its compatibility conditions, on every stratum. An assertion
that d-r depends only on the original starting label would be stronger.

Combine (4), (8), the exact remaining marks/faces, and the moments below.
This is an explicit finite union of systems equivalent to L(c;m,n).
For the special two-ended strata, (6) computes the same kernel without
minor enumeration; H5 even makes the marked count closed (section 6).

## 5. Complete Laurent moment pairing and the actual source poles

After the endpoint steps Q=J(F,G)+h*kappa*t^e is supported in
L=ell-1 through U=s-2; any source outside this interval has already been
retained as a low compatibility equation. Zero boundary rows may be removed
only by a proof, e.g. L=0 for genuinely polynomial F,G. Over
E=C(u,A^(1/s)), for EVERY integer j=L+1,...,U+1 set

    I_j=Res_t(G F_t F^(-j/s)), Res_t=[t^-1] at infinity.

The product rule, including Laurent negative powers, gives

    d_u(G F_t F^q)-d_t(G F_u F^q)=-F^q J(F,G).

A Laurent derivative has zero coefficient of t^-1. Therefore

    Q=0 iff I_j'=h*kappa*Res_t(t^e F^(-j/s)) for all j.     (9)

For the converse write F^(-j/s)=A^(-j/s)t^-j(1+O(t^-1)). The j-th
pairing is A^(-j/s)Q_(j-1) plus coefficients of strictly HIGHER powers
of Q. Its square matrix on t^L,...,t^U is triangular with nonzero diagonal.
This proves completeness, including negative and zero indices, not just
necessity. The same argument works if L>U: all residual rows are absent.

With b_l(q) from (5), the exact right side is

    h*kappa*A^(-j/s)*b_(e+1-j)(-j/s) if e+1-j>=0, else 0.  (10)

It uses only the displayed finite coefficient. Put l=e+1-j>=0 and
P_j=A^l*b_l(-j/s). This is a polynomial in u: in the finite binomial
formula every denominator is A^k with k<=l. The source is exactly
h*kappa*P_j/A^(l+j/s). If P_j=0 it vanishes. Otherwise its pole orders are

    at xi: max(0, (l+j/s)*ord_xi(A)-ord_xi(P_j)),
    at infinity: max(0, deg(P_j)-(l+j/s)*deg(A)).            (11)

These are valuations normalized on C(u); multiply by the ramification
index for integer uniformizer orders on the coefficient cover. Thus all
finite poles lie over zeros of A, and their exact cancellations and the
point at infinity are retained. No generic estimate replaces (11).

Crucial denominator dictionary: D in (3) need not equal s in (9).
Using F^(-i/D) requires the entire index lattice i=j*D/s, not just integer i.
Alternatively use s-th roots throughout and impose coefficient-field descent
on the extra high modes. H5 has D=3m and s=6m: HALF-INTEGER i are necessary.
Neither dropping these indices nor dropping negative t powers is legitimate.
Moments need only finitely many unit coefficients: through deg_t(G)+s-j
for I_j, and through U+1-j for the pairing. A negative cutoff means zero.

## 6. H5 dictionary: exactly eight endpoint constants and eighteen moments

For (18,30), (rho,h)=(2,1), H6 has x=z*w,y=w^-1 and multiplier -kappa/w.
The transition z=u*v,w=v gives x=u*v^2,y=v^-1 and multiplier -kappa.
This is H5's symplectic chart, NOT its separate threefold cover.
The two source inequalities become

    -3h0<=j<=6h0, max(0,ceil(j/2))<=i<=6h0+2j

for h0=m,n. The two faces give B=u(u-lambda)^5, e0=-4c^3,
A=B^(3m), s=6m, A_-=e0^(3m), ell=-3m. Thus D=D_-=3m, v=2,
and (4),(6) are literally H5's T_k,N_k, k<=3n. The top constants at
both ends are one. Every other constant remains.

For a negative row j=-3n+l, 0<=l<=3n-1, its i-range is 0..2l, and the
polar face fixes its coefficient at i=2l. There are (3n-1)*3n unfixed
negative coefficients. For l=1..3n-1, i=1..2l-1, choose the coefficient
of u^(i-1)t^(j-3m-1) in J as pivot row. Lower-triangularity follows since
all other F powers are greater than -3m; the diagonal is 3m*e0^(3m)*i.
There are (3n-1)^2 pivots, leaving 3n-1 constants. The normalized unit
at zero has coefficient degrees <=2l, so each N_k obeys every negative
mark; N_(3n) supplies the fixed polar face, and N_1,...,N_(3n-1) are
independent solutions by their distinct bottom exponents. This proves the
rank upper bound as well, on all c!=0 strata, and no low compatibility.
At (2,3) the minor is 64 square with determinant

    (6*e0^6)^64 product_(l=1)^8 (2l-1)!.

The residual interval is -7..10, and (9) has the eighteen indices -6..11,
with diagonal B^(-j/2), exactly H5 (14)--(15). All nonnegative G marks and
BOTH faces still remain. I_1'=kappa/sqrt(B), and with
N=2u(u-lambda)(2u-3lambda)/(3lambda^2), direct differentiation gives
N'-(B'/2B)N=1. Thus this source has the rational primitive N/sqrt(B);
it is not an emptiness certificate. Pole clearing gives the Euler terms
v J(U,V)+3m U V_u-3n U_u V=-kappa v^(3m+3n+1), as in H5 (6).

## 7. Audited polynomial d=4 dictionary, without commuting projections

H6 at (rho,h)=(4,1) gives x=z*w^3,y=w^-1. The audited bridge supplies
r=xy^3-c*y, hence z=r+c/w, determinant one. Thus J_(r,w)=-kappa*w.
When that bridge proves F,G polynomial, the negative block is EMPTY.
Its polygon gives deg_w F=3m, leading (-lambda)^(3m)r^m, and deg_w G=3n.
Applying section 2 in THESE coordinates gives D=m, step 3, and precisely
G=sum_(k=0)^n c_k[F^(k/m)]_+, c_n=1. The residual interval is 0..3m-2.
The cutoff, descent of projections and resonances 3,6,...,3m-3 are the
scoped statements in `uniform-chart-reduction-and-n5-witness.md`, section 1
and its reduction theorem, and `external-uniform-finite-tail-and-toric-
chart-reduction.md`, sections 2--4. The source and marked ring are unchanged
by the tracked shift; we do NOT claim the two positive-part operators commute.

After the additional shear w_old=w+r and the separate r-collapse hypothesis,
the affine spectral change s0=M(w)r+T0 gives the audited m-1 moments of
`finite-moment-coordinates-all-m.md`, sections 1--2, and the high-source
exception at m=2 of `s-coordinate-reduction.md`, section 2. More generally
H3 section 4 requires max(m-1,b-1) rows and extra high ODEs for b>m.
None of these collapsed assertions is used to prove the Laurent theorem.

## 8. Validation and provenance

Input files: the U1 packet and preamble, H6 sections 2,3,4,6; H5 sections
1--6; the four audited/recorded notes named above; and H3 at its explicit
conditional scope. The dashboard reports H5/H6 conditional review and
integration, but the named review paths returned 404 through the connector;
no independent review of this note or fresh verification of those logs is
claimed. All chart, endpoint and moment identities used here are reproved.
The worker was created off chris@60880171814b9dea67882dbd0ab000dec0ca2fed;
delivery is based on chris@f1b81e9f108b15945a242693c8a9b94db95e2123.
Direct cloning failed DNS. The standalone checker is the worker gate;
the controller must run the repository-wide gate on integration.

The corrected first complete replay passed 218 checks, SymPy 1.14.0,
1.403 seconds. These include independent original-source derivatives,
a complete polynomial coefficient-space rank test at d=4, every H5 high
mode at two exact first-derivative jets, the symbolic 64-pivot minor and
all eighteen moment derivatives. The jet tests do not prove universality;
sections 2--5 contain the proofs. No Groebner basis or modular test was run.

Prediction deviation: the initial run stopped at the symbolic Euler test
because expand/cancel left t*t^a*t^b and t^(a+b+1) uncombined. Independent
simplification gave zero; adding powsimp repaired only the oracle's equality
test. No mathematical prediction was contradicted. P9 was recorded before
adding the direct-series pole checks: all finite and infinity orders and
the independent factorization of the H5 high kernel matched. The final
checker passed 249 checks in 3.528 seconds, still under the 55-second cap.

## First gap

For the STRONGER reading of U1 as a corner-only homogeneous two-projection
normal form: derive an appropriate opposite-endpoint type from actual Keller
hypotheses, or prove the compatibility/rank strata in section 4 simplify as
required. H6 (5)--(7) alone do not do this; section 3 gives explicit controls.
The issue is already visible in the raw d=4 atlas and is separately repaired
there by the audited bridge; (5,20) is an explicit next-corner instance.
The rank-stratified finite equivalence (4),(8),(9), with marks, has no missing
algebraic implication. It is not a proof of uniform rank or residual emptiness.

## Controls

Every control retains its full bracket and its source mark. Composition
controls pass the homogeneous endpoints but fail kappa!=0; they prohibit
dropping constants. The completion f+alpha*w has an original y^-1 term and
fails descent, not the rational endpoint lemmas. Max's finite-row family
fails the stipulated leading form, so cannot justify truncating to our rows.
The (32,48) near-Keller control keeps J_11=486r^4; the extreme-row control
keeps J_2(0)=36(9*tau-5), even at both roots of 6tau^2-5tau+324.
Automorphisms P=x+y^n,Q=y+P^k keep J=1 under the exact chart determinant
and are not excluded for having Laurent poles. The Abhyankar pair
C=x^2 y(y+1)^3,D=xy(y+1) has J=C, not a constant; no perfect-power claim
is drawn from it. The checker replays these named mechanisms explicitly.

Checker SHA256: `e8473a4d43711fa858707873571ba3b463c05aca6e056745e62cba46579b094e`.
