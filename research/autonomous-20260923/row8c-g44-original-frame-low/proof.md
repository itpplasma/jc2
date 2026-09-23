# G44: original lower and upper edge adapter

23 September 2026. AUTHOR-PROOF; fresh independent Luna review required.
Owner: row8c_g44_original_frame_astra_low. No authoritative edits.

## Claim and carrier

Let a noninvertible plane Keller pair already satisfy the exact original
common TD/T chart, with u-degrees (22,33), ordinary degrees (88,132),
and E1 coefficient bounds 2,3. In the polynomial standard frame
(U,V)=(u,f+lambda) supplied by the reviewed d22 standardization, its faces
are, for nonzero scalars and nonzero alpha,beta,

    ell_(4,-1)(P) = c U^6 V^2(U V^4-alpha)^16,
    ell_(4,-1)(Q) = c' U^9 V^3(U V^4-alpha)^24,
    ell_(-2,1)(P) = e [V(V^2 U-beta)]^22,
    ell_(-2,1)(Q) = e' [V(V^2 U-beta)]^33.

In particular the normalized lower endpoint is (3,1), and the upper
endpoint is (0,11). This is a positive necessary-edge theorem, not a G44
exclusion or a chart-admission theorem. No full polygon is asserted:
additional edges below the lower endpoint remain undetermined. The intended
consumer is an original polynomial G44 exclusion; no published consumer
with these precise hypotheses has been verified here.

## Source inputs

The frozen manifest pins the reviewed common-chart first-cell theorem,
d22 standardization, D18 G3 and G1' proofs/reviews, and primary PDFs.
GGHV arXiv:1708.07936v1 Theorem 2.20 (printed pp12–14), Definition2.2,
and section6 (p28) are used directly. GGV arXiv:1401.1784v3 Theorem2.6
(p8), regular-corner conventions (pp22–23), and Corollary7.4 (pp41–42)
are read directly. The source enumeration is imported, not rerun.
The forbidden-slope-one and injective-line theorems are imported with the
same scope as the reviewed D18 packets. Neither global minimality nor
H5-std is used.

## 1. Original lower edge

The matching complete chain is A0=(11,33), A1=(19/4,8).
Equality of the transition values gives direction (4,-1), since
A0-A1=(25/4,25). Clause(7) cannot apply: mA1=(19/2,16)
is not integral in the original polynomial ring. Clause(8) gives
l1=4. Thus clause(13), with t=0, says this is the original pair's
last type-II.b regular corner; its start A0' is the last lower corner.
In particular it has positive (1,-1) value. The valid-edge lattice gives

    A0'=(11-k,33-4k), k integral, 0<=k<=8,
    -22+3k>0.

Hence k=8 and A0'=(3,1). This identifies an ORIGINAL endpoint; A1 is
not substituted for that endpoint. Its P face has endpoints (6,2),(22,66),
so is U^6 V^2 p(UV^4), deg p=16 and p(0) nonzero. Clause(8) gives
multiplicity m_lambda=2*8=16 at a nonzero root in z=U^(1/4)V.
Here the face polynomial is z^2 p(z^4), and z->z^4 is unramified at
that root. Thus p=c(t-alpha)^16, alpha nonzero. The paired Q face follows
by zero leading bracket and the coprime ratio 2:3, or the same transition.
Its normalized endpoints coincide and its expression is the stated cube
of U^3V(t-alpha)^8.

## 2. Cheapest auxiliary falsifier: consistent, but informative

Put t=UV^4 and R=U^6V^2(t-alpha)^16. Every polynomial homogeneous
auxiliary of weight (4,-1) equal to 3 has the form F=UV h(t).
The equation [F,R]=R is exactly

    -4h + 48t h/(t-alpha) -22t h' = 1.                 (1)

A polynomial solution must vanish at alpha. Its degree, if positive,
is 2 by leading coefficients; a constant solution is impossible. Direct
coefficient comparison gives the unique solution

    h(t)=-(t-alpha)(11t-13alpha)/(52alpha^2).

Uniqueness also follows because the difference solves the homogeneous
first-order equation, with formal solution proportional to
 t^(-2/11)(t-alpha)^(24/11), which is not a polynomial.
Thus the polynomial auxiliary test does NOT exclude this face.
Its endpoint at the high-V end is (3,9); its other endpoint is (1,1).
For Q the bracket equation has coefficients 3/2 times those in (1),
so its unique auxiliary is (2/3)F, with the same endpoints.
These calculations concern the full polynomial auxiliary supplied by
Theorem2.6(1); they do not merely select an arbitrary Laurent solution.

## 3. Actual E1 supplies the slope-one barrier

Before translation, write L=f^3u+f^(-2)beta(f), deg beta<=4,
and P=sum b_j L^j, maxexp b_j<=2; Q=sum c_j L^j,
maxexp c_j<=3. Ordinary degrees force maxexp b22=maxexp c33=0
with nonzero constant terms b,c. In weight w(f)=1,w(u)=-1,
P's top form is

    f^44 S^21(bS+a), S=fu+beta4, a=[f^2]b21.

The forbidden slope-one theorem forces this degree22 polynomial in fu
to be monomial. Hence beta4=a=0 and in_w(P)=b f^66u^22.
For Q, a nonzero [f^3]c32 would give top form proportional to
f^67(fu)^32; its bracket with b f^44(fu)^22 has nonzero coefficient
44*32-67*22=-66, contrary to the Keller identity. This coefficient
vanishes, and Q's weight66 form is f^66(fu)^32(cfu+d), d=[f^2]c32.
The same forbidden-slope theorem forces d=0. Thus
in_w(Q)=c f^99u^33. This is the reviewed D18 G3 argument with its
coefficients recalculated; no full polygon is inferred.
Translation f->f+lambda preserves these unique w-maximizers.

## 4. Propagation starts at the lower edge, not a vertical edge

Swap polynomial coordinates to (X,Y)=(V,U). The lower direction is now
eta=(-1,4), with positive sum 3, and P's value there is 22. Its start
(the endpoint maximizing X-Y) is (66,22), and Q's is (99,33).
Thus their common normalized start is (33,11), with 11<33. The ordinary
and Y-degree ratios are 2:3, as required by Corollary7.4.
The auxiliary from section2 changes sign under swapping; its start is
(9,3)=(3/11)(33,11). Therefore p=3,q=11, coprime, and the corollary
propagates a power of exponent qm=22. For Q it propagates exponent33.
All starting hypotheses are now verified at eta, which IS a genuine
edge. No nontrivial vertical face or vertical auxiliary is assumed.

The required interval has positive valuation. From eta to (0,1),
positive combinations of these normals have positive support value at
(66,22). From (0,1) toward the first upper edge, the positive-X axis
monomial supplies positivity whenever the first normal coordinate is
positive. Such an axis monomial exists: if P(X,0) were constant, the
Keller identity on Y=0 would force Q(X,0) affine with nonzero slope,
making the map injective on a full line and hence invertible by the
imported injective-line theorem. The same applies to Q.

By section3 and Y<=22, the vertex (66,22) uniquely maximizes every normal
strictly between (0,1) and (1,-1), including (1,-1). The first edge theta
after this vertex therefore has rho>0 and sigma/rho<-1, and exists
before (0,-1) by the axis monomial. The preceding positivity check places
it in Corollary7.4's interval (Proposition7.3's lower endpoint is no greater
than theta). Hence ell_theta(P)=H^22. Because its power is polynomial,
H has no negative X-exponent and is polynomial. Its high-Y endpoint is
(3,1); homogeneity gives

    H=a X^3Y+b X^k, ab nonzero, k>=0 integral.

Its direction gives k=3+sigma/rho<2, and positive valuation forces k>0.
Thus k=1 and theta=(1,-2), proving the upper P face in the claim.
The identical Q argument gives power33 at the same direction. The
leading bracket vanishes (the weights22,33 exceed the derivative loss),
so the two binomial roots agree. Swapping back proves the claim.

## Scope and remaining consumer

The new ingredient beyond D18 is starting Corollary7.4 at the lower
edge using its uniquely forced polynomial auxiliary. Merely copying
D18's vertical-face argument would have an unproved entrance. The
auxiliary equation itself survives exactly, and its survival supplies
the rational endpoint factor needed for propagation.

The claim does not determine the axis-intercept/lower-edge part of the
polygon: the lower endpoint (6,2) is off both axes. Consequently neither
GGHV22 Proposition4.1's (9,27) polygon nor its Corollary5.7 can be applied
by renaming parameters. A valid G44 polynomial exclusion consumer remains
OPEN. This is a theorem-sized necessary-edge adapter, with exact source
and review scope, not a claimed route-kill or exclusion.
The reasoning is plane-specific (Newton edges, polynomial Poisson bracket,
and injectivity on a source line); it has no dimension-free application
to the three-dimensional hostile normalization control.
