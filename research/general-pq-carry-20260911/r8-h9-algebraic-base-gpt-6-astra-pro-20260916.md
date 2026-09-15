# R8-5: exclusion over every algebraic one-variable base

**Hypotheses/status.** Let k be algebraically closed of characteristic zero. Let H(z,T),K(z,T) satisfy the complete contact hypotheses of `r8-h9-valuative-contact-gpt-6-astra-pro-20260916.md`: weights (-a,b), a,b>0 coprime, positive weights mD,nD, coprime 1<m<n, highest monomials h0*z^(mE)*T^(mW), k0*z^(nE)*T^(nW), h0*k0!=0, integers D,E,W>0, D=bW-aE, and J(H,K)=C*T^p with C!=0 and p>=0. Let P,Q in k[x,y] have J(P,Q)=kappa!=0. All new results are **AUTHOR PROOF, unreviewed**. The theorem excludes whole algebraic contact factorizations whose radial coordinate is algebraic over a polynomial source coordinate. It is not a claim that contact initial forms give such a factorization.

## Packet and inputs

TERMINAL CLAIM: universal marked H9 contact-completion exclusion.
ESTABLISHED: V1--V3 of the valuative note and C1 of the cyclic note; their proofs use the full contact source, not H5 or a generic coefficient. The new R7 review retains subcritical and slope<=1 gaps. The translated bridge supplies data, not AS(c;E_-).
FIRST GAP: an algebraic contact coordinate may vary genuinely in both source variables, rather than be algebraic over a single polynomial coordinate.
FALSIFIER: a whole factorization with such a radial coordinate and polynomial Keller P,Q; a nonzero constant row lost during depression; confusing rational coefficient descent with polynomiality.
FORBIDDEN: initial form = whole pair; algebraic = rational; covers of positive genus = cyclic covers; two endpoint germs = one global section.
CHECK: `check_r8_h9_algebraic_base_gpt_6_astra_pro.py`; exact predictions precede execution, no Groebner basis.

Continuation of 9103e34432542d316718730dd3ca18cc95cfd402; main/max read at 4a7add6104d021c2f2f3b0e903f66d15096b56c9. All current worker branches were listed. Both R8-H10 handoffs to R8-5 were read on its live branch: their fixed-functional obstruction and minor-cover results are respected, not rederived. No main/max or shared dashboard writes.

## 1. The polynomial-product obstruction

**Theorem A1.** There are no U,V algebraic over k(x,y) such that

    P=H(U,V), Q=K(U,V),             V algebraic over k(y).      (1)

In particular no whole contact factorization exists in L(x) for ANY finite extension L/k(y). The extension may be non-Galois, ramified at arbitrarily many points, or the function field of a curve of arbitrary genus. There is no cyclic-cover or rational-curve hypothesis.

### Step 1: an algebraic radial coordinate forces affine angular dependence

The derivations partial_x,partial_y extend uniquely to a finite algebraic field containing U,V, by characteristic zero; differentiating a minimal polynomial explicitly gives the extensions. If V is algebraic over k(y), then V_x=0. The full source gives

    C*V^p*U_x*V_y=kappa,
    alpha:=U_x=kappa/(C*V^p*V_y)!=0.                        (2)

V_y is nonzero: otherwise the bracket would vanish. Also alpha is algebraic over k(y). Put B=U-alpha*x. Then B_x=0 and B is algebraic over L0(x), for some finite L0/k(y) containing V,alpha. Write its monic minimal polynomial over L0(x). Differentiating that equation in x produces a polynomial in B of smaller degree. Minimality forces every coefficient derivative to vanish, so those coefficients belong to L0. Thus B is algebraic over L0 and

    U=alpha*x+B,             alpha,B,V in L               (3)

for some finite extension L/k(y). This argument does not assume rationality in x.

For the last assertion of the theorem, start instead with arbitrary U,V in L(x). Apply V3 with A=L[x] and derivations partial_x,partial_y (the latter differentiates L and fixes x). Its proof works verbatim: derivatives of coefficients are still in L, and the two derivatives preserve A and each localization used in its divisor calculation. The unit-source identity forces V to be a unit of L[x], hence V in L*. This reduces to (1).

### Step 2: two actual coefficients recover a descended rational shear

Apply C1's admissible depression. For b>=2 no change is made. For b=1 replace z_old by z-eta*T^-a; H,K remain polynomials with the SAME contact source and physical top vertices. This changes B but not alpha or V. Denote the depressed contacts again H,K and put N=mE>=2.

Let A(y)=[x^N]P and A1(y)=[x^(N-1)]P. Since the z^(N-1) coefficient of H is zero, expansion of the actual P gives

    A=h0*alpha^(mE)*V^(mW)!=0,
    A1=N*(B/alpha)*A.

Both A,A1 belong to k[y]. Therefore

    chi(y)=B/alpha=A1/(N*A) in k(y).                       (4)

The stratum A1=0 is retained. Only the nonzero highest coefficient A is divided out; chi is NOT asserted polynomial. Translate the source variable rationally by x=X-chi(y). The constant-X coefficients of the SAME P,Q then equal H(0,V),K(0,V) and belong to k(y).

By V1, one of these is gamma*V^j with gamma!=0, j>=1 and

    Z=(p+1)E-W > jE.                                    (5)

The component supplying it need not be H. Consequently

    w=V^j in k(y),             w'!=0.                    (6)

### Step 3: w is polynomial, not merely a descended rational function

At every finite place over y=c of the one-variable field L, extend its valuation to L(x) by the Gauss rule, with x of value zero. Since the ORIGINAL P,Q are polynomials in x,y, their values are nonnegative. Lemma V2, which holds over every residue extension and retains both component-zero cases, gives v(V)>=0. Hence w in k(y) has no finite pole and

    w in k[y],             deg w>=1.                    (7)

Existence of extensions of each y=c discrete valuation and their positive ramification indices is the standard finite-separable DVR construction: Stacks Project, tag 0EXQ, Remark 15.113.6. This use does not assume unramifiedness; the ramification index may be arbitrary.

### Step 4: a product of nonzero polynomials would have to be a unit

Differentiate (6), substitute into (2), and then use the actual highest coefficient from Step 2:

    alpha=(kappa*j/C)*V^(j-p-1)/w',
    A^j*(w')^(j*mE)*w^(m*(Z-jE))
             = h0^j*(kappa*j/C)^(j*mE) in k*.            (8)

Every factor on the left is a nonzero polynomial in y. Its w exponent is a POSITIVE integer by (5), while deg w>=1 by (7). Thus the left side has positive degree and cannot be a unit. This contradiction proves A1. QED.

No root was chosen in this proof, and no finite-parameter extrapolation is used. The minimal-polynomial argument, DVR step and positive-degree contradiction cover every finite extension and every allowed contact parameter.

## 2. Coordinate-invariant consequence and calibrations

**Corollary A2.** In any algebraic whole contact factorization of a polynomial Keller pair, V is transcendental over k(f) for EVERY polynomial coordinate f of k[x,y]. In particular it is not algebraic over any nonconstant affine-linear source coordinate.

Choose its polynomial companion g, rewrite the pair in (g,f), and apply A1. A polynomial coordinate change has nonzero constant Jacobian because its inverse is polynomial. Both polynomial inverse compositions are used to transport the source ring. No statement about arbitrary non-coordinate polynomials f is made.

This strictly extends the previous cyclic-cover result C2: L may now be any algebraic curve field over y. Both the d=4 chart (rho,h,p_atlas)=(4,1,2) and the H5 chart (2,1,0) remain literal coordinate instances. Any later contact uses its OWN p; p_contact is not identified with p_atlas. The source translation in the reviewed bridge is harmless. No new H5 family exclusion follows without the whole-factorization premise.

## 3. A fully descended rational control, with the obstruction visible

For any nonconstant w in k[y], define

    R=-2*x/(3*w*w'),
    P=R^2+w,          Q=R^3+(3/2)*w*R.                   (9)

Direct differentiation gives J(P,Q)=1. These are RATIONAL, not polynomial, functions. They arise from the depressed unit-normal contacts

    H=T^2*((z*T^a)^2+1),
    K=T^3*((z*T^a)^3+(3/2)*z*T^a),
    J(H,K)=-3*T^(a+4),

using V^2=w and U=-2*x/(3*w'*V^(a+3)). Thus even a curve of positive genus, such as V^2=y^3-y+1, can yield rational descended values of BOTH components. Coefficient-field descent alone is insufficient. In (9),

    A=[x^2]P=4/(9*w^2*(w')^2),
    A^2*(w')^4*w^4=16/81,

and A has finite poles. This tests precisely where the polynomial-product contradiction needs polynomiality.

## First gap and controls

The remaining completion problem has genuinely two-variable algebraic radial coordinates or lacks a whole contact representation until an algebraic extension is taken. A1 does not assert their absence. In particular, it must not be used to replace an initial form by a whole homogeneous map.

The checker computes all contact brackets, Euler identities and implicit curve derivatives from definitions, both angular-order orientations, b=1 depression, zero subleading coefficients, and polynomial-versus-rational failures. The earlier 1977-check suites retain the completion, finite-row, (32,48), extreme-row, automorphism, composition and Abhyankar controls. Those fixtures are not assigned an unproved factorization. No B16 root or mu_3 stratum is specialized away.

Execution: 10833 new exact audits PASS in 31.613 seconds, SymPy, no Groebner basis. All frozen predictions held. Author checks are not independent review. The repository-wide integration gate and controller referee remain pending.
