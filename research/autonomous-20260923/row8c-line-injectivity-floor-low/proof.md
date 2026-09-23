# NQ source-line adapter: every noninvertible realization has h_N >= 19

Status: AUTHOR-PROOF; fresh independent review pending. Owner: row8c_line_injectivity_floor_astra_low. This is an actual-source adapter, not a new injectivity theorem. No authority files changed.

## Exact implication and consumer

Let X=A^2_(f,u) be the ORIGINAL plane in the reviewed NQ contract, and let F=(P,Q) have J_(f,u)(P,Q)=kappa in C*. Assume the NQ monomial valuation

    v_N(S)=min{4i-19j : [f^i u^j]S != 0}.

If p_N=-v_N(P)<38, then F is a polynomial automorphism. Consequently every noninvertible realization of the NQ/TD (N) leaf, where TD gives p_N=2h_N, has h_N>=19. This excludes every integer h_N<19, including the previously open 8 through 18, at exactly that original-plane contract. It does not produce the NQ contract for an arbitrary row-8c source. It uses no E2 valuation, degree bound, GGHV hypothesis, target key polynomial, or assumption on the radical of the N-leading form.

Original carrier: C[f,u]=O(X), not the finite-normalization ring. Consumer: FA17 row 8c (b1), replacing its h_N>=8 residual floor by 19 after review. Information beyond the graded C x C* control: a complete coordinate line in the original polynomial plane and the joint Keller identity on that line. First meaningful checkpoint: verify the restriction degree bound and the constant-restriction case without invoking quasi-finiteness alone; both are proved below.

## Proof

Put p(u)=P(0,u), q(u)=Q(0,u). If deg p=d>=2, the monomial u^d occurs in P. Monomiality gives v_N(P)<=-19d<=-38, contrary to p_N<38. Hence p has degree at most one, with the zero polynomial included in the constant case.

If p(u)=au+b with a!=0, equality F(0,u1)=F(0,u2) implies au1+b=au2+b and hence u1=u2. Thus F is injective on the entire line L0={f=0}.

If p is constant, P_u(0,u)=0. Restricting the Jacobian equation yields

    P_f(0,u) q'(u)=kappa.

Both factors belong to C[u], whose only units are nonzero constants. Thus q'(u) is a nonzero constant, and q is affine of degree one. Again F is injective on all of L0.

Apply Gwozdziewicz, Injectivity on one line, Theorem 1.1, to the polynomial plane map H:(f,u)->(P,Q). Its hypotheses are precisely algebraically closed characteristic zero, nonzero constant Jacobian, and injectivity on an actual source line. All hold over C. It follows that H is a polynomial automorphism. Since (f,u) are polynomial coordinates on the original X, this also makes the original map F a polynomial automorphism, with both compositions of its inverse equal to the identity (the four polynomial identities).

At TD scope p_N=2h_N. For integer h_N<19 we have p_N<=36<38, proving the claimed exclusion. The NQ/TD leaf is a nonproper/noninvertible source configuration; an automorphism cannot realize its missing prime. Equivalently, the conclusion already contradicts the counterexample assumption, without further normalizer arguments. QED.

## Primary source and exact adapter

Read depth: all two pages, statement and proof, of the version-pinned primary source https://arxiv.org/pdf/alg-geom/9305008v1 (19 May 1993); cached PDF and text in sources/, SHA256 in freeze.json. Theorem 1.1 is on PDF page 1; its proof and Lemma 2.3 are on page 2. The existing local registry identifier is GWOZDZIEWICZ93-INJECTIVE-LINE. This audit checks that primary version; it does not claim to have read a separate typeset journal scan.

The source proof uses Abhyankar-Moh to straighten the image of the injected line, then Newton polygons. There is a harmless printed composition typo on page 2: after gamma(x)=H1(x,0), the displayed G=H1 composed with H must read G=H1^{-1} composed with H, as the following Jacobian and final H=H1 composed with G already require. No theorem hypothesis changes. In the present adapter no Abhyankar-Moh straightening is needed to produce an embedding: in the degree-one p case the image is explicitly a polynomial graph; in the constant p case it is already a line.

Source coordinate issue: L0 need not be straight in a previously named (x,y) coordinate system. Apply the theorem to F composed with the polynomial inverse of the coordinate map (x,y)->(f,u). This is a plane polynomial map with nonzero constant Jacobian and literal straight line f=0. Automorphism of that composition is equivalent to automorphism of F.

Finite normalizer issue: no theorem is applied to Y=Spec(integral closure of C[P,Q] in C(f,u)). Its possible singularities are irrelevant. X is the original plane throughout. Completeness issue: L0 contains every u in C; neither a punctured line nor a local branch suffices. Target automorphisms are not needed. If P,Q were obtained by a prior polynomial target automorphism, invertibility transfers back; no degree estimate is transferred to earlier output coordinates.

## Reviewed dependency slice and scope

- NQ: research/coord-20260922/bb3-r8c-keller-leading-forms/proof.md, Theorem NQ(i) and section 4(Q2); review-opus/review.md sections 2,3,5 independently reconstruct polynomial coordinates, the full line and monomiality. Its review explicitly does not use or verify E1/E2 monomial rays.
- TD: research/coord-20260922/bl1-r8c-b1-valuative-adjacency/proof.md, (iii), with review-opus/review.md IPWS for (i)-(iii) at NQ scope. Only p_N=2h_N is consumed; (iv) is not.
- FA17: research/final-assembly-20260921/17-coverage-refresh-20260923-loop2.md identifies the same b1 scope and separates it from E2 chart scope.

The NQ geometric entrance remains a reviewed contract, not a universal row-8c producer. The proof removes the former K7 restriction h_N=7, simultaneously excludes the finite band 8..18, and subsumes the constant-or-affine-restriction subcase at every h. It does not exclude h_N=19, where degree two is allowed.

## Cheapest falsifiers and dimensional boundary

Graded control P=u^2, Q=u^3+lambda f/u on C x C*: the full line u in C is missing and Q is not in C[f,u]. The product-of-polynomials argument is unavailable. Morrow P=g^2,Q=g^3 has zero Jacobian, so the constant restriction does not force q' a unit. The fold (z^3+wz,w) has nonconstant Jacobian and fails the same hypothesis.

Positive calibration F=(u,f) gives p_N=19<38 and is an automorphism, as asserted: the lemma concludes invertibility, not impossibility of any Keller map with small p_N. The strict bound cannot be pushed through this degree argument: P=u^2+f has p_N=38 and restriction u^2; with Q=u it is still an automorphism, but P alone is not injective on L0.

The three-dimensional degree-three control in docs/control-normalization.md actually is injective on the complete line x=y=0: its restriction is (z,0,0). It is nevertheless noninvertible. Thus dimension two enters decisively in Gwozdziewicz's theorem; no dimension-free inference is made. This explicit control is stronger than merely observing that the 3D twig is absent.

No finite computation is load-bearing; the proof is exact in C[u]. No synthetic tests or finite enumeration are offered as universal evidence.
