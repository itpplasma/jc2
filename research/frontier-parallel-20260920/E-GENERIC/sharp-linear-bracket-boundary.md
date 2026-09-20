# Sharp boundary of linear bracket obstructions in the visible source algebra

20 September 2026. **AUTHOR-PROOF; fresh Luna review pending.** Authoring route: GPT-6 Astra Pro. Novelty: **NOVELTY-UNRESOLVED**. No CAS, repository gate, independent-review or Lean execution is claimed. All identities below are symbolic proofs in the ORIGINAL polynomial ring.

Pre-write main: `772d0e4f6b662eb4f5d3a6bc957b929908cc25bc`. The comparison from `c35affeabd3b0a832988218fcc54fcff23fc28bc` adds an A0 packet, the K_flat review/control and our separate both-polar contraction theorem, not a changed row-algebra dependency. The scoped independent row review at `cefdd4148f0bad3754df1905c4257dd896d2d8c6`, blob `715358eabfdea394d13c8ec7b7081220645da1ee`, was read. It does not review this new certificate.

This is the exact failure boundary reached while trying to extend the zero-row exclusion to every remaining visible prime. It is a constructive all-parameter result, not a proposal to increase a degree cap. It does NOT produce a polynomial Keller pair: a sum of three Jacobians equal to one is not a single Jacobian equal to one.

## 1. Exact statement

Use the entire source algebra S_v from `valuative-rows-and-first-transverse-exclusion.md`:

    S=C[x,Y], v(x)=-a<0, v(Y)=b>0,
    g=gcd(a,b), A=a/g, B=b/g, B*s-A*r=1,
    tau=x^B Y^A, rho=x^r Y^s,
    c0=res(tau) in C*, delta=tau-c0, sigma=v(delta)>0,
    ell=B-A, e=g*ell+sigma>0.

The first corrected residue is nonconstant and the valuation is normalized. Thus gcd(g,sigma)=1 and the full row formula is available:

    u_j=max(ceil(-r*j/B),ceil(-s*j/A)),
    S_v=direct_sum_j rho^j tau^(u_j)
                       delta^(max(0,ceil(-g*j/sigma))) C[tau].

Define the C-LINEAR span inside the AMBIENT original polynomial ring

    V_br=span_C{J(F,G): F,G in S_v} subset S.           (1.1)

This is not assumed to be an ideal or to be the Poisson homology of a Poisson-closed algebra. Such closure is unnecessary and in general fails when the volume has a boundary zero.

**Theorem SB.** For the stated e>0 source algebra,

    1 notin V_br  <=>  (a=b or e<g).                   (1.2)

In the complementary case a!=b and e>=g, the proof supplies six EXPLICIT polynomials in S_v with

    J(F0,G0)+J(F1,G1)+J(F2,G2)=1.                     (1.3)

There is no unproved existence of a Bezout coefficient or a source regularity assertion in this construction. Coefficients use only the fixed integers and nonzero complex c0.

The negative direction was established by the reviewed row packet: equal opposite valuations have the antiderivative endpoint functional; 0<e<g has row-zero evaluation at c0. Both annihilate every Jacobian from S_v and take a nonzero value on 1. The remainder of this note proves the entire complementary direction.

## 2. Two source monomials supplying a second endpoint value

Write

    M_j=tau^(u_j)rho^j in C[x,Y].

Each M_j is a literal source monomial, by the two original exponent inequalities. Choose

    N=M_1=x^p Y^q,
    M=M_(ell-1)=x^i Y^j,
    D=i*q-j*p.

The row index of N is one, so B*q-A*p=1. The row indices of M and N sum to ell=B-A. Consequently

    -A*(i+p)+B*(j+q)=B-A,

and coprimality of A,B gives an integer h with

    i+p=1+h*B, j+q=1+h*A.                              (2.1)

Since all four source exponents are nonnegative and A!=B, at least one of A,B is at least two. A negative h would make one of the two sums negative. Therefore h>=0.

Consider the two polynomials

    A1=tau*M*delta, B1=N.

They lie in S_v: tau has value zero, and

    v(A1)=g*(ell-1)+sigma=e-g>=0,
    v(B1)=g>0.                                        (2.2)

Thus the threshold e>=g is the exact source regularity needed here; it is not a numerical condition applied to an unrelated chart.

A direct original-coordinate bracket calculation gives

    J(A1,B1)=b1(tau),
    b1(T)=T^(h+1)[(D+2)T-(D+1)c0].                   (2.3)

Indeed J(M,N)=D*tau^h by (2.1), while

    M*J(tau,N)=tau^(h+1)

because B*q-A*p=1. Leibniz then gives

    J(tau*M*delta,N)
      =tau^(h+1)[D*delta+delta+tau],

which is (2.3). In particular,

    b1(0)=0, b1(c0)=c0^(h+2)!=0.                      (2.4)

This endpoint nonvanishing holds even when D is zero or a negative integer. There is no generic determinant assumption.

## 3. A first endpoint value and a polynomial remainder

Let n=ceil(a/sigma)>=1. The actual source polynomials

    A0=x*delta^n, B0=Y

are in S_v because v(A0)=-a+n*sigma>=0 and v(Y)=b>0. Their bracket is

    J(A0,B0)=b0(tau),
    b0(T)=(T-c0)^(n-1)[(1+n*B)T-c0].                 (3.1)

This follows by differentiating x*delta^n with respect to x, using x*tau_x=B*tau. In particular

    b0(0)=(-c0)^n!=0.

Define constants

    alpha=1/b0(0),
    beta=(1-alpha*b0(c0))/b1(c0).                      (3.2)

No denominator vanishes by (2.4) and c0!=0. The polynomial

    R(T)=1-alpha*b0(T)-beta*b1(T)

vanishes at T=0 and at T=c0. These are distinct points. Therefore

    f(T)=R(T)/(ell*T*(T-c0)) belongs to C[T],           (3.3)

where ell!=0 since a!=b. This explicitly determines f; no unconstrained search for a primitive or a bracket is needed.

## 4. The third bracket finishes the exact certificate

Both tau and xY*delta*f(tau) belong to S_v: the latter has value at least

    v(xY*delta)=b-a+sigma=e>0.

The original monomial bracket gives

    J(tau,xY)=ell*tau,

and all factors delta and f(tau) commute with tau. Hence

    J(tau,xY*delta*f(tau))=ell*tau*delta*f(tau)=R(tau). (4.1)

Combining (2.3), (3.1) and (4.1) gives the COMPLETE polynomial identity

    1=J(alpha*x*delta^n,Y)
       +J(beta*tau*M*delta,N)
       +J(tau,xY*delta*f(tau)).                         (4.2)

Every input is explicitly in the full source algebra S_v. The equality holds as a polynomial identity in x,Y, not only after restriction to the boundary, to row zero, or to a formal neighborhood. Each of the three displayed brackets itself has row zero, so there are no hidden nonzero-row remainder terms.

This proves the complementary direction of (1.2), and together with the reviewed annihilators completes the classification of the question 1 in V_br for EVERY parameter in this e>0 visible setting.

## 5. Small exact certificate and the single-bracket warning

For a=2,b=1,g=1,sigma=2,c0=1, take

    tau=xY^2, delta=tau-1, ell=-1,
    M=x, N=Y, h=0, D=1, n=1.

Then

    b0=2T-1, b1=T(3T-2), alpha=-1, beta=2, f=6.

The identity is

    1=J(-x*delta,Y)
       +J(2*tau*x*delta,Y)
       +J(tau,6*xY*delta).                             (5.1)

The first two brackets can be combined since they share Y; their sum is 6*tau^2-6*tau+1. The last bracket is -6*tau^2+6*tau. Thus even this two-bracket version does not give a Keller pair. In particular neither displayed nonconstant summand is to be relabelled a constant-Jacobian map.

This calculation is a hand-derived exact identity. No claim that a script or a second model executed it is made. A Luna checker can independently expand all original x,Y polynomials and verify both source valuation membership and the sum, rather than checking only the author's row formulas.

## 6. What obstruction is ruled out, exactly

In the complementary visible class there is NO C-linear map lambda:S->W, to any C-vector space, with

    lambda(J(F,G))=0 for all F,G in S_v,
    lambda(1)!=0.

Applying it to (4.2) proves the impossibility. Likewise no proper ideal of the ambient S can contain every such bracket. This includes the proposed universal linear zero-row/residue annihilator when it uses only this regular source algebra.

It does NOT rule out a functional depending on additional same-source P,Q data, a different filtered complex, a nonlinear decomposability obstruction, or a theorem coupling several actual missing primes. It certainly does not produce one pair P,Q with J(P,Q)=1. The original problem has bracket width ONE; replacing it by membership in the linear bracket span loses the decisive requirement.

The visible equal-order and subcritical exclusions remain valid and now have an exact sharp boundary. To continue in the complementary class, a proof must exploit information not used by (4.2), such as one common pair satisfying all rows simultaneously, finite-normalizer/target compatibility, or multiple valuations of the SAME original pair. A longer unchanged linear annihilator search cannot restore a contradiction forbidden by this explicit certificate.

This exact failure motivated the separate `both-polar-monic-key-contraction.md` packet: its full-ring contraction argument is not an unchanged linear-functional attempt on this complementary mixed-sign algebra.

## 7. Controls, finite Luna obligations and integration

Mutation e<g makes v(tau*M*delta)=e-g negative, so the positive certificate leaves S_v exactly where the reviewed negative theorem applies. Mutation a=b makes ell=0 and the division in (3.3) illegal; it cannot override the endpoint-integral obstruction. Mutation c0=0 collapses the two endpoints and is outside the fixed nonzero-residue setting. Dropping the ceiling in n can make x*delta^n nonregular. None of these is a permitted simplification.

Fresh Luna should check: the original source exponents of M_1 and M_(ell-1); h>=0 including A=1 or B=1; the bracket sign and factor D+2 in (2.3); the possible zeros of b0(c0), which do NOT invalidate (3.2); all six input valuations; the exact polynomial division in (3.3); the full x,Y identity (4.2); and the distinction between a sum and a single bracket. Compare both prohibited parameter mutations with the prior negative proofs.

Suggested integration after review: the all-parameter linear-span problem for this visible S_v is completed by (1.2); the positive JC2 source problem in the complementary class is still OPEN. This is a sharp failure theorem for a proposed mechanism, not evidence of a polynomial counterexample or of a full-lane exclusion.

The sole mathematical dependency is the complete row/source-algebra packet, now scoped-reviewed. The new certificate is elementary polynomial algebra given above, with no extra imported theorem and no manufactured computation or review receipt.