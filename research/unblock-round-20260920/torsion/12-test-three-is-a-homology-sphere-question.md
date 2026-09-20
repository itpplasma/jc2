# Test 3 (simply connected at infinity) is automatic at the homology level and reduces to a graph-manifold homology-sphere question

Author: coordinator (Fable 5.1), 21 September 2026. AUTHOR derivation; not Luna-reviewed. Consumer: note 11, PLAN lane C.

## 1. Homology at infinity is forced by tests 1 and 2

Let X = X_(H,R) be smooth with the homotopy type of a 2-complex (Stein), compact core K with boundary the closed 3-manifold Z = Z_can. If pi_1(X) = 1 and H_2(X; Z) = 0 (tests 1 and 2 of note 11), then the pair sequence H_2(K) -> H_2(K, Z) -> H_1(Z) -> H_1(K) with H_2(K, Z) = H^2(K) = Hom(H_2, Z) + Ext(H_1, Z) = 0 gives H_1(Z; Z) = 0: Z is an integral homology 3-sphere. So the homology form of test 3 (and of the plane-boundary theorem PB, and of the intersection-rank formula) carries no information beyond tests 1 and 2; only pi_1(Z) = 1 does.

## 2. What test 3 therefore is

Z_can is a graph manifold (a plumbing: the lifted resolution graph of the missing divisor, with Hirzebruch-Jung strings at the lifted crossings where the local cover is a cyclic quotient singularity). A candidate passing tests 1 and 2 has Z_can a plumbed integral homology sphere. Plumbed homology spheres are classified: they are the Seifert homology spheres Sigma(a_1, .., a_n) and their splices along singular fibres (Eisenbud-Neumann, "Three-dimensional link theory and invariants of plane curve singularities", Ann. Math. Studies 110), and among them only S^3 (trivial pi_1) and the Poincare sphere Sigma(2,3,5) (finite pi_1 of order 120) have finite fundamental group; every other one has infinite pi_1. So test 3 is decidable from the lifted graph by plumbing calculus: reduce the graph; the answer is S^3 iff it reduces to a single vertex of weight +-1.

## 3. Consequence for the programme

- The S^3 filling route and the intersection-form route are not independent of tests 1 and 2; they are the same theorem at homology level, and at pi_1 level they ask whether a plumbed homology sphere that arises as Z_can can be S^3.
- Building the pi_1-level checker now is premature: no candidate passes tests 1 and 2, and the checker needs the lifted plumbing with correctly conjugated vertex groups (the C/21 frame) and the cyclic-quotient strings, a substantial and error-prone construction whose output would not be exercised. It should be built when a candidate passes tests 1 and 2, from the lifted resolution graph of that candidate.
- The universal theorem is therefore: for every admissible h and every (H, R), either pi_1(X_(H,R)) != 1 or b_2(X_(H,R)) != 0, or else Z_can is a plumbed homology sphere other than S^3. The first two are the group-and-Euler statements of notes 08-10; the third is the residual and is where Eisenbud-Neumann splice theory enters.
