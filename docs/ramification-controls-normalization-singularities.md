# Ramification controls every normalization singularity

9 September 2026. Original plane input, complete author proof, independent review pending. This continues the same normalization used by ZC and SR, not a new auxiliary inverse problem. No historical priority is certified. The endpoint-chain and finite-cover/smoothness inputs are precisely those audited in zero-correction-cyclic-germs.md and simple-ramification-and-replicated-budget.md.

The underlying cyclic-quotient/at-most-one-point description also appears in A. Borisov's *On the Stein factorization of resolutions of two-dimensional Keller maps*, Theorem 3.4 (author-hosted text: https://people.math.binghamton.edu/borisov/documents/papers/ampleramification.pdf). That structural precedent is explicitly credited; it is not presented as a new discovery here. The proof below reconstructs the precise PAIR needed for the character and index bound instead of importing the paper's other assertions about tangent covers or compactifications. The additional conclusions are the exact restriction n<e, the character q=-e modulo n, smoothness of the reduced curve through the quotient point, and the all-index sharpness family, at the author-proof level stated above. Historical novelty of these refinements has not been certified.

## 1. A universal statement for ALL boundary indices

Let F=(P,Q):A^2_C -> A^2_C be an arbitrary original polynomial Keller map, and pi:X -> A^2 its full finite normalization of generic field degree mu. Keep the entire boundary X minus A^2. Let e_E be the divisorial ramification index along a boundary component E.

**Theorem QS.**

(a) EVERY reduced boundary component E is a smooth affine line, including components through singular points of X.

(b) At a singular point z of X on E, the analytic pair is a cyclic quotient

    (X,E,z) = (C^2,{u=0},0)/mu_n,
    (u,v) |-> (zeta*u,zeta^q*v),
    1<n<e_E,   gcd(n,e_E)=1,   q congruent to -e_E mod n. (QS1)

Here 1<=q<n and gcd(q,n)=1. The integer n is the order of the LOCAL uniformizing group, not the generic field degree mu and not a tangential cover degree. Each boundary component contains at most one singular point of X.

In particular index one or two components have no singular normalization points. For e=3 the only possible singularity is 1/2(1,1); for e=4 it is 1/3(1,2). More generally the local quotient type at a fixed e is in the explicit finite set

    { 1/n(1,(-e mod n)) : 2<=n<=e-1, gcd(n,e)=1 }.     (QS2)

This is a universal necessary theorem, not an assumption on the singularities or a claim that any of the permitted types occurs for an original Keller map. The upper bound n<=e-1 is sharp for local finite normal covers, as demonstrated by a whole exact family in Section 4. The remaining global original-plane obstruction is not discarded.

## 2. Recover the ACTUAL analytic pair before counting weights

Orevkov's unrestricted Lemma 2.1 gives a resolution with each finite-boundary component a linear chain, the dicritical at its endpoint and all the other curves constant. The factorization over the affine target is proper birational to the SAME X. Consequently each germ (X,E,z) has an endpoint-curvette resolution. The complement of E in that germ has fundamental group Z by the explicit chain plumbing in ZC.

At a singular z, reinserting the final plumbing relation makes the punctured surface group finite cyclic. The finite universal cover extends normally across the point by the codimension-two analytic extension theorem. Its punctured fundamental group is trivial, so Mumford's criterion makes it smooth. This is the fully stated adapter in SR, Section 2. The cover is cyclic and free off the origin, and the reduced inverse image E' has cyclic complement group, hence is a smooth plane curve germ by the Milnor-fiber argument. No assumption that X was smooth or an arbitrary normal surface was a quotient entered this construction.

Linearize this finite action while preserving E'. One can choose an eigen-coordinate u vanishing on E': start with a defining function for E', and project onto its normal character by finite averaging. Its linear term is nonzero. Average a transverse coordinate into the tangent character as well. Their derivatives are independent, so the inverse-function theorem gives equivariant local coordinates. Every nonidentity deck transformation has no fixed point off the origin. Both characters are therefore faithful. After choosing a generator, the action is precisely diag(zeta,zeta^q) with gcd(q,n)=1.

The quotient curve is smooth even though the surface may not be. Indeed, averaging is exact in characteristic zero, and restriction to u=0 identifies its reduced coordinate ring with

    C{u,v}^{mu_n}/I_E = C{v}^{mu_n}=C{v^n}.            (QS3)

Thus E is smooth at z. At a smooth surface point, the same endpoint complement group Z makes E smooth by the plane-branch knot argument. Every E was already proved to have finite bijective normalization A^1, so local smoothness everywhere makes that normalization an isomorphism. This proves (a).

Finally the exceptional part attached to a dicritical is one connected constant chain. It contracts to a single point. There are no other exceptional curves above this E in the chosen endpoint resolution. The map from the smooth resolution is an isomorphism outside its exceptional locus; hence E contains at most one singular point of X. Redundant blowups can resolve to a smooth point and do not create an additional singularity on X.

## 3. The Jacobian character and its lowest term give the bound

Let h=pi composed with the uniformizing map, translated to send the origin to the origin. Its two holomorphic coordinates f,g are invariant under diag(zeta,zeta^q). The only possible ramification divisor through this local summand is E', because pi is etale on the original source, different boundary components are disjoint, and the uniformizing map is etale off the origin. At the generic point of E' the index remains e=e_E. Therefore

    J_h(u,v)=det Dh=u^(e-1) a(u,v),   a(0,0)!=0.       (QS4)

This uses actual divisorial ramification on a smooth source. A missing isolated extra zero is impossible for a holomorphic function on a smooth surface.

Differentiate invariance of h under the group generator. It gives

    J_h(zeta*u,zeta^q*v)=zeta^(-1-q) J_h(u,v).

Comparing the nonzero coefficient of u^(e-1)v^0 in (QS4) yields

    e+q congruent to 0 mod n.                           (QS5)

Since q is coprime to n, so is e.

There is a second, stronger constraint than this character congruence. Expand f and g in convergent power series. A term contributing to u^(e-1)v^0 in their Jacobian must come from a pair of monomials whose v-exponents add to one. Thus one is a pure u-power u^r with r>0, and the other is u^s v. Their determinant contribution is nonzero only with

    r+s=e.

Invariance of the pure u-power gives n|r, so r>=n. Invariance of u^s v gives s+q congruent to zero mod n; because q is nonzero mod n, s>=1. The coefficient in (QS4) is nonzero, so at least one such nonzero contributing pair exists. Consequently

    e=r+s>=n+1,      n<=e-1.                            (QS6)

Equations (QS5)-(QS6) prove (QS1)-(QS2). This coefficient argument is independent of any bound on the degrees or orders of the full coordinate series. It is not a classification inferred by testing small matrices or groups.

For e=3 only n=2 survives; for e=4 only n=3 survives after imposing coprimality. These examples illustrate the formula and do not replace it. The proof determines the analytic quotient pair but not the analytic finite map pi at its positive-correction point.

## 4. Exact sharpness family; why these are NOT plane Keller maps

For every n>=2, let mu_n act on C^2_(u,v) by (u,v)->(zeta*u,zeta^(-1)*v). Its invariant normal surface is

    X_n=Spec C[A,B,C]/(AB-C^n),
    A=u^n, B=v^n, C=u*v.

The surface has the isolated cyclic quotient singularity 1/n(1,n-1) at its origin. Define invariant polynomials

    s=u*v,
    r=sum_(j=0)^n [binom(n,j)/(2j-2n+1)]
                     u^j v^((2n-1)(n-j)).              (QS7)

All denominators are nonzero odd integers. Each monomial has character exponent n(2j-2n+1), so the formula descends to an actual map pi_n:X_n -> A^2_(r,s).

The Jacobian on the smooth uniformizing plane is exact:

    det D(r,s)=u r_u-v r_v=n(u+v^(2n-1))^n.             (QS8)

This follows term by term: the Euler operator multiplies the j-th monomial by n(2j-2n+1), cancelling its denominator. Thus the sole reduced ramification curve downstairs is the image E_n of u+v^(2n-1)=0, with generic index e=n+1. That curve is a smooth A^1 with parameter B=v^n:

    A=(-1)^n B^(2n-1),       C=-B^2.

Write d_j=binom(n,j)/(2j-2n+1). Then (QS7) in the invariant ring reads

    r=A+sum_(j=0)^(n-1) d_j C^j B^(2n-1-2j),   s=C.

Eliminate A from AB=C^n to obtain the EXACT monic equation

    G_n(B)=(2n-1)r B
       -sum_(j=0)^(n-1) (2n-1)d_j s^j B^(2n-2j)
       -(2n-1)s^n=0.                                   (QS9)

Its leading coefficient is one, since d_0=-1/(2n-1). Eliminating A and C in both directions identifies the full coordinate ring of X_n with C[r,s,B]/(G_n). Thus pi_n is finite flat and globally free of degree 2n, not just a generic or local finite order. Its domain is the stated normal surface, so it is also the full normalization in its function field.

On E_n the target coordinates are

    (r,s)=(kappa_n B^(2n-1),-B^2),
    kappa_n=(-1)^n 4^n/binom(2n,n) != 0.                (QS10)

To check the constant, use the elementary partial-fraction identity
sum_j (-1)^j binom(n,j)/(z+j)=n!/[z(z+1)...(z+n)] at z=1/2-n and divide by two. This gives the sum of the coefficients in (QS7) after u=-v^(2n-1). Hence the target branch is the cusp with Puiseux pair (2,2n-1); its tangent-normalization degree downstairs is one. At r=s=0 equation (QS9) becomes B^(2n)=0, so

    ell=2n,    e=n+1,    k=1,    b=n-1.                 (QS11)

The local uniformizing group order is n=e-1, attaining the upper bound for EVERY n>=2. These are genuine finite normal covers with positive corrections; no numerical or formal approximation is used.

They are NOT original plane Keller counterexamples. The invariant polynomial (u+v^(2n-1))^n has reduced zero set exactly E_n. It is a nonconstant unit on the unramified open X_n minus E_n. Were a dense open A^2 contained in that unramified locus, its restriction would be a unit in C[x,y], hence constant, and density would make it constant on X_n, a contradiction. Thus there is no such original affine-plane source. In addition pi_n has a totally concentrated fiber of length 2n, forbidden by the proved NT theorem for an original plane Keller map. The first failed source premise is explicit, not hidden in a localization.

## 5. Remaining implication and dimension boundary

QS replaces arbitrary unknown normalization singularities by the finite list (QS2) at each fixed ramification index, proves the boundary itself smooth in all indices, and limits singular surface points to at most one per component. SR additionally excludes that point when e<=2 and determines all index-two tangential and intrinsic-cusp data. Neither theorem eliminates positive-correction germs in higher index: (QS7)-(QS11) show that the local bounds are sharp.

The remaining producer must couple these allowed local finite algebras to the GLOBAL original A^2 open, the torsion-free global boundary divisor class group, all target identifications, and the finite-normalization multiplication. The sharp local models have torsion boundary phenomena and a nonconstant unramified-locus unit; they cannot be promoted into counterexamples by calling that locus A^2. Conversely local cyclicity does not force global torsion in Cl(X). No same-map protected support descent is proved.

WHY THIS IS PLANE-SPECIFIC: the original plane compactification gives an endpoint rational chain, a cyclic surface-link group, and a smooth two-dimensional uniformizing cover to which the two-variable Jacobian coefficient argument applies. The original three-variable control has a boundary surface, so this pair construction and its pointwise singularity classification are not available. Its smooth normalization is compatible with QS's local assertions; it still defeats every claim that those assertions alone give inversion.

Imported inputs are the exact Orevkov endpoint theorem, finite normal analytic-cover extension and Mumford criterion audited in ZC/SR. The character calculation, coefficient bound and family formulas are proved here. Finite regressions of (QS7)-(QS11) do not prove the universal theorem. No independent review, formal kernel, or historical priority certification is claimed.
