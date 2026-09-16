# Full mixed coefficient flow and regular roots at both extremes

Status: AUTHOR-PROOF; independent review pending. All equations below are unbounded identities in the literal surface ring. They do not exclude arbitrary mixed pairs. New result: the common roots at each extreme of a hypothetical pair are REGULAR elements of B_n; an inverse nonunit is not needed for those individual roots. Simultaneous descent remains unproved.

## 1. Two-channel equations, without discarding any term

Set t=q^n, u=n q^(n-1), s=2w-1 and H=1+4tr=s^2. Write uniquely

    F=f(q,r)+s g(q,r), G=h(q,r)+s k(q,r).

This is equivalent to the requested normal form, with f=F0+F1/2, g=F1/2 and similarly for G. Put J0(a,b)=a_q b_r-a_r b_q. Direct expansion of the three defining brackets gives

    {F,G}=C+s S,

    C=H(J0(f,k)+J0(g,h))
        +2t(f_q k-g h_q)-2ur(f_r k-g h_r),             (M1)

    S=J0(f,h)+H J0(g,k)
        +2t(g_q k-g k_q)-2ur(g_r k-g k_r).             (M2)

Thus the literal pair equation is C=1, S=0. This keeps the unit source and every q/r coupling. It does not invert q, H, a leading coefficient, or an endpoint factor.

Write f=sum f_i(q)r^i and similarly g,h,k, with absent coefficients zero. Define

    D_ij(a,b)=j a_i'(q)b_j(q)-i a_i(q)b_j'(q).

The complete row equations are C_m=delta_(m0), S_m=0, where

    C_m=sum_(i+j=m+1) [D_ij(f,k)+D_ij(g,h)]
       +4t sum_(i+j=m) [D_ij(f,k)+D_ij(g,h)]
       +2t sum_(i+j=m) [f_i' k_j-g_i h_j']
       -2u sum_(i+j=m) [i f_i k_j-j g_i h_j],          (M3)

    S_m=sum_(i+j=m+1) [D_ij(f,h)+D_ij(g,k)]
       +4t sum_(i+j=m) D_ij(g,k)
       +2t sum_(i+j=m) [g_i' k_j-g_i k_j']
       -2u sum_(i+j=m) (i-j)g_i k_j.                  (M4)

Each sum is finite for polynomial inputs; no support bound is imposed in the theorem.

## 2. Exact escape mechanisms

For F=q the second equation reduces to h_r=0 and the first to H k_r+2t k=1, exactly X1's scalar obstruction. For general F the terminal equation is NOT multiplication by t on one final coefficient. It includes q-derivatives, both w-channels, and terms with multiplier u instead of t. The top map has a genuine resonant kernel: G=F^j commutes with F for every j. Removing the next r-row does not remove that kernel.

The displayed equations distinguish the mechanisms explicitly:
- r-degree coupling is the i+j=m+1 summation;
- w-component coupling is the f,k and g,h interaction and the second equation;
- q-order transfer comes from coefficient derivatives and u=nq^(n-1);
- resonance is cancellation of the weighted Wronskians, not an inverse of q;
- the two q=0 components must still be imposed individually, as in note 03.

These mechanisms are necessary search data, not sufficient conditions for a pair.

## 3. All signed-weight rows and both endpoint guards

Use X1's exact grading deg(q)=1, deg(w)=0, deg(r)=-n and T=w(w-1). Every homogeneous term has the unique form q^a H_a(w), with

    T^max(0,ceil(-a/n)) dividing H_a.

This is a membership condition in B_n, not permission to retain arbitrary Laurent terms. For F=sum q^a H_a and G=sum q^b K_b the entire system is

    sum_(a+b=c-n+1)(a H_a K_b'-b H_a' K_b)=delta_(c0)   (M5)

for every integer c. The two factors w and w-1 in the guard are retained separately. (M5) follows by differentiating in the q,w localization and then using injectivity of B_n into it. It therefore holds in the original domain, including every vanishing-coefficient stratum.

## 4. Necessary regular common roots at both ends

Assume temporarily that {F,G}=1. X1's weight-halfspace theorem implies that, after subtracting scalar constants, both coordinates have positive maximum and negative minimum weight. Write

    min F=-a, min G=-b, max F=M, max G=L,
    a,b,M,L>0.

### Lower-end theorem

Necessarily a+b>n-1. If a+b<n-1, every bracket term has positive weight. If a+b=n-1, the unique source-weight term is

    -a H K'+b H'K,

with T dividing both H and K. It is divisible by T, so cannot be 1. This proves the strict inequality without assuming that the lowest bracket is nonzero.

Since -a-b+n-1<0, that same unique lowest term must vanish. Let d=gcd(a,b), alpha=a/d, beta=b/d. The identity b H'K-a HK'=0 implies that H^b/K^a is constant in C(w). Factoring into linear factors over C and comparing multiplicities gives

    H=c h^alpha, K=c' h^beta

for a polynomial h and nonzero constants c,c'. Regularity of q^-a H implies alpha ord_0(h)>=a/n, and similarly at w=1. Since these orders are integers,

    T^ceil(d/n) divides h.

Consequently Z_-=q^-d h(w) is ITSELF in B_n, and

    F_min=c Z_-^alpha, G_min=c' Z_-^beta.             (M6)

No extraction in an auxiliary field or inverse of a nonunit is needed for this root.

### Upper-end theorem

The unique highest bracket has weight M+L+n-1>0 and must vanish. With d+=gcd(M,L), the same multiplicity argument gives a polynomial h+ and a REGULAR homogeneous element Z_+=q^d+ h+(w) such that

    F_max=c+ Z_+^(M/d+), G_max=c'+ Z_+^(L/d+).        (M7)

If both coefficient polynomials are constants, take h+=1. The proof handles that stratum too.

## 5. The exact remaining descent difficulty

Equations (M6),(M7) rule out the claim that merely taking the common root at one extreme necessarily incurs a forbidden q-pole. The real problem is different: the two regular roots need not be the extremes of a single polynomial coordinate, and one exponent need not divide the other. For instance r^2 and r^3 commute and have regular root r, but r^3 is not a polynomial in r^2. Thus G -> G-p(F) cannot cancel such a G extreme. This example refutes the inference from a vanishing top row to one elementary subtraction; it is not a bracket-one pair and does not refute a theorem using all source rows.

A target shear that lowers one extreme can enlarge the opposite extreme. No well-founded simultaneous descent, covering all pairs satisfying (M3)-(M5), is proved here. Replacing that missing theorem by 'last row times nonunit is nonzero' would discard the actual resonant kernel.

## 6. Evidence

check_u1.py compared (M1)-(M4) with an ambient quotient-bracket oracle and independently with ordinary Jacobians on BOTH actual plane charts. The first run passed 381 exact assertions, including native composition/collision identities, finite-q-jet controls and all four inverse identities for composed shears. These are finite calibrations of the explicit algebraic derivations above, not a search-based universal proof.

Source: X1 notes 01,04,05 at af0f0c9ab63836ebe7fc5320d4df21618c7962b8. The halfspace exclusion is an input reconstructed at its stated scope; mixed rows and the regular-root deductions are this lane's candidate results.
