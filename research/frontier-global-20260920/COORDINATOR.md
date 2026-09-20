# C programme restart guide

20 September 2026. This is a handoff for a fresh Luna coordinator.
`PLAN.md` remains the only live task queue and `docs/proof-graph.yaml` owns
evidence status. This guide records the mathematical contracts and execution
rules, not a competing queue. JC2 remains open.

## Start with the current source

Work in `/home/ert/proj/jc2`. Read its `AGENTS.md`, `PLAN.md`, and
`docs/agent/research-workflow.md`. Fetch main and compare with the shared
checkout without resetting, switching, cleaning, or stashing another session's
work. Query the canonical node:

    python3 scripts/proof_context.py --node C_20260920_UNIVERSAL_SOURCE_LABELLED_INCOMPATIBILITY --deps 1

Then read only the selected proof, its review, and the dependencies actually
used. Graph indexing is not a dependency-closure proof. Preserve weaker claims
when a note, graph entry, and review disagree.

The user now requests Sol-low workers for distinct proof attempts.
A separate process handles new reviews; finish
existing frozen reviews without creating duplicate assignments. Earlier
no-agent instructions and the repository's Astra pause are superseded at this
scope. Authors never promote their own packets. The controller owns
integration. Do not restart the parked local/free-model fleet.

## The mathematical input

The Sol discovery wave added C/37 (Hermitian projective strata and finite
refinements, with an exact F4 right-row conjugacy) and C/38 (reducible
regular-perfect incidence bounds), both author proofs awaiting independent
review. C/39 now supplies projective transitivity for actual infinite
specialization families using Chen--Lubotzky--Tiep's finite-image theorem,
checked in the primary text. Arbitrary parameters and other subgroup
actions are still outside that result; do not repeat the completed
natural-projective-orbit calculation.
C/40 strengthens this to all transitive actions of every full classical
image in its stated field ranges. Three Sol tasks supplied the primitive
reduction and split/unitary estimates; the controller closed both small-field
cases using the ATLAS-origin maximal lists and replayed involution counts.
This is author evidence, not independent review. The next distinct
discovery scopes are proper semisimple finite images and degenerate
parameters t^4=1. Non-Burau B4 actions remain outside this specialization
programme. Frozen source for review is the commit containing C/40 plus
its explicit C/31 and primary-literature dependencies.
C/36 guards against using Kaliman connectivity in an unchanged quartic
pencil. Claude's new contractible/end-topology packet is separate author
work; it is not automatically a proof or a decision procedure.

The independent Sage count oracle for C/37 uses the installed command
`sage research/frontier-global-20260920/C/check_hermitian_euler.py`.
This installation does not support `sage -python`. Exact tests check
s=2,3,4,5 and the F4 marked conjugacy, not orbit fullness in all fields.

For a hypothetical noninvertible Keller map, use its **complete** nonproper
divisor `D=union h_i`, not a selected component in isolation. Each component
has normalization `A1`; all meet the same target point at infinity. In the
fixed legal Chau frame its polynomial parametrization has degrees

    (m'_i*r, m'_i*s),    gcd(r,s)=1, r<s,

with the shared leading-coefficient ratio. Track the actual legal coordinate
transport. Do not replace `m'_i` by the generic covering degree `mu`.

Organize geometry by component count, the `m'_i`, finite singularities, and
relative infinity contacts. These data help organize exclusions; a coarse
splice or resolution tree does **not** determine the full marked braid words.
The complete geometric braid data remain part of the cover input.

## Two-stage elimination

First discard target classes whose **whole** complement group is abelian, or
whose complete marked link-group/common-power adapter has a reviewed
retained-filling obstruction. No covering-degree enumeration is needed there.

The reviewed coprime irreducible Nori application is in `C/01` and `C/02`.
For `m'=1` and ordinary affine nodes it gives cyclic complement at every
degree. Resolving the other finite singularities leaves the margin

    C^2 - 2*nodes = r+s-1-E_fin.

Thus a survivor must have `E_fin>=r+s-1`. An ordinary cusp costs four in the
specified resolution. This is not an exclusion of all cusps, all irreducible
curves, or any component considered inside a larger divisor.

The next target-only calculation is simultaneous resolution for arbitrary
component counts and `m'_i`. Keep the multiplicity of **each strict component**
at every center, including zero, and include smooth centers forced by another
branch and the final transversality blowups. The general ledger, independently
reviewed in `C/11`, is

    C_i^2 - 2*n_i = 3*d_i-2-sum_b multiplicity_b(C_i).

It requires an actual simultaneous embedded resolution, not a synthetic
multiplicity profile. Positivity for every component permits Nori; the
identity does not force positivity for actual sources. The arithmetic checker
does not certify that a profile is geometrically realizable.

The first simultaneous infinite class is `C/16`, independently reviewed in
`C/18`: a nodal union of any finite number of distinct vertical translates of
a coprime-degree `(r,s)` nodal polynomial curve has component margin `r-1>0`
and full complement `Z^k`. The proof includes the entire shared infinity
resolution. Do not extend it to unrelated components, tangencies, or cusps.

After pruning, every survivor passes through the same marked-cover tests:
transitivity; actually retained fixed meridian sheets; complete peripheral
orbits; normal generation by retained meridian lifts; and plane homology and
Euler conditions. The possible final obstructions are failure of normal
generation, nonzero intersection form, or a nonspherical canonical filled end.
None has been proved universally.

## Rank and Euler hypotheses

For a connected compact oriented four-manifold with the homotopy type of a
finite two-complex, the boundary rank is

    b1(boundary W~)=b1(W~)+b2(W~)-rank(I).

To rewrite this using `2c-chi(Sigma)` requires both `b1(W~)=c` and

    chi(W~)=mu*chi(W)=1-chi(Sigma).

The latter is a separate plane Euler constraint. Derive the actual Euler
characteristic of the retained source curve with all singular and puncture
corrections; do not define it by this desired equality and then claim an
independent verification. Retained orbit counts alone do not determine it.

Keep integral freeness hypotheses when converting a rank equality into the
full PB condition. A zero rational intersection rank is not, on arbitrary
synthetic data, all the topology of a plane complement.

## Canonical filled end

The source-end construction is `C/03-normalization-filled-end.md`, originally
committed as `f560349aea60790f576f2378506cd390a5923441`. Its review and current
scope are recorded in the graph; inspect the exact reviewed text before use.

Normalize `A2` and `P2` in the complement-cover function field. The full labels
give a closed union `M` of missing divisors. Affineness of an actual source
rules out additional isolated omitted points, so the source is `Y\M`.
On a compatible log resolution, mark the full inverse image of missing
divisors and infinity. An exceptional curve over a retained/missing crossing
is **missing**. Fill the remaining components with their actual normal-disc
bundles. The result is the missing-divisor plumbing boundary.

For a plane source, surface factorization identifies that boundary with `S3`
and its exterior with a relative product collar. This construction uses no
contractible-core-to-sphere shortcut. An older abstract surgery is covered
only after its slopes and all finite/infinity pieces are identified with it.
The unresolved theorem is that no nontrivial admissible marked cover survives
all the plane conditions; a canonical construction alone does not imply it.

## B0 contributions and prohibited shortcuts

B0 supplies same-source ramification, support, infinity, factor, and boundary
constraints when they add information to C. Its arbitrary finite-jet control
prevents deriving the adjunction sign from one selected factor or local RNS
support. Whole-plane `J=1` remains essential. A lower bound on contact degree
does not logically refute a proposed contradictory upper bound under the full
hypothetical Keller assumptions; it only shows how strong that upper bound is.

Do not restart nodal cover tables already subsumed by Nori. Do not replace
universal proofs by finite passports, period/genus counts alone, or model
agreement. A non-plane or localized control is not a Keller counterexample.

Claude's first nonabelian primitive examples have degree `(3,4)` and two
ordinary cusps. Their normalized model is `p=t^3-3t, q=t^4-2t^2`; the affine
normal-form and marked-group packet is `C/14`. Consult PLAN and its exact
review before use. The next useful data are the actual peripheral words,
not more quotient fingerprints or finite covering-degree tables. An abstract
`B4` isomorphism alone does not transport retained labels or prove C4.

The next group-theoretic restriction is `C/22`, independently reviewed in
`C/23`. If `H<B_n` has finite index and its ordinary strand image `K<S_n`
is proper, missing-pair orbit crossing characters survive every retained
half-twist filling. Thus C4 requires `rho(P_n)` transitive. A meridian-
preserving epimorphism `phi:G->L` to a link group also forces `phi(H)=L`,
equivalently `rho(ker phi)` transitive; merely having such a quotient is not
itself a contradiction. Apply this to the fold `B4->B3`, `a=c`.

The exact remaining quartic sector therefore has two transitive normal
subgroup images, from `P4` and the fold kernel. The affine family on `F_p^2`
in `C/24` is a concrete stress test, not an exhaustive classification or a
polynomial source. Ordinary strand permutations and covering-sheet
permutations are distinct; `ac^-1` belongs to the fold kernel but only its
square belongs to `P4`.

The next frozen author inputs are C/21 (actual peripheral words), C/29
(all-modulus affine-family character), and C/31 (local retention/source Euler).
C/24 has a scoped independent review in C/25 at moduli 3 and 5; it does not
review C/29. C/30 transports local singular groups for C/31's quartic use.
Treat new author packets as conditional until the other review process has
reconstructed them. C/27 records the residual free-kernel character quotient;
its positivity is still missing. Do not replace that gap by free-kernel rank.
C/32 extends the author C/29 character to proper abelianization lattices of
the fold-kernel stabilizer, through an affine cocycle calculation. Its
characteristic perfect-quotient control passes all solvable-image filters;
it is not a C4 survivor or a Keller source. Review C/29 before its corollary.
C/33 shows that central averaging alone fails for that control: a closed
surface quotient retains central-invariant homology. It does not exclude
other boundary-character extensions. The general residue is abelianization-
surjective subgroups, not exclusively normal kernels of perfect quotients.
The new C/34 author theorem bypasses that character gap for actual sources:
regular normal perfect monodromy forces d<=mu/5, contradicting the primitive
nodal-cuspidal source Euler bound. The quartic normal-kernel case is included.
Review C/31's affine-open retention proof and C/34 before promotion. Combined
with C/32, the candidate quartic residue is nonnormal L with ab(L)=Z^2;
this is not a proof of the abstract half-twist theorem.

C/26 rejects the unrepaired C/21 framing/basis claim while reproducing the
finite root-frame braid words. A repair must distinguish the root basis from
C/14's protected basis and certify epsilon-scaling to an actual normal
push-off. Do not promote the peripheral node while this review gap remains.
The author repair now provides uppercase root generators and a 212-bit
interval bound over every radial epsilon disk along the normalization paths;
both Sage replays pass. C/26 concerns the original frozen input, not this
repair. A fresh repair review still needs to check the current files.

For Nori-failure classification choose a minimal admissible simultaneous
resolution or quantify over all possible positive resolutions. Arbitrarily
adding boundary blowups can manufacture negative margins. No reviewed
theorem yet classifies all defective actual Keller divisors into braid types.
The explicit author controls in C/28 already defeat the proposed geometry-only
graph-dual/cusp-extremal dichotomy. Their remaining applicability limitation is
that they are polynomial target curves, not actual Keller nonproper sets.

## Workers, review, and integration

Workers have distinct files and return an exact source pin, theorem or
countercontrol, proof, executable evidence, and scope. They do not edit PLAN,
the graph, registries, or other workers' proofs, and do not commit, push,
stash, reset, or switch the shared worktree. Keep useful slots occupied with
distinct bounded tasks; do not duplicate open-ended invention to fill slots.
Fable/Claude now runs finite-quotient Euler/C4 searches, including B4; do not
repeat its enumeration. This team owns universal source-Euler arguments and
local source constraints. The separate formal process owns the formal mirror.

The degree-342 Burau control in `torsion/09` reports a trivial half-twist
quotient and has been replayed here; fresh independent review is pending.
Suspend the universal half-twist conjecture rather than pursuing it as a
theorem. Its logged parameter is `t=Z(7)^2=2`, not the original prose's `3`.
C/35 excludes the entire full-vector Burau family at author scope by Euler;
its higher-braid extension keeps Conjecture G explicit. The live universal
target combines retained labels, C4, source Euler and PB, not C4 alone.

Use `math-frontier` for discovery and `proof-audit` for independent review.
An author cannot independently review their own proof. A substantive repair
gets a fresh review. Freeze uncommitted inputs with base commit plus file or
patch SHA256; a hashed uncommitted packet is reproducible evidence.

The controller reads every returned proof, checks the source-to-statement
bridge, runs the relevant independent oracle, and integrates coherent explicit
paths. A code PASS does not promote a mathematical theorem. Keep execution,
correctness review, applicability, and publication review separate.

Refresh main before writes and integrations. Never force-push. Concurrent
reviewers have used the same checkout: inspect the index before committing and
use explicit paths, including `git commit --only <paths>` if unrelated work
is staged. Resolve only understood conflicts and preserve unrelated changes.

Run focused checks and `scripts/gate.py --only <node>`. The gate rebuilds the
proof map, so use a detached temporary worktree when the shared generated map
is dirty. The braid-strand gate passed at `fb36704d` with two existing
exploratory evidence warnings and no errors; checker log SHA256
`6509a58c402c6408360c926005500a164b498ed56afba0000dafc522c73a8630`.
The log is in `/tmp/jc2-euler-gate.wwTRvx/scripts/gate-logs/` on this machine.
This covers the C/22 oracle and structural gate, not new author theorems.
Both repaired quartic Sage scripts also exited zero after interval endpoint
arithmetic was kept outward-rounded; their mathematical repair review remains
pending. Do not infer proof promotion from these replays.

## Concurrent Claude clues

At coordination checkpoints, inspect the existing Claude session's recent
text/tool outputs and newly written research files. Do not launch another
Claude task or duplicate its running batch. The session log is
`/home/ert/.claude/projects/-home-ert-proj-jc2/0466a1d3-54e7-4ee4-9ce9-043f3321fdf2.jsonl`;
its current artifacts are under `research/unblock-round-20260920/torsion/`.
Read only task-relevant records, not private thinking blocks or unrelated
sessions. Treat a reported result as a clue until its proof or exact output
and applicability have been checked. A log's latest assertion is not a graph
promotion.
