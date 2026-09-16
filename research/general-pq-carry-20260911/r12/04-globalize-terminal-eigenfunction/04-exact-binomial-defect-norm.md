# The canonical eigenfunction has one exact binomial-defect norm pole

Date: 2026-09-16. Status: **AUTHOR PROOF; independent review pending.**
This sharpens the R11 Sol note 02 norm-support conclusion AFTER the algebraization
proved in note 02. It does not establish rational descent or target integrality.

## 1. Assumptions and notation

Retain note 02. Suppose the terminal angular degrees are

    deg h=mE, deg k=nE, E>0.

The nonzero constant W=n h'k-m h k' implies that h,k are coprime and both
squarefree. Put

    Lambda=psi(infinity) in C^*,
    Delta=Q^m-Lambda P^n,
    N=mnE,
    H/D=H0/D0 in lowest terms,
    n_H=[C(psi,R0^H0):C(psi)].

Here P,Q denote the actual target functions, including any generic translation
used in Sol. Their images in the terminal chart are F,G. The leading constants
need not be one; Lambda is retained explicitly.

## 2. Angular field generation by an elementary trace argument

The identity R0=h^a k^b, psi=k^m/h^n and am+bn=1 gives

    C(psi,R0)=C(h,k).                                 (1)

In fact this field equals C(z). Here is a direct reproof at this exact scope.
Let M=C(h,k) subset C(z). It is a finite subextension since h is nonconstant.
The differential identity

    W dz=n k dh-m h dk                               (2)

shows that dz is pulled back from a differential over M. Take the field trace
from C(z) to M. Trace commutes with the universal C-derivation in a finite
separable extension (sum over embeddings). If e=[C(z):M], then

    d Tr(z)=e dz.                                    (3)

Consequently the rational function Tr(z)-ez has derivative zero and lies in C.
It follows that z belongs to M. Thus e=1 and (1) equals C(z).

This verifies the field-generation input directly; no global polynomial
inverse theorem is used. It also proves n_H=N when H0=1.

## 3. Exact angular norm

**Lemma.** There is C0 in C^* such that

    Norm_{C(z)/C(psi)} R0
       =C0 psi^(bnE)/(psi-Lambda)^E.                 (4)

Proof. Each of the nE simple roots of k maps to psi=0 and gives ord(R0)=b.
Each of the mE simple roots of h maps to psi=infinity and gives ord(R0)=a.
At z=infinity, ord(R0)=-E because am+bn=1, and psi has value Lambda. There
are no other zeros or poles of R0. Pushforward of its divisor under the field
norm therefore has orders bnE at 0, amE at infinity, and -E at Lambda.
All residue degrees are one over C. The right side of (4) has the same divisor,
since E-bnE=amE. Their ratio is a nonzero constant. QED.

In particular, ramification indices do NOT multiply these orders a second
time; the norm valuation uses the residue-degree-weighted sum of source
valuations. No naive place-balance or omitted-cancellation formula is used.

## 4. Exact global norm of the canonical terminal eigenfunction

Let E_field=C(Z,T), as in note 02, so [E_field:K]=ND and

    T^D=R0(Z)/r,       Yhat=T^H.

Taking first the Kummer norm and then the angular norm gives, up to a nonzero
constant,

    Norm_{E_field/K}(T)
       =r^(-N) zeta^(bnE)/(zeta-Lambda)^E
       =constant/Delta^E.                           (5)

To check the cancellation in the last equality, substitute r=P^a Q^b,
zeta=Q^m/P^n. The Q exponent is mbnE-bmnE=0, and the P exponent is
nE-n^2 b E-amnE=nE(1-bn-am)=0.

Consequently

    Norm_{E_field/K}(Yhat)=constant/Delta^(EH).      (6)

Now let E_Y=K(Yhat). Note 02 proves [E_Y:K]=D0 n_H. Set

    q=[E_field:E_Y]=g N/n_H,       g=gcd(H,D).

Since Yhat is already in E_Y, norm transitivity gives

    (Norm_{E_Y/K}Yhat)^q=constant/Delta^(EH).        (7)

The polynomial Delta is irreducible in the TARGET ring C[P,Q], because m,n
are coprime. For completeness, the substitution P=s^m,Q=c s^n with c^m=Lambda
has kernel (Delta): reduce every polynomial modulo the monic Q^m-Lambda P^n;
the remaining monomials P^i Q^j, 0<=j<m, map to distinct powers of s by
coprimality. The quotient is therefore a domain.

Taking the Delta valuation of (7) shows that q divides EH. Unique factorization
also shows that the norm has no other target divisor. We obtain the exact
formula

    Norm_{K(Yhat)/K}(Yhat)=C1/Delta^s,
    s=EH/q=H0*n_H/(mn) in Z_{>0}.                    (8)

This is an explicit single-defect pole, not merely an unspecified weighted
Euler-invariant denominator. In particular

    mn divides H0*n_H.                               (9)

The norm weight is -mn*s=-H0*n_H, as required by the degree D0*n_H and
eigenvalue -H0/D0. Thus this is consistent with, and sharper than, the
integer-weight norm restriction in Sol note 02.

## 5. Consequences and exact limitation

The canonical algebraic eigenfunction is necessarily NONINTEGRAL over the
target ring C[P,Q], since the norm in (8) has a genuine pole. This confirms
Sol's no-negative-target-integral-eigenfunction theorem with the precise
pole locus and multiplicity for this eigenfunction.

A complete marked proof forbidding this SPECIFIC norm pole would exclude the
terminal state directly. No such prohibition follows merely from constructing
the finite algebraic extension or from the constant Jacobian. Full original
polynomial-source conditions still have to supply the missing exclusion/descent
argument.

The target irreducibility of Delta does not assert irreducibility of its
pullback as a polynomial in x,y. Any use at actual source places must retain
all components and their ramification/cancellation data.

## 6. Independently computed exact controls

For the small (m,n,E,D,H)=(2,3,1,1,1) control,

    Norm(Yhat)=-1/[4(Q^2-P^3)].

This agrees with the constant coefficient of its degree-six monic minimal
polynomial, obtained from 4(Q^2-P^3)Y^6+3PY^2-1.

For the (2,3,3,3,1) control, field generation above gives degree 54 and

    Norm(Yhat)=964467/[576460752303423488*(Q^2-P^3)^3].

The exact checker computes the angular norms by two independent polynomial
resultants in the symbolic parameter psi. For these monic (2,3) faces,

    Norm(k/h)=Res_z(h,k)*psi^(3E)/(psi-1)^E,

with Res(h,k)=-1/4 for E=1 and
Res(h,k)=964467/576460752303423488 for E=3. These tests do not replace the
universal divisor and norm-transitivity proof in sections 2–4.
