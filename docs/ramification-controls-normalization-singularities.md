# Ramification controls every normalization singularity

9 September 2026. Original plane input, complete author proof, independent review pending. This continues the same normalization used by ZC and SR, not a new auxiliary inverse problem. No historical priority is certified. The endpoint-chain and finite-cover/smoothness inputs are precisely those audited in zero-correction-cyclic-germs.md and simple-ramification-and-replicated-budget.md.

The underlying cyclic-quotient/at-most-one-point description also appears in A. Borisov's *On the Stein factorization of resolutions of two-dimensional Keller maps*, Theorem 3.4 (author-hosted text: https://people.math.binghamton.edu/borisov/documents/papers/ampleramification.pdf). That structural precedent is explicitly credited; it is not presented as a new discovery here. The proof below reconstructs the precise PAIR needed for the character and index bound instead of importing the paper's other assertions about tangent covers or compactifications. The additional conclusions are the exact restriction n<e, the character q=-e modulo n, smoothness of the reduced curve through the quotient point, the extremal local branch and correction classification, and the all-index sharpness family, at the author-proof level stated above. Historical novelty of these refinements has not been certified.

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

**Extremal correction theorem QSE.** At a singular point attaining n=e-1, the map from E to its image normalization is locally unramified: k=1. For some integer m>=2, the selected target branch has precisely one Puiseux pair (m,n*m-1), and

    ell=n*m,       b=n*(m-1)-1 >= n-1=e-2.             (QS12)

Thus n divides ell, b is -1 modulo n, and the original generic degree obeys mu>=2e-1. The case e=3 has an ordinary A1 surface quotient point, branch pair (m,2m-1), even local length 2m and odd correction 2m-3. The family in Section 4 realizes EVERY pair of integers n>=2, m>=2 as an exact finite normal local model, and m=2 attains the correction bound. None of those models has an original A2 Keller source. The branch multiplicity m is not the polynomial degree of F. The Puiseux assertion specifies the branch equisingularity type, not a claim of a unique analytic normal form for the entire finite map.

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

### 3.1 A smooth selected image branch already gives the cyclic germ

At ANY boundary point, consider its finite normal local summand pi_z and the one analytic image branch C of E through the target value. All ramification of this summand has image in C; this follows from boundary separation and trace-cokernel purity. If C is smooth, choose a small bidisc in which C is a coordinate axis. The connected complement of its full reduced preimage in the irreducible normal source germ is a finite etale cover of the punctured bidisc. Its fundamental group is cyclic, so its connected cover has one cyclic monodromy orbit of size ell. Uniqueness of the finite normal extension identifies the entire local map with (u,w)->(u^ell,w). In particular the source is smooth, its only preimage curve is E, k=1 and ell=e. No prior assumption that there were no extra retained preimage curves was needed: the covering is taken after deleting the FULL preimage, and uniqueness then excludes them.

Together with ZC this proves, in every ramification index,

    b=0  iff  the selected individual target branch is smooth.

In particular a singular source point or a positive-correction point has an intrinsically singular selected branch, of multiplicity m>=2. Different smooth branches can still meet or be tangent at the same target point. This does not identify the entire multibranch germ with a smooth curve.

### 3.2 At the extremal group order, a node calculation gives the exact cost

Assume n=e-1>=2. Then q=n-1. In the lowest Jacobian coefficient calculation, r+s=e=n+1, n|r and s>=1 force r=n and s=1. Hence some target-coordinate linear combination has a nonzero uv quadratic coefficient.

For n>=3 the ONLY invariant quadratic monomial for diag(zeta,zeta^(-1)) is uv. A generic linear combination of the two coordinate functions consequently has a nondegenerate quadratic part. For n=2 all quadratic forms are invariant, but their pencil still contains a nondegenerate form: otherwise every form in that linear pencil has rank at most one, which forces the two forms to be proportional squares and their Jacobian to be zero. One elementary verification is to write one nonzero rank-one form as u^2 and the other as A u^2+B uv+C v^2. The coefficient of the first parameter power in the determinant of the pencil forces C=0; the quadratic coefficient then forces B=0. This contradicts the nonzero degree-two Jacobian term u^2. Thus the asserted nondegenerate choice exists for every n>=2.

Choose a target linear coordinate f with that property and also with generic vanishing order along C. These are nonempty open conditions on the same two-dimensional coefficient space. Its germ upstairs is a node: the nondegenerate quadratic part has two distinct tangent lines; the implicit-function/Weierstrass factorization gives two smooth transverse factors a,b and, after absorbing a unit, f=a*b in analytic source coordinates. Complete f to the two target coordinates (f,g). The upstairs map h is finite of generic degree n*ell. Its source is a smooth surface and its target is regular, so the same local finite-flatness argument used earlier gives

    I_0(f,g)=n*ell.

This is NOT an assumption that the quotient cover is flat over the singular intermediate surface. Finiteness, the product of GENERIC degrees, and flatness over the regular target are what give this intersection length.

In the coordinates f=a*b, its Jacobian with g is b*g_b-a*g_a. Finiteness ensures g is not identically zero on either axis. Characteristic zero differentiation therefore gives

    I_0(f,Jac(f,g))
      = ord_a(a*g_a(a,0))+ord_b(b*g_b(0,b))
      = ord_a g(a,0)+ord_b g(0,b)
      = I_0(f,g)=n*ell.                                 (QS13)

Intersection multiplicity is unchanged by analytic coordinates or multiplication by units. The actual Jacobian in (QS4) is u^n times a unit. Also the order of f on the smooth upstairs E' is n*k*m: the quotient E'->E has degree n, the tangent-normalization map has local degree k, and a generic linear target coordinate has order m on the selected branch. Consequently

    I_0(f,Jac(f,g))=n*I_0(f,u)=n^2*k*m.                (QS14)

Comparing (QS13)-(QS14) proves the intermediate equality ell=n*k*m and b=k*(n*m-n-1). Section 3.1 gives m>=2; hence b>=n-1. The next paragraph proves the stronger assertion k=1 and the branch type in (QS12). The exact original boundary budget has mu-1>=e*f_E+b>=e+b, so mu>=2e-1. More generally it retains the sharper inequality mu-1>=e*f_E+k*(n*m-n-1) with the ACTUAL residue degree f_E. No unspecified singularity classification or Milnor-number formula is needed for this node intersection calculation.

### 3.3 Resonance excludes the first tangent order and determines the branch pair

The node coordinates in Section 3.2 can be chosen equivariantly. Its two smooth branches are preserved by the cyclic group because their distinct tangent lines are preserved. Average a defining function a for the branch with tangent u=0 into the character zeta, and set b=f/a after absorbing the invariant unit. Then a,b are analytic coordinates and the action is (a,b)->(zeta*a,zeta^(-1)*b), with f=a*b.

The smooth curve E' is tangent to the a=0 branch and is a graph a=H(b), with ord H=l>=2. For n>=3 this follows from the uv quadratic part. For n=2, write the quadratic parts as A u^2+B uv+C v^2 and D u^2+E uv+F v^2. Their Jacobian is a nonzero multiple of u^2. Its v^2 and uv coefficients give B*F=C*E and A*F=C*D. If (C,F) were nonzero, these equations would make the forms proportional, contradicting the u^2 coefficient. Thus both quadratic forms have the common tangent factor u, proving the asserted tangency. The function H is not identically zero because f was chosen with nonconstant restriction to the image branch.

Equivariance gives H(zeta^(-1)*b)=zeta*H(b). Therefore l+1 is a positive multiple n*t of n. Put H(b)=c*b^l+terms of higher order, c!=0. In these coordinates

    b*g_b-a*g_a=(a-H(b))^n A(a,b),   A(0,0)!=0.          (QS15)

Assign weights l to a and 1 to b. The lowest weighted part on the right is A(0,0)*(a-c*b^l)^n. The operator on the left kills every diagonal monomial a^j*b^j. If t=1, so l=n-1, the lowest right-hand part contains the NONZERO diagonal term a^(n-1)*b^(n-1). No higher-weight term can cancel it. This is impossible. Hence t>=2 and l=n*t-1.

Subtract the convergent diagonal series sum_j g_(j,j)*(a*b)^j from g by a target change g->g-G(f); this leaves the Jacobian unchanged. Its remaining first weighted part is now uniquely determined by (QS15). The monomial a^j*b^(l*(n-j)) has Euler eigenvalue l*n-(l+1)*j. None is zero because t>=2. On E', substituting a=c*b^l therefore gives a nonzero coefficient at order n*l. Nonvanishing can be checked without a sign assumption: the sum is a nonzero scalar multiple of

    sum_(j=0)^n (-1)^j binom(n,j)/(z+j)
       = n!/[z*(z+1)*...*(z+n)],
    z=-n+1/t,

whose denominator factors are all nonzero. All higher-weight terms have strictly higher order on E'. Thus the two target coordinates restricted to E' have exact orders

    l+1=n*t,              n*l=n*(n*t-1).              (QS16)

Their gcd is n. The group action on E' already makes its map factor through b^n, so its tangent-normalization degree upstairs is exactly n; downstairs it is k=1. In that downstairs parameter the two orders are t and n*t-1, which are coprime. The selected branch has one Puiseux pair (t,n*t-1), with multiplicity m=t. Together with Section 3.2 this proves all of QSE. No bounded-jet termination or polynomial inverse is extracted from these convergent local coordinate changes.

## 4. Exact sharpness family; why these are NOT plane Keller maps

For every n>=2 and m>=2, put l=n*m-1. Let mu_n act on C^2_(u,v) by (u,v)->(zeta*u,zeta^(-1)*v). Its invariant normal surface is

    X_n=Spec C[A,B,C]/(AB-C^n),
    A=u^n, B=v^n, C=u*v.

The surface has the isolated cyclic quotient singularity 1/n(1,n-1) at its origin. Define invariant polynomials

    s=u*v,
    r=sum_(j=0)^n [binom(n,j)/(m*j-l)]
                     u^j v^(l*(n-j)).                 (QS7)

All denominators m*(j-n)+1 are nonzero. Each monomial has character exponent n*(m*j-l), so the formula descends to an actual map pi_(n,m):X_n -> A^2_(r,s).

The Jacobian on the smooth uniformizing plane is exact:

    det D(r,s)=u*r_u-v*r_v=n*(u+v^l)^n.                (QS8)

This follows term by term: the Euler operator multiplies the j-th monomial by n*(m*j-l), cancelling its denominator. Thus the sole reduced ramification curve downstairs is the image E_(n,m) of u+v^l=0, with generic index e=n+1. That curve is a smooth A^1 with parameter B=v^n:

    A=(-1)^n B^l,              C=-B^m.

Write d_j=binom(n,j)/(m*j-l). In the invariant ring (QS7) reads

    r=A+sum_(j=0)^(n-1) d_j C^j B^(l-m*j),     s=C.

All exponents are nonnegative. Eliminating A from AB=C^n gives the EXACT monic equation

    G_(n,m)(B)=l*r*B
       -sum_(j=0)^(n-1) l*d_j*s^j*B^(l+1-m*j)
       -l*s^n=0.                                      (QS9)

Its leading coefficient is one, since d_0=-1/l, and its degree in B is l+1=n*m. Eliminating A and C in both directions identifies the full coordinate ring of X_n with C[r,s,B]/(G_(n,m)). Thus pi_(n,m) is finite flat and globally free of degree n*m, not just a generic or local finite order. The domain is normal, so it is also the full normalization in its function field.

On E_(n,m) the target coordinates are

    (r,s)=(kappa_(n,m)*B^l,-B^m),
    kappa_(n,m)=(-1)^n m^n*n! / product_(i=1)^n (m*i-1) !=0. (QS10)

The same elementary partial-fraction identity used in Section 3.3 gives the coefficient after u=-v^l. In particular m=2 gives kappa=(-1)^n*4^n/binom(2n,n), recovering the initially published family. Since gcd(m,n*m-1)=1, the target branch has precisely the Puiseux pair (m,n*m-1) and tangent-normalization degree one downstairs. At r=s=0 equation (QS9) is B^(n*m)=0, so

    ell=n*m,   e=n+1,   k=1,   b=n*(m-1)-1.            (QS11)

The local group order n=e-1 attains QS for every n. Every branch multiplicity allowed by QSE occurs in this family, and m=2 attains b=n-1. These are genuine finite normal covers; no numerical or formal approximation is used.

They are NOT original plane Keller counterexamples. The invariant polynomial (u+v^l)^n has reduced zero set exactly E_(n,m). It is a nonconstant unit on the unramified open X_n minus E_(n,m). A dense open A^2 in that locus would make this function a unit in C[x,y], hence constant; density would make it constant on X_n, a contradiction. There is no such original affine-plane source. Also pi_(n,m) has a totally concentrated fiber of length n*m, forbidden by NT for an original plane Keller map. The failed source premise is explicit, not hidden in a localization.

## 5. Remaining implication and dimension boundary

QS replaces arbitrary unknown normalization singularities by the finite list (QS2) at each fixed ramification index, proves the boundary itself smooth in all indices, and limits singular surface points to at most one per component. SR additionally excludes that point when e<=2 and determines all index-two tangential and intrinsic-cusp data. Neither theorem eliminates positive-correction germs in higher index. QSE additionally charges at least e-2 correction units at each extremal quotient point n=e-1; (QS7)-(QS11) attain both local bounds. The exact correction is supported precisely at singular INDIVIDUAL image branches, not at every multibranch collision.

The remaining producer must couple these allowed local finite algebras to the GLOBAL original A^2 open, the torsion-free global boundary divisor class group, all target identifications, and the finite-normalization multiplication. The sharp local models have torsion boundary phenomena and a nonconstant unramified-locus unit; they cannot be promoted into counterexamples by calling that locus A^2. Conversely local cyclicity does not force global torsion in Cl(X). No same-map protected support descent is proved.

WHY THIS IS PLANE-SPECIFIC: the original plane compactification gives an endpoint rational chain, a cyclic surface-link group, and a smooth two-dimensional uniformizing cover to which the two-variable Jacobian coefficient argument applies. The original three-variable control has a boundary surface, so this pair construction and its pointwise singularity classification are not available. Its smooth normalization is compatible with QS's local assertions; it still defeats every claim that those assertions alone give inversion.

Imported inputs are the exact Orevkov endpoint theorem, finite normal analytic-cover extension and Mumford criterion audited in ZC/SR. The character calculation, coefficient bound and family formulas are proved here. Finite regressions of (QS7)-(QS11) do not prove the universal theorem. No independent review, formal kernel, or historical priority certification is claimed.
