# R8-5: nonrational contact deformations and an exact all-order pole law

**Hypotheses/status.** Work over an algebraically closed field k of characteristic zero. The general formal-lifting lemma uses the full normalized contact hypotheses of the contact-normalization note. The explicit deformation theorems use EVERY m>=3, n=m+1, W>=1 and lambda!=0, with a=mW-1, b=m, D=E=1 and contact source exponent p=W+1. They are **AUTHOR PROOF, unreviewed**. These are actual finite local source pairs and controls for a proposed completion mechanism, not H6-marked descended Keller pairs. No zero stratum of the general H9 problem is excluded by setting lambda!=0 in this explicitly named family; lambda=0 is retained as its rational special fibre.

## Packet

TERMINAL CLAIM: universal marked H9 contact-completion exclusion.
ESTABLISHED: N1--N3 of r8-h9-contact-normalization-gpt-6-astra-pro-20260916.md give the exact finite contact normalization and inverse degree. Initial forms do not imply a whole rational factorization, and algebraic factorization alone is automatic.
FIRST GAP: whether exact source preservation and the other endpoint force the formal contact inverse to rationalize, possibly after a target automorphism.
FALSIFIER: a rational factorization of the explicit nonzero deformations; a missing branch singularity; a vanished leading pole in the all-order recursion.
FORBIDDEN: formal lifting = rational lifting; finite support of the pair = finite support of its inverse; constant polar endpoint = full polynomial-image marks.
CHECK: check_r8_h9_contact_deformation_gpt_6_astra_pro.py; predictions precede execution. No Groebner bases.

Continuation of 0b34ea7297776f9d8c22f9631e1d506d53323a59 on worker/r8-h9-general-corner-gpt-6-astra-pro-20260916. Main remains 4a7add61. Only new worker note/checker files and a new controller handoff are written.

## 1. Formal lifting always exists on the contact cylinder

**Lemma M1.** Let R=k[z,T,T^-1]. For ANY F_eta,G_eta in R[[eta]] with constant terms H,K, there is a UNIQUE pair

    U_eta=z+O(eta),       V_eta=T+O(eta),
    H(U_eta,V_eta)=F_eta, K(U_eta,V_eta)=G_eta.             (1)

Every coefficient lies in R. If the two deformed functions are algebraic over k(z,T,eta), so is the generated inverse field. If they satisfy the same full source C*T^p, then

    J_zT(U_eta,V_eta)=(T/V_eta)^p.                        (2)

**Proof.** Suppose coefficients below eta^k have been constructed. At order k the correction is the inverse of the original Jacobian matrix of H,K applied to the two residual coefficients. Its determinant C*T^p is a UNIT of R, so the correction exists uniquely in R. Induction proves (1) at every order, not just a finite jet. The constant term T of V_eta is a unit, so all inverse powers in (2) are meaningful. The chain rule proves (2). Algebraicity follows by the finite contact function-field extension of N1, after extending the coefficient field to include F_eta,G_eta. The two target functions are algebraically independent: any polynomial relation would specialize after removing its lowest eta power to a relation between H,K. QED.

This lemma does not assert convergence, rationality, or descent. It explains precisely why a formal-inverse argument alone does not close the missing producer.

## 2. A finite deformation whose normalization branch is not the contact cusp

Put r=z*T^W and c=(m+1)/m. The homogeneous contact is

    H_m=r^m+T,             K_m=r^(m+1)+c*r*T,
    J_zT(H_m,K_m)=-c*T^(W+1).                            (3)

Consider the WHOLE finite polynomial deformation

    F_lambda=r^m+T+lambda*r,
    G_lambda=r^(m+1)+c*r*T+(c/2)*lambda*r^2.              (4)

**Theorem M2.** For every lambda!=0 and m>=3, (4) has exactly the source and weighted initial forms (3), but there do NOT exist rational U,V in k(z,T) and ANY polynomial target automorphism Phi such that

    Phi_1(F_lambda,G_lambda)=H_m(U,V),
    Phi_2(F_lambda,G_lambda)=K_m(U,V).                    (5)

Thus even rational mixed coordinate changes and polynomial target reparametrization cannot remove these lower deformation rows.

**Proof, source and filtration.** In coordinates (r,T), direct differentiation gives J(F_lambda,G_lambda)=-c*T. The map r=z*T^W has determinant T^W, proving the complete source in (3). At weights (-a,b)=(-(mW-1),m), r has weight one. The added rows have weights 1 and 2, strictly less than m and m+1. Every source equation is retained; this is not a truncated source jet.

**Proof, finite normalization and its degree.** In k[r,T], put X=F_lambda,Y=G_lambda and eliminate T=X-r^m-lambda*r. The resulting MONIC equation is

    r^(m+1)+((m+1)/2)*lambda*r^2-(m+1)*X*r+m*Y=0.        (6)

The full ring is k[X,r], with Y the degree-(m+1) polynomial in r specified by (6). It is free of rank m+1 over k[X,Y], with basis 1,r,...,r^m: spanning follows by monic division, and independence follows from degrees in r over k(X). Being a polynomial ring, it is normal. Thus k[r,T] is exactly the finite normalization, of degree m+1, in k(z,T)=k(r,T).

Its only critical divisor is T=0. Its irreducible branch curve has polynomial parametrization

    x(r)=r^m+lambda*r,
    y(r)=r^(m+1)+(c/2)*lambda*r^2.                       (7)

This parametrization is birational: the degree [k(r):k(x(r),y(r))] divides both m and m+1, hence is one. It is finite because r is integral over k[x(r)]. Therefore it is the normalization parametrization of the branch curve, not a multiple covering of a smooth curve.

**Proof, at least m-1 distinct singular points.** Write A(r)=r^m+lambda*r. Then y'=c*r*A'. The polynomial A'=m*r^(m-1)+lambda has m-1 distinct nonzero roots. At each such root s,

    x(s)=lambda*(m-1)*s/m,
    y(s)=lambda*(m-1)*s^2/(2m),                         (8)
    det(gamma''(s),gamma'''(s))=2c*(A''(s))^2!=0.

The x-images in (8) are distinct. The last identity gives a branch of orders (2,3) after removing its tangent: hence each image is singular. This suffices; no claim is needed that no second branch passes through such an image. Thus there are at least m-1>=2 distinct singular points. The homogeneous contact branch Y^m-X^(m+1)=0 has exactly one singular point, as its two partial derivatives show. No polynomial plane automorphism can identify these curves.

**Proof, rational factorization would identify the branch curves.** Equation (5) would give an injective endomorphism sigma of the rational function field k(z,T), taking the contact target subfield to k(F_lambda,G_lambda). Both contact and deformed field extensions have degree m+1. The field-degree tower therefore forces sigma to be surjective. It identifies their integral closures over the target rings; finite normalization and its branch locus are intrinsic under this isomorphism. The induced target isomorphism is Phi. This contradicts the different numbers of singular points just proved. QED.

The hypothesis m>=3 is essential to this singular-point argument. At m=2 it gives only one singular image, and the proof makes no exclusion there.

## 3. The algebraic inverse has full degree, not just degree greater than one

**Corollary M3.** For lambda!=0, every algebraic solution of H_m(U,V)=F_lambda, K_m(U,V)=G_lambda generates an extension of k(z,T) of degree EXACTLY m+1.

**Proof.** On the connected cylinder Spec k[r,T,T^-1], the deformed source map (4) is etale. It meets the target origin: choose any nonzero s with

    s^(m-1)=-(m+1)*lambda/2,
    T=(m-1)*lambda*s/2!=0.                              (9)

Direct substitution gives F_lambda=G_lambda=0. The normal contact cover of N1 is finite locally free of rank m+1 and has one point over the origin. Its base change to this cylinder is normal because it is etale over the normal contact surface. Any of its disjoint normal components has positive locally constant rank and meets every source fibre. Since the fibre at (9) has only one point, there is only one component. Its generic field therefore has degree m+1. This is the same connected-fibre proof as N3, with the source plane replaced by a connected etale cylinder; no properness of the cylinder map is assumed. QED.

At lambda=0 the near-identity inverse is rational. Corollary M3 demonstrates why rationality of that special fibre does not imply rationality at nonzero lambda.

## 4. Every formal inverse coefficient has a forced leading pole

Use eta as the deformation parameter in (4), and let R_eta,V_eta be the near-identity inverse in normalized coordinates (r,T):

    H_m(R_eta,V_eta)=F_eta, K_m(R_eta,V_eta)=G_eta,
    R_eta=r+sum_(k>=1) a_k(r,T)*eta^k.

Here H_m(r,T)=r^m+T and K_m(r,T)=r^(m+1)+c*r*T. This differs from (1)'s angular coordinate only by R_eta=U_eta*V_eta^W.

**Theorem M4 (Catalan pole law).** For EVERY k>=1,

    ord_(T=0)(a_k)=-(2k-1),
    [T^(-(2k-1))]a_k =
       (-1)^k*Cat_(k-1)*m^(k-1)*r^((m+1)k-m+1)/2^(2k-1),             (10)

where Cat_j=(1/(j+1))*binom(2j,j). In particular the inverse has infinitely many nonzero deformation coefficients with unbounded radial pole orders, even though (4) has only one lower row per component and satisfies the complete source identically.

**Proof.** Eliminate V_eta=F_eta-R_eta^m from the two defining equations:

    R_eta^(m+1)-(m+1)*F_eta*R_eta+m*G_eta=0.

Set S=R_eta-r. Direct expansion gives

    T*S=sum_(j=2)^(m+1) binom(m+1,j)/(m+1)*r^(m+1-j)*S^j
          -eta*r*S-eta*r^2/2.                          (11)

Thus a_1=-r^2/(2T). Inductively suppose a_i has pole cap 2i-1 for i<k. In the eta^k coefficient of S^j, the pole cap is 2k-j; division by T raises it to 2k-j+1. Consequently only j=2 can attain 2k-1; j>=3 and the eta*r*S term give at most 2k-2. If d_k denotes the coefficient of T^(-(2k-1)), then

    d_1=-r^2/2,
    d_k=(m/2)*r^(m-1)*sum_(i=1)^(k-1)d_i*d_(k-i).

The Catalan convolution solves this recurrence as (10), and its coefficient is nonzero in characteristic zero. This proves both the cap and its attainment for every k. QED.

The order in (10) is a divisorial valuation with residue field k(r), not a pointwise assertion at r=0. The displayed leading coefficient vanishes at r=0; that zero stratum is retained.

Infinite coefficients alone would not prove nonrationality: rational functions can also have such expansions. Nonrationality comes separately from M2/M3. Conversely a finite inverse-jet check cannot rule out the series: M1 supplies all orders.

## 5. Exact constant-polar controls and the missing global marks

For any integer q>W substitute z=u+T^-q in (4). This is an invertible rational angular shear with determinant one. The resulting SAME finite Laurent pair has polynomial u-coefficients, the source -c*T^(W+1), the original contact initial forms, and actual bottom rows

    ord_T F=-m(q-W),       coefficient 1,
    ord_T G=-(m+1)(q-W),   coefficient 1.                (12)

The inverse degree and nonrationality statements survive the rational shear. Nevertheless this is NOT a descended H6 pair: at the ORIGINAL toric origin u=0,

    F(0,T)=T^(-m(q-W))+T+lambda*T^(-(q-W)).              (13)

Its coefficient of T is one. Any polynomial P evaluated through x=u*T^rho,y=T^-h, or through the translated x=1+u*T^rho,y=T^-h, has only nonpositive T powers at u=0. Hence (13) violates polynomial descent for every such chart. This is an explicit failed mark, not a claim that H9 itself is false.

At W=1 the source exponent is two, literally matching the d=4 atlas rho=4,h=1. The required full d=4 leading polynomial M and its other marks are not supplied. For H5, the contact's p is the later transported one; original p_atlas=0 remains separate. No B16 leading root or mu_3 sector is removed.

## Controls, execution and first gap

The checker passed 175 exact audits in 0.895 seconds, including full sources and initial forms, both derivatives of computed branch discriminants at the critical images, constant bottom coefficients, and the definition-derived inverse through eta^6 and eta^5 for two m-values. The universal assertions use the written proofs, not those finite samples. All mathematical predictions held. A checker-only assertion initially required the denominator of a polynomial with rational coefficients to be literally 1; it rejected the harmless coefficient 1/2. It was repaired to allow nonzero constant denominators and the full suite rerun. No mathematical formula or conjecture was changed.

The earlier completion, finite-row, (32,48), extreme-row, automorphism, Jacobian-zero and Abhyankar fixtures remain in the separately rerun 1977-check suite. They are never assigned a factorization they do not possess. The new family is a further hostile control: full local source, finite support and a constant polar endpoint are insufficient to force rational contact coordinates, even modulo target automorphisms.

FIRST GAP: full H6 polynomial-image and simultaneous-face marks must obstruct these kinds of genuinely algebraic deformation, or give a different global argument. The rationality producer is now refuted at the weaker local-plus-constant-polar scope, but not at the full marked scope; the latter remains unproved. Subcritical and slope<=1 sectors remain. Independent controller review and the repository integration gate are pending. Universal H9 and unrestricted JC2 are not proved.
