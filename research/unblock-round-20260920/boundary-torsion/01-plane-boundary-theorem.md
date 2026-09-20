# Integral plane-boundary homology: complete proof and exact scope

20 September 2026. Author: GPT-6 Astra Pro. **AUTHOR-PROOF; independent review pending.**
Initial main: `c50fb65aefffb0982301ecd0b9fd94bd21e2f36e`.
Dependency refresh: `64afa79f99f31e98d9bd205ece3a837197863612`.
The arriving `02-luna-review-monodromy-basic-conditions.md` explicitly leaves this boundary theorem open. This packet supplies its integral proof; it does not promote itself to independent PASS.

Origin: the user's Fable handover `b1e6d.md`, Sections 4--5, condition C5. The user requested this theorem and its first calculation without abandoning the other research routes. No other route is retired here.

## 1. The theorem

Let Sigma be any reduced complex affine algebraic curve in C^2, with c irreducible components. Write U=C^2 minus Sigma. Let N be a compact smooth oriented codimension-zero submanifold of U, with the complex orientation, such that N -> U is a homotopy equivalence. Such an exterior is obtained by taking a sufficiently large ball, deleting a sufficiently small regular neighborhood of the curve, and rounding corners. Singularities are retained in that regular neighborhood; an ordinary smooth tubular neighborhood is not presumed at a singular point.

Use compactly supported Euler characteristic chi_c(Sigma), abbreviated chi(Sigma) below. It agrees here with the ordinary algebraic-curve Euler characteristic.

**Theorem PB.** Put b=c-chi(Sigma). Then b is nonnegative and

    H_1(N; Z) = Z^c,       H_2(N; Z) = Z^b,
    H_i(N; Z) = 0 for i >= 3,

and the integral intersection map

    I_N : H_2(N; Z) -> H_2(N, boundary N; Z)

is zero. The boundary is connected, and there is a split exact sequence

    0 -> H^2(N; Z) -> H_1(boundary N; Z) -> H_1(N; Z) -> 0.

Consequently

    H_1(boundary N; Z) = Z^(2c-chi(Sigma)).                (PB)

The splitting is not claimed to be canonical or a splitting of cohomology rings. No smoothness, rationality, nodality, connectedness, or normal-crossing assumption on Sigma is required. Sigma empty is allowed: c=b=0 and the boundary is an integral homology 3-sphere.

### Proof A: the homology of the complement

If Sigma is empty, U=C^2 is contractible and all the absolute homology assertions are immediate; apply Proofs B--C below. Otherwise take the one-point compactification K=Sigma union {infinity}, inside S^4=C^2 union {infinity}. It is compact and locally contractible, for example by semialgebraic triangulation. It is connected: every irreducible affine curve is noncompact, and their closures all contain the added point.

More explicitly, take the disjoint union of the smooth projective normalizations of the c components. K is obtained by identifying finitely many points: the preimages of each affine singular point, and every omitted point at infinity, the latter all to the one added point. Finite identifications add only graph cycles and do not change degree-two homology. Thus H_2(K;Z)=Z^c, H_1(K;Z) is free, H^2(K;Z)=Z^c, and H^j(K;Z)=0 for j>2. This also covers reducible curves with disconnected affine parts.

Alexander duality gives

    reduced H_i(U;Z) = reduced H^(3-i)(K;Z).

Therefore H_1(U)=Z^c, H_2(U)=H^1(K) is free, and H_i(U)=0 for i>=3. The standard local dual generators of H_1(U) are the meridians of the irreducible components. Since chi(K)=chi_c(Sigma)+1 and K is connected,

    1 - rank H_1(K) + c = chi_c(Sigma)+1,

so rank H_2(U)=rank H^1(K)=c-chi(Sigma). Transfer through N -> U proves all the displayed absolute homology claims. In particular H^3(N;Z)=0 by the universal coefficient theorem: both H_3(N)=0 and Ext(H_2(N),Z)=0.

This proof does not need a Stein Morse-theory assertion for the source.

### Proof B: why the intersection map vanishes integrally

Represent two classes a,b in H_2(N;Z) by compact oriented surface cycles in the interior, placed transversely. Their intersection number computed in N is the same local signed count computed in C^2. It is zero there: a bounds a compact singular 3-chain in C^2, because H_2(C^2;Z)=0, and intersecting this chain with the closed cycle b proves that the total signed intersection is zero. The bounding chain need not avoid Sigma; only the two cycles whose intersection is counted lie in N.

Poincare--Lefschetz duality identifies H_2(N,boundary N) with H^2(N). Because H_1(N)=Z^c is free, universal coefficients identify H^2(N) with Hom(H_2(N),Z). Under these identifications I_N(a) is exactly the functional b -> a.b. Every such functional is zero, hence I_N=0 as an integral homomorphism, not merely after tensoring with Q.

This step requires the actual embedding of N in C^2. An abstract 4-manifold having the same Betti numbers is not a substitute.

### Proof C: the boundary exact sequence and torsion

The pair sequence and duality give

    H_2(N) --I_N--> H^2(N) -> H_1(boundary N)
        -> H_1(N) -> H^3(N).

The first map and last group are zero. Thus the claimed short exact sequence follows. Its outer groups are Z^b and Z^c, so it splits as a sequence of abelian groups: choose lifts of a basis of the quotient Z^c. This proves PB, including absence of torsion.

Connectedness of the boundary is also explicit. In the pair sequence,

    0=H_4(N) -> H_4(N,boundary N)=Z
        -> H_3(boundary N) -> H_3(N)=0.

Each boundary component is a closed oriented 3-manifold, so H_3(boundary N) has one Z per component. It is Z, and there is exactly one component. QED.

## 2. Exact application to the Keller cover

Let F:C^2->C^2 be a polynomial Keller map, D=S_F its complete nonproper set, and Sigma=F^(-1)(D). Let W be a smooth compact exterior of D which is a deformation retract of C^2 minus D. Over that complement F is a finite etale cover. Set N=F^(-1)(W).

F is proper over W, so N is compact. Since F is a local diffeomorphism on the source, N is a smooth codimension-zero submanifold of the ORIGINAL C^2 and boundary N=F^(-1)(boundary W). The deformation retraction lifts through the covering, proving N is homotopy equivalent to C^2 minus Sigma. Theorem PB therefore applies to this very N, not an unrelated compactification.

It follows that boundary N -> boundary W is a connected degree-mu cover and

    H_1(boundary N;Z)=Z^(2c-chi(Sigma)).

The source-to-boundary-cover adapter is now complete. Computing the group on the left from proposed target plumbing data is a DIFFERENT task: it needs the actual peripheral representation and gluing information. The theorem does not manufacture that representation or compute c from incomplete orbit labels.

## 3. Maximal boundary rank already implies no torsion, under the stated inputs

**Proposition IR.** Let N be any compact connected oriented 4-manifold with nonempty boundary, H_1(N)=Z^c, H_2(N)=Z^b and H^3(N)=0. Let I be its integral intersection matrix on H_2. Then

    H_1(boundary N;Z) = Z^c direct_sum coker(I),          (IR1)
    b_1(boundary N) = c+b-rank_Q(I),                     (IR2)
    Tor H_1(boundary N) = Tor coker(I).                  (IR3)

The direct-sum isomorphism is noncanonical. These follow from the same pair sequence and the splitting over Z^c, without assuming I=0.

In particular, if the boundary has the maximal possible rank c+b, then I has rank zero over Q. Since it is an integral matrix between free groups, I=0, and its cokernel is free. Thus, under the hypotheses of IR,

    maximal boundary rank => boundary H_1 torsion-free.  (IR4)

For an abstract candidate cover one must ALSO impose the plane Euler identity

    chi(N)=1-chi(Sigma)=mu*chi(W).

Together with the C3 condition H_1(N)=Z^c, the two-dimensional homology conditions then give b=c-chi(Sigma). Only after these inputs does the numerical C5 rank requirement equal the maximal rank c+b. Under them it already forces the C5 torsion requirement. C3 alone does not determine b. This qualification is essential when Sigma is synthetic passport data rather than an actual plane divisor.

Torsion can be an efficient computational rejection test, but it is not an independent strengthening of the exact maximal-rank condition on such a genuine 4-manifold cover. Conversely, torsion-freeness alone does not force the rank equality or I=0: a nonzero unimodular intersection block has torsion-free cokernel.

## 4. What this does and does not close

- CLOSED AT AUTHOR-PROOF LEVEL: the full integral boundary-homology assertion C5 for an actual polynomial-plane source, all singular strata included.
- STILL OPEN: the full source-to-peripheral-orbit computation for an arbitrary singular D; it is not obtained from c alone.
- STILL OPEN: the assertion that every admissible transitive nontrivial peripheral cover violates C1--C5.
- NOT CLAIMED: torsion must grow with degree, a finite permutation survivor has an algebraic plane realization, or JC2 follows from PB alone.

The classical content should not be advertised as a new topological theorem. Cohen--Suciu Proposition 2.5 and Corollary 2.6 already calculate boundary cohomology from projective-hypersurface complements; taking the divisor to be closure(Sigma) union L_infinity is a direct classical comparison. The contribution here is a complete elementary integral proof for the precise N used by the Keller covering and the explicit rank/torsion comparison IR.

Packets 02 and 04 separately prove an all-degree retained-filling obstruction for meridional link groups and an application to irreducible nonproper curves with quadratic projection. Those are additional scoped theorems, not consequences of PB alone. Packet 03 supplies the completed first nodal-cubic calculation.

## 5. Primary inputs actually inspected

1. A. Hatcher, Algebraic Topology, Theorems 3.43--3.44 and Corollary 3.45, Section 3.3, printed pp.254--255. Source: https://pi.math.cornell.edu/~hatcher/AT/AT.pdf . The duality theorem page was inspected visually. Universal coefficients and the pair exact sequence are used with the free groups stated above.
2. D. Cohen and A. Suciu, Boundary manifolds of projective hypersurfaces, arXiv:math/0502506v2, Proposition 2.5, Corollary 2.6, Sections 2.2--2.8, printed pp.6--8. Source: https://arxiv.org/pdf/math/0502506 . The integral exact sequences and their splitting limits were read. Their ring-doubling hypotheses are NOT imported here.
3. The compact exterior is a regular-neighborhood complement. Cohen--Suciu Section 2.2 explains its construction by triangulation or level sets and its homotopy equivalence to the hypersurface complement. The source exterior need not be diffeomorphic to the target exterior.

No new external claim about the status of JC in dimensions greater than two is used. No CAS computation can certify the universal topological proof above. Independent review remains pending.
