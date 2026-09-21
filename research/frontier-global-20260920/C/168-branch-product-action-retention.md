# Local branch-product transport of source actions and retained labels

21 September 2026. DISCOVER / AUTHOR PROOF; fresh independent review needed.
Scratch only. No Git or repository operation. This is a separate supplement
to the frozen `/tmp/astra-nonordinary-mutual-euler.md`; that file is unchanged.

## 1. Purpose and exact result

C126's disjoint branch-normal supports give an EXACT local quotient through
which actual source monodromy factors. It allows the monodromy action AND
the retained local systems to be carried through a perturbation which
preserves the individual analytic branch germs but changes their mutual
contacts. A matching exterior isotopy then glues this data globally.

The result constructs finite permutation/retention data on the perturbed
complement. It does not claim an etale polynomial source for that complement.
The source Euler calculation remains on the ORIGINAL source, using the
nonpositive correction in the separate frozen packet.

The local theorem is unconditional at the exact C126 source interface. The
global theorem below assumes an explicitly marked exterior/collar isotopy
and individual-branch pair identifications. Constructing those at infinity
for a specified polynomial family remains a separate geometry adapter.

## 2. Exact link-group quotient

Let beta_1,...,beta_b be the irreducible analytic branches of a reduced
plane-curve germ in a small ball B, and write

    L=pi_1(B minus union_j beta_j),
    K_j=pi_1(B minus beta_j),
    q=(q_1,...,q_b):L -> product_j K_j.

Here q_j fills all the other branches. Choose actual based meridians; let
N_j be their normal closure for branch j in L. Then

    q is onto,
    ker(q)=<<[N_i,N_j]:i!=j>>.                          (1)

Proof. Use the link in the boundary sphere and a regular diagram with a
Wirtinger presentation. Arc generators of branch j lie in N_j. After
imposing pairwise commutation between distinct N_j, every crossing whose
overstrand and understrand belong to different components simply identifies
the two consecutive understrand arc generators. Delete all the other
components from the diagram of branch j: the arcs separated only by these
mixed crossings are exactly the arcs just identified. Its remaining
self-crossing relations are precisely the Wirtinger relations of its own
knot group K_j. Across different j all remaining generators commute.

More formally, mapping each surviving single-knot arc generator to its
identified arc class defines a map product_j K_j to the quotient of L.
The factors commute, so it is well-defined. The deletion maps give the
reverse map. Both compositions fix every arc generator. This proves (1),
including absence of an additional central amalgamation. The standard
conical local model identifies the analytic-germ group with its link group.
The proof preserves meridians and the coordinate-deletion maps, not just
abstract isomorphism types.

An independent surjectivity argument will also be useful after perturbing.
Each q_j is onto by general position. The image q(N_j) is supported only
in factor j. Its projection to K_j is normal and contains a meridian,
whose normal closure is all of K_j (filling the branch gives the ball).
Thus q(N_j)={1}x...xK_jx...x{1}. These subgroups generate the product.

## 3. Actual action factors, and retention has the needed invariance

Let rho:L -> Sym(Omega) be the restriction of the actual source action in
a common local frame. C126 says the moving supports of different N_j are
disjoint. Therefore their image subgroups commute elementwise. By (1),

    rho=bar_rho composed with q                          (2)

for a unique bar_rho:product_j K_j -> Sym(Omega).

Fix a smooth normal basepoint of branch j and its ACTUAL retained set R_j.
For k!=j, rho(N_k) preserves R_j. Indeed, decompose Omega into local orbits
O_y. If a missing orbit is owned by branch j, every N_k, k!=j, acts trivially
on it. On every other local orbit, including retained singletons, C126 gives
R_j intersect O_y=O_y. Both kinds are preserved. Since q(N_k) is the full
k-th factor, R_j is invariant under bar_rho of every other branch factor.

Let P_j<=K_j be the individual knot peripheral subgroup, with its actual
meridian and longitude marking. A small boundary torus of the j-th link
component lies in the union complement. Its deletion to the j-th knot
complement is the same peripheral torus, so the actual union peripheral
image projects onto P_j. Here the whole torus preserves the ACTUAL retained set, not merely its
meridian fixed set. Shrink the branch germ so its punctured smooth part
contains no additional exceptional value of the finite normalization.
Above this punctured part, continuation permutes the local normal branches
lying in each global prime divisor. Being retained or missing is constant
on such a prime: the omitted set is a union of prime curves, with no
isolated omissions. Therefore longitudinal continuation permutes the
retained labels. Their normal meridian fixes them pointwise by etaleness
on the retained source. These two generators give invariance under the
actual union peripheral torus. This is the finite-normalization retained
local-system argument, not a consequence of meridian fixation alone. Given an element of P_j, lift it through that torus and
cancel its other product coordinates; those already preserve R_j. Hence

    R_j is invariant under
    bar_rho(P_j x product_(k!=j) K_k).                   (3)

Also R_j is fixed pointwise by its meridian. This proves the required
retained-local-system invariance at group level. It does not enlarge the
actual target peripheral subgroup or assert a peripheral-product identity
inside L.

## 4. Local transport through a branch-preserving perturbation

Suppose beta_j^epsilon subset B are a small deformation of the individual
branches, with the following explicit markings:

* Every pair (B,beta_j^epsilon) is identified with (B,beta_j) by an
  individual branch-preserving pair isotopy, including its peripheral torus.
* The full boundary links are isotopic in a collar of the sphere. Under
  this common collar identification and the individual identifications,
  the branch-deletion maps commute on fundamental groups and peripherals.
* Branches may meet differently INSIDE B; their individual singularity
  types and labelled local pieces are preserved. No product theorem for
  their perturbed union complement is assumed.

Set L_epsilon=pi_1(B minus union_j beta_j^epsilon), and use the individual
identifications to form its coordinate-deletion map

    q_epsilon:L_epsilon -> product_j K_j.

Define rho_epsilon=bar_rho composed with q_epsilon. By the surjectivity
argument at the end of section 2, q_epsilon is onto: deletion is onto and
each individual branch group is normally generated by its meridian. Thus

    rho_epsilon(L_epsilon)=rho(L).                      (4)

The common boundary maps agree, because both actions are the composition
of the same bar_rho with the commuting deletion diagrams.

For each moved branch j start with the same R_j at its marked normal
basepoint. The deletion image of its perturbed peripheral group lies in

    P_j x product_(k!=j) K_k.

Equation (3) makes R_j invariant under that group; its local meridian
fixes R_j. Parallel transport therefore defines a retained local system
on the moved branch's smooth locus with all other branches deleted.
Independence of the bundle path follows exactly from peripheral invariance.
On the boundary collar this local system agrees with the original one,
using the same starting set and the commuting marked diagrams.

This is construction of compatible retained subsets for a permutation
action, not a claim that arbitrary such data are algebraically realizable.

## 5. Global gluing under an explicitly supplied exterior identification

Let D_0 be the original algebraic union, and choose disjoint balls about
its mutual contacts to be changed. Assume a perturbation D_epsilon with
the marked local data of section 4 in each ball, and an exterior pair
identification compatible with ALL boundary collars, component labels and
normal bundles. Any required behavior at infinity is part of this exterior
geometric hypothesis; it is not proved by a local link diagram.

Keep the original action on the identified exterior complement and use
rho_epsilon inside each ball. Choose common global connector paths through
the exterior. The homomorphisms agree on each overlap by section 4, so
van Kampen glues them to

    rho_epsilon:G_epsilon=pi_1(C2 minus D_epsilon)
                     ->Sym(Omega).                    (5)

The image of a global group is generated by the exterior and local images.
All those images are preserved by (4), so

    rho_epsilon(G_epsilon)=rho_0(G_0).                 (6)

In particular the transported action is transitive whenever the original
source action is transitive. Retained local systems agree on the overlap
normal bundles and glue in exactly the same way. Hence each moved global
component has a retained local system invariant under its actual perturbed
peripheral group, of the same retained degree d_i.

For intrinsic node/cusp tests of an individual component, use its marked
individual pair isotopy. The deletion images of its corresponding slice
meridians and paths agree in that component's individual local group.
Coordinates belonging to other local analytic branches preserve the
retained test by (3). Thus the transported intrinsic TEST SETS agree with
the original ones on the common Omega. For a node compare its two distinct
analytic branch tests; for a cusp compare its two slice views of the one
analytic branch. This is a retained-set comparison, not only equal fibre
cardinalities. Intrinsic tests outside the balls agree by the exterior
identification.

The argument establishes action and label transport. A special-to-generic
homomorphism of the entire groups is not required or asserted; (1) is the
exact local quotient theorem actually proved.

## 6. Representation-level core consumer on the ORIGINAL source

Here is the small weakening of the genuine-core hypothesis needed for
composition. Let the original source have ordinary components n_i>=4 and
the C31/C126 interfaces. It is enough to supply homomorphisms

    alpha_i:B_(n_i) -> Sym(Omega)

with these three properties:

1. Their images jointly generate the original transitive image rho_0(G_0).
2. Each has an equivariant retained family R_(i,s) in the corresponding
   meridian fixed sets, with common size d_i.
3. Every original intrinsic cusp/node test count t_(i,p), defined using
   the actual common local paths, is the corresponding adjacent/disjoint
   pair intersection count in this family. At one intrinsic node of each
   component the original two retained SETS match such a standard disjoint
   pair, so their union is Omega by the original C126 assertion.

No subgroup B_n inside G_0 and no fictitious new source are assumed.
The proof is the exact C149/C164 calculation: condition 3 and equivariance
make missing-test indices a clique in the Artin path, so s_i(x)<=2. The
original component test ledger is therefore

    E_i=mu*v_i+(1-beta_i)*d_i+sum_(p intrinsic to D_i)t_(i,p)
       =sum_x (s_i(x)-1)(s_i(x)-2)/2
       =|T_i|,  T_i=intersection_a R_(i,a).

Every sheet in T_i is fixed by alpha_i(B_(n_i)). Condition 1 and mu>1
exclude a sheet in all T_i, hence sum_i |T_i|<=mu*(h-1). The ORIGINAL
source Euler equation, with the nonpositive mutual correction already
proved in the separate packet, gives

    chi(X_0)=-mu*(h-1)+sum_i |T_i|+sum_(p original mutual) C_p
            <=0.                                      (7)

Thus the plane source is excluded. No Euler characteristic has been
assigned to the transported permutation data on G_epsilon.

If the perturbed target has the reviewed jointly generating actual cores,
compose those core inclusions with (5) to obtain alpha_i. Equation (6)
gives condition 1. The glued retained local systems and the generic cores'
own-centralizer peripheral property give condition 2. The intrinsic test
comparison in section 5 gives condition 3. This is the precise consumer of
the local product and retained-system transport.

## 7. Frozen evidence, open adapter, and review targets

SHA-256 inputs used:

* C126 branch separation review:
  `6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065`.
* C149 generating-core source consumer:
  `d73aec3eb5138982cdca2934442c853ad80f43d585187e1c8068d7424d142f11`.
* C150 independent abstract-core review:
  `0f42687df1efa07c1705980e68e056628e3ff957bb527b5e136ffd97e3ea8779`.
* Frozen `/tmp/astra-nonordinary-mutual-euler.md`:
  `e4c243b2b2ad8df281b2339b3b0efc1889a06d81945e646b2e12d3463acecf1a`.

MODE / RESULT: DISCOVER; exact local branch-product kernel, retained
peripheral invariance, conditional perturbation/gluing theorem, and a
representation-level form of the original-source Euler consumer.

FIRST EXTERNAL GAP: the marked exterior/collar and individual-branch
isotopies for the specified algebraic perturbation, including infinity,
plus the reviewed generating-core geometry of its generic member. This
packet does not produce those global geometric objects. In particular,
topological equivalence through a singularity-changing parameter is not
assumed; only the exterior and separate individual pairs are identified.

REVIEW TARGETS: reconstruct (1) with actual deletion/peripheral markings;
check (3) on the original local orbits; verify retained-local-system gluing
and the intrinsic SET comparison; check the weakened representation-level
consumer keeps every Euler term on the original actual source.

NON-CLAIMS: no generic Keller source, no product theorem for G_epsilon,
no global source factorization through a tuple root map, no special-group
core embedding, no group-only inference of geometric retention, and no
unrestricted JC2 conclusion. No computation or formal verification run.
