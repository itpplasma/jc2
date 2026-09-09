# Symplectic closed finite-class relation and smooth affine quotient control

Author derivation with independent Sol review passed on frozen SHA-256 `55c1c12394720995cc610f77302bf6ac3145e1792ec975103a122e0382ba99fc`. Not a plane Keller counterexample.

On U=A^2_{x,y}, define sigma on D(x) by

 sigma(x,y)=(-x,-y+1/x^2).

It is an involution and det Dsigma=1: the derivative matrix has rows (-1,0),(-2/x^3,-1). Its graph V is closed in U times U, given by x'=-x and x^2(y'+y)=1. It is smooth affine, isomorphic to G_m times A^1, and both projections are etale open immersions onto D(x). It is disjoint from the diagonal. R=Delta disjoint_union V is a closed etale equivalence relation on all U, with classes of size two on D(x) and size one on x=0. The full composition is retained (two nonidentity arrows compose to an identity). Both pulled-back standard area forms on V agree.

The difference is delta=(-2x,-2y+1/x^2), with projective direction

 rho=[-2x^3:1-2x^2y].

This extends without basepoints to Z=A^2_{x,y}. The first completion projection is q1=id; the second projective projection extends as

 p2=[-x^3:1-x^2y:x^2] : Z -> P^2.

At x=0 its image is [0:1:0]. Its finite affine locus is exactly D(x).

For a fixed direction [a:b] with a nonzero, the fiber in V is

 2a x^2y-2b x^3=a.

This is closed in U and automatically avoids x=0. The first projection is its closed immersion; applying sigma preserves the projective direction and carries it onto the same closed curve, so the second projection is also a closed immersion. Thus every such fiber is finite to BOTH source planes. For [0:1], the V fiber is empty. The completion fiber there is x=0 (set-theoretically); no finiteness into the second affine plane is asserted for boundary points.

## Actual smooth affine quotient

Define invariant polynomials

 A=x^2, B=x^3y-x/2, D=x^2y^2-y.

They satisfy B^2=A^2D+A/4. Let

 W=Spec C[A,B,D]/(B^2-A^2D-A/4).

This affine surface is smooth: simultaneous vanishing of partials in B,D forces A=B=0, where the A partial equals -1/4. The displayed map F:U->W is etale. On x nonzero, coordinates A,B on W have pulled-back Jacobian 2x^4 nonzero. On x=0, coordinates B,D on W have pulled-back Jacobian 1/2.

F is surjective with exactly the stated relation as its fiber relation. If A nonzero, choose either root x of A and put y=(B+x/2)/x^3; the two choices are related by sigma. If A=0, the equation forces B=0 and there is one point x=0,y=-D. Since F is etale, its fiber product is reduced; the closed diagonal and V exhaust its complex points and therefore give its full fiber relation.

W is NOT A^2. The reduced divisor L={A=B=0} has div(A)=2L. It is not principal: if L=div(f), then f^2/A would be a unit. Every unit of W is constant, since after inverting A the ring is C[A,A^{-1},B], whose units are cA^n, and extension as a unit across L forces n=0. Hence f^2=cA, impossible in Frac(W)=C(A,B), where A has odd A-adic valuation. Thus W has a nonprincipal divisor and is not factorial, unlike A^2.

Consequently smooth affine quotient realization, closed finite-class etale relation, preservation of standard area, and the specified finite difference-direction projections together still do not imply diagonalness. The TARGET-PLANE condition (or a demonstrated substitute excluding W) remains necessary for this proposed argument. No theorem says that target factoriality alone suffices.
