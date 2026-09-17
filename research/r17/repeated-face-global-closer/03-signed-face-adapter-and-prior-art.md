# Shared first signed face: native adapter and prior-art boundary

17 September 2026. **PROVED-HERE** for the elementary adapter below; independent review pending. The common-power principle is classical, not claimed as new. Terminal verdict: **OPEN**.

## 1. Why this audit is needed

The phrase 'the first face has no simple nonzero root' can sound like an additional difficult elimination beyond the native Jacobian equations. At the current RNS scope, the simultaneous LEADING native equation already gives the stronger statement that the two first faces are powers of one polynomial. This does not invalidate R/12's graph argument. It identifies a redundancy when BOTH polynomial components, their monomial short edges, and their actual first faces are retained.

Literature was checked before investing in this observation as a potential discovery. Jeffrey Lang, *Newton polygons of Jacobian pairs*, Journal of Pure and Applied Algebra 72 (1991), 39–51, DOI `10.1016/0022-4049(91)90128-O`, explicitly treats similar Newton polygons and opposite-sign weights. The publisher's primary abstract was read; its full proof was not obtained in this worker. No particular numbered Lang lemma is imported. The proof below provides the literal native adapter needed here, and is not a claim to have discovered Newton-polygon similarity or a new terminal invariant.

## 2. Exact statement

Let P,Q in C[x,y] have J(P,Q)=kappa!=0. Normalize beta to one by replacing Q with Q/beta and kappa accordingly. Suppose

    deg_x P=ru, deg_y P=rv,
    deg_x Q=su, deg_y Q=sv,
    [y^(rv)]P=x^(ru), [y^(sv)]Q=x^(su),

with all supports in the corresponding closed rectangles, u,v positive, and coprime 1<r<s. Assume P(0,y) and Q(0,y) are nonconstant. These last hypotheses are literal original-plane hypotheses; for the current RNS survivor U2's source-line theorem supplies them at its recorded author-proof status.

For a support point (i,j) of P with i<ru define

    rho(i,j)=(rv-j)/(ru-i),

and let rho_P be the minimum. Define rho_Q analogously. Then

1. rho_P=rho_Q=:rho, and 0<rho<v/u;
2. for rho=A/B in lowest positive terms, the first signed-weight forms f=in_min,(A,-B)(P) and g=in_min,(A,-B)(Q) have the form

       f=H_E^r, g=H_E^s

   for an actual polynomial H_E in C[x,y] with northeast monomial x^u y^v;
3. if F_p(x,t)=t^(rv)(P(x,t^-1)-p), its first lower mixed-face polynomial under x=tau^A X, t=tau^B is

       G_P(X)=H_E(X,1)^r,

   and the corresponding Q face has the same root polynomial to power s. Thus EVERY nonzero root multiplicity of G_P is divisible by r; the zero-root multiplicity is also divisible by r.

No root cover is needed to obtain H_E. No assertion is made that H_E is a source coordinate, that P=H_E^r globally, or that the terms beyond this face vanish.

## 3. Proof of the shared face

The top y-row is a single monomial, so all the displayed ratios are positive. A nonconstant axis row supplies a support point (0,j0) with 1<=j0<rv. Consequently

    rho_P <= (rv-j0)/(ru) < v/u.

Likewise rho_Q<v/u. Put rho=min(rho_P,rho_Q)=A/B, A,B positive coprime, and

    D=Bv-Au>0.

At this rho, the northeast monomials still belong to both minimum signed-weight forms. Every other term has at least their weight, because

    (Ai-Bj)-(Aru-Brv)
      = B(rv-j)-A(ru-i) >= 0

for P, and similarly for Q. The forms f,g therefore have weights -rD,-sD.

The P-axis bound also gives

    rD=B(rv-rho*ru) >= B*j0 >= B.

The possible leading weight of the Jacobian is

    -(r+s)D-A+B < 0.

Since the actual Jacobian is a nonzero constant of weight zero, its entire coefficient at that lower weight must vanish. The leading-form identity is therefore

    J(f,g)=0.                                             (SF1)

This statement uses both leading forms and the strict weight inequality; it is not an unrestricted rule that every face of every polynomial commutes with a mate face.

Weighted Euler identities for E=A x partial_x-B y partial_y give

    E f=-rD f, E g=-sD g.

Combining them with (SF1) yields, for each original partial derivative,

    s g f_x-r f g_x=0,
    s g f_y-r f g_y=0.

Hence f^s/g^r is constant in C(x,y). Its northeast coefficient is one, so

    f^s=g^r.                                              (SF2)

Unique factorization and gcd(r,s)=1 now imply f=H_E^r and g=H_E^s in the ORIGINAL polynomial ring. Normalize the constant of H_E by its northeast coefficient; the two normalizations are compatible because r,s are coprime. Degree_x and degree_y then give deg_x H_E=u, deg_y H_E=v and northeast monomial x^u y^v.

If only P had reached a mixed face at rho, g would be the single monomial x^(su)y^(sv). Equation (SF2) would force f to be a monomial too, a contradiction. The reverse case is identical. Thus rho_P=rho_Q, proving the first assertion.

Under x=tau^A X, y=tau^-B, H_E=tau^-D H_E(X,1). Multiplying P by tau^(Brv) makes its leading exponent

    Brv-rD=Aru,

and its leading coefficient is H_E(X,1)^r. The term -p*tau^(Brv) has strictly higher order since D>0. This is exactly the face used in R/12. The same calculation applies to Q. QED.

## 4. Consequence for the actual gap map

At the current simultaneous native scope the first-face survivor is more precisely

    G_P(X)=C(X)^r, G_Q(X)=C(X)^s,

not a freely chosen pair of polynomials whose nonzero roots merely have multiplicity at least two. This is a sharpening of the written interface, but not a new exclusion: the coupled leading equation already enforces it.

In particular, a proof that just upgrades 'repeated' to 'common perfect power' has NOT crossed the terminal frontier. A succeeding argument must use lower native rows beyond (SF1), or a genuinely global condition on the polynomial realization. Approximate-root extraction cannot be declared a legal source coordinate change.

The monomial-boundary result from BOTH inhomogeneous endpoints remains distinct and useful. This audit does not reclassify that result as redundant. Nor does it remove the arbitrary-coprime first-row half-divisibility in VT. What is redundant is treating the absence of simple nonzero roots as an additional independent restriction after the shared leading native equation and the current axis hypotheses have already been imposed.

## 5. Hostile audit

- C09 common composition Z^2,Z^3+Z passes (SF2) and has J=0, displaying why the lower constant forcing is still missing from a face-only argument.
- The F1/F2 controls registered in note 02 have C(X)=X(X^2+1), exactly matching this common-power form, yet will fail a lower native Jacobian equation. They test the distinction between this face statement and an entire polynomial pair.
- C01 automorphisms do not satisfy the simultaneous nondivisible RNS degrees and short-edge hypotheses, so this theorem does not rule them out.
- Briancon's polynomial alone supplies no second native component g satisfying (SF1). It continues to refute a P-only critical-point inference.
- This proof uses neither conductor normality nor a resultant degree squeeze. It does not turn H_E into a coordinate or extrapolate a finite computation.

Evidence boundary: the displayed algebraic proof is supplied here. No independent review, full-repository gate, or novelty certificate is claimed.

OPEN
