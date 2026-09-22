# E = 1, mu = 8: cusp curve u nodal cubic with a shared (2,3) place is dead (central meridian)

Card (Opus author, 22 September 2026, base 1f349c41):
- Configuration (excess-one section 8): W = Gamma_0 u Gamma_1, Gamma_0 a cuspidal (2,3) curve (the singular branch beta, m = 2), Gamma_1 a nodal (2,3) cubic (m_1 = 4), sharing the place [0:1:0] at infinity with distinct kappa; mu = 8.
- Computation: on the generic stratum (cusp, node of Gamma_1, 6 transverse mutual nodes), pi_1(C^2 \ W) = Z x B_3 with the Gamma_1 meridian generating the central Z. Two curves and two projections agree (ZvK + GAP Tietze, low-index counts [1,3,5,9,7,28]).
- Theorem K: no admissible rho exists for any position in this family, generic or degenerate. The kill is uniform over the family and comes from the first step of the test: a central meridian in a transitive group has no fixed sheet, but (B) forces the 4-cycle meridian of Gamma_1 to fix 4 sheets. Equivalently, the node of Gamma_1 needs two conjugate Gamma_1 meridians with disjoint supports, and a central meridian equals its conjugates. T1-T3 are never reached, and there is no survivor and no counterexample.
- Oracle: search.py enumerates every rho of the unsimplified 4-generator ZvK presentation into S_8 with the forced cycle types (4 1^4 on Gamma_1, 2 1^6 on Gamma_0). It finds 30 homomorphisms up to conjugacy, 0 of them transitive. The count 30 matches the Z x B_3 prediction (6 transpositions on the 4 fixed points: 6 equal pairs + 24 braid pairs).
- Degenerate positions: Lemma D (flattened degeneration) transfers the kill. rho factors through the branch-flattened group Q, which is a quotient of the generic pi_1.
- Status: AUTHOR-PROOF (Theorem K, Lemma D); pi_1 and search EXACT-COMPUTATION-SCOPED on the two generic curves (run_all.sh, 20 s, log computations.log).
- Depends on: excess-cost L1, L2 (AP), (B) fixed sheet; excess-one S1, S3 (k_{j0} = nu = 1, AP); topological constancy of pi_1 on the equisingular stratum with fixed infinity (standard).
- Scope/limits: this family only. The general mechanism (Lemma C) kills every W in which a component meridian with a fixed sheet is central in pi_1(C^2 \ W), e.g. Oka-Sakamoto splittings with a factor Z.
- First gap: E = 1 classes whose pi_1(C^2 \ W) has no central component meridian: W = Gamma_{j0} with m <= mu/2 (s_1 >= m-2), or reducible W whose Gamma_1 has a nonabelian complement or a non-split union.

## 1. Curves (curves.sage)

Gamma_j = (p_j(t), q_j(t)) with deg p = 2, deg q = 3, kappa_j = lc(q)^2/lc(p)^3. It is cuspidal iff the odd part of q is ct^3 after centring p, and nodal otherwise.
- gen:  Gamma_0 = (t^2, t^3) (y^2 = x^3, kappa 1); Gamma_1 = (-t^2+2, 2t^3+t^2-3t+1) (kappa -4, node (1/2, 5/2)).
- gen2: Gamma_0 = (t^2, t^3); Gamma_1 = (t^2+1, 3t^3-t^2+2t-2) (kappa 9, node (1/3, -4/3)).
Census (exact, QQbar): 8 singular points, Jacobian scheme length 9 = cusp (2) + node of Gamma_1 (1) + 6 mutual points (length 6 = 9 - 3, since distinct kappa gives local intersection 3 at infinity). Hence all mutual points are transverse and avoid the cusp and the node: this is the generic stratum.

## 2. Complement group (bm.sage, zvk.sage, check_G.g)

The vertical projection has 4 strands (2 per component) and 9 braids. The exponent sums are 1 (vertical tangency of Gamma_1), 3 (the cusp is the branch point of x on Gamma_0), and 2 seven times (node + 6 mutual). Our ZvK relators x_i^b = x_i (right Artin action, self-tested in zvk.sage) go to GAP:
- H_1 = Z^2. IsomorphismSimplifiedFpGroup gives <f1,f2,f3 | [f1,f2], [f1,f3], f3f2f3 = f2f3f2> = Z x B_3. The fibre meridians map to f1, f2, f3, f1 for components (Gamma_1, Gamma_0, Gamma_0, Gamma_1), for both gen and gen2.
- Second projection (x,y) -> (x+y/7, y), 6 strands, 11 braids: the same simplified group, all three Gamma_1 fibre meridians map to the central f1, and the low-index counts are equal.
This is the Oka-Sakamoto shape pi_1(C^2\Gamma_1) x pi_1(C^2\Gamma_0) = Z x B_3.

## 3. Lemma C (central meridian kills)

Let rho: pi_1(C^2 \ W) -> S_mu be transitive and let the meridian gamma of a component be central with rho(gamma) != 1 having a fixed sheet. This is impossible.
Proof. rho(gamma) centralizes the transitive group G = rho(pi_1). If g fixes sheet i, it fixes G.i = all sheets, so rho(gamma) = 1. QED.
Here Gamma_1 has k = nu = 1 and m_1 = 4 (excess-one S1, S3 and the budget 7 = 2 + 4 + E). By L2 its meridian acts as 4 1^4. It is nontrivial and fixes 4 sheets, so Lemma C applies. (Second route: at the node of Gamma_1 the two branch meridians are conjugate, and L1 at their two Z_1-points forces disjoint supports. Central means they are equal, so the 4-cycle would be disjoint from itself.)

## 4. Lemma D (degenerate positions)

Family: pairs (Gamma_0 cuspidal, Gamma_1 nodal) of (2,3) curves with distinct kappa. This is a Zariski-open subset of an irreducible parameter space, and the generic stratum of section 1 is dense in it. Take any member W_0 and a nearby generic member W_t. Fix small balls B_p around the singular points of W_0 and set U = C^2 minus (W and the open balls). Distinct kappa keeps the intersection at infinity equal to 3, and the cusp and the node stay finite, so U and the boundary links are isotopic for W_0 and W_t. Inside B_p, each component is equisingular (its cusp or node only moves). So W_t cap B_p and W_0 cap B_p have the same branch discs D_i, up to isotopy rel boundary.
Branch-flattened group: Q(W) := pi_1(U) *_{pi_1(boundary)} prod_p prod_i pi_1(B_p \ D_i). The ball group maps onto the product, because the meridians of D_i generate each factor and die in the others.
(i) An admissible rho_0 of W_0 factors through Q(W_0). By L1 every Z-orbit over p sees only pi_1(B_p \ C_x) for its own branch, and source sheets are trivial. So rho_0 on G_p factors through the product. This includes p0, where beta gives B_3, and any point where Gamma_1 meets the cusp (S5).
(ii) Q(W_0) = Q'(W_t), the same amalgam built from the same balls. It is a quotient of pi_1(C^2 \ W_t) = pi_1(U) *_{boundary} pi_1(B_p \ W_t) (van Kampen), and the quotient map preserves the component meridians.
(iii) The Gamma_1 meridian is central in pi_1(C^2 \ W_t) (section 2), hence central in Q(W_0) and in rho_0's image. Lemma C kills rho_0.
Covered: tangencies of any order between Gamma_0 and Gamma_1, Gamma_0 through the node of Gamma_1, Gamma_1 (a smooth branch or its node) through the cusp. QED Theorem K.

## 5. Oracle (search.py; independent of Tietze and of Lemma C)

The oracle parses the unsimplified relators of G_<kind>.g. It fixes the first Gamma_1 image as a representative 4 1^4, then runs over all 420 elements of that class for the second Gamma_1 strand and all 28 x 28 transpositions for the Gamma_0 strands. It checks every relator and then transitivity.
| curve | relators | homomorphisms | transitive |
|---|---|---|---|
| gen | 22 | 30 | 0 |
| gen2 | 21 | 30 | 0 |
Behavioural check: Z x B_3 predicts exactly the rho with x4 = x1 = (1234), and x2, x3 transpositions commuting with (1234), i.e. inside {5,6,7,8}, equal or braid-related: 6 + 6*4 = 30. The oracle reproduces 30.
Local tests (cusp S_3, disjoint supports at the 7 nodes) and T1-T3 are not needed, since transitivity already fails.

## 6. Controls and scope

- Fold-cusp W and PP: their meridians are full cycles or have no fixed sheet at a central position. Lemma C uses (B) only through the fixed sheet, the same step that kills RK G1. The 3D control is not touched: the input is the planar complement group.
- Same kappa (NN fails) and other infinity data are outside this family. They change pi_1 at infinity, and Lemma D does not transfer to them.
- Uniformity: every position of this configuration family, by a single mechanism. Beyond it, Lemma C kills any W where some component with a fixed-sheet meridian splits off as a central Z (for example Oka-Sakamoto generic unions with a component of abelian complement). Surviving E = 1 classes need a non-central Gamma_1 meridian: W = Gamma_{j0} with m <= mu/2, or unions where each ramified component with m_i >= 2 fails to split centrally.

Reproduce: ./run_all.sh (about 20 s). sha256 prefixes: curves.sage b394cbfb, search.py e365ee14, check_G.g c725daf1, zvk.sage 55c87f25, bm.sage 1bbb6985.
