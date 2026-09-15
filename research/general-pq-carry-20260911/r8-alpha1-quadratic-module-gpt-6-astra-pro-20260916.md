# R8-8 continuation: exact quadratic completion and its relative module

AUTHOR PROOF for the presentation and preprocessing theorems below; independent
review required. Work over an algebraically closed characteristic-zero field.
Assume exactly the unmarked R4 equality-order envelope (8.1)-(8.2), with
b>=3, a,c>=1, a+c=b-1, e in {0,1}, P,Q>=1, gcd(P,Q)=1,
PK=ba-e, PL=bc-1+e, m=KQ+a, n=LQ+c, 2<=m<n, gcd(m,n)=1,
and c>a or c=a,e=1. All leading-profile roots and every middle-zero stratum
are retained. K>=3 is the target; K=2 is used only as a checker calibration.
No additional literal-descent marks are assumed or discarded from a claimed
marked equivalence: the theorem here concerns the unmarked system only.
The uniform completion-emptiness theorem remains OPEN.

## Working packet

TERMINAL CLAIM: exclude every full-source completion for K>=3, uniformly Q.
ESTABLISHED: reviewed R4 section 8; R6 section 1 profile equations; the prior
R8 gauge-slice note, sections 2-3 (AUTHOR PROOF, not independently promoted).
FIRST GAP: no uniform exclusion of the gauge-fixed full-source coefficient
scheme is known in this delivery.
FALSIFIER: a missed profile root, parameter division on a zero stratum, an
omitted Jacobian row, or failure of the explicit reconstruction.
FORBIDDEN: raw variable counting proves a CI; maximal rank is automatic;
profile rigidity excludes completion; fixed-case computations prove all Q.
CHECK: checks/r8_alpha1_quadratic_completion.py and
checks/r8_alpha1_linear_completion.py. Predictions precede execution in their
headers. No Groebner bases, parameter pivots, or cluster elimination were run.

References are all under research/general-pq-carry-20260911/:
- r4-alpha1-residual-emptiness-gpt-6-astra-pro-20260914.md, sections 5-8;
- r6-alpha1-completion-gpt-6-astra-pro-20260915.md, sections 1-3;
- r8-alpha1-label-repair-gpt-6-astra-pro-20260916.md, sections 1-3;
- r8-alpha1-gauge-slice-gpt-6-astra-pro-20260916.md, sections 1-5.
The last two are on this worker branch and remain AUTHOR PROOF.

## 1. Removing epsilon does not permit fixing a profile root or its scale

Set C=b(b-1)-1, N=K+L=C/P and R=bQ+P. Then m+n=NQ+b-1.
An original face coefficient of F at its h-th tie is
x_h*epsilon^(m-hQ), and that of G is beta_h*epsilon^(n-hQ).
Since epsilon is nonzero, put

    Ftilde=epsilon^(-m)F, Gtilde=epsilon^(-n)G,
    xtilde_h=epsilon^(-hQ)x_h, betatilde_h=epsilon^(-hQ)beta_h.

The coefficient identity defining beta_h respects this scaling. Moreover

    chi=epsilon^(b-1)*m*C*beta_N

becomes chi_tilde=m*C*betatilde_N after the target rescaling, because
b-1-m-n=-NQ. Thus normalization epsilon=1 is an exact equivalence with a
separate invertible epsilon parameter; it neither changes r+v+1 nor requires
a source-coordinate transformation. The inverse is given by the displayed
powers of epsilon. In particular, x_K is NOT additionally set to 1: that
would need a further justified normalization. Extra marks, when supplied,
must be pulled back under this explicit inverse, retaining epsilon.

## 2. All profile branches in a bilinear presentation

Introduce x_1,...,x_K and y_1,...,y_L,y_N. Define x_0=y_0=1 and set

    y_(L+1)=...=y_(N-1)=0

as literal prescribed coefficients, not as assumptions about free variables.
For every 1<=j<=N impose

    m*j*y_j = sum_(h=1)^min(K,j) ((m+n)*h-m*j)*x_h*y_(j-h).       (P_j)

**Theorem 1.** Equations (P_j) give exactly the truncated binomial profile
with its complete gap. Nonzero source is imposed by the single quadratic

    zinv*y_N-1=0.                                             (S)

It implies both x_K!=0 and y_L!=0, without discarding any other zero stratum.

Proof. Put A(u)=1+sum x_h*u^h and Y(u)=sum_(j=0)^N y_j*u^j, with the
specified middle zeros. The identity A*(A^(n/m))'=(n/m)*A'*A^(n/m)
gives (P_j) by extracting u^(j-1). Conversely m*j is a nonzero constant,
so induction uniquely recovers every binomial coefficient through N.
The imposed middle zeros therefore are exactly the R4 gap equations,
not a weakening or a strengthening of them.

At j=N every summand except h=K contains a prescribed middle zero. Hence

    m*N*y_N=(n*K-m*L)*x_K*y_L.                               (E)

Here

    delta=n*K-m*L=Kc-La = a/P if e=0, and -c/P if e=1.

It is a nonzero integer; no determinant-one assumption is made. Thus (S)
forces the two endpoints to be units. Conversely any nonzero-source R4
profile defines y_j and uniquely determines zinv=1/y_N, proving the exact
scheme-level equivalence on the nonzero-source open locus. QED.

This avoids expanding large powers A^(n/m), choosing a number-field root,
or saturating by a product of middle coefficients. The defining equations
are bilinear, including the inverse-variable equation (S).

## 3. Complete gauge-fixed Jacobian equations

For d=m,n keep precisely

    S_d = {(d,bd)} union
          {(i,h): 0<=i<d, 0<=h<bd, R*i-Q*h<=P*d}.

For F, the tie indexed by j=0,...,K is

    (i,h)=(m-jQ, b(m-jQ)-jP), with coefficient x_j.

For G use j=0,...,L and coefficient y_j. The j=0 coefficients are 1.
Every other allowed coefficient is free, including zero, except for the
explicit target-gauge slice. Put q=floor((n-1)/m) and impose

    f_(0,0)=0,     g_(jm,bjm)=0, 0<=j<=q.                   (G)

The preceding R8 gauge-slice theorem supplies the polynomial normalization
and its inverse F=F_slice+A, G=G_slice+H(F_slice), deg H<=q. Those parameters
must be retained when reconstructing non-gauge-invariant literal marks.
No face tie is one of these gauge pivots: its weight is Pm or Pn, while
the pivot weights are 0 or Pjm<Pn.

Let f_ih,g_jk denote the resulting coefficients, with absent entries zero.
For EVERY possible output monomial impose

    E_uw = sum_(i+j=u+1,h+k=w+1) (i*k-h*j)*f_ih*g_jk
           -m*C*y_N * [r^u v^w](r+v+1)^(b-2) = 0.          (J_uw)

For u,w>=0 the source coefficient is

    (b-2)!/(u! w! (b-2-u-w)!) if u+w<=b-2, and 0 otherwise.

Bounds u<=m+n-1 and w<=b(m+n)-1 suffice. The producer actually enumerates
every nonzero monomial-pair contribution and every source term. Only rows
that are identically zero as symbolic polynomials are omitted. It never
accepts a finite prefix in place of this whole system.

**Theorem 2.** The unmarked R4 completion scheme, after the explicit
epsilon and target-gauge normalizations, is exactly the scheme defined by
(P_j), (S), and all (J_uw). Every defining equation has ordinary degree at
most two. Before linear preprocessing the entire system is affine bilinear
in the following two blocks:

    left:  x_1,...,x_K, all free F coefficients, zinv;
    right: y_1,...,y_L,y_N, all free G coefficients.          (B)

Proof. Theorem 1 reconstructs all profile coefficients uniquely and exactly.
The support and ties are the defining R4 support and ties. Direct
monomial differentiation gives (J_uw), and equality of all polynomial
coefficients is equivalent to the complete Jacobian identity. The source
scale is m*C*y_N!=0 by (S). Conversely any solution of this presentation
therefore reconstructs a full polynomial completion, followed, when desired,
by the explicit gauge and epsilon inverse maps. Each product in a Jacobian
row is an F coefficient times a G coefficient; (P_j) has products x_h*y_k;
(S) has zinv*y_N. All other terms are linear or constant. This proves both
degree statements and the equivalence. QED.

This theorem is uniform in the label and Q. It is NOT an emptiness proof.
It also does not identify the resulting system with any particular C_d.

## 4. Exact relative module, with every rank stratum retained

Let X and Y be the left and right blocks in (B). Each equation has the form

    M(X)*Y=h(X),                                           (M)

where every entry of M and h is affine in X. The method relative_module()
returns this matrix and right-hand side from every equation, including the
profile and saturation equations.

For a fixed left point X, consistency is EXACTLY

    rank M(X) = rank [M(X) | h(X)].                         (R)

For each possible rank r, the corresponding locus is covered by choosing
an r-by-r minor of M that is nonzero and imposing every (r+1)-by-(r+1)
minor of the augmented matrix to vanish. At r=0 this means M=h=0;
the inverse-variable equation makes that stratum empty automatically.
No stratum is discarded merely because it has less than generic rank.
The right-coordinate fiber on a consistent rank-r stratum is the complete
affine solution space, of dimension number_of_right_variables-r.

Proof. Choosing a nonzero minor gives r independent columns. Vanishing
of the augmented (r+1) minors says that every other column, including h,
lies in their span. Gaussian elimination then reconstructs all solutions
with their kernel parameters. Conversely a solution implies h is in the
column span, proving (R). These are elementary finite-dimensional linear
algebra statements at each point, not a generic-rank extrapolation.

Thus uniform completion emptiness is equivalent to absence of ANY left
point satisfying (R), for every admissible label. Proving only a statement
on the largest-rank open locus would leave a genuine gap.

## 5. Constant-pivot preprocessing and exact reconstruction

**Theorem 3.** Exhaustive elimination of affine-linear equations using only
nonzero rational CONSTANT pivots preserves the solution scheme, every zero
stratum, and the bound of two on polynomial degree. It gives explicit
affine formulas reconstructing all eliminated variables.

Proof. For a constant pivot d!=0, an equation d*v+ell=0 uniquely determines
v=-ell/d as an affine expression in the remaining variables. Substitution
is an isomorphism of the corresponding coordinate rings. Composing such
maps remains affine, so substituting into a quadratic equation cannot raise
its degree. Clearing rational scalar denominators and common integer
factors multiplies an equation by a field unit. Repeating this argument
proves the theorem, including its scheme-level assertion. No polynomial
in free parameters is divided out. QED.

The second script performs this operation until no nonconstant affine
linear equation remains. It writes an exact reconstruction witness and
row map. Original rows are replayed under the composed witness; the checker
also independently differentiates the reconstructed F,G at deterministic
rational coefficient assignments. A zero constant row is discarded; a
nonzero constant row is flagged, never silently discarded.

## 6. Exact fixed-system outputs, not extrapolations

The two smallest K=3 labels give the following unspecialized systems.
Their profiles are NOT fixed to one root or normalized by x_K=1.

| Label | Original quadratic variables/equations | Module M over left variables | After constant pivots |
|---|---|---|---|
| b=4,P=1,Q=2,m=7,n=18 | 871 / 1335 | 1335 by 750, over 121 left variables | 846 / 1289 |
| b=8,P=5,Q=1,m=5,n=13 | 1144 / 1723 | 1723 by 986, over 158 left variables | 1117 / 1678 |

There are respectively 1323 and 1711 nonzero symbolic Jacobian rows.
The raw free completion-coefficient counts are 862 and 1135; four target
gauge variables are removed in either case. The remaining variables include
K+L+1 profile variables and the inverse variable. Constant-pivot rounds
remove 21+4 and 24+3 variables, respectively. Neither computation gives a
constant contradiction. A b=4,e=0,K=4,L=7,Q=1 system is a further control.

Observed checker results in this continuation:

    quadratic/module checker: 7040 exact checks, 1.108 seconds;
    affine-reconstruction checker: 10446 exact checks, 11.853 seconds.

Reproduce from repository root:

    python3 research/general-pq-carry-20260911/checks/r8_alpha1_quadratic_completion.py --check
    python3 research/general-pq-carry-20260911/checks/r8_alpha1_linear_completion.py --check

The latter script exports complete characteristic-zero msolve-format input,
without invoking msolve. Example arguments after the script path:

    --b 4 --a 1 --e 1 --P 1 --Q 2 --output alpha1_b4_Q2_reduced.ms
    --b 8 --a 2 --e 1 --P 5 --Q 1 --output alpha1_b8_Q1_reduced.ms

The generated inputs are 1,469,790 and 2,532,850 bytes. They exceed the
packet's 1 MB local msolve-probe limit and were NOT passed to a local CAS.
Heavy elimination belongs to the controller. Row maps and exact affine
reconstruction witnesses accompany each file.

## First gap

The exact bilinear presentation and reconstruction are complete author
proofs. What is NOT proved is that (M) has no rank-consistent left point at
every K>=3 label, uniformly in Q. No gauge-fixed CI or maximal-rank theorem,
all-label C_d reduction, or fixed-system unit-ideal certificate is supplied.
In particular neither smallest K=3 label is excluded by the preprocessing.

## Controls and prediction audit

Executed: direct coefficient checks on both full K=3 envelopes and an e=0
control; all profile recurrences against independent binomial expansion;
both b=3,Q=2 profile roots, whose bare faces fail precisely the missing
constant and v source coefficients; every original row after affine
reconstruction; automorphism, Jacobian-zero and Abhyankar controls by direct
differentiation. Arbitrary sparse numeric assignments used for row identities
are explicitly NOT claimed to solve the profile equations.

Not replayed: the archived f+alpha*w, Max finite-row and (32,48) fixtures.
Their relevant safeguards remain explicit: unmarked support never implies
literal descent; all Jacobian rows are retained; no early-row agreement is
accepted as a full-source solution. Both endpoints are protected only by
(E) and nonzero source, never by an assumption about a middle coefficient.
No b=8 middle-zero stratum or leading-profile root is removed. The terminal
claim is not promoted. No stated computational prediction failed; the
constant-pivot simplification was modest and produced no contradiction.
