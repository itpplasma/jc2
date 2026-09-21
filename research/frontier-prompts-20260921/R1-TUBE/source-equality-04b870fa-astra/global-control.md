# A global smooth-normalizer control with an exact volume form

21 September 2026. GPT-6 Astra Pro. **AUTHOR-PROOF; independent review pending.**
Main checked before writing: 5d564e3acbde6ae5f878d46c070e2c7e794c2da1.
The comparison from the previous checkpoint changes no direct input to this packet.

## EXACT TARGET / RESULT

Test the proposed replacement: smooth affine Y, an open affine plane X, a single missing affine line M, Pic(Y)=Z[M], positive canonical class (e-1)[M], and even a globally exact regular two-form restricting to the constant volume form on X should force a contradiction.

That implication is FALSE. The following explicit family realizes all those surface/form conditions for every odd e>=3. A separate explicit finite map Y->A2 is also supplied, but its restriction to X is NOT Keller. Thus the missing requirement is the SIMULTANEOUS two-function realization of the required volume form by the original finite map with no source critical points. We do not declare the countercontrol a source for local-normalizer.md, a canonical R1 curve, or a JC2 counterexample.

The construction and proof below are independent of an affine-surface classification theorem. Complements of ample sections on ruled surfaces are classical; no novelty for the surface family is claimed. The exact role of its differential form in this source test remains NOVELTY-UNRESOLVED.

## 1. The affine surface and its unchanged open plane

For an integer k>=2 let S=P1_x times P1_z. Let D be the graph of the degree-k map z=x^k, and set

    Y_k=S minus D,
    M=Y_k intersect {x=infinity},
    X=Y_k minus M.

D is a smooth rational curve, since its first projection is an isomorphism. Its divisor class is (k,1). The Segre map after the degree-k Veronese map in the first factor embeds S using O(k,1); D is a hyperplane section in this embedding. Its complement is consequently closed in the complementary affine chart, so Y_k is affine. It is smooth as an open subset of S.

On x finite the graph complement has coordinate

    y=1/(z-x^k).

This identifies X with A2_(x,y), including y=0: its inverse has projective second coordinate

    z=[x^k y+1:y].

These two homogeneous entries do not vanish simultaneously. The omitted graph point corresponds to the point at infinity for y on each fibre, not to a removed affine point. Also M is the fibre at x=infinity with its unique graph point removed, hence M is an affine line. This is a literal open immersion A2->Y_k, not a birational equivalence in place of one.

Put u=1/x on the other base chart and define the fibre coordinate

    w=-z/(1-u^k z),   z=-w/(1-u^k w).

For each finite u this is a projective linear fibre change taking its graph point to infinity, so (u,w) is an A2 chart. On the overlap the complete transition is

    x=u^(-1),   y=u^(2k)w-u^k.                           (1.1)

Here M is u=0. No other charts or omitted points are required: the two base charts cover P1.

## 2. Picard group and the canonical class

Write F_x and F_z for the two fibre classes on S. Then

    Cl(S)=Z F_x plus Z F_z,   [D]=k F_x+F_z.

Restricting divisors to Y_k gives Cl(Y_k)=Cl(S)/Z[D]. The removed divisor is irreducible, and the coefficient of F_z in [D] is one; therefore

    Pic(Y_k)=Cl(Y_k)=Z[M],   [F_z]=-k[M].                 (2.1)

The equality Pic=Cl uses smoothness. Since K_S=-2F_x-2F_z,

    [K_(Y_k)]=(2k-2)[M].                                (2.2)

In particular, putting e=2k-1 gives precisely (e-1)[M], with e any odd integer at least three. This value of e is a comparison with the equality-case CANONICAL coefficient; it is not claimed to be the ramification index of every map on Y_k.

Euler additivity gives chi(Y_k)=4-2=2=chi(X)+chi(M). Neither this identity nor (2.1) contradicts the smooth affine geometry.

## 3. A globally regular and exact two-form

On X take the original plane volume form omega=dx wedge dy. Equation (1.1) yields

    omega=-u^(2k-2) du wedge dw.                         (3.1)

This is regular on the whole second chart and has exactly divisor (2k-2)M. It has no other zero, since dx wedge dy never vanishes on X.

Moreover the plane primitive lambda=-y dx transforms as

    lambda=(u^(2k-2)w-u^(k-2)) du.                       (3.2)

It is regular on the second chart for every k>=2. The two expressions agree on the entire overlap, so lambda is a GLOBAL regular one-form on Y_k. Direct exterior differentiation gives

    d lambda=omega.

Thus not even exactness of the regular two-form supplies the missing source obstruction. The pullback of the target volume in an actual Keller finite normalizer is exact, but having some such exact form on an abstract smooth extension of A2 is weaker than realizing it as dP wedge dQ for two global functions defining the intended finite map.

The boundary k=1 is not hidden: the displayed expression (3.2) contains -du/u. We make no assertion that this particular primitive is regular for k=1, and do not infer nonexistence of every other primitive merely from that pole.

## 4. An explicit finite map and why it is not the desired source

The polynomial on X

    W=x^(2k)y+x^k

is exactly the regular coordinate w in the second chart by (1.1). Also y is regular there. Hence

    Pi_k:Y_k -> A2,    Pi_k=(y,W)                        (4.1)

is a global morphism.

It is proper. To verify the boundary rather than assume this from affineness, use the projective surface S. At a point of D with x finite, the formula y=1/(z-x^k) has a genuine pole, so no point above that boundary point in the closed graph of Pi_k can have finite y. At the remaining point of D, use (u,v)=(1/x,1/z). The identity

    W=-1/(v-u^k)

holds in a neighborhood of that point. Its denominator vanishes at (0,0), so no point above it in the closed graph can have finite W. These assertions can equivalently be checked in any valuation centered at the respective boundary point: the indicated denominator is in the maximal ideal and the numerator is a unit. Therefore the part of the projective graph above A2 has no boundary points and equals Y_k. This proves properness.

All fibres are finite. For y not zero they lie in X and satisfy

    y x^(2k)+x^k-W=0.

For y=0, there are the finitely many roots of x^k=W in X and the one point with coordinate w=W on M. Proper and quasi-finite implies finite. A general nonzero y and general W give 2k distinct roots, so the field degree of (4.1) is 2k.

Nevertheless this is NOT a Keller extension. In the (x,y) plane, with target-coordinate order (y,W),

    det D Pi_k=-k x^(k-1)(2x^k y+1).                    (4.2)

For example it vanishes at the actual affine source point (x,y)=(1,-1/2). In the (u,w) chart,

    det D Pi_k=k u^(k-1)(2u^k w-1),                     (4.3)

so its normal ramification index at M is k, not 2k-1. Its pullback volume has additional critical divisors inside X and is NOT omega from (3.1). The two regular global functions in (4.1) therefore do not satisfy the required source equation.

This strengthens the control from a merely abstract smooth surface to a smooth affine surface with a specified finite target map. It does not match the actual source's field degree, complete branch divisor, local normalizer, or source Jacobian. Those differences are explicitly the separating premises, not unverified conclusions about a Keller source.

## 5. What the proposed repair now must prove

The valid author results in proof.md and local-normalizer.md retain the ORIGINAL finite map, its unique missing prime, the particular cusp model, and its actual alternating/symmetric monodromy. This control does not refute them. It refutes only dropping that simultaneous map data and claiming a contradiction from smoothness, one missing affine line, Picard/canonical class, an exact regular plane-volume extension, or the existence of an unrelated finite map.

The remaining source task is to rule out, or exploit, the ORIGINAL two global functions P,Q satisfying

    dP wedge dQ=constant times dx wedge dy on X=A2,
    pi=(P,Q) finite on the same Y,
    div(dP wedge dQ)=(e-1)M,

with its forced finite local and original infinity data. No such impossibility theorem is established here. Equations (4.2)--(4.3) show concretely where the natural finite-map candidate fails, rather than recycling a locally valid map as a JC2 counterexample.

## 6. Exact computation and review

Companion check_global_control.py verifies the rational chart inverse, the global W coordinate, both Jacobians and their chain rule, the glued primitive, its exterior derivative, and the distinction between the canonical comparison value e=2k-1 and the actual normal index k of Pi_k. It tests k=2,...,12 and six deliberate mutations. The symbolic all-k proof is above; no finite exhaustion is claimed.

An initial test used SymPy cancel without bringing a nested rational expression over a common denominator, and falsely failed the first identity. It was repaired by together followed by cancel; all subsequent reported checks use that exact version. This was a normalization issue in the checker, not an altered chart formula. The paper, geometry, and application still require fresh independent reconstruction. No shared PLAN/graph status is promoted.