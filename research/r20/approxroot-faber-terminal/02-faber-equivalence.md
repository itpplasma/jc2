# Independent Faber derivation and exact channel equivalence

17 September 2026. AUTHOR-PROOF, independent review pending. Checker: verify_canonical_channels.py. OPEN for the terminal problem.

Main was refreshed to e262301b6d0c5362bbb776b189bbce4ae1033252 before this checkpoint. Its new ranking and the intervening R20 packets are retained. The C0 execution packet's scalar Faber theorem is existing work; this note proves the literal identity with the corrected all-rank canonical channel, not novelty for scalar Faber compression.

## 1. Two root systems, kept distinct

Use the genuine monic frame of note 01; n=u+v for RNS. Set N=rn, M=sn and

    W=D^(1/n), T=P^(1/N),
    Psi_k=(W^k)_+, Phi_m=(T^m)_+,

where positive part includes the constant term in Y and coefficients lie in C[X]. Both roots have leading term Y. Their inverse formal substitutions exist in C[X]((Y^-1)); none is used as a polynomial source change. Monic polynomial division and positive-part extraction stay in C[X,Y].

Since P-D^r has Y-degree at most (r-1)n-1,

    T-W=O(Y^-n).

In particular Phi_n=D, by the defining uniqueness of the approximate root. This is a polynomial identity, not an identification of the full formal roots.

## 2. A Faber calculation independent of the D-adic product rule

For ANY monic F of degree d>=2, put Theta_m=(F^(m/d))_+ and H_m=F^(m/d)-Theta_m=O(Y^-1). Since J(F,F^(m/d))=0 in the formal Laurent ring,

    J(F,Theta_m)=-J(F,H_m),
    deg_Y J(F,Theta_m)<=d-2.                       (1)

Indeed F_X has degree <=d-1, (H_m)_Y has degree <=-2, F_Y has degree d-1, and (H_m)_X has degree <=-1. The left side is an actual polynomial, so the bound follows without discarding a coefficient.

Every polynomial G has a unique triangular expansion G=sum q_m(X)Theta_m, because Theta_m is monic of degree m. Therefore independently

    J(F,G)=sum q_m J(F,Theta_m)
             - F_Y sum q_m'(X)Theta_m.             (2)

The highest nonzero q_m' would have Y-degree d-1+m, strictly above d-2 and above the constant right side of a Keller equation. No lower derivative term has that degree. Consequently every coefficient of a polynomial Keller mate is a COMPLEX SCALAR, including q_0. Conversely arbitrary scalar coefficients satisfy all equations of Y-degree >=d-1, whether or not the low-degree Jacobian is constant.

## 3. Exact transport of the highest block

Write E=e_(s-1) uniquely as

    E=sum_(k=0)^(n-1) b_k(X) Psi_k.

Write Q=sum_(m=0)^M q_m(X)Phi_m. Then

    q_M=beta,
    q_((s-1)n+k)=b_k  for 0<=k<n.                  (3)

Proof. Replacing beta D^s by beta T^M changes only Y-degrees <=(s-1)n-1. For m=(s-1)n+k, replacing D^(s-1)Psi_k by T^m also changes only degrees <(s-1)n: the discarded W^k tail starts at Y^-1, and T-W starts at Y^-n. All lower D-blocks of Q already have degree <(s-1)n. Taking polynomial parts and using uniqueness of the monic triangular basis proves (3). No lower carries have been assumed absent; they are exactly below this band by the displayed bounds.

## 4. Derive the identical canonical top coefficient

Let K=r+s-1 and let pi_K be the canonical projector of note 01. By (1), every first sum term of (2) with F=P has degree <=N-2 and has zero Kth digit. Derivative terms below the block in (3) also lie below Kn. The beta term has derivative zero. Thus the independent Faber calculation yields

    C_K=-sum_(k=1)^(n-1) b_k' pi_K(P_Y Phi_((s-1)n+k)).    (4)

The k=0 term has degree at most Kn-1 and contributes nothing. Moreover

    pi_K(P_Y Phi_((s-1)n+k))=r*pi_1(D_Y Psi_k).      (5)

To prove (5), use P_Y=rD^(r-1)D_Y+R_Y and Phi_((s-1)n+k)=D^(s-1)Psi_k+L_k with deg_Y L_k<(s-1)n. Both the R_Y product and the L_k product have degree <Kn. The remaining product is rD^(r+s-2)D_Y Psi_k, whose Kth digit is precisely the right side of (5).

Finally apply (1)-(2) with F=D and G=E. The brackets J(D,Psi_k) have degree <=n-2, while b_0'D_Y has degree n-1; hence

    pi_1 J(D,E)=-sum_(k=1)^(n-1) b_k' pi_1(D_Y Psi_k).

Together with (4)-(5), this proves EXACTLY

    C_(r+s-1)=r*pi_1 J(D,E),                       (6)

independently of note 01's product-rule derivation. The two encodings agree as polynomial identities for arbitrary coefficients, not just on Keller solutions.

For every lower channel there is also an exact, independent Faber expression:

    C_l=sum_m q_m pi_l J(P,Phi_m)
               -sum_m q_m' pi_l(P_Y Phi_m).        (7)

It is the canonical projection of the full polynomial identity (2). In particular (7) at l=r+s-2 equals all five terms of note 01 equation (5). The checker computes both sides independently rather than feeding the canonical formula into the Faber calculation.

## 5. What this does and does not force

Since D_Y Psi_k is monic up to the nonzero factor n and has degree n-1+k, its one-carry quotient has leading term nY^(k-1). These are triangularly independent over C[X]. Thus (6)=0 is exactly

    b_k'=0 for 1<=k<n,                             (8)

not b_k=0. The coefficient b_0(X) is unconstrained at this first stage. The next note gives the complete classification and native controls.

Applying (2) to the complete Q shows that all q_m become scalars c_m, and then

    J(P,Q)=sum_m c_m J(P,Phi_m),  deg_Y J(P,Q)<=rn-2.    (9)

Consequently EVERY canonical digit C_l with l>=r vanishes for every scalar Faber combination, irrespective of its lower Jacobian. Successively imposing these high equations therefore cannot eliminate the scalar Faber channels or distinguish primitive from composite D. The next meaningful scalar constraints lie among C_0,...,C_(r-1), together with the actual pullback support equations. This is the exact boundary, not a claim that all approximate-root methods fail.

The original degree gap remains

    deg_Y(Q-beta D^s)<=(s-1)n
       iff c_m=0 for (s-1)n<m<sn.

It asks for VANISHING of certain scalars, whereas the high canonical equations proved only that they ARE scalars. Confusing these is the remaining invalid inference.

## 6. Verification boundary

115 counted polynomial equalities passed in the published checker, in addition to assertions checking degree bounds and deliberately nonzero witnesses. Exact native differentiation, sparse monomial convolution, full Euclidean division, and an independently computed Faber expansion agree. These finite checks validate the code, not universal Keller exclusion. No whole-repository gate or independent mathematical review was performed here.

OPEN
