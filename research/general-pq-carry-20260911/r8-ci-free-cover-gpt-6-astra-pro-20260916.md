# R8-1 continuation: an actual monic Groebner CI and a free algebra cover

**Hypotheses and scope.** Characteristic zero, d>=4, the exact corrected
normalized descending GGV presentation of R5 Sections 1-3,8. Retain BOTH
leading roots, including split root algebras, and EVERY coefficient-zero
stratum. Let R=K[q_1,...,q_(d-2),c], wt(q_i)=i, wt(c)=d, and
J_d=(R_(2d),...,R_(3d-2)). Every new theorem here is **AUTHOR PROOF**,
unreviewed. Uniform CI_d for the WHOLE J_d is still **OPEN**. The ideal
P_d below is a proved complete intersection contained in J_d;
its quotient is NOT asserted to be Artinian over K.

Branch: worker/r8-ci-regular-sequence-gpt-6-astra-pro-20260916.
Previous checkpoint: 8b772cd0904e60555ea6f6633ebf578df11d9f8c.
Reconciled main for this continuation: 4a7add6104d021c2f2f3b0e903f66d15096b56c9.

    TERMINAL CLAIM: CI_d for all d>=4, both leading roots.
    ESTABLISHED: exact R5 rows and the unit c^2 coefficient eta_d;
      preceding R8 note Theorem 2, diagonal cubic coefficient nonzero;
      R7 reviewed two-layer degeneration; R8 ten-generator handoff;
      R8 MR handoff (CI alone suffices; final HF is not stepwise MR).
    FIRST GAP: the remaining a rows in the explicit finite free algebra
      U_d must eliminate all non-origin low-coordinate support.
    FALSIFIER: a larger monomial than c^2 or q_r^3 under the explicit
      order, a zero claimed scalar, or a failed normal-form overlap.
    FORBIDDEN INFERENCES: finite free over B implies Artinian over K;
      entry ideals replace maximal minors; axis tests imply support
      emptiness; a CI subsequence is the entire requested CI.
    CHECK: check_r8_ci_free_cover.py; original-square oracle; no GB search.

## 1. A monic Groebner basis of actual rows, with all low coordinates free

Put

    n=d-2, a=floor(2d/3), m=n-a, B=K[q_1,...,q_a],
    P_d=(R_(2d), R_(3(a+1)), R_(3(a+2)), ..., R_(3n)),
    U_d=R/P_d.                                                    (1)

Here m=0 for d=4,5,6 and the displayed cubic list is empty. For every
listed r, 2d<3r<=3d-6; thus EVERY generator of P_d is an ACTUAL row of
the requested prefix, P_d subset J_d subset I_d.

Normalize f_0=R_(2d)/eta_d and f_r=R_(3r)/gamma_(d,r), where eta_d is
the reviewed R5 Section 8 unit and, with theta^2=d/3,

    gamma_(d,r)=3 r^3 (r+12theta^2-12theta+3)
       / (2(6theta^2-3theta-r)(12theta^2-6theta-r)^3).             (2)

Equation (2) is the pure q_r^3 coefficient, proved from the original
square in the preceding R8 note, Theorem 2, equations (1)-(4), at BOTH
roots for all d>=4. Its positivity/nonvanishing is cited, not reproved.
The ten-generator lane independently records the same sharp high-band
cube in its handoff `r8-ten-generator-sharp-cube-to-ci-20260916.md` and
`r8-sharp-high-band-cubic-annihilation-20260916.md` (AUTHOR PROOF).
The new statement here is a simultaneous GLOBAL monomial order over B,
not another quotient by earlier coordinates or coordinate-axis test.

Define integers

    M=3d^2+1, C=16d^2+4,
    omega(q_i)=0 (i<=a),
    omega(q_i)=Ci-M-i^2 (i>a), omega(c)=Cd-M-d^2.                 (3)

Compare monomials first by omega, larger leading, then by any fixed
monomial order on all variables. This is a global monomial order: the
high-variable weights are strictly positive; the zero-weight variables
are handled by the tie order. Equivalently it is a monomial order in
B[q_(a+1),...,q_n,c] with B as coefficient ring.

**Theorem 1 (uniform, actual rows).** The f_0,f_(a+1),...,f_n form a
MONIC Groebner basis over B under (3), and also over K with the block
interpretation above. Exactly

    in(P_d)=(c^2, q_(a+1)^3, ..., q_n^3).                         (4)

Consequently they form a regular sequence, and U_d is a FREE B-algebra
with the explicit B-module basis

    E_d={c^epsilon prod_(r=a+1)^n q_r^alpha_r:
                 0<=epsilon<=1, 0<=alpha_r<=2},
    D_d=rank_B U_d=2*3^m.                                        (5)

All these statements hold over the FULL polynomial base B, not just
its fraction field, generic points, or its origin.

Proof of the leading monomials. Assign a high variable its natural
index i (c has index d). For a monomial let W be its total HIGH natural
weight, k its number of high factors, and T the sum of their squared
indices. Its omega is CW-Mk-T.

In f_0 any monomial containing a low coordinate has W<=2d-1, hence
omega<=C(2d-1)<2Cd-2M-2d^2=omega(c^2), since C>2M+2d^2.
A monomial involving high variables only and having natural weight 2d
must be c^2: at least three factors have weight >=3(a+1)>2d, whereas
two factors attain 2d only when both are c. Thus LT(f_0)=c^2.

For f_r, a term containing a low coordinate has W<=3r-1, so
omega<=C(3r-1)<3Cr-3M-3r^2=omega(q_r^3), since C>3M+3r^2.
A high-only term of weight 3r>2d has at least three factors. With three
indices summing to 3r, their sum of squares is >=3r^2, with equality
ONLY when all indices equal r. Thus q_r^3 strictly leads all other
three-factor terms. With at least four factors, Mk+T>=4M>3M+3r^2,
since M>3r^2. Hence q_r^3 strictly leads these terms as well. Its
coefficient is the unit (2). This proves all asserted leading terms.

For clarity, this argument uses only natural homogeneity, the first
c-quadratic unit, and the pure-cubic units. The constants in (3) satisfy
all inequalities uniformly: C-(3M+3d^2)=4d^2+1>0 and M-3d^2=1.
No sign condition on a complex FREE coordinate has been used.

The leading monomials c^2,q_r^3 are pairwise coprime and monic. The
product criterion proves they are a Groebner basis over B as well as
over K: if f_i=m_i+t_i and f_j=m_j+t_j, their S-polynomial is
m_j t_i-m_i t_j=t_i f_j-t_j f_i, a standard representation with products
strictly below m_i m_j. Only leading coefficients 1 are divided out.
Termination follows from the global order; the product criterion gives
unique normal forms. Therefore precisely the monomials (5) survive,
freely over B. For any initial segment of these generators, a normal
nonzero polynomial times the next generator has leading monomial not
divisible by any preceding leading power. Its class cannot vanish.
This proves regularity directly, without a generic-flatness step. QED.

The relative normal form is therefore an exact terminating POLYNOMIAL
arithmetic algorithm for every d. No rational-function localization,
completion, guessed confluence, or expensive GB calculation is required.
The claim does not contradict R7's raw-row obstruction: low-coordinate
axes remain free in (4), and this is NOT a zero-dimensional initial
ideal in all d-1 variables.

## 2. Hilbert series, all fibers, and the calibration distinction

Theorem 1 gives, with no CI_d assumption,

    H_(U_d)(t)= [(1+t^d) prod_(r=a+1)^n(1+t^r+t^(2r))]
                       / prod_(i=1)^a(1-t^i).                  (6)

Every fiber over Spec B has scheme length D_d, even when coefficients
vanish or roots/discriminants coalesce. At the graded origin of B the
fiber has top weight

    T_d=d+2 sum_(r=a+1)^n r=d+(a+n+1)m.                          (7)

The full prefix quotient R/J_d, and also R/I_d, are generated by (5)
as B-modules. Their fibers have length at most D_d. This is a uniform
relative finiteness statement, NOT finite colength over K.

| d | a | m | rank_B U_d | top weight of the B-origin fiber |
|---:|---:|---:|---:|---:|
|4|2|0|2|4|
|5|3|0|2|5|
|6|4|0|2|6|
|7|4|1|6|17|
|8|5|1|6|20|
|9|6|1|6|23|
|10|6|2|18|40|
|11|7|2|18|45|
|12|8|2|18|50|
|13|8|3|54|73|

Do not confuse these relative fiber lengths with the requested full
CI_d lengths. At d=4, the inherited R7 finite-colength Proposition 2
proves R8,R9,R10 regular, full length 90 and socle weight 20, whereas
U_4=R/(R8) here has positive dimension two and rank two over B.
For the full target the conditional Hilbert expression simplifies to

    H_(R/J_d)(t)=(1+t^d) * GaussianBinomial(3d-2,d-2;t),
    length(R/J_d)=2 binomial(3d-2,d-2), topweight=2d^2-3d.         (8)

Indeed (1-t^(2d))/(1-t^d)=1+t^d and the remaining quotient is the
product definition of that Gaussian binomial. This is only a rewriting
of the CONDITIONAL CI series, not an identification of actual GGV
rows with a Grassmannian presentation or a proof of CI_d.

## 3. A denominator-free perfect pairing on the actual free cover

Let Omega=c prod_(r=a+1)^n q_r^2 be the top basis monomial in (5),
and define the B-linear functional lambda_U:U_d->B to be the coefficient
of Omega in the UNIQUE normal form. For xi in E_d put xi^vee=Omega/xi.
This lambda_U is not the leading coefficient lambda of the GGV equation.

**Theorem 2 (uniform Frobenius structure).** Order E_d by increasing
omega and any tie order. Then the matrix

    H_(xi,zeta)=lambda_U(xi*zeta^vee)                             (9)

is lower triangular with diagonal 1 over the FULL ring B. In particular
its determinant is exactly 1, not just generically nonzero. Consequently
(u,v)->lambda_U(uv) is a perfect B-bilinear pairing. Its Gram matrix in
the same basis on both sides has determinant +/-1. Every multiplication
operator is self-adjoint for this latter Gram matrix.

Proof. Every monic reduction of Theorem 1 strictly DECREASES omega; low
coefficients have omega zero. If omega(xi)<omega(zeta), the unreduced
product xi*zeta^vee has weight below omega(Omega), so its Omega coefficient
is zero. If the weights are equal and xi!=zeta, that product is not
Omega. Either it is reducible, in which case all resulting terms have
strictly smaller omega, or it is a standard monomial different from
Omega. The latter cannot have Omega's weight, because Omega is the
unique maximum-weight monomial of E_d: all high weights are positive.
Thus equal-weight off-diagonal entries also vanish. For xi=zeta the
product is literally Omega, already a normal monomial, giving 1. This
proves (9) and its determinant. Complementation permutes the second
basis, giving the assertion for the ordinary Gram matrix G. Finally
lambda_U((fu)v)=lambda_U(u(fv)) by associativity and commutativity, hence

    M_f^transpose G = G M_f.                                    (10)

The inverse pairing matrix is polynomial over B, since its determinant
is a unit. No discriminant, low coordinate, or other polynomial was
inverted. The proof survives every base specialization. QED.

## 4. Exact remaining equations and a lossless normalized dual producer

Let T be the set of row indices in [2d,3d-2] not selected in (1), so
|T|=a. For e in T, let M_e be the D_d by D_d matrix whose xi-th column
is the B-coefficient vector of NF(R_e*xi) in basis (5). The row builder
of R5 followed by Theorem 1's monic division is an EXACT finite polynomial
prescription for every entry, for every d. Write A_d^CI=R/J_d. Then

    B^(a D_d) --[ M_e : e in T ]--> B^D_d --> A_d^CI --> 0.      (11)

This is a presentation, not a claim of left injectivity. Indeed the
ideal generated by the remaining R_e in the ACTUAL algebra U_d is the
B-span of exactly their products with basis (5). No further commutator
or Cayley-Hamilton closure is needed: confluence and the full algebra
structure have already been proved by Theorem 1.

For every geometric base point x, put L_x=(R_e:e in T) in (U_d)_x.
The following refinement retains all singular and zero strata:

**Corollary 3 (normalized dual fiber criterion).** The following are
equivalent at every x, without any genericity assumption:

    (i)  (A_d^CI)_x != 0;
    (ii) there is v in (U_d)_x with
               M_e(x)v=0 for EVERY e in T,  v_Omega=1.          (12)

Proof. If the quotient is nonzero, its unit is nonzero. Choose a linear
functional phi on the finite-dimensional quotient with phi(1)=1. By
Theorem 2, its pullback to (U_d)_x is uniquely u->lambda_U(vu) for some
v. For e in T and every u, phi(R_e u)=0, so perfectness implies R_e v=0.
Also v_Omega=lambda_U(v)=phi(1)=1. Conversely such v would be zero if
L_x were the unit ideal, contradicting v_Omega=1. This proves (12).
It also proves that the solution set in v is an affine space of dimension
length((A_d^CI)_x)-1 whenever it is nonempty. QED.

Thus fixing the ONE dual coordinate v_Omega=1 loses NO quotient fiber.
This is proved from a functional on its unit, not an assumption that an
arbitrary kernel vector already has nonzero top coordinate.

Here are exact finite systems for the controller, over each factor of K:
for each i=1,...,a, in variables q_1,...,q_a and (v_xi:xi in E_d), use

    H_(d,i)=( q_i-1, v_Omega-1,
              (M_e(q)v)_xi for e in T and xi in E_d ).          (13)

Uniform CI_d is equivalent to ALL a ideals (13) being unit ideals for
every d. Reason: (12) identifies the projected solution set with the
support of the finite B-module A_d^CI. This support is weighted homogeneous
(the presentation respects the natural weights); every non-origin point
can be scaled to some q_i=1 over the algebraic closure. ALL i are used,
not only q_1. Absence of these points forces A_d^CI finite-dimensional
over K, and conversely. A homogeneous ideal of d-1 parameters in the
(d-1)-variable polynomial ring is then a regular sequence; this is the
Cohen-Macaulay parameter criterion (Stacks Project, Section 10.104,
Lemmas 10.104.2 and 10.104.7, tag 00N7). The graded localization argument
is the same as in the preceding R8 note. Equivalently one can use the
ideal of all D_d-minors of the EXPLICIT matrix (11), whose radical must
be (q_1,...,q_a). Neither condition is proved uniformly here.

**Control against automatic closure.** Replace the selected rows by
c^2,q_(a+1)^3,...,q_n^3, and every remaining row of weight e by the
NONZERO polynomial c*q_1^(e-d). This comparison system has the same
variable weights, selected-row degrees, monic basis, perfect pairing,
and full-prefix row degrees. Nevertheless setting c=q_(a+1)=...=q_n=0
maps its quotient ONTO B, so it has positive-dimensional support. This
is not a GGV solution. It refutes the inference that these structural
properties by themselves close (13); the actual remaining rows matter.

## 5. Checks and prediction accounting

`python3 check_r8_ci_free_cover.py`: 169 PASS, 0 FAIL, 2.689 seconds
in this container, hard cap 58 seconds. It constructs R5's descending
solution and independently expands the ORIGINAL corrected square;
every non-residual coefficient vanishes. At d=4,5,6,7 all free parameters
are retained. At d=4..13 it checks the high variables symbolically on
the zero-low and dense-low fibers, at BOTH roots (including split d=12).
The displayed leading monomials, scalar cubic formula, all selected-row
S-pairs, standard basis and multiplication commutation are checked.
The complete homogeneous proof above, not these finite cases, supplies
all-d and arbitrary-low-parameter scope.

P1-P4 in the checker matched. Its initial fixed-prime implementation
reached d=13, where 30071 does not split the quadratic; it was changed
to choose the first splitting prime >=30071. No polynomial identity or
mathematical prediction changed. The full polynomial pairing is
checked at d=4..7, all remaining multiplication matrices are self-adjoint
over the full base at d=4..6, and finite-field relation ranks verify the
lossless normalization (12) at d=4..9 on both tested fibers and roots.

## First gap

The a=d-1-(m+1) rows omitted from (1) are not yet proved to reduce the
free B-algebra U_d to a finite-dimensional K-algebra. In particular
finiteness of all fixed-low-coordinate fibers does not show that the
only allowable low coordinate is zero. Uniform CI_d, B16 and JC2 are
not marked closed. No repository-wide gate or independent referee was
run; the controller retains integration and promotion.

## Controls

Both roots and all zero strata remain because (2) and eta_d are scalar
units and every rewrite is monic over B. The genuine d=3 family
q=y^3+c, A=-q^2/4 is retained by the checker and is outside d>=4.
K[x,z]/(z^2), free over K[x] with x nonnilpotent, refutes any inference
from free-cover finiteness to the terminal origin-only assertion.
The checker verifies Abhyankar J(C,D)=C, triangular automorphism J=1,
and composition J=0; no perfect-power, descent or coverage inference
is made. Completion f+alpha*w, Max's finite-row family, the (32,48)
near-Keller pair and the extreme-row control retain their upstream
exclusions from the corrected dictionary; they are not remapped or
newly excluded here. P_d is openly a SUBSET, never substituted for all
residual equations in a converse. No zero stratum is silently removed.
