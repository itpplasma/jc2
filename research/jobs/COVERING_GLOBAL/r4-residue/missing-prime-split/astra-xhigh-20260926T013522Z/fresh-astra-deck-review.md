VERDICT: PASS
REVIEWED SCOPE: Uniform conditional group/source restriction for COVERING_R4_RESIDUAL.
FIRST BAD BRIDGE: None within the stated conditional scope.
REPLACEMENT ARGUMENT: None required; the non-Galois inertia adapter is made explicit below.

Frozen candidate and integrity

- Base: `8d79d4c75b1371c08145689836c485408e20c8ab`.
- Candidate: `deck-review/result.md`, SHA256 `2a3971a6969c9c2bf9828b700ad04c0118a1e1d6eb7975cbf1fa6b1d26431045`.
- Patch SHA256: `5c3d9a7b31ae58653f1e57f6437017eabb59ae038949ace8bf5dfbacb339490d`.
- Oracle SHA256: `52b45188963c8a11ef05288e8c515e9b4d0c83917da8451819998e97e74a4746`.
- Packet root: `/tmp/jc2-astra-xhigh-20260926T013522Z-_xuc4uq9/lead-2/deck-review`.
- All eleven preserved input snapshots match `freeze.json`; the ten base-revision inputs also match `git show` at that base. The remaining input is explicitly a worktree snapshot.
- The patch's two added-file payloads reproduce the frozen candidate and oracle exactly. Its uncommitted status is not a reproducibility defect.

Exact premises and conclusion

Use the unchanged actual complex polynomial Keller source X=A², target T=Spec R=A²,
K=Frac R, L=C(x,y), μ=[L:K], and full finite normalization π:Y=Spec A→T.
The original source is the specified open X⊂Y. In the imported notes, their U is this X and their normalization X is this Y.
Accept conditionally BUDGET §1: M=Y\X is empty or a pure curve with finitely many pairwise disjoint components E_i.
Accept conditionally QS(a),(b): each reduced E_i≅A¹, and Y is smooth everywhere along every E_i with e_i=1.
These are named source results on this same normalization, not independently certified by this review.
Let n₁ count ALL such e_i=1 components, irrespective of shared target images, and H=Aut_K(L).
Then |H| divides gcd(μ,1+n₁), the setwise stabilizer of M in H is trivial,
and every h≠1 sends some index-one missing prime to a generically retained prime over the same target curve.
No assertion here assumes that every deck transformation preserves X.

EVIDENCE: independent derivation in dependency order

1. Extension and generic divisibility.
An automorphism fixing K fixes R, and carries an element integral over R to another such element.
Its inverse does the same, so it preserves A and uniquely gives an automorphism of Y over T.
Conversely a T-automorphism of integral Y induces a K-automorphism of its field L.
Strictly, pullback reverses composition; composing with inversion gives the group identification, with no effect on any assertion here.
Since L/K is finite separable, H is finite. On the μ K-embeddings L→K̄ it acts by precomposition.
If an embedding satisfies σ∘h=σ, its injectivity gives h=1. Thus all orbits have |H| elements and |H| divides μ.

2. The entire étale locus, including exceptional closed points.
Let V be the étale locus of π in Y. It contains X because the original map is Keller.
At any z∈E_i with e_i=1, QS gives a smooth surface germ; disjointness lets us remove all other E_j from a neighborhood of z.
The determinant J of dπ is a nonzero regular/holomorphic function after trivializing the two canonical bundles there.
It is invertible off E_i. At the generic point of E_i, characteristic-zero separability gives ord_Ei(J)=e_i−1=0.
For example, using a transverse target parameter a and a separable tangential parameter b gives a=t^e·unit and a nonzero tangential differential, hence that order.
If J vanished at z, its zero set in the regular two-dimensional local ring would contain a divisor through z.
That divisor must be E_i, contradicting its generic order zero. Thus J(z)≠0 and π is étale at every such z.
This argument does not assume smoothness of the target image curve at π(z), nor discard its branch collisions.
For e_i>1 the generic point is non-étale; the non-étale locus is closed, so it contains all of E_i, including exceptional points.
Purity of the complete missing set leaves no other points to account for. Therefore, as a constructible disjoint union,
V = X ⊔ ⨆_{e_i=1} E_i.

3. Freeness, quotient and compact-support Euler characteristic.
The identity π∘h=π makes V invariant. If h fixes z∈V, choose a small analytic neighborhood where π is injective.
After shrinking around z, both a point and its image under h lie in that neighborhood, so π∘h=π forces local equality h=id.
Equality on a nonempty analytic open of integral Y forces equality of the induced rational maps; hence h=1 globally.
Thus H acts freely on V. The affine quotient q:Y→Spec(A^H) is finite, with geometric fibers the H-orbits.
The invariant open V is saturated, and q(V)=Spec(A^H)\q(Y\V) is open; its restriction is the geometric quotient V/H.
A finite free constant-group action on this quasi-affine V gives a finite étale torsor of degree |H|.
The scheme/torsor hypotheses are exactly those of [Stacks, Lemma 66.14.2](https://stacks.math.columbia.edu/tag/07S7); the constant complex group is finite étale, so the torsor is finite étale too.
Analytically this is a covering: finitely many disjoint translates of a sufficiently small neighborhood supply an evenly covered neighborhood.
Both spaces are complex varieties of finite type. A finite semialgebraic cell stratification trivializing this finite algebraic covering gives |H| copies of each base cell.
Additivity of χ_c over those cells proves χ_c(V)=|H|χ_c(V/H), with an integer on the right after division by |H|.
Meanwhile χ_c(A²)=χ_c(A¹)=1 and the complete disjoint decomposition above gives χ_c(V)=1+n₁.
Together with step 1 this proves the claimed gcd divisibility, also when M is empty.

4. Preserved markings and the forced exchange.
If h(M)=M, its finite cyclic group C acts on X and is free there by the same local-inverse argument.
The finite quotient exists (X is affine), so 1=χ_c(X)=|C|χ_c(X/C), forcing h=1.
For any prime E and any h∈H, its target prime, normal ramification index and residue degree are unchanged under transport by h.
Every ramified prime of Y lies in M: a prime whose generic point is in X has index one because π is étale there.
Consequently H permutes the complete set of ramified missing primes, not merely a selected subcollection.
If h sent every remaining missing prime to a missing prime, injectivity on the finite set of components would give h(M)=M.
Thus h≠1 sends some e=1 missing E to a prime not contained in M, whose generic point is retained.
The image curve can still meet M at special points; it is not asserted to lie wholly in X. Applying this to h⁻¹ gives the reverse marking change.

5. Ancillary inertia claim without a Galois hypothesis on L/K.
For a divisorial valuation v_E, let I_E be the kernel of the residue action of its stabilizer in H.
Put N=L^{I_E}. Artin's fixed-field theorem makes L/N Galois with group I_E.
Every element stabilizes v_E and acts trivially on its residue field, so the decomposition and inertia groups for this Galois extension are both I_E.
Its residue characteristic is zero; hence e(L/N,v_E)=|I_E|. The tower formula gives e(L/K,v_E)=|I_E|·e(N/K,v_E|N).
This applies the Galois theorem only to L/N, as justified by [Stacks, Section 15.114, Lemma 15.114.5](https://stacks.math.columbia.edu/tag/09E3).
Thus |I_E| divides the original e_E even when L/K is not Galois; it is not an assertion that |I_E| always equals e_E.
An involution stabilizing an e=3,f=1 prime fixes its residue field, so would give 2 dividing 3: impossible.
Such primes therefore occur in exchanged pairs over the same target curve under a proposed involution.
At a stabilized e=3,f=2 prime the residue action cannot be trivial; the separable quadratic residue extension has a unique nontrivial involution, so that is the induced action.
These are necessary conditions on an existing element of H, not a mechanism producing it.

6. Complete monodromy, including the extension back to Y.
Set B=T\π(M) and W=π⁻¹(B)⊂X. The finite dominant map makes W→B a degree-μ finite étale cover.
W is a nonempty open of integral Y and is analytically connected. Fix one fiber and use all based loops in B.
Path lifting identifies its topological deck transformations with the permutations of that fiber commuting with the full monodromy image.
Explicitly, a commuting permutation extends by transport along paths; commuting with every loop is exactly independence of the path choice.
Such a deck map is algebraic: its graph is a connected component of the analytic cover W×_B W→W.
This fiber product is smooth algebraic, whose analytic connected components are its algebraic connected components; the graph projects with degree one and hence isomorphically onto W.
It therefore induces a K-automorphism of L, which extends to Y by step 1. Conversely each h∈H restricts to W.
Thus the complete-monodromy centralizer is isomorphic to H (with the harmless pullback convention of step 1).
In particular n₁=0 makes both groups trivial. A centralizer of one meridian or of an Orevkov quotient cannot replace this group.

7. Hostile control and actual scope of the oracle.
For m≥2, l=2m−1, s=uv and r=u²−2uv^l/(m−1)−v^{2l}/l, differentiation gives J(r,s)=2(u+v^l)².
The map is finite: v satisfies the monic equation v^{4m}+[2l/(m−1)]s v^{2m}+lr v²−ls²=0, and the displayed formula for r is monic quadratic in u.
Thus its normal source A² is the full normalization; smoothness and the Jacobian order give e_E=3 on E={u+v^l=0}.
On E, s=−v^{2m}, r=[2m²/((m−1)(2m−1))]v^{4m−2}; gcd(2m,4m−2)=2 gives f_E=2.
The zero fiber is supported at the origin, with intersection length I(uv,r)=I(u,r)+I(v,r)=2l+2=4m.
Since l is odd, h(u,v)=(−u,−v) fixes r,s. In coordinates w=u+v^l,v it is (w,v)↦(−w,−v).
Its étale source open is w≠0, isomorphic to G_m×A¹, and its only missing prime there is ramified.
The invariant ring on this open is C[w²,w⁻²,v/w], so the free quotient is again G_m×A¹ and χ_c=0 on both sides.
The identity is therefore 0=2·0. The original-plane Euler value 1 is absent; these examples refute an unqualified extension to arbitrary source opens, not the reviewed theorem.
The frozen oracle ran successfully over QQ, lex order u,v, for m=2,3,5: lengths 8,12,20; squared Jacobians and involutions verified.
The mutation r↦r+v fails invariance by −2v and changes the Jacobian by −v; the identity Keller map passes with degree one and empty boundary.
These named controls have independently derived expected behavior above. Their finite verification does not prove the universal group/source statement.

Application correction and scope boundaries

The frozen degree-eleven example has n₁=0 and illustrates the numerical deduction H=1 only at ledger level.
Per the supplied correction, the exact degree-eleven three-polar carrier is already conditionally excluded in a separate archived composition under fresh review.
Nothing here represents it as a compatible actual source, revisits that composition, or makes the uniform theorem depend on that carrier.
C3's shared quadratic branch marks, including projective residue infinity, supply residue involutions only; no lift to H or full-monodromy centralizer is constructed.
For an involution actually in H, μ must be even and n₁ odd, and its missing/retained marking must change.

CONDITIONAL SUFFIX THAT SURVIVES: The full claimed gcd bound, trivial missing-set stabilizer, forced index-one marking exchange, and ancillary inertia/centralizer conclusions.
UNNECESSARY DEPENDENCIES: The uniform theorem uses only the stated boundary geometry and index-one smoothness, not BUDGET's numerical correction identity, C3/QSE, PF/IB, a degree bound, or the degree-eleven carrier. The stabilizer result needs only the original étale A² open and finite H.
NON-CLAIMS: No independent certification of all QS/BUDGET inputs, source existence, R4/R6/R7 or JC2 exclusion, residue-involution lifting, historical novelty, or controller promotion.
REOPENING CONDITION: Recheck this conditional theorem if the named full-boundary or index-one-smoothness inputs change. Applying a residue symmetry requires a separately constructed same-field automorphism, equivalently an element of the complete-monodromy centralizer.
