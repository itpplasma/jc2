# R8-2: residual maximal rank, specialization, and failed comparison models

**Hypotheses and status.** Throughout, the residual rows are those of the FULL corrected normalized GGV equation, over characteristic zero, with monic q of degree d, q'(0)=0, q(0)=c=mu_3, A(0)=-c^2/4, A'(0)=b=mu_2, and deg A=2d. All free
coefficients, all zero strata, both c strata, and BOTH leading roots are retained. Statements quantified over d assume d>=4 and are made separately on both leading-root field components. All results proved in this note have status **AUTHOR
PROOF**; no independent referee or repository gate has been run. The uniform maximal-rank theorem is NOT proved here.

Branch: `worker/r8-maximal-rank-gpt-6-astra-pro-20260916`. Publication base: main `4a98d94ac3fbdbed7f4b4995c687e3870386e9bc`, reconciled with the pre-existing worker tip `b2fdd1753cd6db48f1065bae09cf5f3b3f96b9ce` in merge
`516c571ebaa10f6175f3b0e04bd07a9ee2ab087d`. This supplemental package preserves all six existing worker files. The earlier read-only fallback was not a push; publication now uses the GitHub connector with complete UTF-8 text.

Checker: `check_r8_resj_maximal_rank.py`, self-contained, no repository imports and no Groebner bases. The completed default run has 79 PASS, zero failures, 23.238 seconds internally on the publication replay, including both split residues
for d=5. The earlier completed run took 22.907 seconds internally (23.884 seconds external wall time). The checker enforces a 58-second POSIX deadline. An internal expansion oracle is not an independent model review.

    TERMINAL CLAIM: for every d>=4 and each leading root, assuming CI_d,
      every canonical tail row R_k acts with maximal rank in every
      weight on S_d/(R_2d,...,R_(k-1)).
    ESTABLISHED INPUTS: the reviewed R5 exact residual presentation;
      the R6 Koszul identity and its review; R7 full-I4 Hilbert/Betti
      and apolarity notes, at their stated AUTHOR PROOF scopes.
    PROVED IN THIS DELIVERY: exact MR_4 and MR_5; a uniform
      specialization-lifting theorem; conditional CI consequences;
      a formal all-d factorization; explicit failed comparison models.
    FIRST GAP: no proof that the canonical tail Macaulay minors
      specified in section 10 are nonzero for every d and every weight.
    FALSIFIER: a failed definition-derived rank or contraction check;
      a canonical tail map of rank below the stated minimum.
    FORBIDDEN INFERENCES: finite ranks as an induction; modular
      deficiency as characteristic-zero deficiency; socle cutoff as
      Hilbert-series equality; a comparison ring as the actual ring.

## 1. Sources, ownership, and the exact object

Paths in this note are relative to `research/general-pq-carry-20260911/` unless stated otherwise.

Read on main: `AGENTS.md`, `PLAN.md`, `packets/preamble.md`, `r5-resj-miner-astra-20260914.md`, `t9-resj-module-membership-20260915.md`, `r6-resj-origin-support-astra-20260915.md` and its review
`controller-uniform/reviews/r6-resj-origin-support-astra-opus.md`, `r7-resj-hilbert-betti-gpt-6-astra-pro-20260915.md`, and `r7-resj-apolarity-gpt-6-astra-pro-20260915.md` with its checker. The current worker branches were listed before
work. The handoffs directory was checked; its global-connection square-class handoff was read and does not supply a maximal-rank theorem.

Publication reconciliation also read `controller-uniform/reviews/r7-resj-structure-lanes-opus.md` on main and `controller-uniform/handoffs/r8-maximal-rank-to-ci-apolarity-20260916.md` on the existing worker branch. That main review
validates only its stated R7 scopes, not the new R8 theorems. The existing R8 notes `r8-maximal-rank-d4-certificate-20260916.md`, `r8-weighted-first-defect-20260916.md`, and `r8-froberg-does-not-imply-stepwise-mr-20260916.md` are
complementary AUTHOR PROOF inputs. In particular MR_4, the CI-alone implication and the finite rank contract were already proved there: their appearances below are self-contained calibrations, not additional novelty claims. The new content
of this supplement includes the flat-prefix lifting proof, the complete MR_5 replay and the comparison-model obstructions. The first-defect theorem gives a lexicographic lower bound, not the unconditional coefficientwise bound left
unclaimed in Section 7. The existing counterexample also shows that a final Hilbert match does not imply all intermediate maximal ranks for arbitrary weighted rows; no such reverse implication is used in this supplement.

The first-three-row d=4 CI and the full-I4 Hilbert function are PRIOR work, not discoveries claimed here. The R7 apolarity work supplies the appropriate inverse-module language; the full residual quotient is not a one-generator inverse
system. The present computation reproduces the CI as a calibration and then verifies the SEQUENTIAL maps. The d=5 modular profiles were also anticipated by the controller; the new proof step is their complete, locally replayed
specialization-to-characteristic-zero argument. Nothing here duplicates the running geometric connection lane or claims its hypotheses have been discharged.

Let

    S_d = K_d[q_1,...,q_(d-2),c],
    wt(q_r)=r, wt(c)=d,
    K_d=Q[w]/(w^2-3d), lambda=(3+2w)/(12-16d).

If 3d is a square, K_d is a product and every statement is interpreted on each rational factor. Otherwise it is a field and both characteristic-zero embeddings are covered by field arithmetic. The leading equation is

    (6-8d) lambda^2 - 3 lambda + 3/8 = 0.                 (1)

Set

    q=y^d+sum_(r=1)^(d-2) q_r y^(d-r)+c,
    a=[y^2]A, mu_1=-ca/3, mu_0=ba/3,
    H=cq/4-by/6.

The defining error polynomial is

    E=6(A-q^2/4+H)^2-4yAA'-6H^2
        +byq^2-3mu_1 y^2q+6mu_0 y^3.                    (2)

The reviewed R5 descending solve determines A from the high rows, with A_(2d)=lambda, A_0=-c^2/4 and A_1=b. In particular the b solve includes b's occurrences outside A. Define EVERY remaining row by

    R_e=[y^(4d-e)]E, 2d<=e<=4d-4,
    J_d=(R_(2d),...,R_(3d-2)), I_d=(R_(2d),...,R_(4d-4)). (3)

The checker constructs (2) directly, solves the unit high pivots, and checks that every coefficient outside y^4,...,y^(2d) vanishes. It also independently forms the expanded identity

    E=6A^2-3Aq^2+3q^4/8+3cAq-3cq^3/4-4yAA'
        -2byA+3byq^2/2+ca y^2q+2ba y^3.                 (4)

Thus the asserted residual window is checked, not silently truncated. No free coordinate c or q_r is inverted.

## 2. What CI_d already proves, without maximal rank

**Proposition 1 (AUTHOR PROOF, every d>=4, CONDITIONAL on CI_d).** If the d-1 displayed generators of J_d form a regular sequence, then B_d=S_d/J_d is Artinian with

    P_d(t)=Hilb(B_d,t)
      = product_(e=2d)^(3d-2)(1-t^e)
        /((1-t^d) product_(r=1)^(d-2)(1-t^r)),            (5)
    S=d(2d-3),
    length(B_d)=(3d-2)!/((2d-1)! d (d-2)!) .            (6)

Its socle is one-dimensional in weight S. In particular

    b^(d-1) in J_d,                                     (7)
    q_r^(floor(S/r)+1) in J_d,
    c^(2d-2) in J_d.

Consequently CI_d ALONE gives V(I_d)={0}, and hence the reviewed residual dictionary's consequence b in rad(I_d). MR_d is not an additional prerequisite for this consequence.

Proof. The homogeneous Koszul resolution gives (5). There are d-1 variables and d-1 regular generators, so the quotient has dimension zero. The top degree is the sum of equation weights minus the sum of variable weights:

    sum_(e=2d)^(3d-2)e - (d+sum_(r=1)^(d-2)r)=d(2d-3).

The last term of the minimal Koszul resolution, or its dual, gives the one-dimensional socle. Evaluating the ratio at t=1 gives (6). Finally wt(b)=2d-1 and

    (d-1)(2d-1)=S+1.

Every component above S is zero, proving (7) and the variable-power claims. The generators are positive-weight homogeneous, so the origin is a zero; all variable powers belong to J_d, so it is the only zero. Since J_d is contained in I_d,
the same holds for I_d. QED.

This is NOT a fixed-exponent certificate. Its exponent grows with d. An exact finite cofactor system, when CI_d is available, is

    b^(d-1)=sum_(e=2d)^(3d-2) U_e R_e,
    U_e=sum_(wt(alpha)=S+1-e) u_(e,alpha) x^alpha,
    x=(q_1,...,q_(d-2),c).        (8)

Equating every monomial coefficient of weight S+1 is a finite linear system over the appropriate leading-root field. Proposition 1 proves its consistency under CI_d; this note does not print all-d cofactors.

## 3. A formal all-d rational-Catalan factorization

**Proposition 2 (AUTHOR PROOF, formal arithmetic for every d>=4).** The rational expression P_d in (5), before any CI assumption, belongs to Z[t] and is a product of DISTINCT cyclotomic polynomials. Moreover

    (1-t^(3d-1)) P_d(t)=(1-t^(d-1)) [3d-1 choose d]_t,    (9)

where the bracket is the Gaussian binomial. Equivalently

    P_d(t)=[d-1]_t Cat_(d,2d-1)(t),
    Cat_(d,2d-1)(t)=[3d-1 choose d]_t/[3d-1]_t.          (10)

No identification of B_d with a cohomology ring is asserted.

Proof. Formula (9) follows by cancelling the product expressions. To prove polynomiality independently of a CI, the exponent of Phi_l(t), l>=2, in (5) is

    a_l=floor((3d-2)/l)-floor((2d-1)/l)
        -floor((d-2)/l)-1_(l divides d).                 (11)

Write d=ql+r, 0<=r<l. If r=0, this is zero. If r=1 it is one. If 2<=r<l, it is

    floor((3r-2)/l)-floor((2r-1)/l),

which is zero or one because the two numerators differ by r-1 in [1,l-2]. The exponent of Phi_1 is zero. All exponents are therefore nonnegative, proving the assertion. Formula (10) is (9) expressed using q-integers. QED.

The degree, reciprocity, and value at t=1 are the quantities in (6). This formal factorization does not prove that the canonical equations are regular, or that their tail rows are Lefschetz elements. Section 8 gives an infinite-family
obstruction to one tempting comparison model.

## 4. Maximal-rank specialization lifts through a flat prefix

**Theorem 3 (AUTHOR PROOF, arbitrary positive weights and a finite homogeneous sequence).** Let O be a discrete valuation ring, F its fraction field, k its residue field, and S=O[x_1,...,x_n] with positive weights. Let f_1,...,f_N be
homogeneous forms defined over O. Suppose:

* the first n reduced forms over k have finite colength;
* each subsequent reduced form acts with maximal rank in every weight
  on the quotient by its predecessors.

Then the first n forms over F are a regular sequence, every subsequent form over F has maximal rank in every weight, and all prefix Hilbert functions over F and k agree.

Proof. In each weight the ideal is the row space of its monomial Macaulay matrix. A nonzero residue minor is nonzero over F, so the F-quotient dimension is at most the k-quotient dimension. Finite colength of the special first-n quotient
therefore implies finite colength of the generic first-n quotient. Over either field, n homogeneous parameters in a polynomial ring in n variables are a regular sequence. Thus both first-n quotients have the SAME Koszul product Hilbert
function.

Every fixed-weight component of the first-n O-quotient is a finite O-module whose generic rank equals its residue dimension. The structure theorem over a DVR then says that this module has no torsion: it is free. Inductively suppose the
same is true for every component of a prefix quotient A. Multiplication by the next form, of weight e, is a matrix between free modules A_(t-e) and A_t. Its generic rank is at least its residue rank. The latter is already

    min(dim_k A_(t-e), dim_k A_t),

which equals the largest possible generic rank because the dimensions are equal on both fibers. Hence generic rank is maximal and the two cokernel dimensions agree. The next quotient component is again a finite O-module with equal generic
and residue dimensions, and hence free. Induction proves the theorem. QED.

**Finite stopping rule.** If the maximum variable weight is W and an ideal spans every component in weights T+1,...,T+W, then it spans every component above T. Indeed any monomial of weight greater than T+W has a variable factor of weight
at most W whose removal leaves a smaller weight still greater than T; induction applies. Once the first-n quotient is proved Artinian, all later quotients have the same stopping bound or a smaller one. This makes the all-weight hypothesis a
finite certificate at each FIXED d.

The theorem extends the nonzero-minor principle already used by T9. It does NOT say that an arbitrary modular rank deficiency lifts. Equality of the PREVIOUS prefix Hilbert function is essential. For K=Q(sqrt(3d)) with 3d nonsquare, one
good split residue place suffices; the characteristic-zero assertion then holds under both embeddings. The checker nevertheless runs both residue roots at d=5. When 3d is a square, the two rational factors must be treated separately.

## 5. Exact d=4: 66=90-20-4 and a contracted inverse generator

**Theorem 4 (AUTHOR PROOF, d=4, characteristic zero, both leading roots).** Both tail rows R_11 and R_12 have maximal rank in every weight. The three successive quotient Hilbert functions are:

    weight: 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
    B_10:   1 1 2 2 4 4 6 6 8 7  8  7  8  6  6  4  4  2  2  1  1
    B_11:   1 1 2 2 4 4 6 6 8 7  8  6  7  4  4  0  0  0  0  0  0
    B_12:   1 1 2 2 4 4 6 6 8 7  8  6  6  3  2  0  0  0  0  0  0

Their lengths are 90,70,66. The rank profile of multiplication by R_11, indexed by SOURCE weight r=0,...,9, is

    1,1,2,2,4,4,2,2,1,1; sum=20.                        (12)

The rank profile of R_12 on B_11 has nonzero entries only at source weights 0,1,2, where it is 1,1,2; its total is four. Thus

    66 = 90 - 24 = 90 - 20 - 4.                         (13)

Proof. All matrices are built from (2) over Q(sqrt(12)), not from a specialization of q or c. Exact field row reduction in weights 0,...,24 gives the displayed table and zero in 21,...,24. The stopping rule gives all remaining weights. For
each row R_k, the identity

    rank(R_k:B_(k-1,r)->B_(k-1,r+k))
      = h_(k-1)(r+k)-h_k(r+k)                           (14)

is compared with min(h_(k-1)(r),h_(k-1)(r+k)) in every relevant weight. The comparisons give (12)-(13). Exact field operations cover both embeddings. These reproduce the known full-I4 Hilbert function while certifying the intermediate maps
directly. QED.

Here is an independent inverse-system description of the first map. For a weighted Artinian CI J with top weight S, let Phi_S be its divided- power dual generator. Perfect pairing gives, for any homogeneous f,

    Ann(f contract Phi_S)=J:f,
    Hilb(S/(J:f),r)=rank(f:(S/J)_r -> (S/J)_(r+deg f)).   (15)

Proof: g annihilates f contract Phi exactly when gf annihilates Phi, i.e. gf belongs to J. The image of multiplication by f has kernel J:f, so its degree-r dimension is the right-hand side. QED.

For the actual d=4 CI, define Phi_20 by the following COMPLETE finite system, not by an unspecified choice. Enumerate all 36 monomials of weight 20 in (q_1,q_2,c). Let M_20 have one row for every monomial multiple of R_8,R_9,R_10 of weight
20. Solve

    M_20 v=0, v_(0,0,5)=1.                              (16)

The checker proves rank M_20=35 and the normalization coordinate is nonzero on the kernel, so (16) specifies exactly one divided-power polynomial. It verifies R_8,R_9,R_10 contract Phi_20=0. Then

    Psi_9=R_11 contract Phi_20

has derivative-space dimensions (12), checked by an independent family of contraction matrices. This certifies the colon algebra of the first row. It is NOT the inverse system of B_11 itself. After quotienting by R_11, the correct inverse
object is the kernel submodule

    {Theta in J_4^perp : R_11 contract Theta=0},

not a replacement single generator. The R7 full-I4 non-Gorenstein calibration is respected.

## 6. Exact d=5 by a complete specialization certificate

**Theorem 5 (AUTHOR PROOF, d=5, characteristic zero, both leading roots).** CI_5 holds and R_14,R_15,R_16 act with maximal rank in every weight. The successive lengths and top weights are

    prefix k       13     14     15     16
    length        572    406    359    338
    top weight     35     24     22     21.

Thus the tail maps remove 166,47,21 dimensions respectively and Hilb(S_5/I_5) is the positive-truncated full product.

Proof. Construct the rows exactly over Q(sqrt(15)) using (2). Reduce at p=30071 at BOTH roots of w^2=15. The checker verifies primality, distinct splitting, and invertibility of every coefficient denominator. For each root, each prefix
k=13,14,15,16, and each weight t=0,...,40, it constructs the complete Macaulay matrix and computes its rank. No monomial multiple of an eligible row is omitted.

For k=13 the resulting function equals the CI product throughout this range, including zero in the complete stopping window 36,...,40. It therefore has finite colength over the residue field. For every later prefix the checker verifies,
weight by weight,

    h_k(t)=max(h_(k-1)(t)-h_(k-1)(t-k),0).               (17)

This is exactly the maximal-rank condition; outside the tested range, the CI stopping bound makes it automatic. Theorem 3 now proves the same Hilbert functions and ranks over Q(sqrt(15)), and hence at both characteristic-zero leading roots.
QED.

This is not merely a modular HF observation. The CI flat starting point and prefix induction are what force equality in characteristic zero. The finite-field Gaussian implementation is calibrated independently against a SymPy GF(p) matrix,
and the d=4 proof uses different, exact number-field arithmetic. Integer products in the NumPy implementation are bounded by p^2+p<2^63; no floating-point ranks are used.

**Conditional controller corollary.** If the controller's reported complete special-fiber CI and stepwise-MR records at d=6,7 are certified with the same denominator and stopping-window conditions, Theorem 3 promotes them to
characteristic-zero CI and MR, not merely modular claims. That is an implication about the stated records. This checker DOES NOT rerun d=6 or d=7 CI/MR and does not certify an unavailable transcript. Its d=7 calculation below is only a
single hostile point.

## 7. The socle-only route fails on a tailored actual-row control

**Theorem 6 (AUTHOR PROOF, a hostile modified system at d=4).** Keep R_8,R_9,R_10,R_11 exactly as defined by GGV, but replace the last row by

    Rhat_12=q_1 R_11.

This system has the same generator weights, the same first CI, the same top quotient weight 14, and the same monomial dichotomy (no monomial of weight <=14 in the ideal, every polynomial of weight >14 in it), but its last row fails maximal
rank and its quotient has length 70, not 66.

Proof. The new ideal is simply J_4+(R_11). Its Hilbert function is B_11 in Theorem 4, so its top weight is 14 and its length is 70. All weights above 14 vanish by the stopping rule. No monomial of weight <=14 lies in the original larger
ideal I_4: this is independently checked from the exact reduced Macaulay row spaces, since a coordinate vector lies in such a row space exactly when the corresponding RREF pivot row is supported in one coordinate. No such row occurs. Ideal
containment therefore excludes all those monomials from the modified ideal too. But Rhat_12 is zero in B_11, while its multiplication map from weight zero to weight twelve has dimensions 1 -> 7. Its rank is zero rather than one. QED.

This is NOT a counterexample to canonical GGV or MR_d. It is a direct counterexample to the proposed inference that a top-weight bound plus the monomial dichotomy forces the Froberg Hilbert function. Even a coefficientwise lower bound, if
separately established, would not repair that inference: a larger Hilbert function can have the same cutoff. Also, exhibiting just ONE ideal element in each high weight does not prove that the entire component vanishes; one needs spanning.

### The weighted lower-bound distinction

For a homogeneous f of weight e in any graded algebra A, the exact multiplication sequence gives the coefficientwise inequality

    h_(A/(f))(t) >= max(h_A(t)-h_A(t-e),0).               (18)

This is sufficient for the flat-prefix argument. It does not by itself justify repeatedly replacing unknown Hilbert functions by a single coefficientwise-truncated product: subtraction does not preserve the coefficientwise order.

For completeness, a valid universal weighted statement is the LEXICOGRAPHICAL bound

    Hilb(S/(f_1,...,f_N)) >=_lex
       [ Hilb(S) product_i(1-t^(deg f_i)) ]_+.           (19)

Here [ ]_+ stops before the first nonpositive coefficient. Proof: multiplication by 1-t^e preserves the first differing coefficient; positive truncation is monotone in lexicographical order; and

    [(1-t^e)[A]_+]_+=[(1-t^e)A]_+.

For the last identity, if T is A's first nonpositive coefficient, the product has a nonpositive coefficient no later than T, and truncating A changes no earlier coefficient. Apply these observations and (18) inductively. Positive weights
ensure each component is finite. QED.

This is also the order distinguished in R. Froberg, “An inequality for Hilbert series of graded algebras,” Math. Scand. 56 (1985), 117-144, especially pp. 118,120-123. The original paper's lexicographical theorem must not be quoted as the
stronger weighted coefficientwise theorem requested in route (b). No such unconditional coefficientwise theorem is proved or relied on here. Likewise, in a weighted grading, the stepwise max-difference recurrence and a single
first-nonpositive truncation should not be identified without checking the required prefix behavior. The checker verifies their agreement at d=4,...,9 only as finite formal arithmetic; exact ring equality is proved here only at d=4,5.

## 8. An infinite-family failure of the inverse-polynomial surrogate

The factorization (9) suggests trying the complete homogeneous functions of a polynomial as a Grassmannian-style comparison. The following obstruction shows that this replacement does not establish CI_d.

**Theorem 7 (AUTHOR PROOF, comparison system only).** For every positive d congruent to 7 modulo 10, there is a nonzero point of the coefficient space of

    Q(z)=1+q_1 z+...+q_(d-2)z^(d-2)+c z^d,
    1/Q(z)=sum_(n>=0) h_n z^n,

at which c!=0 and h_(2d)=...=h_(3d-2)=0. Thus these h_n cannot replace the canonical first residual rows in a uniform regular-sequence proof.

Proof. Put N=3d-1, divisible by 10. In the Nth roots of unity choose a regular pentagon and (d-5)/2 disjoint antipodal pairs, none meeting the pentagon or its negatives. There are enough pairs: after excluding five pairs, N/2-5 >= (d-5)/2.
Call the resulting d-element set Z. Its sum is zero, as is the sum of its reciprocals, since all its elements lie on the unit circle. Then

    Q(z)=product_(zeta in Z)(1-zeta z)

has constant coefficient one, degree d, nonzero leading coefficient, and coefficient of z^(d-1) equal to zero. It divides 1-z^N, and its complementary factor T has degree N-d=2d-1. Hence

    1/Q=T/(1-z^N)

has no coefficients in weights 2d,...,N-1=3d-2. The coefficient point is nonzero because c!=0. QED.

The smallest explicit control is

    d=7, Q=(1-z^2)(1-i z^5)=1-z^2-i z^5+i z^7.

The checker verifies exact division into 1-z^20 and all six zero inverse coefficients. Crucially, it then reconstructs the ACTUAL GGV residuals at (q_1,...,q_5,c)=(0,-1,0,0,-i,i) and verifies R_14!=0, over the exact field Q(sqrt(21),i).
Thus the control is rejected by actual GGV at both leading roots. It is not a missed zero stratum or a claimed GGV solution.

## 9. A direct graded d-to-d+1 quotient induction is impossible

**Proposition 8 (AUTHOR PROOF, every d>=4).** There is no surjective graded K-algebra map S_(d+1) -> S_d over a common characteristic-zero field extension preserving the displayed weights. The same obstruction holds for the corresponding CI
or residual quotients.

Proof. The graded indecomposable space m/m^2 of S_d has a one-dimensional component of weight d, represented by c_d. For S_(d+1), the variable weights are 1,...,d-1,d+1, so its indecomposable component of weight d is zero. A surjective
graded algebra map between connected graded algebras induces a surjection on indecomposables, which is impossible in that weight. All residual and CI generators lie in m^2, since their weights exceed every variable weight; passing to those
quotients leaves the same indecomposable obstruction. QED.

This only refutes a DIRECT graded quotient induction. It says nothing against a more elaborate filtration, correspondence, or flat family.

## 10. Exact finite systems for the remaining uniform claim

The following is the exact matrix problem, suitable for the controller; no rational Groebner basis is requested or used. Fix d, one leading-root component, and k with 3d-1<=k<=4d-4. Assume CI_d and preceding MR rows. Set S=d(2d-3), W=d, and
define h_(3d-2) by (5), then h_k recursively by the right side of (17).

For each t=0,...,S, enumerate

    M_t={alpha in N^(d-1): sum_i wt(x_i) alpha_i=t}.

Define the COMPLETE matrix C_(k,t), with columns M_t and rows (e,beta) for 2d<=e<=k and beta in M_(t-e), by

    C_(k,t)[(e,beta),alpha] = [x^(alpha-beta)]R_e,

where a negative exponent means zero. Every entry is fixed by (1)-(4) and the unit descending solve; there are no unspecified generic coefficients. The desired rank is

    rank C_(k,t)=|M_t|-h_k(t).                           (20)

The preceding prefix rank is known under the induction hypothesis; adding R_k can raise it by at most

    min(h_(k-1)(t-k),h_(k-1)(t)).

Therefore a nonzero minor of size |M_t|-h_k(t) proves the required rank, and no separate upper-rank computation is necessary. When that size is zero, the condition is vacuous. The finitely many components above S are already zero under
CI_d. This describes every required minor exactly and keeps every coordinate stratum.

An inverse-system implementation is equivalent by (15) for the first tail; after that it must use the full kernel inverse module. The present note provides NO all-d selection of nonzero minors in (20), NO uniform special-fiber proof, and NO
contraction-rank inequality strong enough to replace them. Sections 7-9 explicitly eliminate three inadequate shortcuts rather than treating them as proofs.

## First gap

Uniform MR_d remains OPEN: no all-d proof of the canonical nonvanishing (20) has been supplied. There is no unresolved claim in the finite MR_4/MR_5 proofs or in the stated formal theorems at AUTHOR PROOF scope. CI_d alone would imply the
residual radical conclusion, but its all-d hypothesis is not established here. No B16 or JC2 closure is claimed.

## Controls

The checker literally replays the d=3 c-axis at BOTH rational leading roots: it survives at lambda=-1/4 and not at lambda=1/12. It also computes the Abhyankar identity Jac(C,D)=C, Jacobian-zero compositions, and the polynomial automorphisms
P=x+y^n, Q=y+P^k with all FOUR inverse identities at the listed calibration parameters. None is passed through a false universal power/leading-coefficient criterion. The modified-tail control and the d=7 surrogate are new, fully replayed
hostile controls.

The completion f+alpha*w, Max's finite-row family, the (32,48) near-Keller pair, and the extreme-row example are SCOPE checks here, not claimed coefficient-level replays: their explicit polynomials are not included in this checker. This
argument starts after the reviewed exact polynomial R5 dictionary, retains all residual rows, and verifies every coefficient outside their complete window from the original equation. It neither establishes polynomial descent from a
truncated Laurent system nor recognizes a Keller pair from selected rows. Consequently it does not use the inferences those controls refute. No unrestricted JC2 bridge, atlas coverage theorem, or corner collapse is claimed.

Run from any directory with SymPy and NumPy installed:

    python3 check_r8_resj_maximal_rank.py

The default computation is limited to exact d=4, both modular embeddings of d=5 with the proved lift, the rational d=3 controls, and one exact specialized d=7 control. Formal product arithmetic at d=4,...,9 is labelled as such in every
output line. No d=6,...,9 full-system rank result, no uniform extrapolation, and no independent review is hidden in the success label.

**Terminal scope.** The delivery proves MR_4 and MR_5 and a reusable uniform lifting theorem. Under CI_d it supplies the all-d exponent b^(d-1) in J_d, but it does not construct CI_d for all d or prove MR_d for all d. Thus it does not close
the remaining uniform Res_j statement or B16. The first missing claim is the canonical nonvanishing (20), not the fact that the problem has been difficult elsewhere.
