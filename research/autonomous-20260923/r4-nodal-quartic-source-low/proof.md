# Nodal (2,4) partner of the R4 cusp: SE application candidate

**Status:** AUTHOR-PROOF with an EXACT-COMPUTATION-SCOPED presentation input; no independent review. The topology computation uses one Sage/sirocco engine in two projections. The second projection is corroboration, not an independent topology oracle. The symbolic geometry oracle is independent of ZvK, but checks geometry only. No promotion is claimed.

**Base:** `53cf1978c801f8b4d43b9276d4b0f0bab1cd9a12`. Exact owned patch and dependency hashes are in `freeze.json`.

**Implication Q24.** Let an actual plane Keller map have exactly two irreducible ramified components. In one common polynomial target frame suppose the first is D={x²=y³}, and the other has a birational polynomial normalization of coordinate degrees deg x=4, deg y=2 with all individual affine branches smooth. If the partner is singular, it cannot be the complete second active component. Arbitrary affine mutual contacts and arbitrary finite normalizer Y are allowed. The smooth-partner case is already reviewed elsewhere.

The original carrier is the plane Keller source and its full finite normalizer, not the target curve by itself. The immediate consumer is R4 at mu=11, where reviewed R1/R2 and the Orevkov 5.2 adapter supply exactly two active components, D this cusp, and every D' branch smooth. We remove the prior smooth-partner restriction for coordinate degree type (2,4); we do not normalize general partners into that type. The same implication is useful in the corresponding two-active R7 cell without fixing mu.

**Decisive checkpoint:** compute one marked complement presentation, then prove it represents every generic translate in the precise connected family. These are separate obligations, supplied in sections 3 and 2 respectively. The first presently unreviewed bridge is the exact global ZvK presentation, together with the new family applicability argument; neither is covered merely by the older SE review.

## 1. Complete geometric normal form and cheapest tests

An affine change of normalization parameter puts the quadratic y-polynomial in the form y=s²+F; this does not change the target frame or the cusp. Then

    x=A s⁴+B s³+C s²+D₁ s+E,  y=s²+F,   A≠0.                 (1)

Here D₁ is a scalar coefficient, not the cusp curve. Two distinct parameters mapping to the same point must be s and −s, with s≠0. Their x-difference is 2s(Bs²+D₁). The normalization derivative can vanish only at s=0, where x'=D₁. Consequently:

* If B D₁≠0, the map is an immersion and has exactly one double point, at s²=−D₁/B. Its two tangent vectors have determinant 8D₁s≠0. It is an ordinary node and no other affine singularity exists.
* If B=0,D₁≠0, the map is injective and immersive; indeed x−A(y−F)²−C(y−F)−E=D₁s, so the image is smooth. This is the already excluded smooth case.
* If B≠0,D₁=0, the image at s=0 has a singular individual branch: after subtracting its even terms the local pair is (Bs³,s²). The reviewed smooth-branch adapter forbids it.
* If B=D₁=0, the displayed parametrization factors through s² and is not birational; its image is a smooth graph. It is not a degree-(4,2) normalization.

Thus the entire singular smooth-branch degree-(4,2) class is precisely (1) with A B D₁≠0. No tacnode or higher-node sub-stratum is being omitted in this degree class.

At q=[1:0:0] use u=y/x, v=1/x and tau=1/s. For D the local equation is v=u³. For (1), ord(u)=2, ord(v)=4, and

    v−A u²=(x−A y²)/x²=(B/A²) tau⁵+O(tau⁶).

Hence the partner's infinity branch has Puiseux type (2,5), and its contacts with L∞ and D are respectively 4 and 4. The cusp D is smooth at q with contact 3 with L∞. There is exactly one point at infinity for each polynomial normalization. All these data persist under every affine translation of D'. In particular SE condition (A) holds at every position: the mutual contact is ord(v−u³)=4. Bezout gives 12−4=8 affine intersections counted with multiplicity, so a mutual affine point always exists.

The fibre-length budget does not by itself exclude the partner: its one node contributes two smooth branches of index two, of length four, within mu=11. We therefore move to the global complement condition rather than declaring a local budget contradiction.

## 2. Family-wide transport, distinct from the sample computation

Let T={(A,B,C,D₁,E,F) in C⁶ : A B D₁≠0}. It is smooth and irreducible. Put

    h(s)=x(s)²−y(s)³.

It has degree eight with leading coefficient A². Let U be the open subset on which h is squarefree and neither node preimage s²=−D₁/B is a root of h. The latter is a resultant nonvanishing condition after clearing powers of B. On U:

* the eight roots of h give eight distinct image points, because the only possible identification of normalization points is the excluded node pair;
* each intersection with D is at a smooth point of both components and is transverse. A root at the cusp of D would give h'=0, and a nontransverse intersection likewise gives h'=0;
* the partner has its one ordinary node, disjoint from D; the cusp of D is disjoint from D'; there are no other affine singularities of the union;
* the three-branch projective germ at q, including L∞, has constant individual types and pairwise contacts: (D,L∞)=3, (D',L∞)=4, (D,D')=4.

Section 3 supplies a point of U, so U is nonempty. A nonempty complex Zariski-open subset of irreducible smooth T is connected and path connected. This does not assert that there are no discriminant hypersurfaces: those hypersurfaces are removed, and paths can go around them. Along U the projective divisor D∪D'∪L∞ has exactly the singularities just enumerated, with constant embedded topological germ types, and fixed component labels. Using the same quoted equisingular-projective-family triviality input as reviewed CP and the reviewed cubic-pair application, its complements are locally topologically trivial along U. Transport along a path therefore identifies complement groups preserving the two component meridian conjugacy classes. Braiding the eight moving nodes causes no problem for these component labels or their normal closures.

This is an application of the existing equisingular transport input, not the false assertion that constant total Milnor number alone always proves global triviality. Compactifying and including L∞, enumerating all affine singularities, and fixing the full infinity germ are essential. Reference scope: `research/coord-20260922/bb6-shared-end-cubic-pairs/review-luna/review.md`, the paragraph beginning “For (B)”; and `research/coord-20260922/bb5-shared-end-product/review-luna/review.md` for the reviewed SE theorem. No broader topological statement is needed here.

For every fixed point of T, generic translations of D' enter U. Translation keeps A,B,C,D₁ fixed and varies E,F freely. Generic translations of two distinct plane curves meet transversely away from their finite singular loci (the same transversality input used by SE). The intersection number stays eight by section 1. Equivalently the conditions defining U exclude exactly nontransversality, the cusp coincidence, and node coincidence in this translation slice. Therefore proving commuting meridian normal closures at one point of U proves SE's generic-translation condition (B) for every fixed nodal curve (1). This last slice statement is necessary: nonemptiness of U alone would not ensure that every fixed translation slice meets it.

## 3. Frozen exact sample and its limits

Choose A=B=D₁=1, C=0, E=1/5, F=2/7. The partner is the (1/5,2/7) translate of

    (x−y²)²−y(y+1)²=0.

The independent symbolic geometry calculation gives

    h=s⁸+2s⁷+2s⁵+(54/35)s⁴+(2/5)s³+(37/49)s²+(2/5)s+143/8575,
    gcd(h,h')=1,  h mod (s²+1)=15473/8575≠0.

Thus this point is in U. `geometry.py` also checks the generic collision and tangent identities; a cusp mutation D₁=0 and the smooth B=0 control distinguish the required geometric hypotheses. Its initial run failed on a syntactic expanded-versus-factored expression comparison; the corrected equality subtracts and expands both sides. The final run passes. That failure did not supply any evidence.

`check.sage`, SageMath 10.9, uses QQ coefficients and `fundamental_group_arrangement`, with projective=False. Direct projection returns the marked presentation

    <a,b,c | a⁻¹ b a b⁻¹, c b c⁻¹ b⁻¹, c⁻¹ a⁻¹ c⁻¹ a c a>,
    D-meridians: a,c;  D'-meridian: b.

Every generator is a meridian of exactly one of the two components. The first two relators say b commutes with a and c. Hence b is central; the subgroup generated by a,c is normal, and the two meridian normal closures commute. In fact the third relation is the braid relation cac=aca, giving B₃×Z, but only commutation is consumed.

A second run after the invertible rational substitution (x,y)↦(x+3y/11,y+2x/13), whose determinant is 137/143, returns

    <a,b,c | b⁻¹ a b a⁻¹, c b c⁻¹ b⁻¹, c⁻¹ a c a c⁻¹ a⁻¹>.

Again b is the D' meridian and central; the additional listed D meridian is a word in the displayed group and does not alter the normal-closure conclusion. The direct and changed-projection resultants have degree eight and are squarefree. Both bounded calls exited zero within 120 seconds. Full compact outputs are in `direct.log` and `oracle.log`.

The two runs use the same engine, so they do not amount to an independent proof of its global monodromy output. No search over finite quotients, anonymous action, or claimed Keller map is involved. Independent reconstruction of this presentation is an appropriate review target. If that input is withheld, sections 1–2 and the conditional SE consumer below remain valid; Q24 then has the single explicit missing global-presentation input, rather than being silently promoted.

## 4. Actual-source consumer and hostile controls

Given the presentation input and the family transport, (B) holds. Section 1 gives (A) and an affine mutual point. Reviewed Theorem SE now excludes an actual plane Keller source whose complete ramified support is D∪D'. Its deformation step retains the source-local disjoint-support property from Theorem A, and applies to all nongeneric actual affine contact strata. We do not need to enumerate those actual strata again: only the generic translate enters section 2, exactly as SE requires.

At R4 mu=11, reviewed R1/R2 force E(3,2) over D and E'(2,1) over D', with no other missing components; reviewed Orevkov 5.2 excludes singular individual branches of D'. Consequently Q24 would close every singular nodal (2,4) partner in the fixed cusp frame. It says nothing about (3,4), larger partner degrees, or mu≥12 configurations without the exact two-active support hypothesis.

Information beyond the closest control is the actual global complement group for the nodal quartic family. The old smooth-partner coordinate-fibre proof does not extend, because D' is nodal and is not a regular coordinate fibre. No claim of trivial pencil monodromy for that singular fibre is made. Parallel parabolas fail SE (A), while the order computation above certifies (A). Non-Keller ramified covers can realize target curves or abstract actions without the source-local factorization; they do not contradict Q24. The three-dimensional control in `docs/control-normalization.md` has a branch surface, not this plane-curve complement or the reviewed plane-source Theorem A factorization. Thus this argument does not imply invertibility of that control.

The owner returns this frozen packet for fresh review. No PLAN, graph, registry, route ledger, branch, index, or remote publication was changed. Unrestricted JC2 remains open.
