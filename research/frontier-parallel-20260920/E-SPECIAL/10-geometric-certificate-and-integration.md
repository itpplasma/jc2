# E-SPECIAL 10: geometric certificates, unramified labels, and integration

20 September 2026. **AUTHOR-PROOF / integration proposal; fresh Luna review
pending for notes 08--10.** Authoring route: GPT-6 Astra Pro. Novelty:
**NOVELTY-UNRESOLVED**. No CAS, repository gate, Lean run, or independent
review is asserted. This is NOT a second authoritative strategy dashboard.

Pre-write main: `29e91bcd20586f3280aa5fcd8303178658ffbc32`.
The last comparison from `6fc18e4edd481a5ef61b878daf2972e51000f8d9` adds
only A0/10. Note 09's actual parent and the intervening concurrent changes
have been checked as recorded in Section 6.

## 1. Exact improvement over the reviewed symmetry consumer

Fix an actual polynomial Keller pair F=(P,Q), J(P,Q)=1, with all closed
P-fibers irreducible and the complete nonproper locus finite over the FIXED
P. Let k=C(P), C/k be the actual completed generic fiber, S its complete
boundary, and suppose g(C)>=2.

Reviewed note 06 needed a nonidentity symmetry in Aut_k(C,S). Notes 08--09
prove the stronger implication

    nonidentity sigma in Aut_kbar(C_kbar,S_kbar)
        => sigma descends to k
        => sigma extends over EVERY finite value to the original A2
        => F has a polynomial inverse.                         (1.1)

The new proof handles geometric units after scalar extension, rational
special fibers, ramified fields of definition, normalization singularities,
and omitted unramified sheets. It does not supply the symmetry in (1.1).
A hypothetical high-genus survivor must therefore have trivial GEOMETRIC
pointed automorphism group, not merely trivial k-rational automorphisms.

The main new objects are the norm of the differential ratio and the finite
inertia commutator. If D=div(dQ), taking the norm of sigma^*(dQ)/dQ gives

    sum_g sigma_g^*D=|G|D.

The coefficient vectors are permutations of one integer vector. The sum of
the squared distances from D is zero, so every conjugate fixes D. This forces
sigma(Q)=aQ+b with a a complex root of unity. The complete omitted-value
centroid then makes b polynomial. On the original smooth source base change,
every finite inertia commutator is a finite-order automorphism equal to the
identity on a whole scheme fiber. The z-adic torsion-rigidity argument makes
it identity globally. Finite inertia generates the coefficient Galois group
because A1 has no nontrivial connected finite etale cover. These are
separate source-global steps; neither is generic jet-class vanishing.

## 2. A complete geometric certificate, not an arbitrary algebraic root

Here is the exact replacement of note 07's arithmetic test. Use distinct
field names:

    k=C(t), K0=k(q), L=C(x,y), mu=[L:K0],
    Lbar=Frac(L tensor_k kbar), K0bar=kbar(q).

Geometric integrality ensures Lbar is a field and [Lbar:K0bar]=mu. Choose a
primitive eta of the ACTUAL extension L/K0 and its monic minimal polynomial
f(W) in K0[W]. Its base change is still irreducible of degree mu: otherwise
the generic curve base change would cease to be integral.

Let Delta(t,q) be the complete monic squarefree finite omitted-value
polynomial, of degree d>=2 on this high-genus branch. Set

    zeta=-[q^(d-1)]Delta/d,
    Phi(t,Z)=Delta(t,Z+zeta)=Z^d+sum_(i=2)^d c_i(t)Z^(d-i),
    r=gcd{i:c_i is not identically zero}.

By note 08, EVERY geometric pointed automorphism acts on q by one of the
r transformations

    tau_a(q)=a(q-zeta)+zeta,      a^r=1.                  (2.1)

This coefficient test is complete even when individual c_i vanish at finite
t. Identical zero and special-value zero are not interchangeable.

For each a, a geometric FIELD lift of tau_a exists exactly when

    (tau_a f)(eta_a)=0 for some eta_a IN Lbar.            (2.2)

The phrase IN Lbar is essential. A root in an arbitrary extension of Lbar
only constructs a larger curve and is not a symmetry of the actual source.

Proof of the criterion: a lift sends eta to such a root. Conversely a root
in Lbar defines a tau_a-semilinear embedding Lbar->Lbar. Its image contains
K0bar and has degree mu over it because tau_a f is irreducible of degree mu.
The ambient field has that same finite degree, so the embedding is onto.
It is therefore a field automorphism. The smooth projective curve/function-
field equivalence makes it an automorphism of C_kbar. This step uses the
ACTUAL field presentation, not a cover with the same discriminant.

The root has finitely many algebraic coefficient constants, so it is defined
over a finite extension of k. There are at most mu roots in Lbar for each a,
and therefore at most r*mu field candidates in (2.1)--(2.2). The identity
value action a=1 remains included: it could have nontrivial deck lifts.

The remaining finite test is preservation of the complete original boundary.
Let A_eta be the integral closure of k[q] in L and let I_fin be the reduced
ideal of the finite omitted points in Spec A_eta. After coefficient base
change, the affine q-action automatically preserves the normal affine curve
Spec(A_eta tensor_k kbar). The full pointed condition is precisely

    sigma(I_fin tensor_k kbar)=I_fin tensor_k kbar.       (2.3)

The poles of q are already preserved by its affine action. Thus (2.3) plus
(2.2) accounts for every finite and infinite puncture. Reduced ideal equality
may be checked by two ideal containments or by a complete permutation of the
geometric boundary points; either requires a certified normalization and
complete boundary, not a guessed list of branch values.

By note 09, EVERY candidate satisfying (2.3) is already defined over k. In
particular eta_a then lies in L. Thus no new qualifying candidate appears
only after a coefficient extension. The former arithmetic enumeration becomes
exhaustive for geometric pointed symmetries as well, once notes 08--09 are
accepted. A nonidentity qualifying candidate supplies the polynomial inverse
through (1.1). The identity candidate supplies nothing.

These are finite exact verification obligations for supplied source data.
No script is claimed to construct the arbitrary-source normalization or to
find a nonidentity root for every Keller pair.

## 3. Only the UNRAMIFIED omitted labels remain after an affine field lift

There is a useful exact reduction of test (2.3). In C_kbar write

    S0 = {poles of q} union {finite zeros of dq},
    S1 = {finite omitted points at which dq is nonzero}.

The Keller coframe gives

    S = S0 disjoint_union S1.                            (3.1)

Here the union within S0 is itself disjoint. S1 is the set of the ACTUAL
unramified omitted points, individually labeled, including distinct points
with the same q-value.

**Proposition UL.** For any field lift sigma with sigma(q)=a q+b,

    sigma(S)=S  iff  sigma(S1)=S1.                       (3.2)

Proof. Pulling back dq gives a dq. Thus the divisor of dq, its finite zero
set, and the pole divisor of q are preserved, with their orders. Consequently
S0 is preserved. Its complement is preserved as well. Combining this with
(3.1) proves (3.2). No omitted point has been restored or ignored. QED.

In particular, if there are NO unramified finite omissions, every affine
field lift in (2.2) automatically passes the boundary test. Any nonidentity
one then gives the inverse. This is a sufficient subcase, not a proof that
S1 is empty for an arbitrary Keller source.

When S1 is nonempty, its permutation is the exact remaining source-label
obstruction. The q=w^2 control with finite missing set {0,1,i,-i} illustrates
it: the q-pole infinity and ramification point 0 are preserved by both lifts
w->+/-i w of q->-q, but neither preserves S1={1,i,-i}. One lift sends -i to
1 but i to -1; the other sends 1 to -i but -i to -1. The retained point -1
cannot be relabeled as missing. Dropping e=1 labels would accept a false
source symmetry.

The different control q=w^3(w-1) fails already at (2.2): the affine swap of
its two branch values interchanges ramification profiles (3,1) and (2,1,1),
which an isomorphism of the source cannot do. This control and the q=w^2
control separate field existence from source preservation after the arithmetic
descent obstruction has been removed.

## 4. Why this does NOT manufacture an infinitesimal lift

The norm argument is about finite permutations of a finite integer divisor
vector. It must not be applied to the formal q-flow or to dual numbers.
Even if B^*=k^*, the dual-number units include

    1+epsilon h,     h in B, epsilon^2=0.

The infinitesimal substitution q->q+epsilon q^2 has differential multiplier
1+2 epsilon q, which is invertible and not a scalar. There is no finite
permutation of actual boundary divisor points to which the sum-of-squares
argument applies. Likewise, a rational q-translation correspondence of
degree greater than one is not a field automorphism of Lbar.

Consequently notes 08--09 do not infer generic E compatibility from the
polynomial commuting Keller frame. A geometric symmetry producer, a complete
or partial lift producer, or a different source-global contradiction is still
needed. The mechanism has changed from the old failed infinitesimal unit
argument, not repaired that argument by changing its name.

The concurrent E-GENERIC/06 original-plane isotrivial control was read. It
has all closed fibers irreducible and original units k*, but retains two
critical points and lacks the affine exact coframe. Its unpointed lift does
not preserve the pole line bundle. It is not used as a premise here and does
not contradict the smooth-base-change/Keller hypotheses of note 09.

## 5. Dependency graph proposal and the precise red-parent effect

Do not change the status of note 06's reviewed statement: its original
k-rational symmetry theorem remains valid. Add notes 08--09 as stronger
AUTHOR-PROOF descendants, with their OWN fresh review obligations.

Suggested nodes for coordinator reconciliation into the canonical graph:

    E_GEOMETRIC_DIVISOR_NORM_RIGIDITY
      status: AUTHOR-PROOF
      source: note 08, GDR/GDC
      dependencies: original k-unit group; complete generic curve/boundary
      scope: sigma^*div(dQ)=div(dQ), hence affine Q-action

    E_ALL_FINITE_INERTIA_SYMMETRY_DESCENT
      status: AUTHOR-PROOF
      source: note 09, GD
      dependencies: preceding node; original smooth Keller source;
                    complete nonproper locus finite over fixed P;
                    finite geometric automorphism group
      scope: every geometric pointed symmetry descends to original A2

    E_GEOMETRIC_SYMMETRY_INVERSE_CONSUMER
      status: AUTHOR-PROOF
      source: note 09, GE; this note Sections 2--3
      dependencies: preceding node; reviewed note 06 fixed-line consumer
      scope: any nonidentity geometric pointed symmetry forces the inverse

These names are proposals, not declarations that canonical nodes were created.
The full generic jet producer remains OPEN. The literal horizontal-vector-
field extension node is not proved by this argument. The closed obstruction
is the arithmetic-definition/all-finite-value extension gap INSIDE the finite
symmetry alternative. The source field root and actual unramified missing
labels remain mandatory, and existence of a nonidentity passing candidate is
not established.

The separate E-GENERIC two-orbit and polarization consumers are neither
assumptions nor consequences of this proof. Their partial-lift/source-class
producers remain independent open directions. A hypothetical survivor with
nonzero E obstruction and trivial geometric pointed automorphism group is
not excluded by notes 08--10 alone.

## 6. Frozen files and actual synchronization record

| Frozen mathematical file | Creation commit | Git blob SHA |
|---|---|---|
| `08-galois-norm-rigidity-of-geometric-symmetries.md` | `2113d67cd7ebc94615863a04a1de3bef66078959` | `f3c4e4bac261f454afa23dad2695f2714ddd059e` |
| `09-finite-inertia-descent-and-geometric-symmetry-exclusion.md` | `6fc18e4edd481a5ef61b878daf2972e51000f8d9` | `655e6a2f3c75edaca643e882f6f69b904d4c4522` |

Both files were created directly on main by the GitHub contents API and read
back at their returned commits. Their git commit metadata was fetched.

Note 08's actual parent is the refreshed
`c2bdd91c038a0a81217bdcf61964f220e7a54ca4`.
Note 09's pre-write read was `d98ef466c83b52e9cf5dd1ef390681ccaf93be5e`,
but its ACTUAL parent is `86ae1b19bc5744808265cf8e9e02bb008aaa9527`.
The API preserved five intervening concurrent commits. The explicit comparison
shows only PLAN/graph/ledger integration, A0/09, C0/E04, D0/13, and
E-GENERIC/06 plus its polarization review. It changes no proof dependency
in notes 08--09. The changed PLAN and the new E control were read, rather
than pretending the pre-write snapshot was the actual parent.

Main was subsequently checked at
`6fc18e4edd481a5ef61b878daf2972e51000f8d9`, then at this file's pre-write
`29e91bcd20586f3280aa5fcd8303178658ffbc32`; the last comparison adds A0/10
only. No existing file was overwritten, no branch was replaced, and no
force push was used. This file does not invent its own future commit SHA.

The earlier reviewed finite-symmetry input is note 06, blob
`28d42103af8df33f5c20e29b2cd7302632558e27`, with fresh review
`07-luna-review-centroid.md`, blob
`7b4b5cb1f62aff3319a2578f27235b6e787085b6`.
Its pass covers its own k-defined statement, NOT the new norm and inertia
arguments merely because they reuse it.

## 7. Finite Luna obligations and execution boundary

A fresh reviewer should rebuild the following from the original equations:

1. Norm of a geometric differential ratio: prove that it is a unit on the
   original U, without assuming O(U_K)^*=K^*. Check the complete conjugate
   divisor sum and the integer sum-of-squares identity. Replay the one-closed-
   boundary-orbit torus control in note 08.
2. Polynomial target action: check finite order, the scalar integration
   constant, the complete centroid, and both pole and finite-zero divisors.
3. All-finite-value extension: reconstruct U_T as the smooth actual fiber
   product, identify its unchanged open in X_T, and verify boundary purity
   and horizontality, including singular X_T and every e=1 sheet.
4. Inertia: prove the z-adic finite-order lemma, the whole scheme-fiber
   identity of each commutator, generation by ALL finite inertia, and the
   infinity term m-b in Riemann--Hurwitz. Test both the infinite shear and
   reduced-versus-scheme fiber involution controls.
5. Descent and inverse: check Reynolds invariants, faithfulness, polynomial
   cyclic linearization, the actual fixed line, and all four inverse
   identities with the stored target change. Verify the primary theorem's
   polynomial and characteristic-zero hypotheses.
6. Finite certificate: verify degree preservation under geometric coefficient
   extension, the root-IN-Lbar criterion, source boundary ideal equality,
   and Proposition UL. Replay both field/no-field and missing/retained
   controls independently, rather than checking only the candidate's own
   transformed equations.

The inputs are finite proofs and exact formulas; no CAS certificate or gate
receipt accompanies them. No local checkout, full repository gate, or Lean
execution was performed in this continuation. Those absent executions are
not PASS. New results remain AUTHOR-PROOF until fresh review; no local/free
model has been used as referee.

## 8. Primary-reference integration proposal

Keep historical novelty unresolved. The new proofs use elementary norms,
divisors, finite-group actions, normal extension and z-adic rigidity; the
inverse and background curve facts are classical imports.

For shared-literature reconciliation, reuse the exact read-depth references
in note 09: Stacks 0DST (finite automorphisms via the derivation tangent
criterion), 0BXX (proper smooth curves and function fields), and 0C1B
(Riemann--Hurwitz); Kraft--Russell arXiv:1204.3196v1 Section 3 Lemma 2,
with the parameter variety a point and a finite cyclic group; and
Gwozdziewicz arXiv:alg-geom/9305008v1 Theorem 1.1, a polynomial Keller map
injective on an actual affine line. The latter two primary texts were reread
and the two-page Gwozdziewicz PDF visually inspected in this continuation.

No broader higher-dimensional linearization or arbitrary affine-surface
rectification theorem is imported. Proposed shared bibliography/graph
changes are left here because this lane's write scope excludes those files.
