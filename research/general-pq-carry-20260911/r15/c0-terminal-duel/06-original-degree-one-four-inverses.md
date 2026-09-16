# Original degree one implies the four polynomial inverse identities

R15-C0 independent reconstruction, 2026-09-16.
Status: **INDEPENDENT PASS as a conditional consumer**, not a producer of degree one. This is a self-contained reconstruction of the birational Keller-map consumer required by the immutable target. It does not add a terminal JC2 proof.

## Exact hypotheses

Let P,Q be arbitrary elements of C[x,y] with J(P,Q)=kappa in C*. Assume ONLY the additional original-field condition

    C(x,y)=C(P,Q).                                      (H)

The field is the original plane function field, not an auxiliary eigenfunction extension or a normalization in a different field. We will prove the existence of A,B in C[U,V] such that

    A(P(x,y),Q(x,y))=x,                                 (I1)
    B(P(x,y),Q(x,y))=y,                                 (I2)
    P(A(U,V),B(U,V))=U,                                 (I3)
    Q(A(U,V),B(U,V))=V.                                 (I4)

No finite morphism hypothesis will be inserted.

## 1. Algebraic independence and the no-contracted-curve fact

If a nonzero relation H(P,Q)=0 existed, choose one of least total degree. Differentiation and the invertibility of the Jacobian matrix over C[x,y] imply H_U(P,Q)=H_V(P,Q)=0. A nonconstant characteristic-zero polynomial has a nonzero partial derivative of smaller degree, contradicting minimality; a nonzero constant cannot be a relation. Thus C[U,V]->C[x,y], U->P,V->Q, is injective.

The map F=(P,Q) cannot contract an irreducible affine curve to a point. Such a curve has a smooth complex point and a nonzero tangent vector there. If F is constant on the curve, its differential kills that tangent vector, contradicting the everywhere invertible Jacobian. Equivalently, the usual Jacobian-etale criterion makes F quasi-finite; the argument here needs only the no-contracted-curve consequence. It does NOT assert that F is finite.

## 2. Polynomial descent of both rational inverse coordinates

By (H), write

    x=A0(P,Q)/A1(P,Q),

where A0,A1 in C[U,V] are coprime and A1!=0. If A1 were nonconstant, algebraic independence implies A1(P,Q) is nonconstant. Choose an irreducible factor h(x,y) of it. The identity

    A0(P,Q)=x*A1(P,Q)

implies that the entire irreducible source curve h=0 maps into the common zero set V(A0,A1). Two coprime polynomials in C[U,V] have no common curve component, so this common zero set is finite (or empty). The image of the irreducible curve would then be a single point, contradicting section 1. Therefore A1 is a nonzero constant, and x=A(P,Q) for a polynomial A.

Apply exactly the same argument to y=B0(P,Q)/B1(P,Q), obtaining a polynomial B. This proves (I1) and (I2). The argument checks every possible denominator divisor; it does not cancel denominators only at a generic point and does not ignore finite missing values.

## 3. The two other identities, separately

Set H1(U,V)=P(A(U,V),B(U,V))-U. Substitution U=P,V=Q and (I1)-(I2) give H1(P,Q)=P(x,y)-P(x,y)=0. Injectivity of C[U,V]->C[x,y] therefore gives H1=0, proving (I3).

Set H2(U,V)=Q(A(U,V),B(U,V))-V. The same substitution gives H2(P,Q)=0, and injectivity gives H2=0, proving (I4). Neither right identity is merely assumed from the left ones; the injective substitution step is explicit.

## Scope of what remains

This consumer accepts an independently established degree-one result for arbitrary original Keller input and returns all four polynomial identities with no additional mathematical gap. A prepared-sector degree-one result only supplies the identities in that sector. An auxiliary-field calculation does not supply (H). Quasi-finiteness alone does not supply (H). No current review record here establishes (H) for every original Keller pair.

For an executable regression, `verify_poisson_native.py` uses independent sparse Fraction substitution to check (I1)-(I4) separately for the nontrivial composed-shear automorphism P=x+y^3, Q=y+P^2, with B=V-U^2 and A=U-B^3. This tests the implementation, not the universal hypothesis (H).

Primary standard references for the alternative geometric formulation: Stacks Project, Tag 02GH (Jacobian presentation of etale morphisms and local quasi-finiteness), Tag 02LQ (Zariski's Main Theorem). The proof above deliberately does not replace an open immersion with a finite morphism or appeal to an unproved boundary-vanishing statement.
