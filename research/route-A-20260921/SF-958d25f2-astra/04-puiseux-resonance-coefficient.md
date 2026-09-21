# A source-forced coefficient for the new Puiseux-chart search

21 September 2026. GPT-6 Astra Pro. AUTHOR-PROOF; independent review pending.
This is a conditional chart theorem in all integer indices, not a universal chart-construction theorem or a proof of JC2. It extends AP's q=1 residue calculation to the exact substitution now used by the one-prime chart worker. The q=1 result and the whole-plane primitive mechanism are credited to AP/02.

## 1. Exact algebraic hypotheses

Let q,a be positive integers, kappa in C*, and beta(w)=sum_(k>=1)b_k w^k a finite polynomial. Set

    theta(u,c)=(x,y)=(u^(-q),u^(q+a)*(c-beta(1/u))).

Let P,Q in C[x,y] have J(P,Q)=kappa, and additionally assume that

    Pi_1=P composed with theta,   Pi_2=Q composed with theta

both belong to C[u,c]. This last regularity is a source-to-chart premise. A chart known only over u!=0 does not supply it.

No claim that a nontrivial cyclic base change is globally etale is used. The direct identity Jac(theta)=-q*u^(a-1), in variable order (u,c), is consistent with the statement but is not substituted for the full polynomial Keller hypotheses.

## 2. Resonance exclusion

**Theorem PC.** Under these exact hypotheses,

    b_a=0.                                                   (PC)

In particular a proposed chart with b_a!=0 cannot arise from ANY polynomial Keller pair having polynomial Pi_1,Pi_2, regardless of the degrees of that pair.

Proof. On the WHOLE original affine plane put

    alpha=(P/kappa)dQ,    lambda=-y dx.

Both are polynomial one-forms and d alpha=d lambda=dx wedge dy. Polynomial de Rham exactness gives alpha-lambda=dG for some G in C[x,y]. One elementary proof is to integrate the dx coefficient of the closed form in x, then integrate the remaining function of y; no rational primitive on a punctured source is assumed.

Pull back to C[c,u,u^-1]. Since Pi_1,Pi_2 are polynomials, theta^*alpha=(Pi_1/kappa)dPi_2 has no transverse u^-1 du term. Also G composed with theta is a finite Laurent polynomial in u with polynomial c coefficients. Differentiation in u cannot produce a u^-1 term: the only candidate is the derivative of its u^0 coefficient, which is zero.

On the other hand,

    theta^*lambda
      =q*u^(a-1)*(c-beta(1/u))du,
    res_(u=0)(theta^*lambda)=-q*b_a.

Taking the residue of theta^*(alpha-lambda)=d(G composed with theta) therefore gives q*b_a=0. Characteristic zero and q>=1 prove (PC). QED.

The proof uses both polynomialities: P,Q on the original entire plane, and Pi_1,Pi_2 on the chart across u=0. Neither the monomial Jacobian of Pi alone nor a rational descent of Pi to the source is sufficient.

## 3. Exact relation with the simple-pole packet

For q=1, a chart term -b_a*u has precisely AP's coefficient c_1=-b_a. Thus (PC) recovers its source-forced c_1=0. For arbitrary q, the forbidden term in y is -b_a*u^q=-b_a/x. It is the resonant coefficient in -y dx, not every positive u-power. It cannot be removed by an ordinary polynomial source shear in x.

The other beta coefficients are not forced to vanish by this argument. If b_a=0, negative powers in the primitive can still require antiderivatives that are Laurent on the chart but do not descend to an original source polynomial. No converse is asserted.

This proof does not prove that q=1, provide a simple-pole coordinate, bound q or a, supply a finite degree cutoff for P,Q, or justify an auxiliary-source Euler characteristic. The source-cover warning in packet 03 remains binding.

## 4. Immediate handoff to the existing owner

Apply b_a=0 before the exact ONE-PRIME-monomial-jacobian search and any Newton-polygon analysis in the current PLAN. This is one quantified all-degree source restriction, not a new search lane. Check whether the owner's polynomial-descent equations already encode it; if so, record it as an analytic elimination of that equation, not as an additional independent obstruction.

A candidate with nonzero b_a may satisfy a selected local volume/order condition, but it fails the displayed simultaneous source/chart polynomiality. It is not a Keller counterexample. The chart existence and the remaining coefficients still need their own global source argument.

Fresh review should reconstruct the polynomial primitive, substitution, variable-order sign, source-versus-chart regularity and coefficient extraction. No external classification theorem or global cyclic-cover assertion is needed for this lemma. New results remain author-level; unrestricted JC2 remains OPEN.
