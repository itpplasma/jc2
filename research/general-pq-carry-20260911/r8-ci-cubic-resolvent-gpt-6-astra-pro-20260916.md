# R8 CI: cubic Euler factorization and a positive inverse-series theorem

**Hypotheses and scope.** Characteristic zero, d>=4, the exact corrected
normalized R5 GGV descending construction, BOTH leading roots and ALL
free-coordinate strata. Set theta^2=d/3, lambda=1/(4(1-2theta)), and
J_d=(R_(2d),...,R_(3d-2)). Theorems 1-3 below are **AUTHOR PROOF**,
unreviewed. They prove the all-degree cubic identity and the previously
open scalar K_h nonvanishing for d=3h+2. They do NOT prove full CI_d.

Branch: worker/r8-ci-regular-sequence-gpt-6-astra-pro-20260916.
Inputs read: main 4a7add6, current R8 CI through acc034f, the R8 MR and
ten-generator handoffs, and the pending files now published at 18f9555
and 9577208. No other worker's file, PLAN, or proof graph is modified.

    TERMINAL CLAIM: CI_d for every d>=4, both roots.
    ESTABLISHED: R5 Sections 1-3,8; original R8 CI Section 2;
      boundary-cascade note's exact adjacent-degree row window.
    FIRST GAP: scalar obstruction now closed; the remaining arbitrary
      low-coordinate support still needs elimination.
    FALSIFIER: a failed rational kernel identity or inverse coefficient;
      omission of the marked q_(d-1)=0 condition.
    FORBIDDEN: positive scalar coefficients force complex variables real;
      finite signs are an all-degree theorem; formal rows replace actual
      source equations outside the explicitly proved cubic window.
    CHECK: check_r8_ci_cubic_resolvent.py; symbolic identity, independent
      positive recursion, and original-square rows; 58-second cap.

## 1. The complete three-index response factorizes

To avoid confusion with q(y), let U(t)=sum_(i=1)^(d-2)q_i*t^i and
D=t*d/dt. Define scalars and polynomials

    P=12theta^2-6theta, g=6(2theta-1)^2,
    X=D(P-D)^(-1)U=sum_i i*q_i/(P-i)*t^i,
    T=(D+g)(P-D)^(-1).                                    (1)

Every inverse in (1) is coefficientwise division by a scalar, only on
polynomials of the displayed bounded degrees. This is not inversion of
any free-coordinate polynomial or an unbounded formal resolvent.

**Theorem 1.** For 2d+1<=e<=3d-2, the ordinary-degree-three part of
R_e after c=0 is

    C_e=[t^e] C(t),       C(t)=(3/2) X*T(X^2).              (2)

In ordered-index notation C_e=sum_(i+j+k=e)N_ijk*q_i*q_j*q_k,

    N_ijk=(1/2)*ijk/((P-i)(P-j)(P-k)) *
      [(i+j+g)/(P-i-j)+(i+k+g)/(P-i-k)+(j+k+g)/(P-j-k)].    (3)

Every N_ijk, not just repeated-index coefficients, is strictly positive
at BOTH real embeddings, hence a scalar unit. Formula (3) also defines
and is positive for virtual positive indices whenever each pair sum<P.
Such virtual indices are used only for the scalar recurrence in Section 3.

Proof from the defining equation. Put k0=6-8d and
D_i=(2k0+4i)lambda-3. In the ordinary expansion of L from R5 the first
two responses, in ordered sums, are

    l_i=(6lambda-3/2)/D_i=-3theta/(P-i),
    M_ij=-[(k0+2(i+j))l_i*l_j-3lambda-3(l_i+l_j)+9/4]/D_(i+j).

The original equation gives the cubic coefficient

    N_ijk=(2/3)(k0+2(i+j+k))*(l_i*M_jk+l_j*M_ik+l_k*M_ij)
           -(l_i+l_j+l_k)-2(M_ij+M_ik+M_jk)+3/2.           (4)

The b source has degree at least three on c=0 and its nonconstant
multiplier has positive degree in this row range, so cannot contribute.
The mu0 row is outside the prefix and mu1=0 on c=0. All pair pivots are
inside R5's unit range. Substituting l,M into (4) and clearing their
six linear denominators gives (3). Equivalently the bracket in (3) is
3(P+2-4theta)*sum_pairs(P-i-j)^(-1)-3, since
P+g=3(P+2-4theta). This is a rational identity in theta,i,j,k; its
symbolic verification is included, rather than fitted degree values.
Symmetrization of the three equal convolution sums proves (2).

For the actual indices, P-(i+j)>=2d+4-6theta>0 at both roots: writing
d=3theta^2 makes the last expression 6(theta-1/2)^2+5/2>0. Likewise
P-i>0, and g>0 since |theta|>1. Every numerator and denominator in
(3) is positive. The same argument proves the stated virtual-index
version directly under its pair-sum hypothesis. QED.

This is a factorization of the cubic RESPONSE, not of the complete
nonlinear residual. It does not remove the quartic source resonance.

## 2. A positive diagonal multiplier has a signed cubic inverse

**Theorem 2 (independent algebra lemma).** Fix N>=1 and real numbers
mu_0>0, mu_j>=mu_0 for 1<=j<=N. Let M act diagonally by M(z^j)=mu_j*z^j
on truncated formal series. For every alpha>0 the unique series S with

    S(0)=1, S*M(S^2)=mu_0-alpha*z mod z^(N+1)               (5)

has [z^j]S<0 for EVERY 1<=j<=N. No monotonicity between mu_i and mu_j
for positive i,j is required. Replacing z by -z gives strict alternating
signs (-1)^(j-1) for the nonconstant coefficients of the positive-slope
inverse. The theorem is about determined scalar coefficients.

Proof. At index j the coefficient of the new S_j in (5) is
mu_0+2mu_j>0, proving unique recursive existence. Set Z=1-S^2,
Y=1-S=psi(Z), psi(Z)=1-sqrt(1-Z)=sum_(k>=1)a_k Z^k.
Then a_1=1/2, a_k>0, and

    a_k/a_(k-1)=(2k-3)/(2k)<1 for k>=2.

The first coefficient is Z_1=2alpha/(mu_0+2mu_1)>0.
For j>=2, rewriting (5) gives the exact coefficient identity

    (mu_j+mu_0/2)Z_j = [z^j]{
       psi(Z)*(M-mu_0)Z + mu_0*B(Z)},
    B(Z)=Z*psi(Z)-psi(Z)+Z/2
        =sum_(k>=2)(a_(k-1)-a_k)Z^k.                     (6)

Both expressions on the right have order at least two, so at degree j
they use only already known Z_1,...,Z_(j-1). Each coefficient of B is
strictly positive. If these earlier Z coefficients are positive, then
(M-mu_0)Z has nonnegative coefficients there; the coefficient of B(Z)
at j is strictly positive, already from its quadratic term and
Z_1*Z_(j-1) (or Z_1^2 at j=2). Induction proves Z_j>0. Since
Y_j=Z_j/2+[z^j]sum_(k>=2)a_kZ^k>0, S_j=-Y_j<0. QED.

The requirement mu_j>=mu_0 is load-bearing. The checker gives a positive
multiplier below that threshold for which the negative-coefficient
conclusion fails. No sign restriction is imposed on free GGV variables.

## 3. The marked adjacent-degree coefficient is never zero

Let d=3h+2, h>=2, r=2h+1, m=h-1. Set only q_i=0 for i<r and write
u=q_r, v_j=q_(r+j), 1<=j<=m. The exact rows

    G_j=R_(3r+j), 2<=j<=h,

are purely q-cubic, with no c or higher ordinary terms. Indeed
3r+h=7h+3<d+2r=7h+4, and 4r=8h+4 is larger still; two q factors,
or c plus one q, have weight below the window. The source is already
included by the definition of the residuals. For j<h,

    G_j=beta_j*u^2*v_j+terms using only u,v_1,...,v_(j-1),
    beta_j=3N_(r,r,r+j)>0.                                (7)

The actual mark q'(0)=0 removes q_(d-1), which would be v_h. It is NOT
added to the polynomial system. Define virtual scalar constants
A_0=A_1=1 and recursively A_j by setting all higher coefficients of the
formal cubic response to zero. Concretely,

    A_j=-sum_(i+k+l=j; i,k,l<j)N_(r+i,r+k,r+l)A_i A_k A_l
                 /(3N_(r,r,r+j)), 2<=j<=h.                (8)

The last row after the earlier scalar substitutions is K_h*v_1^h at
u=1, where

    K_h=sum_(i+k+l=h; i,k,l<h)N_(r+i,r+k,r+l)A_i A_k A_l
        =-3N_(r,r,r+h)*A_h.                               (9)

**Theorem 3.** At both embeddings, (-1)^(j-1)A_j>0 for 1<=j<=h,
and (-1)^h K_h>0. In particular K_h is a unit for EVERY h>=2.

Proof. In (2) write X=t^r*x_0*S(t), where
x_j=(r+j)/(P-r-j)>0. The scalar substitution q_r=1,q_(r+1)=1 gives
S(0)=1 and S_1=x_1/x_0>0. These are definitions of the coefficients
A_j, not restrictions imposed on solutions. The shifted diagonal
multiplier on S^2 has coefficients

    mu_j=(2r+j+g)/(P-2r-j), 0<=j<=h.                       (10)

Their denominators are positive. In fact |theta|=sqrt(h+2/3)<=h for
h>=2, and P-2r-h=7h+6-6theta>=h+6>0. Also mu_0>0, and
mu_j-mu_0=j(P+g)/[(P-2r-j)(P-2r)]>0 for j>0.
Apply Theorem 2 with z=-t, and with slope chosen so S_1=x_1/x_0.
The unique scalar inverse has the strict alternating signs. Since
A_j=(x_0/x_j)S_j, its signs are identical. The virtual index r+h=d-1
has positive denominators too; thus (9) proves the claimed K_h sign.
No complex free variable was declared positive. QED.

This closes exactly the K_h gap of the preceding boundary-cascade note.
The companion adjacent-certificate note gives the polynomial clearing
of denominators and its lift; (9) alone is not yet a full CI_d proof.

## 4. Checks, controls, and remaining target

`python3 check_r8_ci_cubic_resolvent.py`: 80 PASS, zero failures,
1.364 seconds, 58-second cap. The full three-index rational identity
is checked symbolically. The inverse theorem is checked against direct
cubic inversion for nonmonotone rational multipliers satisfying its
hypotheses, and against a control violating them. Every ordinary cubic
coefficient is compared with the ORIGINAL square at d=4,5,6 with all
free variables. The adjacent recurrence and marked K are compared
through d=38, both roots, with all higher q coordinates retained.
Finite probes do not supply the uniform sign proof; Section 2 does.

An initial un-factored multivariate simplification exceeded the local
45-second command cap; factoring the two rational expressions first
reduced the complete checker to the recorded time. No identity changed.
Every mathematical prediction matched. No rational Groebner search,
repository-wide gate, or independent referee is claimed.

Controls: positive scalar coefficients do not exclude complex zeros
(e.g. x^3+y^3 vanishes at (1,-1)). The positivity argument concerns
uniquely determined A_j and K_h, not arbitrary free parameters. The
mark is retained as the missing v_h row coefficient, not replaced by
a translation or a different normalization. The d=3 exceptional family
is outside the scope and remains in the sibling section checker. The
completion, finite-row, near-Keller, extreme-row, Abhyankar, triangular
and composition controls keep their upstream corrected-dictionary
scope; no new descent, coverage or perfect-power inference is made.

First gap: arbitrary remaining low-coordinate support for the full
J_d. Neither the cubic identity nor a single scalar obstruction is
identified with all d-1 rows. Full CI_d, B16 and JC2 remain unproved.
