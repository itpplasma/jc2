# Ten broader frameworks, screened to three

9 September 2026. JC2 intake: d58438407bf9c0f4a9fa9857e8f446f271953d05.
Requested bigger-picture screen, not an unrestricted proof. These labels A1-A10
are unrelated to earlier S1-S10 labels or Weyl-rank notation. No independent
review, parallel-agent review, formal verification, or priority claim.

The test is not whether a proposal has an abstract vocabulary. It must retain
an actual global property that survives the input adapter, exclude known
controls at a printed hypothesis, and lead to the four polynomial inverse
identities. A reformulation may be useful, but is not itself a closed gap.

## Decisions after the deeper checks

| ID | Broader framework and precise proposal | Decision | Decisive check |
|---|---|---|---|
| A1 | Etale rigidity for rational factorial simply-connected affine surfaces | REFUTED | Kulikov satisfies every listed hypothesis and maps etale with degree three to A2. See the reviewed correction and primary source in SURVIVORS.md. The conditional Galois adapter is retained. |
| A2 | Globally nonsingular polynomial Hamiltonian systems whose zero fiber is a genuine finite-class etale equivalence relation | KEEP, second | A new four-dimensional integrable counterexample kills the version without composition. The existing genuine groupoid cannot admit a degree-at-most-three submersion presentation; natural higher generators either fail commutation or acquire spurious components. General HG is unproved. |
| A3 | Many-variable cubic maps with a transported co-rank-two coordinate mark; reversible arithmetic-circuit/relative algebra theory | KEEP, third | The finite degree-lowering reduction and inverse transport are exact. Running the same process on the three-variable control gives a noninjective cubic map in 47 variables. Forgetting the mark is therefore fatal. A mark-sensitive inverse invariant remains missing. |
| A4 | Formal deformation quantization turns a Poisson embedding into an automorphism | PARK as a terminal method | Formal polynomial-coefficient quantum lifts exist to all orders, but quantum automorphy is equivalent to the classical inverse. No finite h-algebraization or reverse DC1 implication is available. |
| A5 | Contractibility, rational homology or simple connectivity forces etale maps to be proper | REJECT those hypotheses alone | The known control already lives on contractible affine three-space; [DP] gives rational simply-connected surface counterexamples and Q-homology-plane counterexamples. Integral Z-acyclicity in negative log-Kodaira dimension collapses back to A2, not a helpful enlarged class. |
| A6 | Holonomic/finite-monodromy D-modules with acyclic de Rham complex vanish | REJECT | The explicit rank-one Kummer connection in QUANTUM.md is nonzero and acyclic; it remains so after tensoring to dimension two. Multiplicative algebra structure cannot be discarded. |
| A7 | Polynomial infinitesimal Lie/Poisson symmetry automatically integrates to algebraic group actions | REJECT automatic integration | The polynomial divergence-free sl2 triple below has a non-locally-nilpotent root. Its rank-drop divisor is retained; this does not refute the repository's stronger rank-drop-free reconstruction theorem. |
| A8 | Exact symplecticity/Liouville preservation makes polynomial correspondences invertible in arbitrary dimension | REJECT dimension-independent form | The polynomial cotangent lift of the exact three-variable control preserves the Liouville form and inherits its zero-momentum collisions. Extra topology at infinity cannot be assumed. |
| A9 | Finite presentation plus contraction to the identity gives a Nakayama/formal-completion vanishing theorem | REJECT | The earlier exact identity K_(F_tau)=K_F[tau,tau^-1] means every infinitesimal identity fiber misses the whole defect. It is an algebra, not an available finite coefficient module. |
| A10 | Arithmetic flatness or vanishing p-curvature forces global invertibility | REJECT those tests alone | Target coordinate derivations lift uniquely across an etale algebra; their p-th powers are automatically zero. The three-variable control retains this after odd-prime reduction and still has its two distinct explicit points. A new global arithmetic invariant is required. |

Three programs survive the attempted falsifications. This means ONLY that no
counterexample satisfying their exact proposed hypotheses was obtained in this
screen. It is not a probability, proof of plausibility, or exhaustive literature
classification. SURVIVORS.md states their actual hypotheses and next stop tests.

## Concrete output beyond a list of ideas

1. A general Galois/uniform-inertia envelope argument for affine varieties,
   with divisor visibility proved and every missing sheet retained. The
   obstruction to using it generally is specified rather than assumed away.
2. A polynomial, globally nonsingular four-dimensional integrable system with
   a disconnected Lagrangian fiber A2 disjoint union (Gm x A1). Its affine-plane
   component can be moved to the diagonal by an explicit linear symplectic map,
   yet the full fiber is not an equivalence relation.
3. Exact degree-at-most-three first-jet obstruction for global equations of the
   known symplectic groupoid; a separate pair of globally commuting equations
   acquires a spurious zero component and loses submersivity.
4. A fully explicit, terminating cubic stabilization algorithm with inverse
   transport. Its all-the-way negative control takes 22 gates, ending in 47
   variables; both colliding inputs are transported and all outputs checked.
5. An all-order Moyal lift over the original polynomial coefficient ring,
   together with the proof that formal lifting alone does not solve inversion.

Some of these are rederived standard adapters; they are not all novelty claims.
The historical Galois case, stable degree reduction, deformation quantization,
Kummer connections and divisor localization must be attributed as such.

## Further exact negative gates

On C[x,y] define

    e=partial_x,
    h=-2x partial_x+2y partial_y,
    f=-x^2 partial_x+2xy partial_y.

Then [e,f]=h, [h,e]=2e, [h,f]=-2f and all three divergences vanish, but

    f^n(x)=(-1)^n n! x^(n+1) != 0.

The root does not define a Ga-action. The generic rank is two and the rank
drops on y=0. A Lie-algebraic proof must establish the missing global/local-
finiteness hypothesis, not simply cite a classification of group actions.

For A10, in characteristic p, the p-th power of any derivation is a derivation.
If D_i is the unique etale lift of partial_(Y_i), D_i^p restricts to zero on
the target polynomial ring. Relative derivations are zero for an etale map,
so D_i^p=0. This is a proof of automatic vanishing, not a computational claim
about arbitrarily many primes. It gives no separability/properness upgrade.

For A8 and A9, the existing generalization packet is reused explicitly, not
presented as newly discovered material. The exact three-variable polynomial
and its collision are taken as controls only after recomputing its determinant
and equal values. Its higher-dimensional status does not settle JC2.

## Pilot priority and evidence boundary

The original A1 allocation is retired by the Kulikov counterexample. A2 and A3 remain proposed approaches. This is a proposal for this pilot; the canonical
PLAN.md remains authoritative for concurrent work. Each route must produce a
new global theorem or a falsifier satisfying all its hypotheses before its
success is counted. No unattended/background work is running.

The recorded checker makes exact rational/symbolic computations. It checks
one complete cubic-reduction trace, finite linear equation spaces and concrete
identities. It does NOT verify FSR, HG, MC, or unrestricted JC2. Counts and
bounds are printed in evidence.json; no count is a completion percentage.
