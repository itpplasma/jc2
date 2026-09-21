# Final audit: cubic/first-E6 arbitrary-contact composition

Date: 2026-09-21.  No repository or Git state was changed.

## Frozen inputs

Candidate: `/tmp/codex-cubic-e6-contact-composition.md`, SHA-256
`245110892c6d5dc7b8e74597bd4a807e2c60c37fd9423d1a3fc7c27983185548`.

The first-E6 packet is `/tmp/astra-e6-arbitrary-contact-union-extension.md`,
SHA-256 `8cb33c3e0c2a4bd4df96098cfe433005e84a17b9f7e1be3254b4232149c3e663`,
with local and global reviews respectively
`9e8e150a6f60e0e1eb4a94b964ade60475632285b221cefa7cb9c51206a3caa9` and
`a0e5ba088a4d61f1d9a5c24d80db653fc25234c925fa434c3d3f64683348e068`.
The cubic inputs are C177--180 at main `29cab902`; the reviewed v2 marked
cubic core has SHA-256 `e4970875330b13add2ad34c28318afa577cee6a70a0f635a73c0d39387b78957`
and its review `618d492d85ef2868d211513e9780f6d71c10b184fe3a7e7a98169be74f3070d3`.

## Verdict and first gap

**PASS, scoped and conditional.**  The candidate faithfully composes the
reviewed cubic C177--180 contract with the first-E6 arbitrary-contact packet.
I found no invalid bridge inside that composition and no hidden use of a
generic Keller source, a global product/root factorization, or a full
singular-union isotopy.

The first unsupported bridge on an unconditional reading is the imported
actual-source/geometric interface: C31/C126 finite-normalization labels and
common-frame paths, C168--170 marked action/retention transport, and the
generic shifted union's genuinely marked jointly generating cores with their
own-centralizer data. These are explicit premises of the constituent reviews,
not conclusions silently produced by this short composition. Under them the
composition is valid.

## Interface check

The two component adapters meet at the same representation-level interface.
The generic shifted union is used only to obtain maps

    B_(n_i) -> G_epsilon -> Sym(Omega),

whose images jointly generate the original source image. The source itself,
its degree `mu`, retained labels, intrinsic tests, and every Euler quantity
remain those of the original target/source pair. No hypothetical source over
the shifted union is introduced.

The cubic input supplies an actual positive root marking, a compact marked
`B_3` core, full cusp peripheral/centralizer control, and the two-view cusp
test. The E6 input supplies the actual analytic E6 knot-group action first;
only after equality of that action with the generic marked action does the
local `B_4` root epimorphism and its kernel enter. Thus the cubic `B_3` and E6
`B_4` maps are not conflated, and componentwise affine/scalar normalizations
are used only for individual witness construction, never as a coordinate
change of the union.

The common-fibre argument is compatible with the mixture: each discriminant
is monic in `y` after the allowed scalar normalization, the cubic contributes
its two fibre punctures, and the product remains monic. The cubic degree-three
infinity jet and the E6 finite germ are independent pieces of the relative
resolution; the no-escape and common-collar adapters depend on degree,
leading coefficient, and fixed polynomial differences, not on an intrinsic
node in every component.

## Mixed intrinsic/contact points

At a cubic-cusp/E6 collision (and similarly at E6/E6 or cubic/ordinary
collisions), `k_p` counts distinct global components, while tests use analytic
branches only locally. The cubic contributes a pair of actual slice tests;
the E6 contributes a triple of lifted adjacent-half-twist tests, all views of
one analytic E6 branch. The actual full source fibre count `n_p` is retained
in the mutual correction; neither component test is substituted for it at a
mutual point.

The C126 orbit decomposition then applies unchanged. A missing orbit has one
owning analytic source branch. Every test belonging to a nonowning component
contains the whole orbit, because its pair/triple conjugator paths are actual
local paths and preserve that orbit. If `a_y` is the owning component's
retained contribution, the orbit contributes

    (k_p-1)|O_y| - ((k_p-1)|O_y| + a_y) = -a_y.

Therefore the exact correction remains

    C_p = -sum_(missing y over p) a_y <= 0,

with no contact-multiplicity or branch-count substitution. This is precisely
the point at which a hidden cubic/E6 mismatch would have broken the proof;
the imported local review supplies the needed individual knot-action equality
before root reduction and the triple-test orbit statement.

## Intrinsic ledgers and final inequality

For a cubic, `r=2`, there is one cusp and no intrinsic node, so its component
ledger is exactly

    E_i = |R_(i,1) intersect R_(i,2)| = |T_i|.

For ordinary degree at least four and exact first-E6 degree at least five, the
reviewed node/ledger argument gives the same `E_i=|T_i|`; for first E6 this
uses the reviewed `W_i-C_E` identity and the intrinsic ordinary node to force
`C_E=0`. Every `T_i` is fixed by the corresponding representation-level core.

The core images jointly generate the original transitive action. Thus for
`mu>1` their common test intersection is empty and

    sum_i |T_i| <= mu(h-1).

On the original plane source,

    1 = chi(C^2)
      = -mu(h-1) + sum_i |T_i| + sum_p C_p <= 0,

which is the stated contradiction. The `h=1` boundary is included: there are
no mutual corrections, and transitivity forces the sole `T_1` empty. The
cubic one-component case uses its actual isolated-cusp source-fibre formula;
the E6 one-component case uses the reviewed isolated E6 triple formula. At
mutual intrinsic points, only the component-test count is used.

## Terminology correction

The global constituent review says “two E6 slice meridians” in its common
collar paragraph. In this composition that wording should be read as the
E6 triple-test package (three lifted standard adjacent half twists), not as
three analytic branches. The arithmetic and the retained-orbit argument use
the triple formulation from the local review and C160--161; the typo is not
load-bearing.

## Conditional boundary / non-claims

The result remains conditional on the explicitly reviewed C31/C126 source
interface, marked branch deletion/peripheral diagrams, C168--170 image and
retention transport, C162--163/C149--157 generic core geometry, and the
single-component cubic and first-E6 root/peripheral contracts. It does not
cover multiple or higher E6 profiles on one component, arbitrary
non-graph-dual components, or unrestricted JC2. No repository files were
edited.
