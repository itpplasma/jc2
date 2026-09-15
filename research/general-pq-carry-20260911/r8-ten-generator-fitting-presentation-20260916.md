# R8 ten-generator Fitting route: an actual finite relative presentation

Branch: worker/r8-resj-ten-generator-fitting-support-gpt-6-astra-pro-20260916.
Base: 4a98d94ac3fbdbed7f4b4995c687e3870386e9bc. No main/max write.

## Status and contract

**AUTHOR PROOF**, unreviewed: the explicit presentation theorem below, conditional on the stated high-section theorem as an input. **EXACT COMPUTATION**: the d=10, q6-axis certificate below, over Q(sqrt(30)); its conjugate covers the other embedding. No uniform finite-colength or B16 conclusion is asserted. The exact target remains b in radical(I_d); origin support is a stronger sufficient target.

Use the corrected miner variables: q(y)=y^d+sum q_i y^(d-i)+c, q'(0)=0, c=mu3, b=mu2. Neither c nor b is a Route-B jet coordinate. Let w^2=3d, lambda=(3+2w)/(12-16d), d>=10. Everything is componentwise at both roots, including rational split cases. Every coefficient-zero stratum is retained. The only divisions below are by explicitly nonzero elements of the coefficient field.

Inputs inspected: current main PLAN and contract; R7 finite-colength and prefix-model notes; Hilbert/Betti branch 126f6f7, especially r7-resj-high-section-structure-gpt-6-astra-pro-20260915.md; CI branch ea6bff4; maximal-rank branch 6f2fde3. The high-section result is an AUTHOR PROOF input, not silently promoted to reviewed status. Its ten basis states are

    e=(1,u,v,c,u^2,uv,v^2,uc,vc,u^2c), u=q_(d-3), v=q_(d-2).

Their weights are (0,d-3,d-2,d,2d-6,2d-5,2d-4,2d-3,2d-2,3d-6).
The base is B=K[q1,...,q_(d-4)]. No freeness of A over B is assumed.

## 1. Exact residual coefficients

Set Q(t)=1+sum_(i=1)^(d-2) q_i t^i+c t^d, k=6-8d, L_0=lambda. For 1<=r<=2d-1 set

    H_r=(k+2r)[t^r]L_<r^2-3[t^r](L_<r Q^2)
        +3c[t^(r-d)](L_<r Q)+(3/8)[t^r]Q^4
        -(3c/4)[t^(r-d)]Q^3,
    L_r=-H_r/delta_r,
    delta_r=(2k+4r)lambda-3             (r<2d-1),
    delta_(2d-1)=k lambda-3/2.

Set b=L_(2d-1), L_(2d)=-c^2/4, mu1=-c L_(2d-2)/3, mu0=b L_(2d-2)/3. The residual R_r is

    (k+2r)[t^r]L^2-3[t^r]LQ^2+3c[t^(r-d)]LQ
    -2b[t^(r-2d+1)]L+(3/8)[t^r]Q^4
    -(3c/4)[t^(r-d)]Q^3+(3b/2)[t^(r-2d+1)]Q^2
    -3mu1[t^(r-3d+2)]Q+6mu0*[r=4d-3].

Here I=(R_(2d),...,R_(4d-4)). This is the coefficient expansion of

    6(A-q^2/4+cq/4-by/6)^2-4yAA'
       -6(cq/4-by/6)^2+byq^2-3mu1 y^2q+6mu0 y^3,
    A=y^(2d)L(1/y).

The checker builds the descending recurrence and independently expands this original square in ascending y-powers, checking EVERY coefficient. No low coefficient is omitted when low=range(1,d-3).

The construction pivots are units: delta_r=3(r-4d+2w)/(3-2w) and delta_b=3(w-2d)/(3-2w). For d>=10, |w|=sqrt(3d)<d, so these numerators and denominators do not vanish in their stated ranges. The seven additional field units are the eta and rho coefficients in the high-section theorem; its shifted-sign certificate covers both roots for all d>=10.

## 2. Seven monic lifted rules, retaining all low terms

Take the ACTUAL rows with indices

    2d, 3d-9, 3d-8, 3d-7, 3d-6, 3d-5, 3d-4.

Successively reduce each by the preceding rules and divide by its coefficient of, respectively,

    c^2, u^3, u^2v, uv^2, v^3, uvc, v^2c.

Call the resulting polynomials g_0,...,g_6. This is a triangular invertible change of these seven actual rows, not a replacement by their specializations. Order high monomials first by weight (d-3,d-2,d), then by (v-exponent,u-exponent,c-exponent). Each g is monic for that order; every other high monomial is smaller. Its coefficients are polynomials in ALL low variables. In particular the v^3 rule retains theta*u^2c as well as every low correction. No low polynomial is inverted.

The asserted leading terms follow from the high-section theorem: any term containing a low variable has strictly smaller high weight; among terms without low variables the only tie to orient is v^3 versus u^2c. Deterministic division therefore terminates and leaves the ten states above. Write NF for this division. NF need not be confluent or multiplicative: no Groebner-basis or free-module claim is hidden here.

Define three actual 10 by 10 polynomial matrices over B, by columns,

    M_x[:,j]=coordinates_e NF(x e_j),   x=u,v,c.

They are free-module LIFTS of multiplication, not matrices in an assumed free basis of A. Their (i,j) entries have weight wt(x)+wt(e_j)-wt(e_i).

## 3. Explicit finite presentation theorem

Let S be the 10-row matrix whose columns are:
(1) every column of [M_u,M_v], [M_u,M_c], [M_v,M_c];
(2) coordinates_e NF(R_r), for every 2d<=r<=4d-4.
Zero columns can be deleted. Define P by adjoining ALL columns

    M_u^a M_v^b M_c^h S[:,j],    0<=a,b,h<10.

**Theorem (AUTHOR PROOF).** B^columns(P) --P--> B^10 --> A --> 0 is exact. There are at most 1000(2d+20) nonzero candidate columns before repetitions; the seven selected row reductions vanish. This is an actual relative presentation derived from the residuals, not an unspecified relation module. Fitt_0^B(A)=I_10(P).

Proof. Let F=B^10 and pi:F->A send the ten states to their lifts. Weighted induction using the section basis proves surjectivity. By construction pi M_x=x pi. Every seed column therefore lies in ker(pi).

Let N be the B-span of the displayed bounded ordered products. N is stable under all three matrices. For multiplication by M_u use its monic degree-ten characteristic polynomial on F to reduce the first exponent. For M_v commute it past the initial M_u factors: each error is a shorter M_u prefix times a commutator column with arbitrary B-coefficients, hence is already in N. Reduce M_v^10 by its characteristic polynomial. For M_c commute past the M_u and M_v blocks; errors have ordered prefixes with exponents less than ten and again lie in N. Reduce M_c^10. This uses Cayley-Hamilton on the actually free F, NOT on A and not on a presumed free ten-dimensional fiber. Thus N is the smallest invariant submodule containing the seeds and is contained in ker(pi).

On F/N the three operators commute. The vector e_0 is cyclic: every divisor of a standard high monomial is standard, so multiplying e_0 to a basis state encounters no reduction. Each of the seven leading monomials is in the border of the standard set. Its matrix evaluation on e_0 equals precisely its prescribed NF, so g_i annihilates e_0. Reduction of any residual by these rules differs from the residual by their polynomial multiples. Its NF is a seed, hence every residual annihilates e_0. We obtain inverse surjections A->F/N and F/N->A, both fixing the ten states. Thus N=ker(pi). The Fitting formula follows from the displayed finite presentation. QED.

This also supplies a concrete dual test: at a base point a, A(a)=0 exactly when P(a) has rank ten. The transpose equations are the actual finite spectral/dual constraints; dropping the commutator columns changes the problem.

## 4. First characteristic-zero axis certificate

**EXACT COMPUTATION**, fixed d=10 only. Set every low variable other than q6 to zero. Keep q6=s, and retain all three high variables. At s=1 the checker obtains rank ten over Q(sqrt(30)) from the following columns of P (basis indices start at zero):

    [U,V]e4, U[U,V]e4, ..., U^5[U,V]e4,
    [U,V]e5, V[U,V]e5, V^2[U,V]e5, V^3[U,V]e5.

Their weights are (29,36,43,50,57,64,30,38,46,54). Their determinant is nonzero in the exact quadratic field. Homogeneity makes the symbolic determinant a nonzero scalar times s^53, since (sum(column weights)-sum(basis weights))/6=53. Consequently s^53 belongs to Fitt_0 after this axis base change; this entire punctured axis is excluded. Nonzero field elements remain nonzero under conjugation, covering both roots at d=10. No assertion is made that 53 is the smallest exponent.

Reproducer: python3 check_r8_ten_generator_fitting.py --d 10 --axis 6 --out certificate.json. It writes the exact determinant, column labels and weights. This run returned rank ten, exponent 53, and passed the independent original-square oracle. It does NOT prove full support at d=10, let alone all d. Other low variables were set to zero for this computation only; they are retained in the presentation theorem.

## First remaining gap

The presentation theorem solves the exact-presentation obligation. It does NOT solve the assigned support problem. The remaining claim is that these SPECIFIED columns span every non-origin fiber. Subsequent checkpoints must test and attack that claim, not rename it as a theorem or infer it from one axis or one nonzero minor. No repository-wide gate or independent review has run.
