# Affine-fibre constants and Hamiltonian torsion

22 September 2026. AUTHOR-PROOF; independent review pending. Owner: fibre-torsion-dictionary-low. This is a torsion dictionary and one exact source-plane control, not a Keller producer or novelty claim.

## The dictionary on the original affine source

Let S=C[x,y], B=C[u], delta=Jac(u,-), and H=S/delta(S). Suppose u is nonsingular, its generic fibre is geometrically integral, and ker(delta:S->S)=B. For c in C put t=u-c and let r_c be the number of connected components of the affine fibre X_c. Then canonically

    H[t] = {z in H:tz=0} ≅ ker(delta:S/tS->S/tS)/C ≅ C^{r_c}/C.

The last C is the diagonal constants; labelling components only chooses coordinates. All fibres are nonempty: a nonconstant polynomial u-c cannot be a unit. Nonsingularity makes each fibre a smooth reduced affine curve. Its distinct irreducible components are disjoint (a regular local ring is a domain), so its connected components are integral. The induced vector field delta is nowhere zero and spans its tangent bundle. On an integral smooth curve in characteristic zero, a nonzero derivation of its function field has constants algebraic over C, hence exactly C: if a nonconstant function were killed, the function field would be a finite separable extension of C(f), forcing the derivation to vanish. Thus the displayed kernel consists precisely of componentwise constants, which are regular by the disjoint finite decomposition.

Here is the explicit connecting map, also proving every part of the isomorphism without invoking a snake lemma implicitly. For a kernel element hbar, choose h in S lifting it. There is unique a in S with delta(h)=t a. Send hbar to [a]. Changing the lift by t k changes a by delta(k), so the map is well defined; t[a]=0. Conversely t[a]=0 means t a=delta(h) for some h, providing a preimage. Its kernel consists precisely of images of B: if [a]=0, write a=delta(k), then delta(h-tk)=0, so h-tk=p(u). Conversely each p(u) maps to zero. The image of B in S/tS is precisely C. This is the connecting homomorphism from the multiplication-by-t exact sequence of the two-term complex S --delta--> S.

Consequently H has no B-torsion if and only if EVERY original affine fibre X_c is connected. Indeed connectedness kills all H[u-c]; conversely any nonzero torsion element has an annihilating polynomial of least degree. Factor it over C; removing one linear factor gives a nonzero element killed by that factor. No connectedness assertion about a complete normalizer is substituted for connectedness of X_c. The geometric generic-fibre premise is customary source context; the displayed argument only needs the stated kernel and smoothness hypotheses.

## One complete source control

Take u=x+x²y and delta=-x² partial_x+(1+2xy)partial_y. Its gradient has no common zero. For c≠0 its fibre is C* with coordinate x and y=(c-x)/x². For c=0 the two disjoint components are x=0, isomorphic to A¹, and 1+xy=0, isomorphic to C*. These statements are scheme-theoretic since the factors are comaximal: 1=(1+xy)-y x. The generic affine curve has coordinate ring K[x,x^(-1)], K=C(u), so is geometrically integral. There delta=-x² d/dx and its constant field is K. Moreover K intersect S=B: if a reduced p(u)/q(u) were polynomial, at any root c of q its numerator has nonzero constant restriction to the nonempty fibre while its denominator vanishes. Thus the required polynomial kernel is B.

Let E={0,infinity} be the FULL missing set on its complete generic P¹. The source-relative differential alpha satisfying du wedge alpha=dx wedge dy is

    alpha=-dx/x²,  d_rel(1/x)=alpha.

Thus the primitive is rational. A differential on P¹ with at most simple poles at these two points is exactly K dx/x: in a Laurent expansion its exponents must be -1 at most at both ends. Hence the FULL logarithmic coefficient space W_E, defined by f alpha in H⁰(P¹,Omega¹(E)), is K x. Its actual entire polynomial lattice is

    M_E=W_E intersect S=B x.

To verify fullness of this intersection, write f=p(u)x/q(u) with coprime p,q. For each root c of q choose a fibre component on which x is nonzero generically. For c≠0 this is the whole fibre; for c=0 choose 1+xy=0. The valuation of x and p(u) there is zero, while that of q(u) is positive, contradicting polynomial regularity. Hence q is constant. Intersection with a K-subspace also proves saturation: if 0≠b in B and b f lies in M_E for f in S, then f lies in W_E and therefore M_E. The source ideal is precisely (x), not S. The generator x alpha=-dx/x has constant nonzero residues (-1,+1), and its generic de Rham class is horizontal: at fixed x it has no u-dependence. This is a full-boundary statement, not a mate-polar marking assertion.

## Canonical connection and exact torsion orbit

For any nonsingular u choose a polynomial vector field E with E(u)=1 and set T(f)=E(f)+div(E) f. Direct differentiation gives [E,delta]=-div(E)delta and T(delta h)=delta(Eh), so nabla[f]=[T(f)] is a well-defined connection on H. Two lifts differ by a polynomial multiple h delta, since (u_x,u_y) is unimodular. Their operators differ by delta(h f), hence define the same connection. Also nabla(b[f])=b'[f]+b nabla[f]. This reuses, and explicitly reconstructs, the reviewed canonical connection in adjoint-connection-orbit-low; an uncorrected lift is not used.

For this control take

    E0=(1-2xy)partial_x+4y²partial_y,
    E0(u)=1, div(E0)=6y.

Write tau=[1]. The polynomial xy restricts to constants 0 and -1 on the two zero-fibre components, and delta(xy)=u. The dictionary therefore proves tau≠0 and u tau=0. In particular no polynomial mate exists: delta(v)=1 would imply tau=0.

Direct computation, with all brackets taken in the literal H, gives

    nabla[x]=[1+4xy]=-[1]=-tau,
    nabla[1]=6[y],
    nabla[y^n]=2(2n+3)[y^(n+1)]  (n>=0).

The first reduction uses delta(y)=1+2xy. For every integer n>=1,

    delta(y^n)=n y^(n-1)+2n x y^n,
    delta(x y^(n+1))=(n+1)x y^n+(2n+1)x² y^(n+1).

These polynomial identities give the exact quotient relation

    u[y^n]=-n/(2(2n+1))*[y^(n-1)].

More explicitly its primitive certificate is

    u y^n + n/(2(2n+1)) y^(n-1)
      = delta( x y^(n+1)/(2n+1) + y^n/(2(2n+1)) ).

Iterating shows u^n[y^n] is a nonzero constant multiple of tau, whereas u^(n+1)[y^n]=0. Thus [y^n] has exact u-primary order n+1. The connection orbit N=sum_(j>=0) B nabla^j[x] contains every [y^n], with nonzero scalar factors. It is not finitely generated: the torsion submodule of any finite B-module is finite and has a common nonzero annihilator, incompatible with these unbounded u-primary orders. Localization kills this entire positive orbit, while [x] remains the nonzero logarithmic class. Thus generic horizontality and a full saturated constant-residue logarithmic generator do not bound its literal connection orbit.

## Scope, provenance and executable check

The control has the original plane, a nonsingular u, geometrically integral generic fibre, full boundary lattice, saturation, constant residues and a rational primitive. It fails the source-unit-ideal and polynomial-mate hypotheses. It must not be combined with a different control supplying those missing properties. The finite stable-submodule Keller consumer remains unchanged. The precise unresolved actual-source issue is control of disconnected affine fibres or their torsion contribution; this dictionary alone does not supply that control.

This concerns relative curves of a plane and their single tangent derivation. It asserts neither a fibre-component formula for a single derivation on a higher-dimensional fibre nor invertibility of the C3 normalization control. No universal inverse identities, new source exclusion, or literature novelty is claimed.

The sibling finite-connection-consumer-low and adjoint-connection-orbit-low proofs and scoped reviews were read. check.py uses exact differentiation over Q, an independent substitution of the generic curve and its two zero-fibre components, and explicit derivative certificates. Its finite recurrence replay is evidence for the displayed universal derivations, not an all-degree search. The wrong divergence correction and wrong quotient sign are rejected. freeze.json records exact base, patch and source-file hashes. AUTHOR-PROOF only; the author does not perform its own independent review.
