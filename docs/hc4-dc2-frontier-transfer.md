# Refreshed HC4/DC2 interfaces and the exact rank-seven doubling barrier

9 September 2026. Complete author arguments for the new interface calculations; independent review pending. No terminal JC2, HC4 or DC2 claim and no historical priority certification.

## 1. What actually changed upstream

The remote main references were read again during this continuation:

    jc2:  532d4988afe112df2d4aa1777cd2807d844daac4
    hc4:  c0d2aa9cc1efd31c073309bac04740149a351c70
    dc2:  429b98f71d3fbae7fccc7bc1795d8460319ec12e

The HC4 main commit adds `docs/hesse-rank-six-theorem.md`, blob `674b3c296f1f897312900f74114a0b28c0d205d5`. Its H6 theorem asserts polynomial inversion for every four-variable constant-Hessian-determinant potential whose varying Hessian coefficient span has dimension at most SIX. It has no degree, pivot or apolar-scheme assumption. The file states that general span seven through ten, including the doubled Keller pivot branch at seven, remain open. Its proof invokes the earlier H5 and finite/line-sector papers. Those dependent author proofs were not all independently re-audited in this continuation.

The fetched HC4 PLAN is older than that final theorem: it still records open rank-six subcases. Thus the latest mathematical file, not the stale dashboard, supplies the scoped claim. Neither the commit title nor H6 is an unrestricted HC4 theorem.

The DC2 head differs from `87fa7057989f915851574957a599e941041906b0` only by an added frontier prompt. No new terminal theorem appeared in that intervening commit. The existing exact Keller division-index bridge, generic-vacuum quotient, low-index coordinate result, NC and FE retain their stated scopes. This note does not manufacture a new DC2 implication out of that prompt.

The read operation is not a new independent review of either upstream project. No upstream file was changed in this continuation.

## 2. The exact Hessian coefficient span of an arbitrary doubled plane map

For ANY original plane Keller map F=(P,Q), let xi=(x,y), eta=(u,v), and

    Phi(xi,eta)=u*P(xi)+v*Q(xi).

Define finite-dimensional constant matrix spaces

    H_F=span_C{Hess P(xi), Hess Q(xi): xi in C^2},
    J_F=span_C{JF(xi)-JF(0): xi in C^2},
    h_F=dim H_F <=3,             j_F=dim J_F <=4.

The use of evaluations is equivalent to the span of polynomial coefficient matrices: a linear functional vanishing at every evaluation vanishes on every coefficient, and conversely.

**Theorem HB.** The varying Hessian coefficient space of Phi is the direct sum

    W_Phi = {[[S,0],[0,0]]: S in H_F}
             direct-sum {[[0,M^T],[M,0]]: M in J_F}.

Consequently

    dim W_Phi=h_F+j_F <=7.                              (HB1)

**Proof.** Direct differentiation gives

    Hess Phi=[[u Hess P+v Hess Q, JF^T],[JF,0]].

At the origin eta=0, so subtraction of Hess Phi(0) leaves precisely the displayed two kinds of blocks. Setting eta=0 produces every J_F block. Subtracting two values at the same xi and varying eta produces every H_F block. Their block supports have zero intersection. These operations prove both inclusions and the dimension equality. QED.

Constant invertible source and target affine changes preserve h_F and j_F. Source changes conjugate the symmetric blocks and act invertibly on the Jacobian blocks; target changes recombine the two Hessians and left-multiply the Jacobian. Changing the evaluation basepoint does not change the span of pairwise Jacobian differences. This does not assert invariance under arbitrary nonlinear source automorphisms.

When h_F+j_F<=6, the author H6 theorem applies to Phi. Its gradient inverse G supplies ALL FOUR plane inverse identities, not just injectivity: set

    g_i(r,s)=G_i(0,0,r,s), i=1,2.

Since grad Phi(x,y,0,0)=(0,0,P,Q), the identity G composed with grad Phi=id gives g_1(P,Q)=x and g_2(P,Q)=y. The last two coordinates of grad Phi composed with G=id at (0,0,r,s) give P(g_1,g_2)=r and Q(g_1,g_2)=s. This is a precise reuse of H6 and the existing doubling consumer, not a new proof of H6 or an unrestricted conclusion.

## 3. Full span seven really occurs even for a polynomial automorphism

Take the actual composition of three elementary shears

    U=x+y^2,
    V=y+U^3,
    P=U+V^2,      Q=V.                                  (HB2)

Its determinant is one and its two-sided inverse is

    U0=r-s^2,
    g2=s-U0^3,
    g1=U0-g2^2.                                         (HB3)

Both compositions follow in reverse/forward order from the three shear equations. The checker also verifies all four resulting polynomial identities.

For this map h_F=3 and j_F=4. Here are small exact coefficient certificates, not a numerical rank sample. For the rows (P_xx,P_xy,P_yy), the columns at monomials (1,y^3,y^4) form the matrix

    [[0, 12, 30],
     [0,  0, 30],
     [4, 40,  0]],                 determinant 1440.

For the rows (P_x-P_x(0),P_y-P_y(0),Q_x-Q_x(0),Q_y-Q_y(0)), the columns at (y,y^4,y^5,y^10) give

    [[0,0,6,6],
     [4,0,0,0],
     [0,3,0,0],
     [0,0,6,0]],                   determinant -432.

Both bounds are maximal in their respective matrix spaces. By HB1 the doubled potential therefore has dim W_Phi=7. Its gradient is nevertheless polynomially invertible, using the inverse of F and the polynomial matrix JF^(-T). Thus span seven is not itself a noninvertibility certificate; it is a genuine failure of H6's hypothesis on an original plane Keller input.

The checker additionally finds rank four in the degree-at-least-three coefficient matrix of the four gradient components of this same Phi. Thus the constant-direction quadratic-gradient-component criterion QG does not automatically cover this positive control either. No claim is made that nonlinear changes cannot find a useful presentation; such changes would need to be constructed and their inverse transport proved.

## 4. The apolar obstruction is an exact thickened line, not an unspecified scheme

If h_F=3,j_F=4, W_Phi is the entire seven-dimensional block space in HB. Let a,b,c,d now denote constant differential symbols for x,y,u,v, respectively, and remove the potential's terms of degree at most two as in HC4. Its quadratic annihilator is exactly

    I2=span{c^2,c*d,d^2},       (I2)=(c,d)^2.            (HB4)

Indeed the annihilator of the full upper symmetric block plus full mixed block consists precisely of the pure dual block. Equivalently these three derivatives kill Phi because it is affine-linear in u,v, while the seven independent coefficient directions exclude any other quadratic relation.

The projective apolar scheme is the first infinitesimal thickening of the line c=d=0; its generic transverse algebra has basis 1,c,d and length THREE. It is not a generically reduced line. The full rank-six H6 proof, by contrast, uses four graph quadrics and its corresponding binary quotient; its full normal branch proves generic and then everywhere reducedness of the line using those four rows. That fourth equation is absent in (HB4). The exact FIRST failed transfer premise is therefore explicit before any Frobenius argument can be invoked.

Nor does adding an arbitrary polynomial base gauge R(x,y) to Phi lower this maximal span. Varying eta still produces the full three-dimensional upper block, and projection to the mixed block still produces all four J_F directions. The ambient block space has dimension seven, so the new span is still exactly seven. This is an all-degree gauge obstruction, not a claim about arbitrary dual-dependent modifications.

## 5. What the DC2 cross-reference supplies and does not supply

For the actual Keller lift in A_2, the already proved full CCR and ordered-frame expansion give both oriented division indices equal to mu. The actual generic vacuum quotient is Delta_t^(mu-1). A noncharacteristic Fourier slice has zero kernel but nonzero cokernel when mu>1. None of these integer or module identifications forces mu=1, and the refreshed DC2 head adds no theorem removing that gap.

The nonlinear extraction paper in this wave is more specific than an attempted use of these bridges. It proves that for every theta in C[c], every source-fiber component of b-a*theta(c)=d for the ORIGINAL three-variable control is not A^2. This closes an unbounded-degree family in the PURE-POSITION nonlinear lane explicitly left outside DC2's NC theorem. NC requires positive differential order; the new theorem uses a polynomial target coordinate, of order zero. FE already covers constant theta but only affine combinations, so it does not supply the nonconstant-theta conclusion by itself.

An Euler-characteristic obstruction to being A^2 is not the stronger assertion that its coordinate ring cannot embed in any polynomial Weyl algebra. This wave does not import that stronger FE conclusion under a nonlinear input.

All logical directions are preserved. An actual JC2 solution would imply automorphy of these Keller lifts and settle the corresponding nonlinear null-pivot HC4 class. It would not prove arbitrary DC2 or the unrestricted no-pivot HC4 branch. Conversely a claimed arbitrary DC2 or H6 producer cannot be assumed as an unavailable terminal premise.

## 6. Actual endpoint and verification boundary

The current new plane-geometric result is C3: e=3 boundary components have f<=2, with the specified f=2 rigidity and cost. It does not eliminate the full span-seven block (HB4), all e=3,f=1 components, or higher ramification. The negative theorem NS eliminates its printed nonlinear family, not every possible original plane construction.

The fixed-object methods in HC4 suggest that a useful next bridge must control the actual square-thickened line (HB4), or an actual global normalization algebra, without inventing a fourth annihilator or assuming reducedness. A nonlinear coordinate/Legendre operation would need its explicit two-sided polynomial transport; a finite apolar algebra alone does not terminate an inverse.

Exact computations in `research/check_cubic_shear_bridge.py` verify the two printed minors, the actual Hessian span, the QG coefficient rank, and all four positive inverse compositions. These finite checks are not a universal inverse proof. Upstream H6 and the banked geometric theorems remain author proofs pending independent review. This continuation created no independent reviewer, formalization project, external publication, or new remote commit.
