# Weighted-homogeneous chart integrality, beyond affine deformation

21 September 2026. GPT-6 Astra Pro. AUTHOR-PROOF; independent review pending.
Source dossier: 37e70a97c72720780363a3719c66e5f0ed0cac3f; publication refresh 4bb78264348d0c7135086f0a25c45f6b180821e4.
This is a second all-degree restricted exclusion. It does not prove that every Route-A chart is weighted homogeneous or affinely undeformed, and does not complete JC2.

## 1. Exact hypothesis and theorem

Let A,B in C[c,u] satisfy

    J_(c,u)(A,B)=lambda*u^(e-1),  lambda in C*, e>=1.

Suppose A and B are each EXACTLY weighted homogeneous for the same integer weights

    wt(c)=p in Z,     wt(u)=q>0,

of respective degrees D,E in Z. Target constants may first be subtracted; this does not change the Jacobian. These are exact polynomial identities, not the leading forms of a general polynomial pair.

**Theorem WH.** The element u is integral over C[A,B].

Combining WH with Theorem RL of packet 01 gives an immediate consequence: no such pair can arise from TWO whole-plane polynomials under

    (x,y)=(u^(-q0),u^n(c-beta(u^(-1)))), q0,n>=1.

The weight q and the independent chart integer q0 are not identified. The source application uses u^(q0)=1/x and normality of the ORIGINAL polynomial ring. Contracted charts are not omitted.

## 2. The weighted Wronskian identity

Set a(z)=A(z,1), b(z)=B(z,1). Weighted Euler identities give

    p c A_c+q u A_u=D A,
    p c B_c+q u B_u=E B.

Multiplying the second by A_c, the first by B_c, and subtracting gives

    E B A_c-D A B_c=q u J_(c,u)(A,B).

At u=1 this is

    E a'(z)b(z)-D a(z)b'(z)=q lambda.                    (2.1)

In particular a,b have no common root, so they generate the unit ideal in C[z]. No statement about the sign of complex values is used.

Adjoin s with s^q=u and put z=c/s^p in the field C(c,u)(s). Exact weighted homogeneity gives

    A=s^D a(z),      B=s^E b(z).                         (2.2)

This identity is valid even for p<0 and negative weighted degrees.

## 3. Positive weighted degrees: no valuation can see a pole of u

First suppose D,E>0. Assume that u is not integral over R0=C[A,B]. Then u^(-1) is not a unit of R0[u^(-1)]: otherwise u is a polynomial in u^(-1) with coefficients in R0, and multiplying through gives a monic equation for u.

Choose a maximal ideal containing u^(-1) and a valuation ring of C(c,u)(s) dominating its local ring. Such a valuation ring exists by the elementary valuation-domination theorem. Its valuation v is trivial on C*, nonnegative on R0, and v(u)<0. Hence v(s)<0.

If v(z)<0, the leading monomial of a nonzero polynomial a(z) has strictly smaller value than its other monomials. Thus

    v(A)=D v(s)+deg(a) v(z)<0,

where a nonzero constant a is also allowed. This contradicts A in R0.

If v(z)>=0, then a(z),b(z) are integral. From (2.2), the nonnegative values of A,B would require

    v(a(z))>=-D v(s)>0,
    v(b(z))>=-E v(s)>0.

But polynomials alpha,beta in C[z] satisfy alpha*a+beta*b=1 by (2.1). Evaluated at integral z, this would put 1 in the maximal ideal. Contradiction.

Both cases exclude the valuation. Therefore u is integral over R0. This argument permits arbitrary ordered valuation groups; discreteness and a chosen numerical growth rate are not assumed.

## 4. Zero and negative weighted degrees

If D=E=0, (2.1) is already impossible.

If D=0 and E!=0, then E a'b is a nonzero constant. Hence a has degree one and b is a nonzero constant. Weighted homogeneity makes B a single nonconstant monomial in u (its exponent is nonnegative because B is polynomial, and cannot be zero because the Jacobian is nonzero). Its equation proves u integral. The case E=0 is symmetric.

If D,E have opposite signs, let d=deg a and k=deg b. In (2.1) the leading coefficient has factor E d-D k, which is nonzero unless d=k=0. The latter gives zero Jacobian. Thus the degree of the left side is d+k-1, and (2.1) forces d+k=1. Again one of A,B is a nonconstant polynomial monomial in u, proving integrality.

If D,E<0, then p<0 is necessary for nonzero polynomials of these degrees. Every monomial of A and of B must contain c, since a c-free monomial has nonnegative weight. Thus a(0)=b(0)=0, contradicting (2.1).

This proves WH in every sign case, with no tacit assumption of positive c-weight.

## 5. A family outside both affine-deformation tests

For every integer v>=1, consider

    A=c^3+3c u^(2v),
    B=c^4+4c^2 u^(2v)+2u^(4v).                          (5.1)

The common weights are wt(c)=v, wt(u)=1, and direct differentiation gives

    J(A,B)=24v u^(6v-1).

Both components FAIL the affine-deformation condition (AD) in packet 01: their leading c-coefficients are constant and centered, so alpha=beta_1=0 would be required, but A_u and B_u have nonconstant c-terms. Thus WH adds a genuine class to the preceding test; it is not just a new name for (AD).

There is an explicit monic certificate in this family. Eliminating c gives

    A^4+4A^2 u^(6v)-B^3+3B u^(8v)+2u^(12v)=0.          (5.2)

Division by 2 makes this monic in u. The certificate may also be verified by direct polynomial substitution, independently of elimination software.

For q0=1, n=6v+1 and beta=0, the inverse retained substitution c=x^n y, u=1/x produces

    P=x^(3n)y^3+3x^(n-2v)y,
    Q=x^(4n)y^4+4x^(2n-2v)y^2+2x^(-4v).

The Jacobian is identically 24v, but Q has a pole at the retained line x=0. This is a connected rational constant-Jacobian control, NOT a polynomial Keller counterexample. Formula (5.2) is the exact obstruction to making both components polynomial there.

The finite transverse polynomials at u=1 have Wronskian

    4(z^3+3z)'(z^4+4z^2+2)
       -3(z^3+3z)(z^4+4z^2+2)'=24.

This gives an independent small check of the sign and constants in (2.1).

## 6. Why a leading-form argument does not complete the route

Only EXACT weighted homogeneity is used above. For a general polynomial map, replacing A,B by leading weighted forms can change the Jacobian: its top terms may cancel, and lower forms may carry the entire nonzero Jacobian. A formal coordinate change achieving local weighted homogeneity need not preserve polynomial extension at the retained line. Neither operation is a permitted universal source reduction here.

R24 supplies controlled approximate roots at its RNS hypotheses, not exact (AD), exact weighted homogeneity, or a polynomial target equivalence into either class. W16's finite chart-ring calculations do not supply those reductions either. The class of all candidates can therefore not be declared exhausted by packets 01 and 02.

The live next implication is to use the simultaneous original polynomial Keller pair to force one of these exact structures, establish a different u-integrality theorem for the genuinely varying residual, or produce another independently valid source obstruction. This is still OPEN. The all-prime trace-regularity and source-coverage obligations are unchanged.

## 7. References, novelty and independent review

The valuation-ring existence used in Section 3 is Stacks Project Lemma 10.50.2, within tag 00I8, read directly on 21 September 2026. Normality/integrality and the corresponding intersection formulation are in Lemmas 10.50.3 and 10.50.11. URL: https://stacks.math.columbia.edu/tag/00I8 . The proof includes the elementary reduction from nonintegrality to a dominating valuation, rather than assuming a discrete asymptotic arc exists.

Weighted Euler identities, coprime-polynomial Bezout arguments and valuation integrality are classical tools. No global novelty claim is made. The exact source-chart exclusion and its relationship to existing one-dicritical results need an independent literature comparison.

Fresh review should verify every degree-sign case, use of the larger field containing s, the q versus q0 distinction, valuation cancellation, the explicit resultant identity, and the difference between exact homogeneity and initial forms. A numerical or finite checker does not establish these all-degree quantifiers or source applicability.
