# The zero key-polynomial branch is universally impossible

2026-09-16. Evidence: AUTHOR PROOF, independent review pending.
Decision: FOLLOW THROUGH on the new key-polynomial split of 012.
This note completely excludes the branch `Ystar=y` for every terminal positive
contact. It uses the full constant Jacobian and only a legal triangular source
coordinate change. The nonzero branch `Ystar-y != 0` remains.

## 1. Hypotheses and the exact zero branch

Let P,Q in C[x,y] satisfy

    J(P,Q)=kappa in C^*,                                (1)

and let 1<m<n, D,H>0 be the integers supplied by a terminal radial contact.
Put

    c=H/D in Q_{>0}.                                    (2)

Theorem 12.1 constructs

    Ystar=D/(H*kappa)*(m*P*Q_x-n*Q*P_x).

Assume its zero branch

    Ystar=y.                                             (3)

Equivalently

    A:=m*P*Q_x-n*Q*P_x=c*kappa*y.                       (4)

No contact coefficient, root, resultant or generic minor is used below.

## 2. A second exact Wronskian component

Define

    B:=m*P*Q_y-n*Q*P_y.                                 (5)

A direct derivative calculation, using (1), gives

    B_x-A_y=(m+n)*kappa.                                (6)

Indeed

 B_x-A_y
 =m*(P_x Q_y-P_y Q_x)-n*(Q_x P_y-Q_y P_x)
 =(m+n)*kappa.

By (4), A_y=c*kappa, hence

    B_x=(m+n+c)*kappa.                                  (7)

Therefore for a unique polynomial f(y) in C[y],

    B=kappa*((m+n+c)*x+f(y)).                           (8)

This uses only ordinary polynomial integration in x.

## 3. The global triangular eigenvector field

Put

    lambda=m+n+c>0,
    V=((B/kappa)*partial_x-(A/kappa)*partial_y)
      =(lambda*x+f(y))*partial_x-c*y*partial_y.          (9)

Then

    V(P)=m*P,       V(Q)=n*Q.                           (10)

Proof. From (4)--(5),

 B P_x-A P_y
 =m P*(Q_y P_x-Q_x P_y)=m*kappa*P,

while

 B Q_x-A Q_y
 =-n Q*(P_y Q_x-P_x Q_y)=n*kappa*Q.

Divide by kappa. QED.

Thus the zero key branch turns the actual Keller pair into two positive-weight
eigenpolynomials of one explicit triangular polynomial vector field.

## 4. A legal polynomial shear diagonalizes V

There is a unique polynomial g(y) satisfying

    c*y*g'(y)+lambda*g(y)=f(y).                         (11)

For f(y)=sum f_r y^r it is explicitly

    g(y)=sum_r f_r/(lambda+c*r) * y^r.                  (12)

Every denominator is nonzero because c,lambda>0. No algebraic extension or
localization at a coefficient is involved.

Make the polynomial source automorphism

    X=x+g(y),       Y=y.                                (13)

Its Jacobian is one. Equation (11) gives

    V(X)=lambda*X,       V(Y)=-c*Y,                     (14)

so in the new polynomial coordinates

    V=lambda*X*partial_X-c*Y*partial_Y.                 (15)

The pair P,Q remains polynomial and still satisfies J_(X,Y)(P,Q)=kappa.

## 5. Positive eigenvalues force a common polynomial factor

Expand

    P=sum p_ij X^i Y^j,       Q=sum q_ij X^i Y^j.

By (10) and (15), every nonzero monomial of P obeys

    lambda*i-c*j=m>0,                                  (16)

and every nonzero monomial of Q obeys

    lambda*i-c*j=n>0.                                  (17)

If i=0, the left side is -c*j<=0. Hence EVERY monomial in both P and Q has

    i>=1.                                                (18)

Therefore

    X divides P,       X divides Q.                     (19)

Write P=X*P1,Q=X*Q1. Direct differentiation gives

    J(P,Q)=X*(P1*Q1_Y-Q1*P1_Y)
           +X^2*(P1_X*Q1_Y-P1_Y*Q1_X),                 (20)

which is divisible by the nonconstant polynomial X. It cannot equal the
nonzero constant kappa. This contradicts (1).

**Theorem 13.1.** No polynomial Keller pair satisfying a terminal positive
contact can lie on the branch `Ystar=y`. Equivalently, every such hypothetical
contact necessarily produces the NONZERO original source polynomial

    K=Ystar-y != 0                                      (21)

with `maxdeg_t K(X,Y)<-H` in the actual radial chart.
QED.

## 6. Controls and evidence boundary

The argument is global: (4) is an identity in C[x,y], not only its terminal
initial form. The triangular change (13) is an actual polynomial automorphism
and preserves the full Jacobian. Repeated roots, deck characters, opposite
endpoint strata and beta strata never enter, so none is discarded.

The positivity c>0 is essential only to make every `lambda+c*r` nonzero and
to force i>0 in (16)--(17). It is supplied by H,D>0 in the reviewed radial
terminal interface. More generally the proof works whenever c and
lambda+c*r are nonzero for r>=0 and positive-eigenvalue monomials cannot have
i=0; no broader claim is needed.

This closes one of the two exact branches created in 012. It does NOT prove
that the remaining nonzero K in (21) is impossible. The R9 descended
non-Keller control already warns that a polynomial-center image can contain
nonzero polynomials of radial order below y, so a support-only claim about K
would be false.

## NEXT ACTION

Use the fact that K is not arbitrary: it is the explicit differential
polynomial

    K=D/(H*kappa)*(m*P*Q_x-n*Q*P_x)-y,                  (22)

has no radial row at or above -H, and is coupled to J(P,Q)=kappa. Derive its
own full source/Poisson equations. The preferred goal is to show that K
produces a strictly smaller legal H9 key state and iterate with a well-founded
integer measure; a mere higher valuation without a source-state producer is
not sufficient.
