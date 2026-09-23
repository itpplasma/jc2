# Nodal second component: exact missing-place budget and global control

23 September 2026. AUTHOR-PROOF; no independent review yet.
Owner: row8c_nodal_second_component_astra_low. Mode: FALSIFY after the positive route reaches its missing producer. No h19 exclusion or authority update.

## Target and surviving gap

The target was exclusion of the NQ/TD h19 triples (1,2,1),(2,0,2), on the original source Spec C[f,u] and the same-morphism NQ reconstruction. The reviewed E2 adapter gives exact u-degrees (4,6),(6,9). The reviewed nodal normal form is F|L0=(u²,u³+eta*u), eta nonzero. With g=y²-x(x+eta)², g(F)=fH, H(0,u)=-kappa(u²+eta). The residual curve D=V(H) is closed and reduced, intersects L0 twice transversely, and each normalized component maps unramifiedly to the normalization A1_t of g=0.

The proposed implication tested here is that these global curve properties, possibly augmented by a degree-two function f with precisely the two simple zeros, force the normalization map to be proper or give an Euler-characteristic contradiction. It is false. The explicit control below satisfies all these curve properties on a smooth affine surface with an everywhere étale map. It is NOT the original plane and does NOT satisfy the NQ source carrier or its constant-coordinate-Jacobian hypothesis. The result retires only a proof using the listed weaker properties.

The decisive plane-specific input still missing is a restriction on finite-target places at infinity of D derived from the full original C[f,u] source and its marked NQ boundary. The fact that the image of a line in a surface is a divisor supplies H, but does not supply that restriction. The three-dimensional normalization control has no such line divisor and is not asserted to satisfy this carrier.

## 1. Exact budget for an actual normalized component

Let T be a connected smooth affine curve and t:T -> A1 a nonconstant unramified morphism. Complete it smoothly to bar T and extend t to a finite morphism bar t:bar T -> P1 of degree n. Let B be the points of bar T\T mapping to finite values, and let e_b be their ramification indices. Then

    chi(T) = n - sum_{b in B} e_b.                  (1)

All points above infinity are absent from T. Write their number as r. Their total ramification contribution is n-r. There is no ramification inside T; all finite ramification is at B, with contribution sum_B(e_b-1). Riemann–Hurwitz therefore gives

    2-2g = 2n-(n-r)-sum_B(e_b-1).

Subtracting r+|B| proves (1). In particular, replacing chi(T) by n assumes B empty; unramifiedness alone does not justify that step. For the actual NQ residual, images of the points B lie in the nonproperness set of F, precisely as in the prior Proposition N(iv). Neither the two intersections with L0 nor the E2 u-degree adapter bounds this sum without further boundary information.

## 2. A globally étale affine-surface control

Use X=Spec C[c,c^(-1),u], and define

    P=u²+c+2/3, Q=u³+(3/2)c*u,
    F=(P,Q), f=c+2/3, L={c=-2/3}.

The Jacobian in c,u is (3/2)c, an invertible regular function on X, so F:X -> A2 is everywhere étale. L is a complete affine line and

    F|L=(u²,u³-u).

Set g(x,y)=y²-x(x-1)². Direct polynomial expansion gives g(F)=fH with

    H=-(36c²+27c*u²-24c-18u²+4)/36.

Consequently H|L=u²-1. Thus D=V(H) meets L at u=±1 transversely, exactly as required by the node pullback identity (here J|L=-1 and eta=-1).

The normalization of D is explicitly

    T=Spec C[z,z^(-1),(z²-2)^(-1)],
    c=(2-z²)/3, u=(2z-2/z)/3,
    t=-(z+2/z)/3.                                  (2)

Substitution gives H=0 and F(c(z),u(z))=(t²,t³-t). To verify that this is the normalization rather than just a parametrized branch, observe that z²=2-3c and 3uz=2z²-2. Thus z is integral over the coordinate ring of D, and generically z=(2-6c)/(3u). Moreover z^(-1)=z-(3/2)u and (z²-2)^(-1)=-(3c)^(-1). The ring displayed in (2) is therefore finite and birational over that of D, and is normal. The curve H=0 is irreducible: as a quadratic in u over C(c), its required square is

    u² = -4(3c-1)²/[9(3c-2)],

which has an odd pole at c=2/3 and is not a square. Localization at c preserves irreducibility.

The map t has derivative (2-z²)/(3z²), which never vanishes on T. It is degree two. Its two finite-target omitted points z=±sqrt(2) both have index two; z=0 and z=infinity lie over infinity with index one. Thus chi(T)=-2 and (1) reads -2=2-4. There is no contradiction.

The line function restricts to

    f=(4-z²)/3.

On T it has exactly two simple zeros, z=±2; their images on D are the two intersections with L. On the complete normalization P1 it even has degree two, with its only pole at infinity. Hence adding this strong pole bound on f does not force properness of t.

D has its ordinary node at c=1/3,u=0, with normalization points z=±1; these remain in T. The node maps to the target node. The two L intersections lie at z=±2 and lift the opposite branches, since t(2)=-1 while u(2)=1, and signs reverse at z=-2. Thus the control retains the global residual node and branch exchange, not merely local intersection multiplicities.

## 3. What this adds, and what it cannot establish

The older fold control fails global unramifiedness at c=0. Removing that divisor upgrades it to an actual everywhere étale morphism on an affine surface, with a closed residual curve and global unramified normalization. This is a new calibration of Proposition N(iv), not a new Keller candidate. X has the nonconstant unit c, so it is not A2; its Jacobian is a unit but not a nonzero constant in the displayed c,u coordinates. The formal square-root change of the earlier control does not turn X into the original polynomial plane.

No conclusion is drawn about the admissibility of the missing finite-target places on a true NQ compactification. The E2 adapter bounds u-degree but does not itself identify the branches of g(F) at each marked boundary intersection; cancellation in P³-lambda Q² is central there. In this normal form that key root restricts to -eta*u²(2u²+eta), but a restriction along L0 does not determine the omitted places. A positive continuation must compute those places from the full same-source boundary, or supply another global polynomial-source invariant.

The two h19 triples, the band 19<=h_N<=28, production of NQ, and JC2 remain OPEN. Escalation to a fresh Max attempt is appropriate for that missing producer; no additional finite-jet or Euler-only scan is justified by this packet.

## Pinned dependencies

- research/autonomous-20260923/row8c-h19-first-survivor-low/{proof.md,review-luna/review.md}
- research/autonomous-20260923/row8c-nq-e2-adapter-low/{proof.md,review-luna/review.md}
- research/coord-20260922/bm1-r8c-b1-degree-two-line/proof.md, especially Proposition N and the fold control (author-level input; all new control calculations are proved here).
- docs/control-normalization.md for the dimension-three calibration.
