# Outer-face elimination for arbitrary two-line multiplicities

10 September 2026. Author proof, independent review pending. Scratch only. Uses the previously proved positive-weight rational-slice theorem: for a polynomial Keller pair whose positive-weight leading forms are powers of a common primitive H, there is a polynomial S of weight u+v with [S,H]=λH, λ≠0. This note classifies the remaining unit-weight case and derives a new reusable consequence in the present packet. No novelty claim or universal JC2 proof.

## 1. Complete positive-weight eigenform classification

Let u,v be coprime positive integers, H nonconstant weighted homogeneous, and S polynomial homogeneous of weight u+v satisfying [S,H]=λH with λ≠0.

If u,v>1, S=Axy and H is a monomial, by the existing positive-weight argument.

If u=1,v>=2, the only monomials of weight v+1 are xy and x^(v+1), so

 S=Axy+B x^(v+1).

A cannot vanish: if A=0, [S,·]=(v+1)B x^v∂y is locally nilpotent on polynomials and has no nonzero-eigenvalue eigenvector. Set Y=y+(B/A)x^v. This determinant-one polynomial change preserves the grading and writes S=AxY. The monomials x^rY^s of fixed weight r+vs have distinct eigenvalues A(s−r) under [S,·]. Consequently

 H=C x^r(y+κx^v)^s,          r,s>=0, r≠s, κ=B/A.             (1)

If H is primitive then gcd(r,s)=1, with the usual one-exponent-zero interpretation. In particular, a genuine nonmonomial edge requires κ≠0 and s>0. Its endpoint with largest x coordinate is (r+vs,0), ON THE X AXIS. The other endpoint is (r,s).

For v=1,u>=2 the symmetric statement holds: a genuine edge has its largest-y endpoint on the y axis. For u=v=1, the known quadratic Hamiltonian classification yields two distinct linear factors of unequal multiplicities (or a single linear factor).

All coordinate divisions here are pointwise divisions by the nonzero scalar A. No coefficient-scheme polynomial normalization is asserted.

## 2. Rectangle theorem in aligned two-line coordinates

**Theorem.** Let [P,Q]=c≠0 and suppose the ordinary homogeneous top forms are

 P_(pg)=α x^(ap)y^(bp),       Q_(qg)=β x^(aq)y^(bq),

where a,b,p,q are positive integers, g=a+b, αβ≠0. Then

 supp P⊆[0,ap]×[0,bp],      supp Q⊆[0,aq]×[0,bq].            (2)

No minimal-counterexample assumption and no coprimality of p,q is needed. Scalars α,β can be normalized away. The condition a,b>0 is essential to the argument.

Proof. At weight (1,1), both exposed faces are the single indicated corners. Suppose either support contains a point with larger y coordinate than its corner. Increase the ratio t in the weights (1,t), starting at t=1, and choose the first t0>1 where an exposed face of either polynomial ceases to be that single corner. There are finitely many support points; hence t0 is finite, rational, and attained. At t0 every newly exposed point has smaller x and larger y than the old corner. Write the weight as coprime positive integers (u,v), with v>u.

At this first transition the weighted degrees are

 D=p(ua+vb),                  M=q(ua+vb),

since both old corners are still on their exposed faces. In particular D+M−u−v>0, as a,b,p,q>=1. The highest weighted Jacobian equation therefore gives [P_D,Q_M]=0.

The rational weighted centralizer/unique-factorization argument writes P_D and Q_M as powers of one primitive polynomial H. It also shows that if either face were a monomial, the other would be a monomial: a common primitive root of a monomial is itself a monomial. Thus both exposed faces change simultaneously at t0; the possibility that only one changes is ruled out by the actual leading Jacobian equation.

Because v>u, either u,v>1 or u=1,v>=2. The former is impossible for a genuine edge by Section 1. In the latter case the common H has the form (1), so the largest-x endpoint of each of its powers has y coordinate zero. But the largest-x endpoint of the first-transition P face is its original corner (ap,bp), whose y coordinate is bp>0. This contradiction rules out every point above either original corner.

Now increase the x/y weight ratio from (1,1). The symmetric first-transition argument rules out every point to the right of either original corner. Combining these bounds gives (2). This proves the theorem for the full original supports, without deleting any term or treating a remainder as another Keller pair.

## 3. Coefficient-ring meaning and termination boundary

Fix the monic leading forms and degree bounds in Section 2 over Q, and let I be the ideal of ALL coefficients of [P,Q]−1. Every coefficient outside the two rectangles vanishes at every complex point of V(I), by the theorem. The Nullstellensatz therefore puts each such coefficient in radical(I); rational faithful flatness descends the corresponding power membership to Q. This is a family of radical consequences for arbitrary multiplicities. No exponent, explicit cofactor, or ordinary ideal membership is supplied by this pointwise argument.

The exterior elimination terminates after finitely many coefficients because the degree-bounded supports are finite. In fact the theorem removes all exterior coefficients at once. It never re-applies a Keller theorem to a truncated map.

For the prototype Ptop=x⁴y², Qtop=x⁶y³, the coefficient of x⁴y⁴ in Q is exterior and must vanish on Keller points. Its first possible supporting edge has normal (1,2); the old endpoint (6,3) has positive y coordinate and violates the x-axis-endpoint classification. This recovers the geometric role of the q44 exclusion, without claiming the prototype's sharper explicit power certificate.

The method has an exact stopping point. Once support is inside the rectangles, EVERY strictly positive weight exposes only the unchanged northeast corner. The polynomial S=xy satisfies [S,x^a y^b]=(b−a)x^a y^b whenever a≠b, independently of all strictly southwest coefficients. Thus positive-weight leading-eigenform constraints alone impose no further condition on those interior coefficients. Arbitrary interior perturbations can satisfy all these leading constraints while having nonconstant Jacobian. The full lower Jacobian equations, or a different weight/boundary argument, are indispensable for interior elimination. No peeling theorem for that remaining interior is asserted here.
