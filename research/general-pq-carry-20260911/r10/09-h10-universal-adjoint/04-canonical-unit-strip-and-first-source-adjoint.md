# Canonical unit-strip elimination and the first source adjoint

2026-09-15. GPT-6 Astra Pro. **AUTHOR PROOF; independent review pending.**
Decision: FOLLOW THROUGH beyond the generic cofactor atlas. This note
constructs a UNIVERSAL coefficient-independent unit-pivot pattern, then
excludes its first resultant-zero stratum by actual source adjoints.
Universal H10 remains OPEN on the exact remaining reduced system.

Base main: 2eee20e8262c66033c8242ba76061f175d71436d. The complete translated
bridge and the raw map are as in note 01. This is a dual/row-elimination
construction, independent of the primal Rees saturation. It does not
specialize to a corner, m=3, H5 or B16.

## 1. Work in the same translated SOURCE polynomial, not a new endpoint

Write xi=x-1 and

 A(xi,y)=P(1+xi,y)=sum_(i=0)^I A_i(y) xi^i,
 B(xi,y)=Q(1+xi,y)=sum_(j=0)^L B_j(y) xi^j,

where

 I=mU, L=nU, D=mV, E=nV, 1<m<n, U,V>=1,
 deg A_i<=D, deg B_j<=E,
 [y^D]A(xi,y)=tau*(1+xi)^I, tau in A_base^*.

Thus A_0(y) has degree D, leading coefficient tau, and D>=2. To avoid a
notation collision, the coefficient ring is called A_base; it may be
nonreduced. The polynomial A above is the first component, not that ring.

The raw spectral chart is xi=u*t^rho, y=t^-h. Its coefficient g_(j,rho*j-h*b)
is exactly [y^b]B_j. This is only a relabelling of the SAME raw variables.
Every original inverse-binomial mark and every nonlinear H9 relation is
still imposed on them. The complete Jacobian maps are related by

 J_(u,t)(F,G)=-h*t^(rho-h-1) J_(xi,y)(A,B)(u*t^rho,t^-h). (1)

Consequently the source-polynomial target rectangle and the raw target
of note 01 differ by a row relabelling and the scalar unit -h. A source
adjoint on J_(xi,y) is transported to a raw Jacobian covector by dividing
its row weights by -h. Mark weights are unchanged.

## 2. The unit minor exists on EVERY coefficient stratum

Use ALL raw B coefficients with j>=1 as pivot columns. For each
k=1,...,L, select the coefficient rows of xi^(k-1)y^(D-1+b), b=0,...,E,
of the COMPLETE polynomial Jacobian J_(xi,y)(A,B).

There are R=L(E+1) selected columns and rows. Denote this square block by P.

**Theorem 1 (universal unit minor).** With k ordered increasingly and b
ordered increasingly within each block,

 det P=(-D*tau)^[L(E+1)] * (L!)^(E+1) in A_base^*.         (2)

In the raw spectral target the corresponding determinant is

 (h*D*tau)^[L(E+1)] * (L!)^(E+1).                       (3)

No root, resultant, discriminant, free coefficient or nonconstant minor
has been inverted in (2)--(3).

Proof. Put R_r(y)=[xi^r]J(A,B). Direct differentiation gives

 R_r=sum_(i+j=r+1) (i*A_i*B_j' - j*A_i'*B_j).            (4)

For r=k-1 a coefficient of B_j can occur only when j<=k. Thus the selected
matrix is block lower triangular in k. The diagonal block j=k is the
high-coefficient multiplication map by -k*A_0'(y). Since deg A_0'=D-1
with leading coefficient D*tau, its row indexed by b receives columns
b'>=b, with diagonal entry -k*D*tau. Thus each diagonal block is upper
triangular and has determinant (-k*D*tau)^(E+1). Multiplication proves
(2). Equation (1) gives (3). Every displayed scalar is a unit in any
C-algebra carrying tau^-1, including nonreduced algebras. QED.

All selected rows are homogeneous: y degree D-1+b is positive because
D>=2, whereas the source is the constant kappa. In particular no source
row has been discarded or used as a homogeneous pivot by accident.

## 3. A recursive global splitting by polynomial long division

Put B_0=b(y), deg b<=E. Define, successively for k=1,...,L,

 H_k=sum_(i=1)^min(I,k)
          (i*A_i*B_(k-i)' - (k-i)*A_i'*B_(k-i)),

 B_k=quo_y(H_k, k*A_0'),                               (5)

where quo_y is ordinary Euclidean division over A_base by a polynomial
with UNIT leading coefficient. Then

 R_(k-1)=rem_y(H_k,k*A_0'), deg R_(k-1)<D-1.             (6)

**Theorem 2 (canonical whole-G reconstruction).** Formula (5) gives the
unique B of the complete rectangle, with prescribed B_0=b, satisfying
ALL R=L(E+1) selected homogeneous rows. Every B_k depends A_base-linearly
on b. Thus their common kernel is a globally split free module of rank
E+1, parametrized by b's coefficients. This statement commutes with EVERY
base change preserving the stated unit tau, with no rank hypothesis.

Proof. In (4), the unknown B_k occurs only as -k*A_0'*B_k. The degree of
H_k is at most D+E-1, so its quotient in (5) has degree at most E. The
vanishing of all coefficients of y degree at least D-1 is exactly the
assertion that H_k-k*A_0'*B_k is the Euclidean remainder. Unit-leading
polynomial division exists, is unique, and is linear in its dividend
over an arbitrary commutative ring. Induct on k. QED.

Equivalently, after row/column permutation the full T is [[P,Q],[R,S]],
with P the permanent unit block above. Every adjoint of

    T_hat=S-R*P^-1*Q                                   (7)

lifts by

    lambda=(-nu*R*P^-1,nu), lambda*T=0.                 (8)

Its exact source evaluation is nu*b_hat. Here the removed Jacobian rows
have zero source, so they introduce no kappa-dependent affine shift.
Any later removal of a prescribed mark DOES introduce its actual shift.

The only Jacobian rows no longer written explicitly are exactly those
proved equivalent to (5). The remaining rows comprise

 - r=0,...,L-1: y degrees 0,...,D-2;
 - r=L,...,I+L-1: y degrees 0,...,D+E-1.

Their number is L(D-1)+I(D+E). All marks and all actual H9 equations are
added to those rows on the same reconstructed B. There is no U1-window
truncation and no claim that a projected fractional-power remainder has
B's global support.

## 4. The highest-y mark removes one more variable, without a zero stratum

The complete original highest-y marking, after its constant invertible
binomial row transform, includes

    [y^E]B_0=tau_n, tau_n in A_base^*.                   (9)

The row in (9) has pivot 1 on b_E. Thus the complete affine linear system
has a global exact parametrization with at most E=nV free coefficients
before the remaining residual equations. The affine shift tau_n must be
retained in (7)--(8). Other face marks are NOT dropped.

For this particular highest-y family, the other coefficients are also
forced by the selected Jacobian rows and (9). Indeed write a_D(xi),b_E(xi)
for the top y coefficients. The top Jacobian row is

    E*a_D'*b_E-D*a_D*b_E'=0,
    a_D=tau*(1+xi)^I.

Its xi-coefficient recurrence has unit scalar pivots; the unique solution
with b_E(0)=tau_n is tau_n*(1+xi)^(IE/D)=tau_n*(1+xi)^L.
The equality IE/D=L uses the ACTUAL rectangle ratios m,n,U,V.
This proves the entire highest-y mark family, rather than assuming its
coefficients can be independently gauged. Retaining these redundant rows
is harmless; every other source/face equation remains in the reduced map.

## 5. The first low source row provides a genuine resultant-zero adjoint

Let

    C(y)=A_0'(y)/(D*tau), deg C=d=D-1, C monic,
    R0=A_base[y]/(C),
    a1=class(A_1), Delta=det(multiplication by a1 on R0).  (10)

R0 is finite FREE of rank d, even for repeated roots or nilpotent bases.
The complete xi^0 Jacobian equation is

    A_1 B_0' - A_0' B_1=kappa.

Reducing modulo C gives the exact finite-algebra source equation

    a1 * class(B_0')=kappa*1 in R0.                     (11)

**Theorem 3 (source-forced unit, not generic localization).** In the
incidence ring of (11),

    Delta*Norm_R0(class(B_0'))=kappa^d.                 (12)

Hence on kappa!=0, Delta is necessarily a UNIT. Its inverse in that
incidence ring is Norm_R0(class(B_0'))*kappa^-d.
The stratum Delta=0 has no nonzero-source solution, including over any
nonzero nonreduced C-algebra.

Proof. Multiplication maps in the finite free algebra obey M_ab=M_a M_b.
Equation (11) makes their product kappa times the identity. Taking
determinants gives (12). No eigenvalue, simple-root, reducedness or
separability assumption is used. The determinant of kappa*Id is kappa^d,
so (12) explicitly constructs the required inverse. QED.

This is an exact polynomial incidence certificate: modulo the coefficients
of (11), the identity holds. Before quotienting, det(M_a1 M_B0')-kappa^d
is in their ideal by expanding det(kappa*Id+M_remainder)-kappa^d.
Thus its Delta=0 consequence is not merely a geometric rank argument.

There are also EXPLICIT LINEAR ADJOINTS on every field-valued Delta=0
fibre. Let M_a1 be the multiplication matrix in (10). Since it is singular,
a1 is not a unit, so 1 is NOT in its image: a1*z=1 would give its inverse.
Apply note 02's cofactor family to (M_a1,1). It supplies, on exact rank
charts and a nonzero source-minor open,

    psi*M_a1=0, psi(1)=1.

On the complete source target define

    lambda_psi(H)=psi(class([xi^0]H modulo C)).          (13)

For EVERY raw B, (4) and (10) give lambda_psi(J(A,B))=0. On the actual
source lambda_psi(kappa)=kappa. Set all mark weights to zero and transport
by (1) to obtain a genuine adjoint of the COMPLETE raw T.

Thus (13), not only a necessary primitive, excludes the entire
resultant-zero sector for every corner. Its construction keeps repeated
roots through the algebra R0; it does not select a simple sheet. On a
common-root cover the same adjoint is simply evaluation of the xi^0
Jacobian row at a root shared by A_0' and A_1, but (13) needs no such
root choice. Exact rank charts have the nilpotent semantics of note 02;
(12) separately supplies the all-ring inconsistency certificate.

## 6. On the surviving stratum, another exact parameter reduction

Having EXCLUDED Delta=0, work on its explicitly named complement Delta!=0.
The inverse of M_a1 is adj(M_a1)/Delta. Let Z(y), deg Z<d, be the unique
representative of a1^-1 in R0. Then (11) is equivalent to

    B_0'(y)=kappa*Z(y)+C(y)*Q(y), deg Q<=E-D.            (14)

Consequently all solutions of the first angular source row are

 B_0(y)=c0+kappa*Integral_0^y Z(v)dv
                    +Integral_0^y C(v)Q(v)dv,           (15)

followed by the reconstruction (5). These integrals mean termwise
polynomial integration over a C-algebra; only nonzero integer coefficients
are divided by, and the free constant c0 is retained.

Proof. A polynomial has zero class modulo monic C exactly when it is a
multiple of C. The degree bound in (14) follows from deg B_0'<=E-1,
deg C=D-1, deg Z<D-1. Conversely (14) gives (11), and (5) supplies B_1
with the exact xi^0 high rows. Polynomial division then makes the low
remainder equal to kappa, not just congruent to it. QED.

Before imposing (9), (15) has E-D+2 free parameters: c0 and E-D+1
coefficients of Q. The top marking (9) is exactly

    [y^(E-D)]Q=E*tau_n.                                (16)

Indeed C is monic and the kappa*Z term has lower degree. Therefore the
complete universal problem, with its first angular source row solved,
has an exact affine parametrization with only

    E-D+1=(n-m)V+1                                     (17)

remaining scalar parameters. All other Jacobian rows, endpoint/source
marks and actual nonlinear H9 equations still constrain those SAME
parameters. Constant c0 is included in (17), not discarded as a kernel
mode. Further constant-term normalization, when actually prescribed,
may eliminate it by a unit pivot; that is not assumed here.

This reduces the parameter count uniformly, not the solution set by
an unsupported implication. It applies to h=1 and h>1, all Lag signs,
collisions and all allowed coefficient rings. The remaining source
compatibility is NOT asserted empty. In particular solving a first
source row is not a solution of the complete U1 residual system.

## 7. Explicit finite precision for the normalized bottom cochain

Set Y=t^h and q=(rho-h)/(hD). At angular degree zero,

    U_0(Y)=tau^-1 Y^D P(1,Y^-1), U_0(0)=1.

In the full target indexing (i,b) of note 01, the bottom cochain is

    beta_(i,b)=0 if i>0,
    beta_(0,b)=[Y^b]U_0(Y)^q, 0<=b<D+E.                (18)

Proof. For i=0 the target t exponent is rho-h(b+1)-1. In the residue
u^-1 t^(-(rho-h)) U^q, the required compensating power is exactly hb.
No negative or higher angular coefficient of U exists. QED.

Thus precisely D+E=(m+n)V coefficient slots suffice to construct beta;
there is no hidden infinite-jet limit or scalar-root extension. Its
source coefficient is the constant binomial coefficient 1.

Its adjoint defect is supported only on angular columns j=0,1: the
coefficient [u^1]G F_t W of note 01 cannot receive an angular monomial
of degree >=2. This is an exact sparse starting point for the recursive
adjoint lift (8), but does not declare its remaining low-band defect zero.

## 8. Pre-execution predictions and precise frontier

Predictions fixed in this commit before the new unit-strip checker:

P1. Direct source-plane Jacobian columns give exactly the determinant (2),
    for independent polynomial examples with varying m,n,U,V and tau.
P2. Quotient recursion (5) makes every selected row zero and reconstructs
    the original B_0 exactly; all unselected rows are still recorded.
P3. The full top-y family follows from (9) and the selected rows.
P4. Multiplication matrices satisfy the norm identity (12), including a
    repeated-root and a dual-number specialization.
P5. A resultant-zero cofactor adjoint (13) annihilates EVERY raw G column
    and evaluates to kappa, not just to a bare source-row coefficient.
P6. On Delta!=0, (15),(16) solve the first FULL angular Jacobian row with
    its source and have exactly (n-m)V+1 free parameters.
P7. The existing bottom checker independently verifies (18) and the
    transgression by differentiating source polynomials and expanding the
    three u-linear factors of G F_t W. Its 783 controls already pass.

FOLLOW THROUGH: carry a dual of the small reduced map through (8) and
(15), with every remaining equation retained. The first genuinely missing
universal implication is now source separation for that complete reduced
map on Delta!=0, not existence of a raw transpose, not an unspecified
generic pivot, and not survival on the resultant-zero sector (which is
excluded here). No unit ideal for the surviving H9 system is claimed.
