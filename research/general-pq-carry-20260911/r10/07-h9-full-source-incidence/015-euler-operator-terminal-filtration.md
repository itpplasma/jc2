# The global Euler derivation is triangular on the terminal radial filtration

2026-09-16. Evidence: AUTHOR PROOF, independent review pending.
Decision: FOLLOW THROUGH. This is an exact structural theorem for the SAME
complete pair. It does not by itself turn the formal homological inverse into
a polynomial source element; that descent step remains explicit.

## 1. Global and chart derivations

Use the notation of 014:

    A=(m*P*Q_x-n*Q*P_x)/kappa,
    B=(m*P*Q_y-n*Q*P_y)/kappa,
    V=B*partial_x-A*partial_y,

so V(P)=mP,V(Q)=nQ. In the terminal radial chart

    X=A0(t)+z*t^R,       Y=t^-H,
    R-H=S=(m+n)D,

write the same derivation as

    V_chart=alpha(z,t)*partial_z+beta(z,t)*partial_t.    (1)

The complete pair has

    F=h(z)t^(mD)+lower,
    G=k(z)t^(nD)+lower,
    J_zt(F,G)=-H*kappa*t^(S-1),                          (2)

and

    D*(n*h'*k-m*h*k')=-H*kappa.                         (3)

Cramer's rule applied to V(F)=mF,V(G)=nG gives the exact rational expressions

    alpha=(m*F*G_t-n*G*F_t)/J_zt(F,G),
    beta=-(m*F*G_z-n*G*F_z)/J_zt(F,G).                  (4)

Because the denominator in (2) is a monomial times a nonzero constant,
alpha,beta are finite Laurent polynomials whenever F,G are.

## 2. Exact leading orders

The t^S coefficient of the numerator of alpha is

    mnD*h*k-nmD*k*h=0.                                  (5)

Hence

    maxdeg_t alpha <= -1.                               (6)

For beta, the t^S coefficient of its numerator is

    -(m*h*k'-n*k*h')=H*kappa/D                          (7)

with the signs fixed by (3). Dividing by (2) gives

    beta=t/D + beta_<,
    maxdeg_t beta_< <= 0.                               (8)

Thus

    V_chart=(t/D)*partial_t+N,                          (9)

where N strictly lowers maximum radial degree on every finite Laurent
polynomial with polynomial z-coefficients.

More precisely, if H0(z,t) has maximum t-degree r and nonzero leading row
h_r(z)t^r, then alpha*partial_z H0 has degree at most r-1, while
beta_<*partial_t H0 has degree at most r-1. Therefore

    V_chart(H0)=(r/D)*h_r(z)t^r + lower_t.              (10)

This remains true if h_r' vanishes or if some lower rows cancel.

## 3. Associated-graded homological inverse below y

Let c=H/D. For every nonzero finite Laurent polynomial H0 with

    maxdeg_t H0=r<-H,                                   (11)

the operator V+c has the exact leading action

    (V+c)H0=((r+H)/D)*h_r(z)t^r+lower_t,                (12)

and the scalar (r+H)/D is nonzero. Hence V+c is injective on the associated
graded pieces strictly below radial degree -H, and every prescribed leading
row there can be killed uniquely by a polynomial multiple of a source element
having that SAME leading row.

Applied to the key polynomial K of 014,

    (V+c)y=-c*K,                                        (13)

with maxdeg K<-H. Row by row, (12) constructs a UNIQUE formal terminal-series
correction

    Yhat=y+H_1+H_2+...

with decreasing radial degrees such that

    (V+c)Yhat=0.                                        (14)

This is an exact formal statement in the radial completion.

## 4. Critical descent boundary

Equation (14) is NOT yet a polynomial source coordinate. Repeated correction
can create arbitrarily low radial rows and, in original source coordinates,
arbitrarily high polynomial degrees. The finite support of one correction does
not imply a common finite support for the whole sequence. Declaring termination
from (12) would repeat the forbidden `formal mode => global polynomial` step.

The zero-key branch treated in 013 is exactly the case where the correction
terminates before it starts: y itself is an eigenpolynomial of V. Theorem 14.1
shows every hypothetical contact instead has a genuine lower error K with
positive x-degree.

Thus the universal contact problem has been sharpened to a descent question:
can the unique formal negative-eigenvalue eigenfunction (14), whose leading
source term is the original coordinate y, have a nonterminating tail while P,Q
remain an actual globally marked polynomial Keller pair? A proof that the H6/U1
literal source lattice forces termination would reduce to 013 and close H9.
No such termination theorem is claimed in this note.

## 5. Relation to full-source incidence

All formulas (4)--(13) use the complete source equation through the exact
monomial chart Jacobian (2). Positive, zero and negative residual rows are not
removed. The construction is compatible with the Poisson coefficient-ideal
replacement of 007: both are invertible rewritings on the same complete source
incidence before any projection.

No generic rank, root localization, deck averaging or compactification lemma
is used. The refuted nonproper-cover argument in 011 is irrelevant.

## NEXT ACTION

Exploit the ORIGINAL polynomial expression for K rather than the unrestricted
formal inverse: let d=deg_x K>=1. Its leading x coefficient is forced by source
descent to vanish to high order at y=0, while the highest-x rows of V(P)=mP
and V(Q)=nQ force exact power identities with the standard H6 highest-x root
polynomial. Determine whether those identities lower the starting H9 state or
contradict the strict successor arithmetic.
