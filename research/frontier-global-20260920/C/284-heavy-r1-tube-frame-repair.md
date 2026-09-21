# Unibranch local groups in the actual retained tube frame

2026-09-21. **AUTHOR PROOF / independent review required.** Scratch repair
of `sol-r1-unibranch-core-euler.md` (SHA-256
`47b843f45771e1d74c5dda6b6c97caad3b1c2b2b6f052b1202bf116a8e9244c8`).
It addresses the first gap in `luna-review-r1-unibranch-core-euler.md`.
Research inspected at `9a7c86681ca51a05fab5797abe653c13430d36dc`.

## 1. Exact result and the remaining distinction

The actual source supplies a common retained set when **all connectors are
chosen in the same normal tube over the smooth target curve**. Path
independence of individual sheets is neither asserted nor needed. In that
connector class, source Euler proves that the unibranch local groups share
at least one retained fixed sheet. Consequently they cannot jointly generate
a transitive action of degree greater than one.

This repairs the source adapter. It does not prove that an arbitrary known
generating tuple of local groups can be put in this frame while retaining
generation. Independent conjugations of its entries need not preserve the
generated group; section 5 gives an exact control.

## 2. Source, tube, and prescribed connectors

Let `F:X=A2 -> A2` be an actual polynomial Keller map, let `D=S_F` be its
complete reduced nonproper divisor, and assume `D=C` is irreducible with
normalization `A1`. Let its finite singularities be `N` ordinary nodes and
`k>=1` unibranch points `y_1,...,y_k` of arbitrary analytic types. Put

    C^o = C minus Sing(C),   V = A2 minus C,
    G = pi_1(V,b_0),        rho:G -> Sym(Omega),   |Omega|=mu.

The source cover over `V` is connected. C201--202 supplies its finite normal
extension `pi:Y -> A2`, with `X=Y minus M` and no isolated omitted points.
C31 makes `F^-1(C^o) -> C^o` a finite etale cover of constant degree `d`.

Choose an actual oriented normal circle bundle `P -> C^o`, embedded in `V`,
with possibly varying sufficiently small radius, and a basepoint `b_0` on
it. The retained subset `R subset Omega` is the set of sheets whose radial
limits belong to `X`; its size is `d`. For the finite collection of paths
used below it suffices to take a tube over a compact neighborhood of their
projections, and choose a uniformly small radius there. Thus no assertion
about a uniform radius on the noncompact curve is required.

For each `y_i`, take a sufficiently small local ball `B_i` and a smooth
point `z_i` of its unique analytic branch. Choose a point `b_i` on a small
positive normal circle above `z_i`, with this circle contained in `B_i`.
The normal radii and the tube can be chosen so that `b_i` is in `P`.
Choose a path

    tau_i:[0,1] -> P,  tau_i(0)=b_0,  tau_i(1)=b_i.

Such paths exist: `C^o` is connected, its circle fibres are connected, and
its smooth normal bundle is locally trivial. Fix these paths, rather than
identifying them with unspecified pre-existing ZVK connectors. Define

    K_i = image of pi_1(B_i minus C,b_i) in G
          using the whisker tau_i.

All these groups, the cover action, and all retained tests now use the SAME
basepoint and the SAME specified path choices.

## 3. Actual retained transport lemma

**Lemma.** Parallel transport of the complement cover along any path in `P`
sends the retained set at its starting normal circle bijectively onto the
retained set at its ending normal circle. In particular each local branch
retained set at `b_i`, pulled back along `tau_i`, is exactly `R`.

**Proof.** At a retained point over `C^o`, `F` is an analytic isomorphism.
Its restriction to `F^-1(C^o)` is finite etale by C31. In product charts for
the normal disk bundle, every retained branch therefore gives a degree-one
normal-disk section. The normal meridian fixes its sheet. Continuing these
sections along a path in `C^o` agrees with path lifting in the finite etale
curve cover and permutes its retained points.

More explicitly, cover the compact projected path by finitely many such
charts and subdivide the path. On each subinterval choose its normal radius
small enough that all retained inverse charts remain in `X`. On overlaps
the inverse charts agree by uniqueness of continuation of the complement
cover. Retained labels therefore transport bijectively; the reverse path
gives the inverse. Normal-circle rotations fix these labels and changes of
trivialization cause no change to the assertion. Missing degree-one sheets
are not included simply because their meridians are fixed. This is the
pathwise form of reviewed C3P Lemma 2.1. QED.

A loop in `P` may permute individual elements of `R`; it preserves `R` as a
set. This is sufficient. Two choices of `tau_i` with the same endpoints
differ by a based loop in `P`, so their comparison lies in the actual
peripheral image `Gamma=image pi_1(P)`, which preserves `R`. No calculation
identifying `Gamma` with a centralizer is used.

In particular a detour around a deleted node preimage is made on `C^o` and
lifted to `P`. Its comparison loop is a loop in this same normal bundle.
Its effect on retained sheets is controlled by the lemma, without guessing
an external based word for the other node meridian. This establishes the
node-detour requirement at the abstract actual-source level; a proposed
explicit ZVK word must still be checked to represent that very path.

By C31, because `y_i` has exactly one analytic branch,

    n_i = #F^-1(y_i) = |R intersect Fix(rho(K_i))|.          (3.1)

Indeed the C31 local branch set is the set at `b_i` just transported in the
lemma. Its pullback is `R`, and its local group is exactly the `K_i` defined
with `tau_i`. This is the missing equality, now with its actual source and
path construction. It does not identify retained sets attached to arbitrary
slice meridians or arbitrary complement paths.

## 4. Source forces a common retained fixed sheet

**Theorem.** For every collection of the tube connectors just specified,

    | R intersect intersection_i Fix(rho(K_i)) | >= 1.      (4.1)

Thus if `mu>1`, the subgroup generated by these `rho(K_i)` is not transitive.
In particular an actual based proof that they jointly generate `rho(G)`
excludes `C` as the complete nonproper divisor of a nontrivial Keller map.

**Proof.** Since the normalization is `A1`,

    chi(C^o)=1-2N-k,   chi(A2 minus C)=N.

At each node C126 gives `n_node=2d-mu`. To recall why equality, its local
group is generated by the two branch meridians; each fixes its branch's
retained set. Their retained intersection is therefore fixed by the whole
local group. C31 counts this intersection, and C126's disjoint-complement
identity gives its size `2d-mu` in the actual node frame.

Using C31's Euler stratification and (3.1),

    1 = mu*N + d*(1-2N-k) + N*(2d-mu) + sum_i n_i,
    sum_i n_i = (k-1)d+1.                                 (4.2)

For `T_i=R intersect Fix(rho(K_i))`, every element outside their intersection
is missing from at least one `T_i`. The elementary union bound gives

    |intersection_i T_i| >= sum_i |T_i| - (k-1)|R| = 1.

This proves (4.1). A point fixed by every generating subgroup is fixed by
their generated group. A transitive action on more than one sheet has no
globally fixed point, proving the last assertions. QED.

This formulation also handles `k=1`; source Euler gives `n_1=1` and the
local group has a retained fixed point. If `d=0`, (4.2) is already impossible.
No conductor estimate, primitive projection, real form, or rank condition
is used. The theorem is therefore a consumer for all heavy-R1 configurations
of the stated node-plus-unibranch type, as well as other such profiles.

## 5. Exact obstruction to aligning arbitrary generating connectors

On `Omega={1,2,3}` let

    L_1=< (12) >,   S_1={3},
    L_2=< (23) >,   S_2={1}.

Both local retained counts are one. With `k=2,d=1,N=0`, the source-Euler
cardinality equation is `1=-1+1+1`. The two displayed groups generate
`S_3`, while `S_1` and `S_2` are not the same retained set.

Rewhisker the second entry by `g=(13)`. Then

    g S_2={3}=S_1,   g L_2 g^-1=< (12) >=L_1.

The aligned groups now share the retained fixed point `3` and generate an
intransitive group. Thus the assertion "first prove joint generation using
arbitrary connectors, then independently align their retained sets" is
false even when every local generator is a meridian image, every local
action is nontransitive, and all displayed Euler counts hold.

Each cyclic local image factors through the abelianization of any
unibranch plane-curve local group, followed by reduction mod two. This
control does not assert an actual algebraic target, its peripheral map,
C4, or a Keller realization. It refutes the independent-conjugation
inference only. The companion checker verifies both permutation groups,
the retained sets, the count, and the change under conjugation.

## 6. Frozen dependencies and exact boundary of the repair

SHA-256 hashes of the actual files read:

* C31: `426f1de9af3536a9cdb5ea81b90515ef72b4646d1503dcea19cd3b425bc6e5f0`.
* C126: `6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065`.
* C201: `1894446186b2eb2de07599a12f03140c36812f53e221f84ab314a8a125e409be`.
* C202: `ae6dd997fc7d5bbb31089c180ebe8ea44fa075c15ccb6de70f799d93dafb7236`.
* boundary-torsion/06 C3P:
  `b0a9e547fc6162e4561d7e6b2b490e357c3e1eea4606f0e98042a4ead902b8df`.
* boundary-torsion/07 C3P review:
  `f65c6670c2e992ba3986abd21c03ad2899306d9675e3d5d8906f0bd5bbbd747d`.

C264--269 were inspected for the R1 consumer but are not logical premises
of this repair. Their conductor classification and member-transfer scopes
are unchanged. The direct conductor-to-support falsifier in the earlier
packet also survives unchanged.

**FIRST OPEN IMPLICATION:** the local groups at the bad unibranch points,
with these actual tube connectors, jointly generate a transitive image for
every intended heavy-R1 curve. No proof of this implication is supplied.

**NON-CLAIMS:** no arbitrary-connector generation theorem, no analytic-type
classification, no multibranch-bad-point extension, no universal R1 or deep
infinity exclusion, and no unrestricted JC2 proof. The new theorem supplies
the formerly missing common-frame source adapter and a uniform fixed-sheet
consumer; it does not construct the remaining geometric generation input.
