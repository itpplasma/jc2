# CX necessity audit: a plane gate and exact failures of universality

10 September 2026. AUTHOR PROOFS / independent review pending. JC2 is not proved.

Input main: 555626863052a648d6e5280fd30e8e1df87f0145. Final refreshed main: a00bc8c78b59fbcce207ddddeafefbc3f50f94b7. This separate necessity-audit handoff preserves the controller's jelonek, sheets, family, hilbert and new two-ended lanes. The concurrent controller has stopped property-mining and redirected to two-ended geometry. This note completes only the original necessity screen; it does not reopen that programme or claim an audit of the new proposal.

## 1. Exact cubic geometry

For the original F=(a,b,c), put w=1+xy and K=w^2*z+y^2*(4+3xy). Then a=w*K, b=y+3*x*K, c=2*x-3*x^2*y-x^3*z. The checker independently verifies det DF=-2, the three frozen colliding points, and

    t=y+1/x,
    g(t)=c*t^3-2*t^2+b*t-2*a=0,
    g'(t)=2/x.

Put C=27*a^2*c^2-18*a*b*c+16*a+b^3*c-b^2. The discriminant is exactly disc_t(g)=-4*C, not -4*c^2*C. The full normalization in docs/control-normalization.md and docs/normalization-boundary-budget.md has entire boundary E=A^2, with coordinates (c,t), mapped by

    a=t^2-c*t^3, b=4*t-3*c*t^2.

Its image is the single irreducible non-properness hypersurface Sigma={C=0}. E->Sigma is finite and bijective: a cubic has at most one distinct multiple root; when c=0 the relevant quadratic also has a unique multiple root. Thus E is the normalization and a homeomorphism on complex points.

For c!=0 simple roots reconstruct x=2/g', y=t-1/x, z=(2-3*x*y-c/x)/x^2. Multiple roots are removed boundary points. At c=0 there is ALSO the original source point x=0,y=b,z=a-4*b^2; retaining it gives the exact counts 3 off Sigma, 1 on Sigma minus Gamma, and 0 on

    Gamma={(4/(27*c^2),4/(3*c),c):c!=0}.

There is no extra {c=0} component. The collision target (-1/4,0,0) has C=-4, so is outside Sigma. On E the fiber length is 2 except at 3*c*t=2, where it is 3. The latter curve is G_m, so its Euler characteristic is zero. The boundary Euler integral is 2*chi(A^2)+chi(G_m)=2. A smooth discriminant meridian is a transposition; the transverse triple-root identity g=c*v^3-2*epsilon produces a 3-cycle. Monodromy is S_3.

Over a=0 the disjoint component {w=0} maps isomorphically onto {a=0,b!=0}, with inverse

    x=2/b, y=-b/2, z=5*b^2/4-b^3*c/8.

On {K=0}, y=b, z=-b^2*(4+3*b*x)/(1+b*x)^2 and

    b*(1-b*c)*x^2+2*(1-b*c)*x-c=0.

For b!=0 this is (1-b*c)*(1+b*x)^2=1: two sheets off b*c=1, none on it. At b=0 the undivided equation is 2*x-c=0 and gives one point. The quadratic derivative 2*(1-b*c)*(1+b*x) is nonzero at actual points. Its apparent branching occurs at the removed boundary, not in the Keller source.

## 2. Two proposed shortcuts fail

LOCALIZATION. A dominant map of integral varieties of generic field degree greater than one cannot become an isomorphism to a target open after restricting to any nonempty source open: neither fraction field changes. This excludes localization at w, x, a resultant, or any other nonzero polynomial for F. The divisor restriction above is lower dimensional, and the source open immersion into its finite normalization has a different target. Neither contradicts the lemma.

DIMENSION. For any fixed c0!=0, the actual surface F_3=c0 is

    z=2/x^2-3*y/x-c0/x^3, x!=0,

hence G_m x A^1. Its map to (a,b) remains generically three-to-one and etale, with determinant 2/x^3. For c0=1, eta=2/x and t=y+1/x give

    a=eta*t/2+t^2-t^3, b=eta+4*t-3*t^2, eta!=0,
    det d(a,b)/d(eta,t)=-eta/2.

This is literal dimension-two noninjective etale geometry, but its source is NOT A^2 (it has nonconstant units and Euler characteristic zero). At c0=0 the source splits into {x=0}, an A^2 mapping by the automorphism (y,z)->(z+4*y^2,y), and {2-3*x*y-x^2*z=0}, a G_m x A^1 carrying the other sheets. Selecting the A^2 component drops sheets.

The binary resultant identity Res(lambda L,lambda^-1 Q)=lambda^(s-r)Res(L,Q) is correct for form degrees r,s. It fixes scaling uniquely for (1,2), not for (1,1), and has finite ambiguity when |s-r|>1. Failure of this gauge in degree (1,1) is not a universal theorem about ambient dimension two. No family-necessity theorem has been proved.

## 3. A genuine plane-only consequence of BUDGET

This deduction retains the AUTHOR-PROOF dependency on docs/normalization-boundary-budget.md; it is not an independent review of that theorem.

For an actual plane Keller map, let e_j,f_j,b_j(t) be the full normalization-boundary data, B=sum b_j(t), and

    mu=1+sum_j e_j*f_j+B.

Let r_j(v) be the number of normalization points of the INDIVIDUAL irreducible image curve D_j above v, zero off D_j. Let B_v sum the corrections at source boundary points above v. The finite map of affine-line normalizations has degree f_j; its local indices above v sum to f_j*r_j(v). Finite-flat fiber conservation therefore gives

    mu=#F^-1(v)+sum_j e_j*f_j*r_j(v)+B_v,

and hence

    #F^-1(v)=1+sum_j e_j*f_j*(1-r_j(v))+(B-B_v).        (P)

If every r_j(v)<=1, then #F^-1(v)>=1. Thus an omitted target point requires a SELF-MULTIBRANCH point of some individual irreducible D_j. Intersections of different unibranch components alone do not suffice. More precisely an omitted point satisfies

    sum_j e_j*f_j*(r_j(v)-1)=1+(B-B_v)>0.

The named dimension-two step is the positive FINITE POINT correction budget on the disjoint A^1 boundary normalizations. For the cubic three-dimensional control the correction lives on a G_m of Euler characteristic zero, so the analogous pointwise comparison with its Euler integral fails. Its omitted Gamma is cuspidal and unibranch.

This supplies a plane-impossible candidate T: existence of an omitted point unibranch on every individual non-properness component through it. The next section disproves universal necessity of T.

## 4. Exact quartic Keller countercontrol

Use Gao's map with

    p(w)=w^3-6*w^2+6*w,
    q(w)=3*w^4/8-2*w^3+3*w^2/2,
    gamma=2-4*x*y-x^2*z, w=gamma*(1+x*y),
    G=(gamma*x,(p(w)+2*gamma)/(gamma*x),
                 (q(w)+gamma*w)/(gamma*x)^2).

The quotients cancel to polynomials of degrees (4,11,12), and det DG=2. The checker verifies this and the collision (1/2,0,0),(-1/18,24,8208) -> (1,0,0).

For target (a,b,c) with a!=0 put X=a*b,Y=a^2*c. The source points are exactly the SIMPLE roots of

    W(w)=w^4/4-2*w^3+3*w^2-X*w+2*Y.

Indeed W'=p-X=-2*gamma and the inverse at a simple root is

    gamma=(X-p)/2, x=a/gamma, y=(w-gamma)/a,
    z=gamma*(6*gamma-4*w-gamma^2)/a^2.

The checker verifies the defining intermediates and target identities modulo W. This is an exact all-fiber dictionary, not a finite numerical test.

A quartic with no simple roots has partition (2,2) or (4). A quadruple root is impossible: the cubic coefficient forces (w-2)^4/4, whose quadratic coefficient is 6, not 3. Writing the double-double case as (w^2-r*w+s)^2/4 forces r=4,s=-2,X=-4,Y=1/2. Thus

    W=(w^2-4*w-2)^2/4.

The two roots 2+sqrt(6),2-sqrt(6) give the same discriminant point (p,q)=(-4,1/2). Both have p'!=0 and their slopes q'/p'=w/2 differ. This is an ordinary transverse NODE, with two local branches of the same irreducible discriminant surface. Irreducibility follows from its parametrization; finiteness of the curve parametrization follows from monic p.

No point over a=0 is omitted, because x=0 supplies G(0,y,z)=(0,2*y,z/2+9*y^2/2). Hence the COMPLETE omitted locus is

    {(a,-4/a,1/(2*a^2)):a!=0}.

All of it is nodal, none unibranch. Cusp parameters 2+sqrt(2),2-sqrt(2) give triple-plus-simple roots, retaining one sheet. Consequently T is NOT necessary, even for three-dimensional Keller counterexamples. The plane implication (P) survives; its proposed universal input does not.

## 5. A uniform stabilization destroys the affine split-fiber ingredient

For ANY Keller map H in n variables define

    Htilde(X,U)=(H_1(X)+U_1^2,...,H_n(X)+U_n^2,U_1,...,U_n).

This target shear of H x identity retains determinant, generic degree and noninjectivity. EVERY nonconstant affine-linear combination of its components is irreducible, including after affine changes of target frame.

Proof: write it as f(X)+sum a_i*U_i^2+sum b_i*U_i+d with f=sum a_i*H_i. If all a_i=0 it is linear. Otherwise df is nowhere zero by invertibility of JH. A variable with a_i=0,b_i!=0 gives a unit-coefficient linear polynomial and irreducibility. In the remaining case complete squares. With one active quadratic variable, reducibility over C(X) would make f plus a constant a rational square. Unique factorization then makes it a polynomial square up to a constant. Its nonconstant square root has a zero over C, forcing df=0, impossible. With r>=2 active variables, the homogenized quadratic over C(X) has rank r+1>=3, whereas a product of linear forms has rank at most two. Gauss's lemma applies because some quadratic coefficient is a nonzero constant. This proves the all-coefficient assertion.

Apply to F: (F_1+u^2,F_2+v^2,F_3+w^2,u,v,w) is an explicit six-dimensional counterexample with all affine-hyperplane pullbacks irreducible. Its determinant and inherited collisions are checked. Thus the split affine-coordinate fiber in F is not universal.

QUANTIFIER LIMIT: this does NOT refute a theorem allowing arbitrary POLYNOMIAL target coordinates: T_1-T_4^2 recovers F_1 in this very example. That coordinate-flexible necessity remains OPEN. Irreducible-affine-combination reductions have prior literature (de Bondt--Yan); no novelty is claimed.

## 6. The literal plane hyperbola obstruction

For [P,Q]=c!=0 the closed polynomial one-form P*dQ-c*x*dy has a polynomial primitive S. On P=a, c*x*dy=d(a*Q-S). On xy=-1, parameterized by y=t,x=-1/t, x*dy=-dt/t has nonzero residue, contradiction. Hence this hyperbola cannot lie in a plane Keller component fiber. This is a dimension-two area identity, not a consequence of the three-dimensional volume identity.

It does not exclude every embedded C*: x=t^2,y=t^-1 (xy^2=1) has x*dy=-dt and zero residue. Nor has existence of the needed component fiber been made universal; Section 5 refutes the literal affine-frame version.

## 7. Hilbert experiment and stopping boundary

The sanctioned charts have total degree pairs (12,18),(10,15),(8,12), gcds 6,5,4. The classical degree exclusions already imply automorphy, while these nondividing degree pairs cannot occur for plane automorphisms. For each fixed nonzero Jacobian c, or after adjoining its inverse, the FULL affine coefficient ideal is therefore (1), by the Nullstellensatz. Its actual initial ideal is (1) under every monomial order and its quotient Hilbert function is zero. Variable c without inversion retains bracket-zero controls and is a different problem.

This is a theorem-based observation, NOT a CAS Groebner/Hilbert computation or a new unit certificate. Initial forms of only the displayed generators, or unsaturated homogenizations retaining infinity components, would change the experiment. No such substitution or kappa-saturation was performed. The checker's monomial counts (35,70),(25,49),(18,34) are input sizes, not Hilbert functions. The assigned hilbert lane is untouched.

No universal ingredient with a proved plane contradiction was obtained. The coordinate-flexible fiber and general family-necessity assertions remain unproved, not refuted. This lane stops with the exact countercontrols and (P); it does not assert exhaustion of every possible CX property or restart the recurrence programme.

## Evidence and provenance

Run `python check.py` and `python check_quartic.py` with SymPy. There are 74 and 29 named exact assertions respectively. Each ran in two fresh processes with byte-identical JSON outputs under SymPy 1.14.0. These supplement the paper proofs and are not independent review, formal verification or JC2.

Map sources: Gao, arXiv:2608.00222v1, Sections 3.4--3.5 and Appendix A.2, https://arxiv.org/html/2608.00222v1 . Both maps' formulas and identities used here were independently checked. Resultant context: Tao, 21 July 2026, https://terrytao.wordpress.com/2026/07/21/a-digestion-of-the-jacobian-conjecture-counterexample/ . Arithmetic: Moskowicz, arXiv:1810.08202v2, Theorem 1.1 and the repository's aligned-chart intake, https://arxiv.org/html/1810.08202v2 . Stabilization prior-art context: de Bondt--Yan, arXiv:1304.0634, https://arxiv.org/abs/1304.0634 . The displayed elementary stabilization proof does not invoke a theorem from that paper. No external proof prose or code was copied; no historical priority is claimed.
