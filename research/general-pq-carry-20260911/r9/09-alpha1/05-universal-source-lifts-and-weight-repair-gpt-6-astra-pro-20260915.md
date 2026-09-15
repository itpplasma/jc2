# R9-09: universal first-source lifts and the late-row weight repair

Status: AUTHOR PROOF, unreviewed. The terminal all-label marked completion problem remains OPEN. Continuation of worker/r9-09-alpha1-20260915 from 18261642084cf0a48bcd56ab2abf33344b37b3c0; base main remains 2eee20e8262c66033c8242ba76061f175d71436d. No existing note is edited or promoted.

## Working packet

TERMINAL CLAIM: exclude all actual alpha=1 polynomial completions, all labels, Q, source shifts and marks. FIRST GAP addressed: note 04 proposed identifying the raw late v-row of note 03 with a nonzero class of the full weighted lifting cokernel. That identification is false at the indicated leading monomial. FALSIFIER of the correction: an actual face for which the explicit bounded source lifts below fail the full linearized Jacobian or the strict support envelope. CHECK: check_05_source_lifts.py, with predictions stated before execution, direct differentiation of two actual rational profiles, and independent enumeration of strict monomial bounds. FORBIDDEN: identify v-degree with coefficient deficit; infer a nonzero cokernel class from a nonzero row of one chosen lift; infer full nonlinear completion from a tangent.

## 1. Exact scope, without consuming an unregistered kernel theorem

Work over a characteristic-zero field. Let B>=3, s=B-2, a+c=B-1, e in {0,1}, P,Q>0, gcd(P,Q)=1,

    PK=Ba-e, PL=Bc-1+e,
    m=KQ+a, n=LQ+c, R=BQ+P,
    C=B(B-1)-1=P(K+L), N=K+L.

Let an ACTUAL face consist of the polynomials

    F0=sum_(j=0)^K x_j r^(m-Qj) v^(Bm-Rj),
    G0=sum_(j=0)^L y_j r^(n-Qj) v^(Bn-Rj),
    J(F0,G0)=chi r^s, chi!=0,

with x_0,y_0 nonzero and every tied zero retained. These formulas and the face identity are the only face hypotheses used below; all identities are proved directly. Untied variations obey r-degree <m,<n, v-degree <Bm,<Bn and strictly positive deficit Pd-Ri+Qh. Source parameters sigma,tau have deficits R+Q,R respectively.

For a vector field X=A partial_r+B1 partial_v, direct differentiation gives

    J(XF0,G0)+J(F0,XG0)=X(J0)+(partial_r A+partial_v B1)J0. (1)

Indeed the second derivatives combine to X(J0); the four derivatives of vector-field coefficients contribute (div X)J0, the cross terms cancelling. This formula is valid for rational vector fields when the displayed operations are defined.

## 2. Universal bounded particular solutions at BOTH first source weights

Define

    D=partial_r - v/(B r) partial_v,
    X_tau=Bs/(Bs-1) D,
    X_sigma=Bs/(Bs-2) v D.                                  (2)

Then the polynomial pairs (X_tau F0,X_tau G0) and (X_sigma F0,X_sigma G0) belong to the complete untied envelope and satisfy respectively

    L(delta F,delta G)=s chi r^(s-1),
    L(delta F,delta G)=s chi r^(s-1) v,
    L(delta F,delta G)=J(delta F,G0)+J(F0,delta G).             (3)

Thus BOTH first translation-source classes vanish in the FULL linearized cokernel, at EVERY actual label/profile. This does not assert that arbitrary earlier nonlinear forcing vanishes in that cokernel.

Proof of (3). div(D)=-1/(Br), div(vD)=-2v/(Br). Insert J0=chi r^s into (1). Before scaling the two right sides are chi(s-1/B)r^(s-1) and chi(s-2/B)r^(s-1)v. The factors in (2) give (3). The denominators are nonzero: B>=3 implies Bs-2>=1.

Proof of strict polynomial support. On a face monomial r^i v^h,

    v^k D(r^i v^h)=(i-h/B)r^(i-1)v^(h+k), k=0,1.

The top monomial (i,h)=(d,Bd) is annihilated. Every other face monomial has i=d-Qj>=a or c>=1 and h=Bd-Rj>=0. Hence no negative r exponent occurs. Its new r degree is <d, and h+k<=Bd-R+1<=Bd-1 because R=BQ+P>=4. Its deficit is R+kQ. All tied coefficients and tied zeros remain unchanged. No profile coefficient is divided by. QED.

The exact target gauge of note 02 can subsequently be restored by subtracting its tangent gauge directions, which lie in ker L. The existence of the lifts does not depend on selecting a gauge or erasing a genuine kernel parameter. A marked system still requires its marks to be transported or checked explicitly; no marked completion is claimed.

## 3. The error in using note 03 as a first weighted obstruction

In note 03, a=e=P=1, s=c=B-2, R=BQ+1. The exhibited nonzero coefficient is at

    r^(c+ell Q-1) v^(ell R).

Its OUTPUT DEFICIT, not its v-degree, equals

    Rs-R(c+ell Q-1)+Q ell R=R.                              (4)

It is therefore a monomial in the FIRST tau-source block. The complete block has the bounded particular solution (2), so this displayed raw residual coefficient cannot itself certify a nonzero cokernel class.

More explicitly, the weight-R part of the note-03 corrections is delta_old F=u v, delta_old G=c w r^(c-1). Set delta_new=(X_tau F0,X_tau G0). Both are allowed coefficient pairs. The weight-R residual of the old choice is L(delta_old)-s chi r^(s-1), and (3) gives

    L(delta_new-delta_old)=-(old weight-R residual).        (5)

Thus the ENTIRE weight-R residual, including its w U_ell coefficient, is cancelled by an allowed change of that block. The change preserves all earlier DEFICIT equations. It need not preserve earlier equations ordered by v-degree: the two filtrations must not be conflated.

The negative long-v-prefix result in note 03 remains a valid control. What fails is its attempted promotion in note 04 to an unavoidable weighted compatibility class. Specifically, the prediction that the projected first source must reproduce the nonzero raw w U_ell scalar is withdrawn. The two are different objects.

## 4. All elementary source denominators, including the zero-shift stratum

Let E=B r partial_r-v partial_v. Then div(J0 h E)=chi r^s (E+C)h. A source monomial from (r+sigma v+tau)^s has indices k,l>=0, j=k+l<=s and multiplier

    C-Bj-k.                                                (6)

It is ALWAYS a positive integer:

    C-Bj-k >= C-(B+1)s=1.                                  (7)

Consequently no zero of an actual profile, no missing middle coefficient, and no source specialization sigma=0 or tau=0 can make THESE scalar denominators vanish. This is a classification of (6), not a classification of every later nonlinear compatibility multiplier.

For j<=min(a,c), the elementary radial particular vector obtained by multiplying E by r^(-j)v^k is polynomial on both faces and belongs to the strict envelope. For larger j it can develop poles along r=0; those poles, rather than a zero denominator, are the next obstruction to that particular construction. Nonradial kernel compensators have not been removed.

## Validation and controls

The checker reports 302505 exact assertions, 359 admissible label calibrations, and direct exact Jacobians for BOTH rational B=3,Q=2 profile roots (1/5,2/5). Enumeration is regression, not the universal proof. It checks every possible face monomial, including monomials whose tied coefficient happens to be zero, so no generic-profile assumption enters. The proof uses the nonzero monomial face Jacobian explicitly: Jacobian-zero composition, triangular automorphism and Abhyankar controls do not satisfy this hypothesis. No bounded prefix is accepted, no literal descent is inferred, and no finite calculation is promoted to an all-label theorem.

## Continuing consequence

The source lifting problem is not closed by (3). Continue with the FULL nonlinear forcing and every kernel mode. The next construction is an exact two-translation radial lift to all orders and a proof of its ramification obstruction; its scope must remain separate from the full marked completion problem.