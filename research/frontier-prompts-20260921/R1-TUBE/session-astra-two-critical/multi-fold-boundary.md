# Canonical R1 does not force an affine one-outside projection

2026-09-21. AUTHOR-PROOF / exact target-geometric control; independent review pending. No Keller realization is claimed.

## 1. Exact statement

Let

    p=t^5+t^4+t^3,       q=t^11+t^9.

Their image is an irreducible polynomial curve with finite birational normalization A1, one unibranch singularity of semigroup <3,10>, and exactly eleven ordinary nodes. Its FULL canonical degree-<11 space is

    L0=span(1,p,p^2)=C[p] intersect C[t]_{<=10}.

Thus it is canonical R1. Nevertheless no nonconstant affine target coordinate has projection multiplicity degree-minus-one at this cusp. In particular the one-outside form of `two-critical-repair.md` cannot be forced for all canonical R1 curves merely by changing affine target coordinates.

This statement does NOT assume that the curve is the complete nonproper divisor of a Keller map. It refutes a proposed geometric classification, not the actual-source existential generator statement. Nonlinear target automorphisms are not ruled out.

## 2. Normalization and the only nonimmersive point

The field degree of C(t) over C(p,q) divides both 5 and 11, hence is one. Monicity gives finiteness. Also

    gcd(p',q')=t^2,
    p'=t^2(5t^2+4t+3),
    q'=t^8(11t^2+9).

Only t=0 is nonimmersive. It has no second preimage: q=0 gives t=0 or t=+-i, and p(+-i)=1 != p(0)=0.

Put h=q-p^3. Then

    h=-3t^10-5t^11-7t^12-6t^13-3t^14-t^15.

The two generators p,h have orders 3,10 with coprime orders. Every integer >=18 is in <3,10>. For each such integer choose a monomial in p,h of that leading order and recursively subtract leading coefficients. Completeness shows that every series of order >=18 lies in C[[p,h]]. Below 18 the possible monomials have the distinct orders

    0,3,6,9,12,15,10,13,16.

No cancellation between distinct orders creates a further value below 18. Thus the semigroup is <3,10>, the conductor is exactly t^18 C[[t]], and the local delta is 18-9=9. This argument does not assert analytic equivalence to the monomial branch: the full nonmonomial local algebra is retained.

## 3. Full canonical R1, not a delta surrogate

Modulo t^18 use the actual local-algebra basis

    1,p,p^2,p^3,p^4,p^5,h,p*h,p^2*h.

All entries are explicit polynomials from Section 2. In the columns

    p^3,p^4,p^5,h,p*h,p^2*h

and rows t^11,...,t^16, the coefficient determinant is -75. The first three basis elements already have polynomial degree <=10. Therefore a local-algebra element which is a polynomial of degree <=10 cannot have a nonzero coefficient on any of the last six basis elements: its six displayed high coefficients would be nonzero. It is exactly a linear combination of 1,p,p^2.

Section 4 proves that all other finite singularities are nodes, which are resolved in the canonical definition. Hence this one local-algebra test is the FULL canonical condition and L0=span(1,p,p^2).

## 4. Exhaustion of the eleven ordinary nodes

The divided-difference resultant is

    Res_u((p(t)-p(u))/(t-u),(q(t)-q(u))/(t-u))
       = t^18 (t^2+1) B(t),

where

    B=t^20+8t^19+37t^18+120t^17+296t^16+584t^15
      +933t^14+1214t^13+1251t^12+936t^11+351t^10
      -280t^9-660t^8-694t^7-441t^6-142t^5
      +63t^4+111t^3+82t^2+33t+9.

The residual D=(t^2+1)B has degree 22, D(0)=9, and gcd(D,D')=1. These are exact QQ calculations reproduced by the checker.

For clarity, squarefreeness has the needed strong interpretation here. A divided difference is monic up to a nonzero constant in u, so its quotient algebra is finite free over the t-line. The resultant is the determinant of multiplication by the other divided difference. A simple resultant root has local cokernel length one, hence one partner and local intersection multiplicity one. At a nonzero parameter the two derivatives do not vanish together, so the partner is distinct from the parameter. Length one makes the divided-difference Jacobian invertible; this is exactly a nonzero scalar multiple of the determinant of the two parametrized tangent vectors. Thus each residual root is one branch of a transverse node, not a tacnode or triple point.

The 22 residual roots pair into eleven nodes. The derivative gcd excludes further nonimmersive points and the resultant excludes further multiple-image points. This proves exhaustive finite singularity coverage for this specified curve.

The node t=+-i has image (1,0), separate from the cusp. Exact gcd tests also give

    gcd(D,5t^2+4t+3)=gcd(D,11t^2+9)=1,

so the nonzero critical points of BOTH original projections have globally smooth images.

## 5. Every affine coordinate fails the one-outside condition

For L=alpha*p+beta*q+gamma, subtract L(0). The complete list of degree/order pairs is

    beta=0, alpha!=0:        (5,3),
    beta!=0, alpha!=0:       (11,3),
    beta!=0, alpha=0:        (11,9).

There is no cancellation between the degree-5 and degree-11 leading terms, nor between the order-3 and order-9 initial terms. None of these orders equals degree-minus-one. An affine reparametrization preserves the local multiplicity at the unique cusp. Hence no affine target frame supplies the cusp cluster required by the one-outside theorem.

This is the exact boundary of that proposed universal reduction, not a claim that other source obstructions cannot exclude this curve.

## 6. A concrete repair rather than stopping at the falsifier

Make the lawful parameter change t=i*u and scale target coordinates. The pair becomes

    Q(u)=u^9(u^2-1),       p_new(u)=u^5-i*u^4-u^3.

The cusp has a nine-puncture cluster; there are two outside normalization roots +-1, and two simple other projection critical points +-3/sqrt(11). Their images are smooth by the gcd certificate in Section 4. The outside pair maps to the ordinary node over Q=0, away from the cusp.

This is the motivation and calibration for `two-outside-repair.md`: treat two actual real outside roots, including their node at the cusp's PROJECTION VALUE but not at the cusp point, and then realify the p coefficients while retaining the whole marked pair. Merely pretending the two outside punctures form one is invalid. The new repair remains author-level until its based transport proof is independently reviewed.

## 7. An all-degree calibration proof for the one-outside repair

For odd n>=5 put r=n-2, p=t^r and Q=t^(r+1)(1+t). Equality of p at distinct nonzero parameters gives u=zeta*t, zeta^r=1, zeta!=1. Equality of Q then gives

    (1-zeta)+(1-zeta^2)t=0,
    t=-1/(1+zeta),       u=-1-t.

Since r is odd, zeta=-1 is absent. The partner is unique, the resulting equation has a simple root, and every pair is transverse. There are (r-1)/2 nodes. The only nonimmersive parameter is zero and its semigroup is <r,r+1>. Every nodal parameter has real part -1/2, while the other Q-critical parameter is -(r+1)/(r+2)<-1/2, so that fold is globally smooth. This proves the infinite calibration family used in `two-critical-repair.md`; the finite n=5,7,9,11 runs merely check its formulas.

## 8. Execution and authority

`check_two_critical_and_boundary.py` was run with Python 3.13.5 and SymPy 1.14.0, and py_compile succeeded. It verifies the resultant, squarefreeness, full conductor-jet rank and determinant -75, critical-point separation, and every affine degree/order case. It also verifies the nongeneric projected-characteristic distinction and four nodal calibration instances.

Checker SHA-256 at this checkpoint: 87a81422750029b36363cec2753903ae6fe725414b68abd7efd6fd316b978d62. The tests do not verify topology, construct a Keller source or prove universal R1 coverage. No independent review PASS is claimed. Main immediately before this write: 4caed2e1cd21ecc8a422bd60aaee04cf80194825; the intervening compare changes only other lanes.
