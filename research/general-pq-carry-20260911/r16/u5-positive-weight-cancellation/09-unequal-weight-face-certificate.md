# Unequal positive faces and a fully degree-controlled source shear

Date: 2026-09-16. Status: AUTHOR-PROOF; independent review pending. This is a consequence of the positive-weight coefficient calculation, not an assertion of a target cancellation for every pair. No historical-priority claim. Terminal status OPEN.

## Registered test before execution

For coprime positive integers a<b, the coefficient proof below predicts that a nonmonomial (a,b)-initial form of a polynomial Keller component can occur only when a=1. Its form must be alpha*x^u*(y-c*x^b)^n, c!=0, n>=1, u>=0, u!=n. On non-axes-triangular Keller pairs with such a face, the SAME explicit source shear (x,y)->(x,y+c*x^b) should lower BOTH ordinary component degrees. The separate checker will verify the toric Jacobian, exact polynomial certificates, and this degree bound on explicit positive-face controls. Finite examples do not prove universal existence or the all-weight statement.

## 1. A forced primitive at every positive integral weight

Let J(P,Q)=kappa!=0, and let (a,b) be a coprime positive integral weight. Scaling a rational weight to this normalization does not change any initial form and is not a source operation. Write D=deg_(a,b) P. In the auxiliary finite-cover chart

    x=q^-a, y=q^-b*w,

P=q^-D f(q,w), f(0,w)=h(w)=in_(a,b)(P)(1,w). This chart is NOT asserted to be birational or a polynomial source automorphism. It is used only to substitute the ORIGINAL polynomial pair, which becomes a finite Laurent pair in q,w. Its canonical Jacobian is

    J_(q,w)(x,y)=-a*q^(-a-b-1).

In the actual root field L=C(w,zeta), zeta^D=h, put P=T^-D and solve q=T*zeta*(1+O(T)) by the formal implicit equation. Exactly as in note 07, the full Jacobian gives

    partial_w Qhat
      =-a*kappa*q^(-a-b-1)/partial_q P
      =(a*kappa/D)*zeta^(-a-b)*T^(D-a-b)+higher powers.

Because Qhat belongs to L((T)), the displayed coefficient produces an exact primitive of dw/zeta^(a+b). Projecting to its cyclic character yields A in C(w) satisfying

    D*h*A'-(a+b)*h'*A=D*h.                              (1)

No coefficient of Q is replaced by a freely chosen formal solution. This necessary certificate follows from the actual polynomial mate.

If h is nonconstant, A has no finite poles. A pole of order k>0 at a root of h of multiplicity m would give a nonzero coefficient -D*k-(a+b)*m at an order below the right side; a pole away from h is equally impossible. Therefore A is polynomial. Every root of h is a simple root of A, and its multiplicity m must differ from D/(a+b).

## 2. Classification when a<b

Put n=deg h. Since every monomial of in_(a,b)(P) has nonnegative x-exponent, n<=D/b. If deg A=k>=2, comparison of highest degrees in (1) forces

    k=(a+b)*n/D <= (a+b)/b <2,

a contradiction. A constant A cannot satisfy (1) for nonconstant h. Hence deg A=1 and h has exactly one distinct root.

If the initial form is nonmonomial, that root c is nonzero and

    h(w)=alpha*(w-c)^n, n>=1.

All its coefficients are nonzero in characteristic zero. Weighted homogeneity makes successive y-exponents differ by one and the corresponding x-exponents differ by b/a; thus a divides b. Coprimality forces a=1. Consequently

    in_(1,b)(P)=alpha*x^u*(y-c*x^b)^n,
    u=D-b*n>=0.                                        (2)

The root multiplicity restriction from (1) becomes u!=n. This proves the classification, with all zero-coefficient strata handled: if h has its single root at zero, the initial form is monomial and there is no nonmonomial face.

For a>b exchange x and y. Thus no nonmonomial positive Newton face of a Keller component can have coprime unequal weights with BOTH entries greater than one. This assertion concerns faces, not arbitrary isolated monomial vertices.

## 3. Its source shear really lowers ordinary degree

Assume we are outside the axes-triangular case in the passed U3 fan dichotomy, and that P has the nonmonomial face (2) with b>1. The common-power relation on this face makes

    in_(1,b)(Q)=beta*x^v*(y-c*x^b)^m,

with nonnegative integral v and positive integral m. The SAME c appears; it is not a separately chosen approximation for Q.

Apply the explicit polynomial source automorphism

    S(x,y)=(x,y+c*x^b), S^(-1)(x,y)=(x,y-c*x^b).

Its determinant is one, so J(P o S,Q o S)=kappa. Since c!=0, the initial form (2) contains a nonzero pure x^D term. Every other monomial of P has weight at most D and therefore ordinary degree at most D. Thus deg P=D. After S, its top weighted form is alpha*x^u*y^n, of ordinary degree u+n<D. Every lower weighted term stays of weight <D under S, hence has ordinary degree <D. Therefore

    deg(P o S)<deg P.

Exactly the same argument gives deg(Q o S)<deg Q. This proves the source-change-compatible invariant for THIS move explicitly. No assertion is made for arbitrary source automorphisms. Unlike target cancellation, this move changes the source and is not itself a proof of the assigned positive target-cancellation theorem.

The axes-triangular exception is already an automorphism and has its ordinary target cancellation; it is not used in this argument.

## 4. Exact residual original-plane shape

These facts identify a necessary shape of a degree-minimal hypothetical counterexample; they do not exclude it.

Choose a hypothetical polynomial Keller nonautomorphism with minimal ordinary degree sum in its orbit under the polynomial source and target automorphisms under consideration. This minimum exists in the positive integers. Ordinary target cancellation would lower that sum, so its degrees have reduced coprime exponents r,s>1 by note 02. Its ordinary common leading form has one or two unequal linear factors by note 07. An explicit invertible linear source map can align those factors with the coordinate axes; linear maps preserve ordinary degrees and the property of being a polynomial automorphism.

If an unequal positive nonmonomial face remains, sections 2-3 supply an explicitly degree-lowering shear, contradicting minimality. The total-degree initial form is now a monomial, so no face at weight (1,1) remains either. All positive weights therefore expose the same vertex of each Newton polygon. This is equivalent to all support points being componentwise bounded by that vertex: a point with a larger x- or y-exponent would be exposed near the corresponding end of the positive quadrant.

The one-line case would make a component univariate; the Keller condition then forces it to be affine, and its mate triangular. Hence a hypothetical minimal nonautomorphism must have the two-line rectangular form

    P=(x^u*y^v)^r+U, Q=beta*(x^u*y^v)^s+V,
    u,v>=1, u!=v, r,s>1, gcd(r,s)=1,

where U has support in [0,ru] x [0,rv] minus its top corner, and V in [0,su] x [0,sv] minus its top corner. Constants have been normalized by legal scalar target maps. Interchange to arrange s>r.

This is an all-source necessary reduction with each source move and its degree cost supplied. It is NOT an exclusion of the rectangular class, NOT universal target existence, and NOT a new proof of JC2. Within that rectangular class, every positive weight sees the same nondivisible ratio s/r. Positive fan navigation is exhausted; the surviving equation is the full mixed polynomial defect of note 01, or equivalently the simultaneous rows of note 03. U2's one-unsaturated-row hypotheses do not follow from being rectangular.
