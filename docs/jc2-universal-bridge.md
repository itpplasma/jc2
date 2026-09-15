# JC2 universal applicability bridge and opposite-endpoint repair

15 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF; independent review pending.**
Worker branch: `worker/r7-jc2-bridge-opposite-endpoint-gpt-6-astra-pro-20260915`.
Latest reconciled reviewed main: `6f83fbcdf6e200f4f8f430b8b18b3d9c4d972e1a`.
Machine-readable companion: `docs/jc2-universal-bridge.yaml`.

## 0. Result and exact boundary

There are two different applicability questions.

**General H9/H10 interface.** Every B-attaining standard counterexample has one actual global Laurent pair with the H6 source marks, common-power starting face, exact monomial Jacobian and actual endpoint data. The general H9 and H10 notes explicitly retain all opposite-endpoint strata; they do not assert that every corner has H5's prescribed second face. The raw interface is H6 plus the reviewed all-strata U1 theorem.

**New repaired two-projection interface.** This work proves a stronger constructive replacement for the formerly conditional corner-only endpoint prescription. One fixed source translation, `x -> x+1`, leaves the starting face unchanged and forces BOTH Laurent polynomials to have a nonzero constant polar coefficient. The original marks survive as an invertible binomial system. Exact deck-character selection then gives a universal two-projection formula, with a closed number of endpoint coefficients, on the SAME global pair. No corner-by-corner opposite-face classification is needed.

**Not proved:** that every actual corner, in the original coordinates, has H5's fixed polygon and its prescribed face K_c; that H9's simple-root germ/exit graph exists for every corner; or that H9/H10 residual systems are universally empty. A homogeneous necessary-data control is not a sourced Keller counterexample. The literal assertion that the unchanged specialized H5 consumers apply to every corner remains unestablished; the replacement below does not silently make that assertion.

The contract labels `PROVED HERE` for new mathematical arguments are author assertions at the user's requested classification level. They are NOT a repository promotion: the proof graph's reviewed statuses have not been changed.

## 1. Quantifiers and the checked GGV front end

Let a hypothetical polynomial Keller counterexample exist. Then the nonempty set of its possible positive integer degree gcds has a minimum B. Choose a pair attaining B. This is a new witness selection, not a coordinate operation on an arbitrary nonminimal pair. Neither degree-sum minimality nor preservation of an arbitrary previously selected corner is claimed.

Primary source: Guccione--Guccione--Valqui, *On the shape of possible counterexamples to the Jacobian Conjecture*, arXiv:1401.1784v3, 30 May 2016, `https://arxiv.org/html/1401.1784v3`.

The load-bearing imported statements are:

- Proposition 4.7: a B-minimal pair has a degree-preserving (m,n)-pair representative, with coprime m,n>1, rectangular support and strict upper successors. The proof at (4.14)--(4.16) rules out nonlinear inverse coordinate degrees and supplies the affine premise used by H6's tracked preparation.
- Proposition 5.20: standardization of polynomial inputs can be performed by the recorded translation `y -> y+lambda`, preserving the relevant degrees, top endpoint and strict successors. This is explicit in the proof, not an arbitrary transport of an existential face.
- Corollary 5.21: if B is finite, a standard B-minimal polynomial pair with these properties exists. It is a **Corollary**, not a proposition.
- Proposition 6.1 and Definition 6.2: the actual starting triple, positive starting weight, negative second normal component, proportional commuting leading forms and integral endpoint data. Its proof supplies r0>s0>=0 for the left endpoint of the common face.
- Theorem 2.6: the homogeneous auxiliary eigenpolynomial used in the face equation. Its output for R^m is rescaled by m to obtain [Eaux,R]=R.

The stronger numerical filters 6.4--6.7, 7.6, 7.8--7.13 are not needed to prove the new translation/projection bridge. They may remain as additional H6 necessary marks. No unproved list in Remark 7.14, no B=16-only equality, and no generic corner table is used here as universal coverage.

H6 section 1 records how to retain a witness for every preparatory operation: align the two leading linear factors by an invertible linear map, make the indicated source translations, track nonzero target scalings, and then freeze the actual corner. Source affine determinant Delta and target scaling constants A,B multiply the original kappa by A*B*Delta, which stays nonzero.

After preparation write the common top vertex as T=(U,V), U<V, U+V=B, with component vertices mT,nT. Put

    d=gcd(U,V), alpha=U/d, beta=V/d, p=d*m, q=d*n.

Then gcd(alpha,beta)=gcd(m,n)=1, while gcd(p,q)=d. The top Magnus integer beta*gcd(p,q) equals V, and beta*p=mV, beta*q=nV. None of these numbers is identified with the cover degree or the starting-face power index. In general the actual starting corner A0 is NOT T.

## 2. Common face, every root, and the original exact chart

Let the actual primitive normal be (rho,-h), rho>h>=1, gcd(rho,h)=1. Write its common face as

    R=x^r0 y^s0 product_i(x^h y^rho-lambda_i)^e_i,
    W=rho*r0-h*s0>0, M(u)=u^r0 product_i(u^h-lambda_i)^e_i.

The lambda_i are distinct and nonzero and e_i>0; repeated roots are represented by the multiplicities e_i. Internal zero coefficients are not excluded. Nonzero face scalars a_m,a_n are retained.

For completeness, the common-power deduction uses both leading forms and the actual coprime degree ratio. If A,B are their leading forms, then J(A,B)=0 and their weighted Euler degrees are mW,nW. Over C(x,y), contraction with the Euler derivation gives dB=(nB/(mA))dA. Hence d(B^m/A^n)=0, so B^m/A^n is constant. Unique factorization and gcd(m,n)=1 give A=a_m R^m, B=a_n R^n. This does NOT force R to be primitive.

The original H6 chart and spectral transition are

    x=z*w^(rho-1), y=w^-h;       z=u*t, w=t,
    x=u*t^rho, y=t^-h.

Their Jacobians are respectively -h*w^(rho-h-2) and -h*t^(rho-h-1). Thus the source exponent in the spectral chart is e=rho-h-1, not an arbitrary fixed exponent borrowed from another corner. In the first chart it is e-1.

For a source component P_r, r=m,n, each monomial x^i y^j becomes u^i t^(rho*i-h*j). Exact source membership is

    0<=i<=rU, rho*i-h*rV<=ell<=rho*i,
    ell congruent rho*i modulo h,
    j=(rho*i-ell)/h in Z_{>=0},

together with every original support/face mark. These conditions reconstruct the source uniquely. Deck invariance alone is not source polynomiality.

All actual faces transport simultaneously under this injective exponent map. If A is its exponent matrix and nu a source supporting covector, the corresponding Laurent covector is A^(-T)nu; equality of weighted leading forms follows term by term. Both faces are therefore coefficients of the same global polynomial, not independently chosen local data. Their actual values need not equal a preselected H5 pair of face formulas.

## 3. New theorem: a universally prescribed polar endpoint

Abbreviate the new proof notes, relative to `research/general-pq-carry-20260911/`, as:

CP = `r7-jc2-bridge-constant-polar-endpoint-20260915.md`.
TP = `r7-jc2-bridge-two-projections-20260915.md`.

The strict upper successor of the prepared pair has a supporting inequality j-s*i<=r(V-sU), s>1. On j=rV this forces i=rU. Thus

    [y^(rV)]P_r=tau_r*x^(rU), tau_r!=0.

Now define, for BOTH components at once,

    F_r(u,t)=P_r(1+u*t^rho,t^-h), F=F_m, G=F_n.        (B1)

CP proves

    deg_t F_r=rW, [t^(rW)]F_r=a_r*M^r,
    ord_t F_r=-h*rV, [t^(-h*rV)]F_r=tau_r,
    J(F,G)=-h*kappa*t^(rho-h-1).                       (B2)

The proof is short and uniform. In P_r(x+1,y), lowering the x exponent strictly lowers the positive-rho starting weight, so the first face is unchanged. Every translated monomial satisfies rho*i-h*j>=-h*rV, with equality only at i=0,j=rV. Its coefficient is the original highest-y coefficient evaluated at x=1, namely tau_r!=0. Thus no generic choice of translation is needed.

The entire second source face, not just the bottom scalar, is prescribed:

    [y^(rV)]P_r(x+1,y)=tau_r*(x+1)^(rU).

In (B1) its coefficients are [u^k t^(rho*k-h*rV)]F_r=tau_r*binom(rU,k) for 0<=k<=rU. These equations and the full starting face are imposed on the same coefficient array.

The translation does NOT preserve the old strict strip as a support inequality. Instead, if b_(k,ell)=[u^k t^ell]F_r, every original coefficient is

    [x^i y^j]P_r=sum_{k=i}^{rU} (-1)^(k-i)*binom(k,i)
                          *b_(k,rho*k-h*j).             (B3)

All old zero, face and support constraints are imposed through (B3). It is an invertible triangular binomial transform, with diagonal one. Thus no source mark or zero stratum is lost.

Equivalently the relation to the OLD spectral chart is u_old=u+t^-rho, t_old=t. Root projections must be recomputed: this transformation does not commute with the positive/negative cutoff. For example u_old, which is an old nonnegative row, becomes u+t^-rho; projecting afterwards removes a term that projecting before substitution retains. Only the diagonal deck action used next commutes with the cutoff, and that fact is proved directly.

## 4. Root indices, both projections, and all residual rows

Put

    gamma=gcd(W,r0,e_1,...,e_l),
    chi=gcd(r0,s0,e_1,...,e_l)=gcd(gamma,s0),
    S=mW, a=h*mV, b=h*nV.

The raw high rational-coefficient root index is D_+=m*gamma. The raw low index is D_-=a, because its angular leading coefficient tau_m is constant. Neither index is inferred from gcd(m,n)=1.

The deck group is (u,t)->(zeta^-rho*u,zeta*t), zeta^h=1. TP proves that the raw high root of index k has character zeta^(-k*h*s0/gamma), while the raw low root of index k has character zeta^-k. Their distinct leading degrees prove independence, so invariance forces exactly the high indices divisible by gamma/chi and the low indices divisible by h. Other source marks are still retained; this is not an invariance-equals-descent inference.

Consequently the actual G has the unique form

    G=sum_{j=0}^{n*chi} C_j [F^(j/(m*chi))]_(t>=0,infinity)
     +sum_{j=1}^{n*V}   D_j [F^(j/(m*V))]_(t<0,zero).   (B4)

Both series are powers of the SAME global F. The leading scalar branch at each end is chosen separately; top and bottom coefficients fix C_(n*chi) and D_(n*V). All remaining lower fractional modes are retained. There are n*chi+n*V-1 unfixed complex endpoint coefficients BEFORE the remaining source constraints; this is not the dimension of the solution locus.

The projected high and low parts kill all homogeneous rows outside

    -a-1 <= degree_t(J(F,G)+h*kappa*t^e) <= S-2.        (B5)

The source e=rho-h-1 lies inside this interval because W>=rho and a>0. There is no rank-minor or negative-valuation case omitted in the new interface.

Every row in (B5) remains an equation. Equivalently, for every integer j=-a,...,S-1 impose

    I_j=[t^-1](G*F_t*F^(-j/S)),
    I_j'=h*kappa*[t^-1](t^e*F^(-j/S)).                 (B6)

The pairing with the residual rows is triangular with nonzero diagonal A_+^(-j/S); hence (B6) is equivalent to the whole residual equation, not a finite necessary prefix. TP sections 2--6 prove the forward implication and full inverse reconstruction.

## 5. Same-global-polynomial endpoint-jet theorem

This also makes explicit the finite-u/infinity compatibility used by H10. For any polynomial row f(u) of degree at most N, write

    f(u)=sum_{r=0}^N a_r*(u-xi)^r.

Its other endpoint is necessarily

    eps^N*f(1/eps)=sum_{r=0}^N a_r*eps^(N-r)*(1-xi*eps)^r. (B7)

The linear map from its N+1 finite Taylor coefficients to its N+1 reversed infinity coefficients has determinant (-1)^(N*(N+1)/2), for EVERY xi, including xi=0. Indeed, column r begins in degree N-r with coefficient 1; reversing the columns leaves a triangular matrix with diagonal one. Thus it never loses rank on a zero-coefficient stratum.

Conversely (B7) reconstructs one unique polynomial row. Source lattice gaps, binomial inverse marks, specified roots and face coefficients are additional equations on that same vector. Applying the result to every coefficient of F and G gives simultaneous compatibility of all endpoint descriptions, including descriptions obtained by the recorded monomial rescalings. Independently assigned formal germs are not a permissible input to (B4)--(B6).

An insufficient finite jet is not enough: f=1+(u-1)+(u-1)^5 and f+(u-1)^3 have the same first three Taylor coefficients at 1 but different infinity data. The checker includes this hostile control and the full determinant theorem's formula.

## 6. Hostile corner test: exact falsification scope

Take

    T=A0=(4,12), A0'=(1,0), (rho,h)=(4,1),
    R0=x*(x*y^4-1)^3,
    K1=R0+y^4, K2=R0+x*y^8.

They have the same starting face, rectangle and strict strip. The auxiliary is explicitly

    Eaux=x*y*(-4X^2+9X-5)/5, X=x*y^4,
    [Eaux,R0]=R0.

Its endpoint is (3,9)=(3/4)A0; the standard d=4 starting-face data and auxiliary equation are thus witnessed, not merely numerically suggested.

In the OLD chart x=u*t^4,y=t^-1, K1 and K2 have lowest terms t^-4 and u*t^-4. For F=K_i^m, the raw low index is respectively 4m and m. R0^m itself has no negative t support. Therefore the starting face, these source marks and the auxiliary equation alone do NOT prescribe the opposite valuation/divisor or a single low root index.

But J(K_i^m,K_i^n)=0. These are **homogeneous GGV-necessary-envelope controls, not GGV Keller pairs and not counterexamples to a statement whose hypotheses include kappa!=0**. In particular they do not refute the still-unproved fixed-H5 implication for actual Keller pairs.

After the fixed translation x -> x+1, BOTH controls have bottom coefficient 1 at t^-12m. They positively test the repaired endpoint theorem, while their zero Jacobian remains visible to (B5)--(B6). The genuine polynomial automorphism controls in the checker instead test the nonzero source chain rule; they are not passed off as m,n>1 standard corners.

## 7. Exact consumer boundary

The following general inputs are now attached to one source pair: standard-pair witness; actual corner and (alpha,beta,p,q); common-power top with every multiplicity; exact source multiplier; polynomial angular coefficients; full marked image and inverse reconstruction; all raw and deck-allowed root modes; both negative and nonnegative blocks; actual opposite data in the old chart or the explicit constant polar data in the repaired chart; all shared endpoint equations.

This suffices to invoke the **general** H9 source-face and cone theorems and the **general** H10 moment, automatic top-primitive and local-alternative statements at their stated guards. Their complete local alternatives must still be retained; a positive-pole, simple-root or particular common-power branch is not declared universal.

It does NOT supply H5's literal polygon, its p=4m to 6m rescaling, the face K_c, or a universal H9 Theorem-5 germ/exit graph. Those hypotheses belong to specialized consumers. Their universal applicability cannot be inferred from the proof here. A support-dependent specialized estimate must be applied in its proven original coordinates or re-proved with the exact inverse-translated marks (B3).

The precise replacement global route is:

    any counterexample => B-attaining standard witness => actual H6 corner
      => (B1)--(B3) => (B4) with every mark and endpoint coefficient
      => the complete residual system (B5)/(B6).

The equivalence at each arrow after witness selection is proved. Universal emptiness of this family would imply JC2; this work does not assert that emptiness. The first unproved step in the OLD stronger bridge is unchanged specialized-H5 coverage, not existence of the new constant polar endpoint.

## 8. Evidence and integration

`research/general-pq-carry-20260911/check_r7_jc2_universal_bridge.py` passed **3669 exact checks** in 28.011 seconds in the author's environment. Predictions precede the first run in the checker header. Oracles compare direct differentiation/substitution with independent exponent enumeration, unit-power recurrence with a finite binomial formula, and direct endpoint evaluation with coefficient transfer. All arithmetic is exact. A synthetic h=2,gamma=2,chi=1 fixture explicitly tests a nontrivial removed character.

This is a mathematical author proof with regression/oracle evidence, not independent review or kernel formalization. A full repository gate was not run: no complete connector-fetched checkout was assembled. No main/max file was written or promoted. The controller must independently review, attach any approved graph node and frozen entry, and run the repository gate before integration.

Relevant reviewed sources, all under `research/general-pq-carry-20260911/`:

- `h6-uniform-coverage-astra-20260914.md`, sections 1--3 and 6; review `controller-uniform/reviews/h6-astra.md`.
- `u1-universal-laurent-r4-gpt-6-astra-pro-20260914.md`, sections 1--5; review `controller-uniform/reviews/u1-astra-opusreview.md`.
- `r3-h9-universal-pole-lemma-gpt-6-astra-pro-20260914.md`, general scope and section 1; the simple-root/exit statements are used only at their recorded scope.
- `r3-h10-universal-endgame-gpt-6-astra-pro-20260914.md`, sections 0--3; its separate polynomial submachine is not substituted for the Laurent interface.
- `r6-h10-two-endpoints-gpt-6-astra-pro-20260915.md`, fixed H5 hypotheses and transfer theorem. PLAN's R6-4 entry continues to label the every-corner extension unsupported.

Checkpoint history: `5afa2a3` froze the scope; `3b193cc` proved the constant-polar lemma; `aaf0e1e` proved the two-projection/deck theorem; `09cc97f` merged reviewed main 6f83fbc into this worker only; `48bc8f5` pushed the checker. No author result has been represented as independently reviewed.
