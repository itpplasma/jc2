# R8 CI: recursive monic norm descent

**Hypotheses and scope.** Characteristic zero. Let B0 be a polynomial ring
over a field K, put B=B0[x] with positive grading wt(x)=r, and let U be a
finite free graded commutative B-algebra of rank D with a homogeneous B-basis.
Let f_1,...,f_s be homogeneous elements generating an ideal L in U. This note
proves a reusable algebraic descent theorem. Its application to the exact GGV
prefix uses only the already proved finite free covers and exact multiplication
matrices; BOTH leading roots and all zero strata remain. New claims are
**AUTHOR PROOF**, unreviewed. Full CI_d is not yet asserted.

Branch: worker/r8-ci-regular-sequence-gpt-6-astra-pro-20260916.
Inputs: norm-support theorem at 771b1d3; all monic R8 CI covers through
5e9bd745. Checker: `check_r8_ci_norm_descent.py`, exact local replay
22 PASS / 0 FAIL in 0.096 s.

    TERMINAL CLAIM: recursively shrink the low-coordinate base to K.
    ESTABLISHED: C=sqrt(Fit_0) for generic norm coefficients; every R8 cover
      is finite FREE, not just finite after localization.
    FIRST GAP: at each low-coordinate flag, prove the remaining prefix ideal
      is the unit ideal in the specialized finite algebra; equivalently one
      generic norm coefficient below has nonzero pure-x coefficient.
    FALSIFIER: a norm coefficient claimed monic whose x-top coefficient
      vanishes at one root, or a coefficient not lifting to the original J_d.
    FORBIDDEN: a nonzero norm at one modular point as an all-d theorem;
      integrality over B0[x] as nilpotence of x; quotienting by an element not
      proved to lie in J_d.

## 1. Norm coefficients lie in the original ideal

Let M_i be multiplication by f_i and introduce T=(T_1,...,T_s). Put

    G(T)=sum_i T_i f_i,
    M(T)=sum_i T_i M_i,
    N(T)=det M(T)=sum_alpha Delta_alpha T^alpha.             (1)

**Lemma 1.** Every Delta_alpha belongs to L intersect B.

Proof. The adjugate identity in End_(B[T])(U[T]) gives

    M(T) adj(M(T)) = N(T) Id.

Apply this equality to the basis vector 1 in U. If H(T) denotes the element
of U[T] represented by adj(M(T))1, then

    G(T) H(T)=N(T) in U[T].                                  (2)

The left side lies in L U[T]. Taking the coefficient of every T^alpha in
(2) gives Delta_alpha in L. Since the determinant has entries in B, each
Delta_alpha also lies in B. No flatness or reducedness is used. QED

Thus a coefficient of the generic norm is not merely a support witness: it
is an honest polynomial consequence of the original remaining equations.
When U=R/P with P subset J and every f_i the image of a row of J, choose
lifts of (2). Then each Delta_alpha has a representative in P+(remaining
rows), hence in J.

## 2. Homogeneous norm coefficients

Give T_i the compensating weight E-deg(f_i), for an arbitrary common E at
least every deg(f_i). Then M(T) is homogeneous of degree E as an endomorphism
of the graded free module after its basis shifts. Consequently N(T) is
homogeneous of degree D E. Equivalently, without auxiliary weights, the
coefficient Delta_alpha is homogeneous in B of degree

    deg Delta_alpha = sum_i alpha_i deg(f_i).                 (3)

This also follows directly from determinant multilinearity: a T^alpha term
chooses alpha_i columns from M_i, and the basis degree shifts telescope around
every permutation in the determinant.

In particular, if deg Delta_alpha=N r, then after setting the positive-weight
variables of B0 to zero one has

    Delta_alpha(0,x)=c_alpha x^N                               (4)

for a scalar c_alpha in K. The scalar is exactly Delta_alpha evaluated at
B0=0,x=1.

## 3. The monic descent theorem

**Theorem 2 (recursive norm descent).** Assume some coefficient Delta of
(1) has degree N r and

    Delta|_(B0_+=0,x=1) != 0.                                 (5)

Then, after division by that scalar, Delta is monic of degree N in x over
B0. Moreover Delta lies in L, and

    U/Delta U

is finite FREE over B0 of rank D N. If U=R/P for P subset J and L is generated
by images of elements of J, there is a lifted ideal

    P' = P+(Delta_tilde) subset J                              (6)

such that R/P' is the same finite free B0-module.

Proof. Homogeneity and (5) make the coefficient of x^N a nonzero scalar;
all other terms contain a positive-weight B0 variable. Hence Delta is monic
after scalar normalization. Lemma 1 proves Delta in L and supplies a lift
inside J. Since B0[x]/(Delta) is free over B0 with basis 1,x,...,x^(N-1),
and U is B-free of rank D,

    U/Delta U = U tensor_B B/(Delta)

is B0-free of rank DN. No claim that f_i itself vanishes in this quotient is
needed: P' is only a new complete-intersection SUBIDEAL of J used to shrink
the coefficient base. QED

The theorem may be iterated. Starting from an exact free cover over

    K[q_1,...,q_a],

process r=a,a-1,...,1. At stage r set q_1=...=q_(r-1)=0 and q_r=1. If the
remaining prefix ideal becomes the unit ideal in that finite fiber algebra,
the generic norm-support theorem says N(T) is not identically zero there.
At least one coefficient Delta therefore satisfies (5). Theorem 2 replaces
the cover by a new finite free cover over K[q_1,...,q_(r-1)]. After a steps
the resulting subideal of J is finite colength, proving CI_d.

This gives the exact equivalence

    CI_d
      <=> every recursive low-coordinate fiber is killed by the remaining
          prefix rows, r=a,a-1,...,1.                           (7)

The forward direction is immediate. For the reverse direction apply Theorem
2 repeatedly and then the Cohen-Macaulay parameter criterion. Statement (7)
is an algorithmic proof architecture, not a claim that the fiber condition
has already been established uniformly.

## 4. Why this is stronger than the previous Fitting reduction

The norm-support theorem compressed support into coefficients of one
determinant. Theorem 2 additionally proves that every successful coefficient
can be fed back into the actual ideal to reduce the polynomial base. Thus one
never needs a closed form for all D by D minors, nor a single global monomial
order for the original rows.

At a fixed stage one can search for a coefficient by evaluating scalar linear
combinations in the specialized finite algebra. Such a computation is only
reconnaissance unless the resulting coefficient is given an all-d symbolic
proof. The branch's d=3h and d=3h+2 polynomial boundary certificates are
already examples of the kind of monic relation Theorem 2 consumes, obtained
without determinants.

## 5. Provenance and controls

The only external algebra in the proof is the classical adjugate identity and
monic polynomial division. The support equivalence used in the iterative
criterion is the preceding norm-support theorem, whose provenance records
Stacks tags 0BD2, 07ZA, 07ZC and 00N7.

The checker verifies the adjugate identity in a nonreduced monic quadratic
algebra, verifies the generic-T coefficient identity, and replays homogeneous
monic division. Nilpotents and reducible fibers are allowed. No free coordinate
is inverted. No perfect-power, coverage or descent argument is introduced, so
all repository hostile controls retain their upstream scope.

## First gap

The general recursion is proved. What is still missing is the uniform fiber
unit theorem required by (7). The first unresolved family after the existing
boundary certificates is the mixed quadratic-forcing boundary d=3h+1 and,
after one successful descent, the lower indices r<floor(2d/3). Full CI_d,
(Res_j), B16 and JC2 remain OPEN. Independent review and the repository-wide
gate remain with the controller.
