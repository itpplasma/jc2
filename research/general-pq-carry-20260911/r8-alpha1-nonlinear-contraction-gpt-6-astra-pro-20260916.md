# R8-8 lemma 6: a finite nonlinear contraction, with every residual row

AUTHOR PROOF, unreviewed. Work over a characteristic-zero field k containing an
arbitrary ACTUAL admissible R4 profile, at any label and Q. Fix the entire face,
including its zeros, and use the complete unmarked envelope (8.1). Set
R=bQ+P, s=b-2, rho(r)=R, rho(v)=-Q, F0=t^m A(u), G0=t^n B(u),
J(F0,G0)=chi*r^s with chi!=0, t=rv^b, u=r^(-Q)v^(-R).
Normalize epsilon by the explicit nonzero target scaling already recorded.
Keep BOTH independent source parameters sigma,tau and impose
J(F,G)=chi*(r+sigma*v+tau)^s. In particular tau=0 is never removed.
The original full-source problem is sigma=1, with its original root shift tau.
Extra literal-descent marks must be transported under the reconstruction;
no unmarked-to-marked converse is asserted. All statements are for every
profile, not a selected root, a generic middle-coefficient locus, or a
characteristic-p extrapolation. Completion emptiness itself remains OPEN.

## Working packet

TERMINAL CLAIM: all-label K>=3 completion emptiness, for every Q and root shift.
ESTABLISHED: reviewed R4 sections 5-8; the R8 target-gauge theorem; R8 lemma 4,
complete bounded homological kernel; R8 lemma 5, weighted centralizer/rank.
The last three are AUTHOR PROOF and have not been promoted by this worker.
FIRST GAP: nonlinear compatibility after eliminating the homological image.
FALSIFIER: a missed source/complementary row, parameter-dependent division,
or reconstruction valid only formally rather than polynomially.
FORBIDDEN: a tangent integrates; full column rank implies inconsistency;
raw variable counting proves CI; a modular profile represents all roots.
CHECK: checks/check_r8_alpha1_nonlinear_contraction.py. The entire Jacobian
is differentiated independently after reconstruction; no Groebner basis.

References in research/general-pq-carry-20260911/:
* r4-alpha1-residual-emptiness-gpt-6-astra-pro-20260914.md, section 8;
* r8-alpha1-gauge-slice-gpt-6-astra-pro-20260916.md, sections 2-3;
* r8-alpha1-complete-kernel-gpt-6-astra-pro-20260916.md, Theorem 4;
* r8-alpha1-centralizer-rank-gpt-6-astra-pro-20260916.md, sections 3-4.
The last three are on this worker branch. The kernel theorem is cited, not
reproved. Its two-column polynomiality test retains exceptional mixed modes.

## 1. The positive coefficient grading and the complete row set

An untied coefficient of r^i v^h in coordinate d=m or n has weight

    w=Pd-Ri+Qh > 0.                                           (1)

Give sigma weight R+Q and tau weight R. Use the exact target-gauge slice

    [F]_(0,0)=0, [G]_(jm,bjm)=0, 0<=j<=qg=floor((n-1)/m).

Let C_w be the finite vector space of the remaining coefficient variables of
weight w; write its vector as c_w. The profile contributes weight zero only.
Let D_w have one basis vector for EACH possible output monomial r^i v^h of
weight deficit

    w=Rs-Ri+Qh.                                               (2)

Include every source monomial, even when no bracket product can produce it.
Rows that are identically zero may be kept. There are finitely many rows:
i<=m+n-1 and h<=b(m+n)-1 suffice, hence w<=Rs+Q*b(m+n) is a safe bound.
Weight-zero equations are exactly the already fixed full face identity.

Write E=J(F,G)-chi*(r+sigma*v+tau)^s. Direct differentiation gives

    E_w = L_w c_w + Q_w(c_<w,sigma,tau),                       (3)
    L_w(delta F,delta G)=J(delta F,G0)+J(F0,delta G).

Here Q_w is polynomial and weighted homogeneous of weight w. Every nonlinear
bracket term comes from weights u,v>0 with u+v=w, hence uses STRICTLY earlier
blocks. The source coefficient at r^(s-k-l) v^k is

    -chi*s!/(k!l!(s-k-l)!)*sigma^k*tau^l,
    weight (R+Q)k+Rl.                                       (4)

This derives (3) from every coefficient, rather than assuming a truncated
row boundary. Note that output rows can continue AFTER the last coefficient
block; those are pure compatibility equations and must still be included.

## 2. Exact global contraction theorem

Put d_w=dim(C_w), r_w=rank(L_w), k_w=d_w-r_w and kappa0=sum_w k_w.
These are ranks over the field of the fixed actual profile, including every
special root/zero stratum. Choose constant row operations on L_w, giving

    U_w L_w = [ B_w  A_w ; 0  0 ],                          (5)

where B_w is an invertible r_w by r_w matrix. Reorder current coefficient
columns accordingly as (y_w,z_w); z_w has k_w entries. Equivalently choose
r_w independent ORIGINAL rows and an invertible column submatrix. No
coefficient of a lower mode, z, sigma or tau is divided by.

**Theorem 6.** There are explicit weighted-homogeneous polynomials

    c_w=P_w(z_<=w,sigma,tau)

and an explicit finite weighted-homogeneous residual ideal

    J_prof in k[z_1,...,z_kappa0,sigma,tau]

such that the gauge-fixed full completion scheme is ISOMORPHIC to
Spec(k[z,sigma,tau]/J_prof). This is a global polynomial isomorphism, not
just a tangent statement, a formal germ, a projection of point sets, or an
existential elimination statement. It retains every original complementary
row and gives a unique complete coefficient reconstruction.

Proof. Suppose every c_u, u<w, has been replaced by its polynomial P_u.
Substitute them into Q_w. The first block of (5) uniquely gives

    y_w=-B_w^(-1)(A_w z_w + (U_w Q_w)_top).                 (6)

Set the other current coefficients equal to z_w. The remaining equations are

    (U_w Q_w)_bottom=0.                                    (7)

Record ALL of (7). If C_w=0, record the entire Q_w. Formula (6) is polynomial
because B_w has entries in k and invertible determinant in k. Induction is
finite by section 1. Every formula has its assigned positive weight.

In coordinate-ring language, elimination of y_w by (6) is an isomorphism,
and (7) is exactly the remaining ideal because U_w is invertible. Iterating
this argument proves the asserted isomorphism. The inverse map is simply
projection to the selected nonpivot original coefficients z; the forward
map is (6) for every block. Thus an actual zero in ANY original coefficient
is retained as the equation that its reconstructed polynomial vanish. No
zero stratum is removed. All residual equations, including rows beyond the
last coefficient block, are required for the converse. QED.

The algorithm may represent P_w and (7) by arithmetic circuits (finite DAGs
using constants, addition and multiplication). Such a representation is an
exact polynomial, not a series cutoff. It prevents gratuitous expansion of
large expressions. The inverse projection does not depend on expanding them.

## 3. The first regular sequence is now proved, not guessed

**Corollary 6.1.** In the polynomial ring in ALL sliced coefficient variables
and sigma,tau, the selected independent rows, in increasing block order,
form a regular sequence of length sum_w r_w. Their quotient is precisely
k[z,sigma,tau]. Every intermediate quotient in this order is a polynomial
ring after the preceding substitutions.

Proof. Within each block multiply the selected rows by the invertible
constant matrix B_w^(-1). After the earlier substitutions, the resulting
relations are y_(w,j) minus a polynomial independent of all current pivot
variables. Successive elimination leaves a polynomial ring, and each next
relation is a monic polynomial in a new variable and hence a nonzerodivisor.
An invertible change of generators within the block does not change its
ideal or regularity: the Koszul complexes are isomorphic by the induced
exterior powers of that invertible matrix. Alternatively the original
selected rows generate the same graph ideal, and the invertible leading
matrix performs the same successive elimination. QED.

This is a CI of CODIMENSION sum_w r_w, not a zero-dimensional CI in all
variables. The residual ideal in the remaining kappa0+2 variables is still
essential. Thus this theorem does not replace the missing residual-height
or source-radical proof with raw equation counting.

## 4. Uniform linear-size nonlinear parameter bounds

The cited complete-kernel Theorem 4 applies to exactly L_w before the gauge;
the exact target gauge removes qg+2 dimensions. It therefore gives

    kappa0 <= m+n+b-qg-5,                                  (8)
    kappa0 <= m+n+a-qg-3 when e=1.                         (9)

Each kernel input has weight STRICTLY LESS than P(m+n), including absence
at the Euler-resonant weight P(m+n). At each weight there are at most two
raw kernel candidates, and restricting to the slice cannot increase this.
Their only possible weights are the H_i and M_p weights of that theorem.
No non-P-divisible, P-divisible or exceptional mixed candidate is dropped.

Hence the original quadratic number of completion coefficients reduces to
at most m+n+b-qg-3 nonlinear variables INCLUDING both source parameters.
For a fixed label type this is linear in Q. These are uniform upper bounds,
not a claim that every profile has the same kernel dimension or pivots.
For each profile the contraction is over its own coefficient field; the
proof makes no generic-rank substitution across different profile roots.

## 5. Exact terminal ideal and the zero-shift stratum

Over algebraically closed k, the following are equivalent for a fixed profile:

(a) no completion exists with sigma=1 and ANY tau;
(b) V(J_prof) has no point with sigma!=0;
(c) sigma belongs to radical(J_prof).

Indeed (b) implies (a), and (b) is equivalent to (c) by the Nullstellensatz.
For (a) implies (b), all equations are homogeneous for the positive weights.
Given a zero with sigma!=0, choose lambda with lambda^(R+Q)*sigma=1 and
scale EVERY variable by lambda to its assigned weight. The result is again
a zero and has sigma=1. Its tau remains an allowed arbitrary value, including
zero. This proves the implication without normalizing tau away.

Thus all-label, all-Q, all-profile completion emptiness is exactly this
source-radical assertion for the reduced ideal. It is enough, but stronger,
to prove that J_prof is primary to the full parameter origin. No such
radical or primary assertion is established in this note. No instance of
(C_d) is claimed without a dictionary.

## 6. Full-system computations and independent replay

The checker constructs L_w from the actual monomial supports and profiles,
chooses its constant pivots, then builds all nonlinear reconstruction and
residual circuits. It evaluates the reconstructed FULL polynomials and
independently differentiates them. At each test point, every chosen original
Jacobian row is zero, every other original row equals its residual circuit,
and no nonzero output monomial lies outside the retained residual set.
It includes the zero source origin and nonzero parameter assignments that
FAIL completion, ensuring the producer does not accept arbitrary tangents.

The F_1009 calibrations from the preceding kernel note give:

| Fixed modular profile | Sliced coefficients | Kernel + source inputs | Pivot rows | Retained rows |
|---|---:|---:|---:|---:|
| b=4,P=1,Q=2,m=7,n=18 | 858 | 18+2 | 840 | 483 |
| b=8,P=5,Q=1,m=5,n=13 | 1131 | 7+2 | 1124 | 587 |
| b=8,P=5,Q=3,m=11,n=29 | 4645 | 22+2 | 4623 | 2692 |

The retained-row counts include rows that simplify identically to zero;
none is discarded by a heuristic. Circuit node counts are 265016, 320198,
5974926. These are modular residual ideals at three stated profiles, not
all roots or characteristic-zero emptiness certificates. A separate exact
rational triangular example checks the graph identity and the nonzero
complementary residual, and both rational b=3 roots are derivative controls.

Initial execution: 2688450 exact assertions, 27.721 seconds, no Groebner
basis. Most assertions are support/dependency and full-row bookkeeping,
not independent theorems. The --export option writes every circuit input,
operation, coefficient reconstruction and residual, with explicit modulus.
No mathematical prediction failed. The first source directions at weights
R and R+Q were found compatible with the linear blocks in all three
calibrations; this was reconnaissance, not an attempted emptiness proof.

## First gap

The contraction and the selected regular sequence are proved above. The
remaining gap is sigma in radical(J_prof), uniformly in all labels, Q and
actual profiles. Full nonlinear compatibility is not inferred from the
kernel formula, constant pivots, or any of these modular replays. The prior
quadratic relative-module packet remains a valid presentation, but its
warning about deficient right ranks is superseded at the admissible scope
by the already committed centralizer-rank note. Independent referee review
and repository-wide integration gates remain outstanding.

## Controls

The checker differentiates the triangular automorphism, Jacobian-zero
composition and Abhyankar C,D directly. They are not treated as points of
an admissible fixed-profile completion scheme. Both rational b=3 profile
roots are controls only; K=2 is not re-solved here. Every zero profile tie
is inserted literally; no pivot is justified by a generic middle value.
The archived f+alpha*w, Max finite-row, (32,48) near-Keller and extreme-row
coefficient fixtures are NOT replayed in this checker. Their hypothesis
audits are: polynomial descent is not replaced, the COMPLETE top envelope
is imposed, and EVERY residual row (including J_11 or row 2 when present)
is retained. No argument accepts a finite prefix or infers a perfect-power
leading coefficient from a Jacobian-zero or Abhyankar control.
