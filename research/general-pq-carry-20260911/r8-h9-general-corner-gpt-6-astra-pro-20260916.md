# R8-5: sharp marked-chart windows and a restricted contact cut

**Hypotheses and status.** Work over an algebraically closed field of characteristic zero. Let rho>h>=1 be coprime integers, p=rho-h-1, and x=u*t^rho, y=t^(-h). Polynomial descent always means membership in k[u*t^rho,t^(-h)], not merely Laurent polynomiality. The endpoint theorem below concerns arbitrary polynomial residuals R(x,y); its application to a marked pair retains that pair's existing M, W, faces and nonzero source separately. All new results are **AUTHOR PROOF, unreviewed**. They do not prove universal H9 collapse or exclude all small-index contacts.

Base: main 5d318ba7f4a2e9122596464bc1573449ae78a9a3. Delivery branch: worker/r8-h9-general-corner-gpt-6-astra-pro-20260916. The filename date follows the requested round-8 convention.

## 0. Frozen packet and dependencies

TERMINAL CLAIM: exclude every actual marked completion of the contacts left by R7, for every H6 chart and both endpoints.
ESTABLISHED HERE: a sharp, deck-equivariant transport of the two-endpoint source-window argument, including polynomial descent and all Laurent rows.
FIRST GAP: simultaneous marked polynomial completion of a surviving contact is not ruled out by source-window constancy.
FALSIFIER: a nonconstant descended residual satisfying all claimed window inequalities; the equality examples in Section 3 are such falsifiers when the strict inequality is omitted.
FORBIDDEN INFERENCES: constant Jacobian is not impossibility; a local contact is not a descended pair; constant polar data are not all opposite-endpoint equations; finite tests are not an all-index proof.
CHECK: direct differentiation, exact row dimensions, boundary controls, and restricted-contact controls in the accompanying checker. No Groebner basis.

Upstream inputs, not reproved here:
- r3-h9-universal-pole-lemma-gpt-6-astra-pro-20260914.md, with its three reviews: the simple-root source obstruction and H5 alternatives.
- r7-h9-contact-indices-gpt-6-astra-pro-20260915.md: the two contact coordinate-order patterns (AUTHOR PROOF).
- r7-h9-binomial-lift-gpt-6-astra-pro-20260915.md and the R7 nonprimitive/contact notes: termination is not global contact exclusion.
- r6-h10-two-endpoints-gpt-6-astra-pro-20260915.md and controller-uniform/reviews/r6-h10-two-endpoints-astra-opus.md: literal H5 two-endpoint scope.
No unreviewed JC2 bridge is used as a theorem. No claim about CI_d, MR_d, either leading root, or either mu_3 stratum is made.

## 1. The exact descended row space

Write Rhat=R(u*t^rho,t^(-h))=sum_j r_j(u)*t^j, with FINITELY many integer j, positive, zero or negative. For each integer j define

    a_j = min {a>=0 : rho*a >= j and rho*a = j (mod h)}.

**Lemma 1 (AUTHOR PROOF).** The allowable j-th rows of descended polynomials are exactly

    r_j(u) = u^a_j * A_j(u^h),  A_j in k[v].                 (1)

Proof. x^a*y^b maps to u^a*t^(rho*a-h*b). At fixed j, b=(rho*a-j)/h is a nonnegative integer precisely for a=a_j+h*q, q>=0. The exponent map is injective. Thus there is no cancellation concealing a forbidden source monomial. This proves necessity and sufficiency. In particular, for positive j,

    a_j >= j/rho.                                          (2)

Fix nonzero alpha_1,...,alpha_s with pairwise different lambda_i=alpha_i^h. Fix positive rational slopes sigma_i=b_i/a_i and sigma_inf=b_inf/a_inf, represented by positive integers. Empty finite-root sets are permitted. Impose the following WHOLE residual windows:

    Rhat(alpha_i+delta^a_i, delta^(-b_i)*z)
        has no negative delta powers;                      (F_i)
    Rhat(epsilon^(-a_inf),epsilon^b_inf*z)
        has no negative epsilon powers.                    (I)

Here z remains a formal Laurent variable; coefficients of different z powers are not identified.

For j>=0 put

    v_ij=ceil(sigma_i*j), D_j=floor(sigma_inf*j),
    N_j=floor((D_j-a_j)/h)-sum_i v_ij.

**Lemma 2 (AUTHOR PROOF).** Negative rows vanish. For j>=0 the exact row space satisfying (F_i),(I) is

    u^a_j * product_i (u^h-lambda_i)^v_ij * B_j(u^h),
    deg B_j <= N_j,                                        (3)

with dimension max(0,N_j+1). A negative degree cap means the zero space, not a missing stratum.

Proof. At a fixed j, (F_i) says a_i*ord_alpha_i(r_j)-b_i*j>=0. Equation (1) gives equal root multiplicities at all h conjugates of alpha_i; since alpha_i!=0 these roots are simple roots of u^h-lambda_i. Hence their full orbit factors divide r_j. Distinct orbit factors and u are coprime, so their degrees add. Window (I) says deg r_j<=D_j and kills all negative j. Division by the displayed monic factors gives exactly (3). For j=0, a_0=v_i0=D_0=0, so only a constant remains. QED.

This proof retains every zero coefficient and all deck-congruence classes. It never divides by an unknown row coefficient or evaluates z at a particular value.

## 2. Transport of the Jacobian windows from definitions

For an arbitrary polynomial pair P,Q let R=J_xy(P,Q), F=P(u*t^rho,t^(-h)), G=Q(u*t^rho,t^(-h)). Direct differentiation gives

    J_ut(F,G)=-h*t^p*Rhat.                                 (4)

For any integers A,B define the normalized finite expressions

    f=delta^A*F(alpha+delta^a,delta^(-b)*z),
    g=delta^B*G(alpha+delta^a,delta^(-b)*z),
    Omega=delta*(f_delta*g_z-f_z*g_delta)-A*f*g_z+B*f_z*g.

Then, without any leading-form assumption,

    Omega=-h*a*delta^(A+B+a-b*(p+1))*z^p
                *Rhat(alpha+delta^a,delta^(-b)*z).          (5)

At infinity, with f=epsilon^A*F(epsilon^(-a),epsilon^b*z) and similarly g,

    Omega=+h*a*epsilon^(A+B+b*(p+1)-a)*z^p
                *Rhat(epsilon^(-a),epsilon^b*z).            (6)

**Lemma 3 (AUTHOR PROOF).** Vanishing of ALL Omega coefficients below the displayed threshold in (5) or (6) is equivalent to the corresponding residual window in Section 1. This statement remains valid when a threshold is negative.

Proof. The determinant of (u,t) with respect to (delta,z) is a*delta^(a-1-b); its infinity analogue is -a*epsilon^(-a-1+b). Multiplication by the normalizing powers contributes precisely the two Euler correction terms in Omega. Combine with (4). The nonzero scalar and the Laurent monomial z^p are invertible, so the asserted equivalence follows. QED.

## 3. Sharp endpoint criterion, including the origin contribution

Define

    Sigma = 1/rho + h*sum_i sigma_i.

**Theorem 4 (AUTHOR PROOF).** All descended polynomial residuals satisfying the full windows (F_i),(I) are constant if and only if

    sigma_inf < Sigma.                                    (7)

Consequently, when (7) holds, these normalized Jacobian windows together with the scalar coefficient Rhat_(j=0)=kappa force J_xy(P,Q)=kappa. They do NOT assert that a marked pair with this constant Jacobian is impossible.

Proof of sufficiency. Lemma 2 kills negative j. For j>0 any nonzero row has degree at least a_j+h*sum_i ceil(sigma_i*j), hence at least Sigma*j by (2). Its infinity cap is at most sigma_inf*j, strictly smaller. This is impossible. Only j=0 remains, and its row is constant.

Proof of necessity. Choose a positive integer L divisible by rho and by the denominators of all sigma_i. If sigma_inf>=Sigma, the explicit polynomial

    R_L(x,y)=x^(L/rho)*product_i(x^h*y^rho-lambda_i)^(sigma_i*L)  (8)

descends to the single positive row

    r_L(u)*t^L=u^(L/rho)*product_i(u^h-lambda_i)^(sigma_i*L)*t^L.

Its degree is Sigma*L; each finite-root multiplicity is sigma_i*L. It therefore satisfies every window and is nonconstant. This proves sharpness, including equality. Also 1+R_L has the prescribed constant residual coefficient 1. It can actually be realized as a polynomial Jacobian by P=x, Q=integral_0^y (1+R_L(x,s)) ds. This is a control for a window-only implication, not a marked Keller counterexample. QED.

For a fixed finite support interval it suffices, more sharply, that N_j<0 for each positive allowed j. Equation (3) decides this EXACTLY; (7) is the universal unbounded-support criterion.

### Literal chart calibrations

H5: rho=2,h=1,p=0, finite alpha=1, slope 3, infinity slope 2. Taking A=3m,B=3n in (5) gives 3(m+n)-2; taking A=6m,B=6n in (6) gives 6(m+n)+1. These are the reviewed H10 thresholds. Criterion (7) reads 2<1/2+3. It recovers the source-window theorem, NOT the H5 exclusion or an extra family exclusion.

The d=4 chart: rho=4,h=1,p=2. Equation (1) reads a_j=max(0,ceil(j/4)). The finite threshold is A+B+a-3b; the infinity threshold is A+B+3b-a. Criterion (7) reads sigma_inf<1/4+sum_i sigma_i. Thus this chart is a literal specialization, not a substitution of H5's slopes into d=4. A d=4 application still has to supply the actual marked slopes and windows. For h>1 the orbit multiplicity h and the congruence in (1) are essential.

## 4. Current boundary

No exclusion follows merely because an actual pair satisfies (5)-(7): it already has a constant Jacobian. What remains is incompatibility of its contact initial forms with the SAME descended lower coefficients, both full marked faces and the nonzero scalar source. The window theorem transports the H10 mechanism off H5 exactly, but does not prove that nonlinear compatibility system empty.
