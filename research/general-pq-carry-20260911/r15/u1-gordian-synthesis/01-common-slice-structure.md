# Common slices, and an explicit coframe which does not integrate

Status: AUTHOR-PROOF; independent review pending. The plane commuting-frame identities are recalled inputs, not claimed new. The explicit coframe and its two-chart closed-complement obstruction are proved here. No unrestricted no-pair theorem is asserted.

## 1. Exact plane interface

For R=C[x,y], J(P,Q)=kappa in C*, put D=J(P,-)/kappa and E=J(-,Q)/kappa. Then

    D(P)=0, D(Q)=1, E(P)=1, E(Q)=0, [D,E]=0.

The inverse coefficient matrix gives

    dH=E(H)dP+D(H)dQ

for every H in R. Commutativity follows either by the Jacobi identity or by applying the commutator to P,Q and using their invertible differential matrix. No local nilpotence or completeness follows from this calculation. In particular the two derivations on an algebraic extension of C(P,Q) are not being identified with globally integrable translations on its normalization.

On the smooth Poisson surface B_n, a bracket-one pair gives the corresponding exact frame dF,dG and commuting X_F,X_G, with X_F(G)=1 and X_G(F)=-1. For every (a,b) in C^2 other than (0,0), H=aF+bG has a polynomial mate: choose c,d with ad-bc=1 and take K=cF+dG. Thus excluding only X_F and X_G from a class of derivations is weaker than excluding every nonzero constant combination. Note 03 makes this precise for the locally nilpotent class.

## 2. The differential module of B_n is already free

Write t=q^n, s=2w-1; then s^2=1+4tr. The symplectic form is omega=dq wedge dw/t, extended regularly by the surface equation. Set

    eta=s dr-4r dw.

The defining brackets give

    dq wedge eta=(s^2-4tr)omega=omega.                 (1)

Since omega is nowhere zero, (dq,eta) is a global regular basis of Omega^1_B. In particular a rank-two projective-module or Euler-class obstruction to a REGULAR coframe cannot rule out a bracket-one pair here: the module is explicitly free, and its first displayed row is exact.

The second row is not closed:

    d eta=6 dw wedge dr=6n r q^(n-1)omega.             (2)

Also omega itself is exact: the R14-X2 sum-of-brackets identity gives the regular primitive

    q d(rs)-6/(n-1) w d(rq).

Neither (1) nor exactness of omega makes eta exact.

## 3. No closed complement of this particular exact row

Use X1's actual charts, not two copies of a formal neighborhood. For e=0,1 let sigma=2e-1 and

    w=e+t v_e, r=sigma v_e+t v_e^2,
    v_1=v_0-q^(-n) on the overlap.

Substituting into eta gives, in each polynomial chart C[q,v_e],

    eta=dv_e-n q^(n-1)(3 sigma v_e^2+2t v_e^3)dq.    (3)

Every regular one-form beta with dq wedge beta=omega is eta+a dq for a in B_n, because (dq,eta) is a basis. Closedness of beta would force

    a|U_e=n q^(n-1)(3 sigma v_e^2+2t v_e^3)+h_e(q)

with h_e in C[q]. On substituting v_1=v_0-t^(-1), the particular term on chart 1 exceeds the particular term on chart 0 by

    n q^(-n-1).

Consequently gluing a requires h_0-h_1=n q^(-n-1), impossible for two polynomials. Thus dq has no global CLOSED regular complement, despite having the explicit regular complement eta. This is the differential of the same forbidden transition q^(-n) which obstructs a polynomial mate of q. It is not an obstruction to an arbitrary exact first row dF.

## 4. What this does and does not transfer

The common structure is a polynomial slice equation with exactness/gluing constraints; the specific no-slice obstruction is a nonzero Laurent transition for the q-fibration. The plane has a polynomial frame dP,dQ already. It does not follow that its boundary charts carry this q-fibration, the same transition, or the same restricted allowed complements. An auxiliary free-coframe calculation cannot supply that missing attachment.

References: R15-X1 at af0f0c9ab63836ebe7fc5320d4df21618c7962b8, notes 01 and 04; R14-X2 at a4a52d98d2058675f488e89827dcbbd79e2d388f, note 04. Equations (1)-(3) are direct computations in the displayed actual charts. Exact checks are in check_u1.py; a later checkpoint adds the transition calculation to its independent chart oracle.
