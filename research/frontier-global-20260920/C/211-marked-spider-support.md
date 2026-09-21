# General disjoint nodal pairs: source ledger and a marked-topology boundary

2026-09-21. DISCOVER / FALSIFY. Author candidate, not independently reviewed.
Research pin supplied by controller: `4c4a229e`. No repository edits or Git.

## 1. Scope and frozen inputs

Terminal target: exclude a Keller map `F:A²→A²` of degree `mu>1` whose COMPLETE
nonproper set is the disjoint union `D0 ⊔ D1`, each irreducible, normalized by
`A¹`, and with only ordinary nodes. The previous Chebyshev theorem is frozen;
this note does not replace its marked chain hypothesis by Euler data.
The new positive result is the marked SPIDER support theorem in §6. It gives
the required inequality for E6- and E8-shaped arm systems once their exact
common-frame producer is supplied; the universal geometric producer remains
open. Sections 4--5 delimit weaker replacements that do not supply it.

Inputs, SHA256:

- C31, `research/frontier-global-20260920/C/31-local-retention-and-source-euler.md`:
  `426f1de9af3536a9cdb5ea81b90515ef72b4646d1503dcea19cd3b425bc6e5f0`.
- C126, `.../C/126-luna-review-t123-branch-separation.md`:
  `6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065`.
- `sol-common-pencil-suzuki-scope.md`:
  `000fdffffc9723d573a03a980d3850d5e4d818d88688f1ee06e36964c3db4d66`.
- Primary-source audit `luna-suzuki-primary-scope.md`:
  `cc5ed117bea4846f98579c8a66cf8c195f5d11ae822f7aa2e8aa3244a0db1569`.
- Suzuki's publisher PDF, `suzuki-audit-tmp/suzuki1974.pdf`:
  `cd3b20734e38d0b101a304158bf6c9ad0c1b71adeb5f8c7a727702bd6178e8a0`.
- Earlier author theorem `astra-chebyshev-pencil-generalization.md`:
  `cf3977ef57bec66cb4cde32a53e207ffeb2eefafd4884b633ff98ef98a675ee0`.

Scratch paths are relative to `/home/ert/proj/jc2-scratch.WuqWEE`; research
paths to `/home/ert/proj/jc2`. The concurrent external manuscript is NOT an
input theorem. Suzuki is used only in the audited primary-source scope.

## 2. What the actual source forces

Let `nu_i` be the node count and `d_i` the ACTUAL retained degree over
`D_i^sm`. At every node of `D_i`, C126 and C31 give retained branch sets
`R,R'`, each of size `d_i`, with `R ∪ R'=Omega`. The actual number of source
points over that node is therefore `2d_i−mu`. This is not the cardinality of
an arbitrary fixed-point set: retained unramified missing sheets are excluded.

The strata have Euler characteristics

    chi(D_i^sm)=1−2nu_i,    chi(A²\D)=nu_0+nu_1−1.

Consequently the ORIGINAL source, without quotienting its sheet action, has

    1 = mu(nu_0+nu_1−1)
        + Σ_i d_i(1−2nu_i) + Σ_i nu_i(2d_i−mu)
      = d_0+d_1−mu.                                      (2.1)

Thus `d_0+d_1=mu+1`, and at a genuine based positive meridian `m_i`,
`d_i ≤ |Fix rho(m_i)|`. Any marked target argument proving

    |Fix rho(m_0)| + |Fix rho(m_1)| ≤ mu                   (2.2)

would finish the exclusion. Since each nodal fibre has a node,
`d_i≥mu/2`. Completeness of `D` is essential to (2.1).

## 3. A compact nodal smoothing strengthens the Suzuki conclusion

The audited common-pencil/Suzuki argument gives a primitive polynomial `H`,
distinct complete fibres `D_i=H^{-1}(c_i)`, a common count `nu_0=nu_1=N`, and

    2g+n_infinity−1=2N.                                  (3.1)

One can additionally prove `g=N`, `n_infinity=1`; this is NOT obtained by
declaring that a zero infinity Euler jump determines an infinity link.

Choose a closed disk in the normalization `A¹` containing all `2N` inverse
images of the nodes in its interior. Its nodal image is compact and has one
boundary circle. Remove small node neighborhoods: the remaining smooth part
is a disk with `2N` holes. For a small nonzero change of the fibre value,
compact submersion transport identifies this smooth part and its boundary
collars with a piece of a nearby smooth fibre. At each node the local model
`uv=t` glues an annulus to the corresponding two boundary circles. The result
is an embedded compact genus-`N` surface with one boundary circle in the
nearby generic fibre: its Euler characteristic is `1−2N` and its boundary is
the original outer circle. Hence the generic compactification has genus at
least `N`. Since every affine generic fibre has at least one puncture, (3.1)
forces `g=N`, `n_infinity=1`.

This argument uses only finitely many compact charts and collars. It makes
no assertion that an arbitrary large sphere is a uniform fibre boundary.
The `N` local vanishing circles at either value form a disjoint cut system:
cutting along them recovers the connected planar piece with `2N+1` boundary
circles. In the whole genus-`N`, one-puncture fibre they are a maximal
nonseparating cut system. This still does NOT identify the intersections
between the two different cut systems, their based words, or their link at
infinity.

## 4. Exact non-Chebyshev target control

Let

    G(x)=x³−(9/4)x,
    H(x,y)=G(x)+y⁴+6(x−3/2)y²,
    c=3sqrt(3)/4.

Then the two complete fibres `H=±c` are disjoint irreducible quartics, each
normalized by `A¹` and each having exactly three ordinary nodes. A generic
fibre is a smooth plane quartic and is therefore nonhyperelliptic of genus 3.
Thus a common parameter-degree-2 coordinate cannot be inferred from the
disjoint nodal hypotheses or from Suzuki saturation.

Here is an exact check. `H_y=4y(y²+3x−9/2)`. On `y=0`, the critical points
have `x=±sqrt(3)/2`; their values are `G(x)=∓c`. On the other critical branch,
`y²=−3(x−3/2)`, completing the square gives

    G(x)−9(x−3/2)²=G(x−3).

The remaining critical points have `x=3±sqrt(3)/2`, with two nonzero choices
of `y` for each `x`, and the respective values are again `∓c`. All are Morse:
on `y=0` the Hessian determinant is `72x(x−3/2)≠0`; on the other branch the
Schur complement is `G''(x−3)=6(x−3)≠0` and `H_yy=8y²≠0`.

The projective equation of any fibre is

    Y⁴+6XY²Z−9Y²Z²+X³Z−(9/4)XZ³−c'Z⁴=0.

Its only point at infinity is `[1:0:0]`, where the derivative with respect
to `Z` is 1. Thus every fibre has exactly one smooth branch at infinity.
Every positive-dimensional affine component must meet infinity, so this
one smooth branch also proves irreducibility and reducedness. Each special
quartic has arithmetic genus 3 and exactly three nodes, hence normalization
`P¹`; removing its single infinity point gives `A¹`. The generic projective
quartic is smooth everywhere, of genus 3; its canonical embedding is the
plane-quartic embedding, excluding hyperellipticity. Its affine coordinate
poles at infinity have orders 4 and 3.

This is a TARGET pencil, not a Keller map, and not a counterexample to the
desired actual-source exclusion. No marked E6 node presentation is asserted
merely from the weighted leading terms or the genus.

## 5. Full multitwist-action control: Euler and node support do not suffice

This section tests a proposed universal implication from two positive maximal
nodal degenerations. It is NOT a polynomial target or an actual Keller source.

For `N≥2`, let `K=F(a_1,b_1,...,a_N,b_N)` and define automorphisms

    S(a_i)=a_i,       S(b_i)=b_i a_i,
    T(a_i)=a_i b_i^-1, T(b_i)=b_i.

These are the positive twists of standard dual curves on each of `N`
one-holed tori, assembled by boundary connected sum. Both products fix the
based boundary word `Π_i[a_i,b_i]`. Each set of `N` twisting curves is a
maximal cut system on a genus-`N`, one-boundary surface. Put
`G_N=K⋊<s,t>` using these exact automorphisms; the base group is free.

On `Omega={1,2,3,4,5}`, choose `j_i∈{4,5}`, using both values, and put

    s=(12),  t=(23),
    a_i=(12)(3 j_i),   b_i=(1 j_i)(23).                  (5.1)

On each four-element set `{1,2,3,j_i}`, `a_i,b_i` are commuting double
transpositions. Direct multiplication gives all four semidirect relations:

    s a_i s^-1=a_i,        s b_i s^-1=b_i a_i,
    t b_i t^-1=b_i,        t a_i t^-1=a_i b_i^-1.

The paired positive node meridians of the standard handle degenerations are

    (s,a_i s)=((12),(3 j_i)),
    (t,b_i^-1 t)=((23),(1 j_i)).                         (5.2)

These are conjugate within their respective components already in `G_N`:
`a_i s=b_i^-1 s b_i`, and `b_i^-1 t=a_i^-1 t a_i`.
Their moved supports are disjoint. Retain EVERY fixed sheet of each meridian,
and transport that prescription by conjugacy. It is automatically equivariant
for all peripheral transport; at every node the two retained tests have union
`Omega` and intersection of size one. Thus `d_0=d_1=3`, and the full nodal
Euler ledger has

    mu=5,   d_0+d_1=6=mu+1,   n_{i,node}=1.

The fibre image alone is transitive: for `j_1=4,j_2=5`, the orbit of 1 under
the four displayed double transpositions contains all five sheets. It is
in fact `A5`, as an independent exact closure check of 60 permutations confirms.
The group generated by the full image is `S5`.

Hence positivity, two maximal cut systems, the complete free-by-free
monodromy action, fibre transitivity, actual-form local node tests, and the
source Euler equation DO NOT imply (2.2). The obstruction is not merely the
absence of a chosen base braid relation: these automorphisms also satisfy the
usual cubic braid relation on every handle simultaneously.

### 5.1 This control fails the source C4 condition

It must not be promoted to a source example. For `N=2`, `j_1=4,j_2=5`, take
the index-five action groupoid of the exact presentation above and fill the
retained loops: `s` at sheets 3,4,5 and `t` at sheets 1,4,5. A nonzero integral
one-cocycle on its oriented generator edges is the following table; inversely
oriented edges have the negative weight of the corresponding forward edge.

| edge at sheet | 1 | 2 | 3 | 4 | 5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| s | 0 | 1 | 0 | 0 | 0 |
| t | 0 | 0 | 1 | 0 | 0 |
| a_1 | -1 | 0 | 0 | 1 | 0 |
| b_1 | -1 | 0 | 1 | 0 | 0 |
| a_2 | -1 | 0 | 0 | 0 | 1 |
| b_2 | -1 | 0 | 1 | 0 | 0 |

Substitution in the eight semidirect relators at all five sheets gives zero,
as do all six retained loops. But the closed lift of `s²` at sheet 1 has
weight 1. Thus the retained filling has nonzero `H¹`, contrary to source C4.
An independent integer relation-matrix check gives `H_1=Z`: after contracting
the tree edges `s@1,t@2,a_1@3,a_2@3`, there are 26 generators, relation rank
25, and all nonzero Smith invariants are 1. The displayed cocycle alone
already proves the required nonvanishing without relying on that computation.

### 5.2 Connected incidence is still insufficient for this weaker implication

In the genus-two model choose a simple curve `gamma` formed by band-summing
the slope `(1,1)` curve on the two handles. With the standard boundary access
arcs it represents `a_1 b_1 a_2 b_2`, up to conjugacy. Its permutation image
is a 3-cycle on `{2,4,5}`. Let `psi` be the third power of its positive twist.
Twisting inserts conjugates of `gamma³` at each crossing; hence
`rho∘psi=rho` on the entire fibre group, not only on homology.

Replace the A cut system by its image under `psi`, retaining the B system.
The first monodromy becomes `S'=psi S psi^-1`, and the representation still
satisfies `rho(S'(w))=s rho(w)s^-1`. All node tests for the first degeneration
are transported by `psi`, so their permutation images and retained sets are
unchanged; the second degeneration is unchanged. Both remain positive
maximal nodal degenerations with exactly the same five-sheet control.

Nevertheless the incidence graph is now connected. Each old `A_i,B_j`
intersects `gamma` algebraically once. The twist transvection gives

    |<psi(A_i),B_j>| ≥ 3−delta_ij >0.

Thus every transformed A curve meets every B curve. This example has multiple
intersections and is NOT a tree, and it is NOT asserted to have polynomial
infinity topology. Nor is C4 asserted for this transformed control. It
refutes only the claim that adding connected geometric incidence to the
conditions at the start of §5 already proves (2.2).

## 6. Marked spider support theorem: a reusable E6/E8 consumer

The statement is purely about an actual permutation representation; there is
no assertion that an abstract action has a Keller realization.

Let `Omega` be a finite set of size `mu>1`. A spider is a finite tree which
is the union of nonempty arms meeting at a single central vertex `z`; the
interiors of its arms are pairwise disjoint. A path, with an interior vertex
chosen as its centre, is allowed. Give the vertices a proper two-colouring
`epsilon(v)∈{0,1}`. Suppose there are permutations `s_0,s_1,q_v` such that:

1. They jointly generate a transitive action on `Omega`.
2. For every vertex, put `r_v=s_{epsilon(v)}` and `c_v=q_v^-1 r_v`.
   The permutations `r_v,c_v` are conjugate and have disjoint moved supports.
   This is the SAME-FRAME actual positive node pair, not merely a vanishing
   cycle up to an unspecified free-group conjugacy.
3. If `l` is a leaf with neighbour `v`, there is `eta_l∈{1,-1}` such that

       c_v = q_l^(-eta_l) r_v q_l^(eta_l).                (6.1)

4. On each arm, write `v_0=l,v_1,...,v_k=z` in order from its leaf. For
   `1≤j<k`, the actual permutation `q_{v_{j+1}}` belongs to

       <s_0,s_1,q_{v_{j-1}},q_{v_j}>.                    (6.2)

   Exact based degree-two Nielsen recurrences suffice; this membership may
   not be inferred merely from the unbased intersection graph.
5. The leaves include both colours.

Then

    |Supp s_0|=|Supp s_1|=mu/2,
    |Fix s_0|+|Fix s_1|=mu.                              (6.3)

In particular, a hypothetical source with the original ledger (2.1) and
retained tests contained in these two fixed sets is impossible.

### Proof

Write `u_i=|Supp s_i|`. At any vertex, `q_v=r_v c_v^-1`. By hypothesis 2
the two factors have disjoint supports and equal support sizes, so

    Supp q_v=Supp r_v ⊔ Supp c_v,
    |Supp q_v|=2u_{epsilon(v)}.                          (6.4)

We first obtain a sharper leaf inequality than mere support containment.
Fix a leaf `l` of colour `i`, with neighbour of colour `1−i`, and put
`D_l=Supp q_l`, `B=Supp s_{1−i}`. Hypotheses 2 and (6.1) give

    B ∩ q_l^(-eta_l)(B)=empty.

If a point of `B` were fixed by `q_l`, it would belong to this intersection.
Thus `B⊂D_l`; since a permutation preserves its moved support, its translated
copy is also contained in `D_l`. These copies are disjoint and have equal
size. Consequently

    2u_{1−i} ≤ |D_l| = 2u_i.                            (6.5)

Leaves of both colours yield `u_0=u_1=:u`. Therefore EVERY vertex has moved
support of size `2u`. Also each leaf carrier `D_l` contains both base supports:
its own by (6.4), and the other by the argument above.

Let `L_l=<s_0,s_1,q_l>`. Every element of `L_l` fixes `Omega\D_l` pointwise.
Equation (6.1), together with `q_v=r_v c_v^-1`, shows that the leaf's neighbour
`q_v` belongs to `L_l`. Now (6.2) inductively puts every vertex permutation on
this arm, INCLUDING the central one, in `L_l`. Hence

    Supp q_z ⊂ D_l.

Both sets have size `2u`, so `D_l=Supp q_z` for every leaf. Denote this common
set by `D`. Every vertex belongs to an arm, so all `q_v` are supported in
`D`; both base permutations are supported there as well. If `u=0`, all
generators are trivial, contradicting transitivity on `mu>1` points. Thus
`D` is nonempty. Transitivity now forces `D=Omega`, proving `mu=2u` and
(6.3). Finally (2.1) gives

    mu+1=d_0+d_1 ≤ |Fix s_0|+|Fix s_1|=mu,

the required contradiction. No source Euler equation was transported to a
quotient, a block action, a deformed target, or a hypothetical generic source.

### Exact Nielsen inputs which suffice

At a left-type leaf, the identity

    r_v q_l r_v^-1 = q_l q_v^-1

rearranges to (6.1) with `eta_l=1`. At a right-type leaf, the identity

    r_v q_l r_v^-1 = q_v q_l

gives (6.1) with `eta_l=-1`. At an internal degree-two arm vertex, a standard
common-frame recurrence

    r q_{v_j} r^-1 = q_{v_{j-1}} q_{v_j} q_{v_{j+1}}^-1

gives (6.2) by solving for `q_{v_{j+1}}`; its reversed version works as well.
Here `r` is the opposite-colour base permutation. Crucially, the theorem
does NOT require any guessed monodromy formula at the central branching
vertex. It synchronizes the arm carriers through the cardinality of its
actual `q_z` support.

### Named consumers and the remaining producer obligation

- An E6 spider has arm lengths `(1,2,2)`; an E8 spider has `(1,2,4)`.
  Each has odd and even arm lengths, hence leaves of both colours. Thus the
  theorem applies to every actual marked realization satisfying 1--4.
- The even-vertex A chain is recovered by choosing an interior centre.
- Arbitrary mixed-parity spiders are covered; no finite permutation
  enumeration or degree bound occurs in the proof.

The first unresolved geometric implication is EXACT: from the original
polynomial pencil, construct based loops `q_v`, positive node pairs
`(s_i,q_v^-1s_i)`, the leaf identities (6.1), and the degree-two memberships
(6.2), all in one representation frame, with their images generating the
actual source action. The genuine branch signs and peripheral paths matter.
An unbased E6/E8 incidence diagram, a Coxeter matrix, an equality of Euler
defects, or a finite computational presentation fingerprint does not supply
this producer. Nor has this note proved that every general disjoint nodal
pair has an A/E6/E8 spider realization at all.

## 7. Handoff

Proved candidate results: the compact nodal-core genus/one-puncture adapter
(§3), the exact non-Chebyshev quartic target (§4), the exact weaker-mechanism
controls (§5), and the representation-level spider support theorem (§6).
The desired universal actual-source exclusion remains conditional on the
explicit geometric producer just stated. No universal JC2 claim is made.

Next distinct action: produce and independently audit the E6 common-frame
arm/node marking for the quartic target; §6 is ready to consume it. A
separate infinity classification would be needed before this gives all
disjoint nodal A1-normalized polynomial pairs. The finite scratch search
`astra-e6-tree-support-control.py` is exploratory only, with an unproved
geometric model identification; it is NOT evidence for the universal theorem
and is not a dependency of any result in this note.
