# A global polynomial source coordinate produced by every terminal contact

2026-09-16. Evidence: AUTHOR PROOF of the identities below, independent
review pending. Universal positive-contact exclusion is still OPEN.
Decision: INVENT NEW PATH after the compactification route was blacklisted.
The construction stays in the ORIGINAL polynomial source ring and uses the
complete constant-Jacobian equation.

Current main was re-read as
`2eee20e8262c66033c8242ba76061f175d71436d`; own branch before this chunk was
`0dc8e981a22b4ba8f409dd5418e5250ec75b5ee6`. Latest siblings were refreshed;
in particular R10-01 is now `67fe64c44780c9af039b52d7e622a39bbd995558`
and R10-09 `0af9046e97607ac05ec90127dd9bc5a5409fffe4`.
The still-written R10-01 Lemma 17.1 remains unusable: the explicit cubic
control in own 011 refutes it. No conclusion from 017/018 is imported.

## 1. Exact theorem

Let P,Q in C[x,y] be an ACTUAL polynomial Keller pair,

    J_xy(P,Q)=kappa in C^*.

Assume the independently supplied radial H9 interface for the SAME pair:

    X=A(t)+z*t^R,       Y=t^(-H),                       (1)
    R>H>=1,
    R-H=(m+n)D,

and put

    F=P(X,Y),            G=Q(X,Y).

At a terminal positive contact their COMPLETE maximum-radial rows are

    F=h(z)t^(mD)+lower_t,
    G=k(z)t^(nD)+lower_t,                                (2)

with 1<m<n coprime, D>0, and

    D*(n*h'*k-m*h*k')=-H*kappa.                         (3)

No hypothesis is made on the lower rows beyond finiteness and their exact
source descent.

Define the ORIGINAL source polynomial

    Ystar = D/(H*kappa) * (m*P*Q_x-n*Q*P_x).             (4)

**Theorem 12.1 (global key-polynomial producer).** Its exact pullback has

    Ystar(X,Y)=t^(-H)+ strictly lower radial rows.       (5)

Equivalently

    Ystar(X,Y)-Y has maximum radial degree < -H.         (6)

The coefficient of t^-H in (5) is literally 1 and independent of z.
This holds on every coefficient/root/deck stratum on which (1)--(3) hold;
no root is chosen and no contact polynomial is divided by.

Proof. Because Y=t^-H is independent of z and X_z=t^R,

    (Q_x)(X,Y)=t^-R G_z,
    (P_x)(X,Y)=t^-R F_z.                                (7)

Therefore

    (m*P*Q_x-n*Q*P_x)(X,Y)
       = t^-R (m*F*G_z-n*G*F_z).                        (8)

The two finite Laurent polynomials F,G have no radial rows above mD,nD.
Consequently the right side before t^-R has no row above
S=(m+n)D. Its coefficient at t^S is exactly

    m*h*k'-n*k*h' = H*kappa/D                            (9)

by (3). Multiplication by t^-R moves this row to

    S-R=-H                                               (10)

using R-H=S, and every other row strictly below it. Multiplying by the
constant unit D/(H*kappa) proves (5). QED.

This argument uses the COMPLETE source pair to know that (4) is an original
polynomial. It is not a formal fractional power, a terminal-chart polynomial
invented after projection, or a rational whole-contact factorization.

## 2. An equivalent primitive identity

The same polynomial can be seen from the exact global Liouville primitive.
Since J(P,Q)=kappa, the one-form

    P*dQ-kappa*x*dy

is closed and has a polynomial primitive R0 in C[x,y]. Put

    T=(m+n)*R0-n*P*Q.                                   (11)

Direct differentiation gives

    T_x=m*P*Q_x-n*Q*P_x,                                (12)

so Ystar=D*T_x/(H*kappa). In the radial chart the row t^S of T is

    [t^S]T=(H*kappa/D)*z.                               (13)

Indeed the z derivative of that row is (9), while its t derivative is
fixed by exactness; any rows of T above S coming from the polynomial center
A(t) are z-independent and disappear under T_x. Thus (12) is precisely why
(5) survives arbitrary polynomial centers with exponents above R.

Equation (13) is a useful diagnostic only. The proof of Theorem 12.1 is the
short source-plane calculation (7)--(10), so no hidden integration constant
or Liouville-moment normalization is required.

## 3. Exact dichotomy and what it would take to finish

Set

    K=Ystar-y in C[x,y].                                (14)

Then either

    K=0,                                                (15)

which is the global first-order polynomial identity

    m*P*Q_x-n*Q*P_x=(H*kappa/D)*y,                      (16)

or K is a nonzero ORIGINAL source polynomial with terminal valuation strictly
higher than y:

    maxdeg_t K(X,Y)<-H=maxdeg_t y.                       (17)

Thus every terminal positive contact manufactures an exact polynomial
approximate coordinate, not merely a new Laurent coefficient. The remaining
problem can be restated as excluding BOTH branches (15) and (17) under the
complete H6/U1 marks and the minimal-counterexample front end.

The nonzero branch (17) is precisely the kind of new key polynomial whose
existence must be charged to the literal source semigroup. A proof that the
actual marked source semigroup has no element strictly beyond y at this
terminal place would close the contact immediately. Such a semigroup theorem
is NOT currently established: the R9 control `xy^4-1` shows that arbitrary
marked polynomial-center images can contain nonzero polynomials of still
lower radial degree. That control is non-Keller, so it does not refute a
Keller-specific strengthening, but it forbids a support-only assertion.

The zero branch (16) is also not declared impossible here. It is a concrete
PDE together with J(P,Q)=kappa and all source marks; it is substantially
smaller than the original incidence and is a candidate for a separate exact
classification.

## 4. Hostile controls and relation to other lanes

- The construction never projects the original coefficient vectors and so
  is immune to R10-02's `z=a*f` closure trap.
- No coefficient of h,k, no root difference, no resultant, and no generic
  minor is inverted. Only the prescribed units H,D,kappa are divided by.
- The R9-02 descended positive-contact control does NOT satisfy the premise
  J(P,Q)=constant; replacing its nonconstant source by kappa would be an
  invalid regression. Its existence is why (3) and the full source premise
  are explicit.
- R10-09's target-triangular gauge removes the genuine C[P] homogeneous
  kernel without altering a positive terminal contact. The polynomial
  Ystar is invariantly defined from the ungauged or gauged actual pair after
  transporting the legal target automorphism; it is not one of the discarded
  formal endpoint modes.
- The false compactification implication recorded in own 011 plays no role.

## NEXT ACTION

Classify the exact zero branch (16). In parallel, determine the literal
source-semigroup consequences of (17) using the SAME radial adapter inverse,
not deck congruence alone. If either branch forces a smaller H9 state, iterate
with a proved well-founded measure; if one admits a full marked control,
preserve it and pivot to the other full-source obstruction.
