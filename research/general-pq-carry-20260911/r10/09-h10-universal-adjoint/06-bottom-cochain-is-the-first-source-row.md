# The normalized bottom cochain is exactly the first source-row functional

2026-09-15. GPT-5.6 Sol. **AUTHOR PROOF; independent review pending.**
Decision: FOLLOW THROUGH, but remove a spurious extra dual degree of freedom.
Universal H10 is not promoted by this note.

Base/source pins are those of `00-working-packet.md`.  The source-coordinate
notation is that of notes 04--05, while the normalized bottom cochain is the
one reconstructed in note 01.

## 1. Same polynomial, two coefficient descriptions

Put

    xi=x-1,
    A(xi,y)=P(1+xi,y)=sum_i A_i(y) xi^i,
    B(xi,y)=Q(1+xi,y)=sum_j B_j(y) xi^j.

Write

    D=mV,   d=hD,   a=rho-h>0,   q=a/d,

and retain the complete highest-y marking

    [y^D]A=tau*(1+xi)^(mU),   tau in A_base^*.

Under the translated spectral substitution

    xi=u*t^rho,   y=t^(-h),

let

    F=A(u*t^rho,t^-h),
    U=t^d*F/tau,
    W_q=t^-a*U^q.

At u=0 define the formal Laurent series at y=infinity

    Phi(y)=(A_0(y)/(tau*y^D))^q in A_base[[y^-1]].        (1)

It has constant coefficient one.  No scalar q-th root is adjoined.
For a Laurent series at infinity write

    CT_infty(sum c_k y^k)=c_0.

## 2. Exact row-transport theorem

For an arbitrary polynomial target

    H(xi,y)=sum_r H_r(y) xi^r

let its translated Jacobian-target pullback be

    H_tr(u,t)=-h*t^(a-1) H(u*t^rho,t^-h).                (2)

The normalized bottom cochain of note 01 is

    beta_F(H_tr)=Res_u Res_t u^-1 W_q H_tr du dt.         (3)

**Theorem 1.** For every H, over every commutative C-algebra carrying the
stated unit tau,

    beta_F(H_tr)=-h*CT_infty(Phi*H_0).                   (4)

In particular beta_F is not an additional global endpoint functional:
it is exactly the xi^0 source-polynomial coefficient functional transported
through the invertible source/translated row dictionary.

Proof.  The u-residue in (3) can only use the u^0 coefficient of W_q and
the xi^0 coefficient H_0, because W_q has no negative u powers.  At u=0,

    W_q=t^-a Phi(t^-h).

Substituting (2) leaves

    -h*u^-1*t^-1 Phi(t^-h) H_0(t^-h).

Every remaining t exponent differs from -1 by a multiple of h, so its
t-residue is exactly the y^0 coefficient.  This is (4).  No convergence,
root separation, reducedness or endpoint truncation is used. QED.

On the actual source H=kappa, (1) has CT_infty(Phi)=1, so

    beta_F(-h*kappa*t^(a-1))=-h*kappa,                   (5)

recovering note 01 directly.

## 3. The transgression defect is the same row with the opposite sign

The xi^0 coefficient of the complete source-plane Jacobian is

    R_0=A_1 B_0' - A_0' B_1.                             (6)

Define

    nu_0(R)=h*CT_infty(Phi*R_0).                         (7)

Then Theorem 1 gives, for every raw B,

    beta_F(J_tr(A,B))=-nu_0(J(A,B)).                     (8)

Thus the defect covector `c_F` of note 01 equations (14)--(17) is exactly

    c_F(B)=nu_0(J(A,B))
          =h*CT_infty(Phi*(A_1 B_0'-A_0'B_1)).           (9)

For completeness one can also obtain (9) directly from the definition
`c_F=[u^1] Res_t G F_t W_q`.  The B_1 term is

    -h*CT_infty(Phi*A_0'*B_1).

For the B_0 term, Euler integration by parts gives

    CT_infty(Phi*A_1*B_0')
      =-CT_infty(y*(Phi*A_1/y)'*B_0).

Since

    Phi'/Phi=q*(A_0'/A_0-D/y),   h*q=a/D,

one obtains exactly the remaining u-linear terms in `G F_t W_q`, with
rho=a+h.  Hence (9) is also an independent source-coordinate derivation.

## 4. Consequence for the adjoint extension equation

Note 01 asks to solve

    mu*B_marks + nu*L_F = c_F.                           (10)

The canonical solution supplied by the row isomorphism is simply

    mu=0,   nu=-beta_F                                  (11)

when all target covectors are written in the same translated coordinates.
Indeed beta_F*L_F=-c_F.  Therefore

    beta_F+nu=0                                          (12)

as a complete target covector, and its source value is zero.  In
source-polynomial coordinates the same cancellation is (7) against (4).

This proves a stronger no-go statement than the earlier hostile examples:
the normalized bottom cochain and the first angular source row are literally
the same coefficient functional under the exact chart transform.  They
cannot be treated as two independent equations whose mismatch might produce
H10.  Their apparent opposite source values are the coordinate expression
of the tautological cancellation (12).

The result is compatible with the actual Keller automorphism controls and
with R10-05's observation that the bottom moment is a necessary source
statistic rather than an obstruction.

## 5. What remains and the next path

The load-bearing dual must therefore use information NOT already contained
in this transported xi^0 source row: later xi rows together with original
marks/H9 incidence, or an endpoint functional whose difference from the
source-row span survives the complete row isomorphism.

Notes 04--05 already give the exact permanent unit strip and the second
source-unit minor.  The next useful problem is now smaller and sharper:
after their elimination, construct a dual of the remaining small affine
system, rather than trying to extend beta_F again.

This note is an exact structural reduction, not universal source
nonmembership.  Universal H10 remains open at the complete reduced marked
system on the surviving resultant-unit stratum.
