# Cross-model review (Claude/Fable side): reducible-union source-core budget chain

21 September 2026. Independent hostile reconstruction, no prior context.
Reviewer model: Fable 5.1 (Claude side). Scope: the consumer chain
C/273-274, C/287-288, C/289 + C/291-292, immersed-source-extension + C/299,
forest-local-core + C/300, with dependencies C/31, C/126, C/262-263,
C/201-202, and C/275-276 as calibration. Files written by this review:
this file, `check_xmr_union_budget_20260921.py`, and its `.receipt.txt`.
No other file was edited; no git command was run except read-only
`rev-parse`, `hash-object`, `log`, `show`, `diff`.

## Frozen inputs

`git rev-parse HEAD` = `de646b58cb9eb8169fb73809d2ef7e67a30221fb` (branch
`main`, dirty tree; every file below is tracked and unmodified in the
working tree). Blob ids are `git hash-object`; SHA-256 given where a
packet cites one. Paths are under `research/frontier-global-20260920/C/`.

| File | git blob | SHA-256 (packet-cited hash) |
|---|---|---|
| 273-reducible-generating-core.md | e32ce42f… | 71726712… (matches C/274) |
| 274-luna-review-reducible-generating-core.md | 7871c626… | - |
| 287-intersecting-union-source-core-budget.md | 0cdd83cc… | ec5748361d…13a6c20b2f1565b91b468652f (matches C/289, C/291, C/300; C/288 prints a garbled 59-hex string `…aa13b2f15…`, single revision 3c75bdb9 so the intended blob is unambiguous) |
| 288-luna-review-intersecting-union-source-core-budget.md | db6f86ea… | - |
| 289-luna-review-intersecting-union-section5.md | a7b8c574… | - |
| 291-intersecting-union-section5-repair.md | 6d8ba2eb… | db20c4bf… (matches C/292) |
| 292-luna-review-intersecting-union-section5-repair.md | e02df786… | - |
| immersed-source-extension-20260921.md | be44ed7b… | d74d8cf2… at HEAD; C/299 reviewed b47a0605… = revision 09a9dcc0; `git diff 09a9dcc0 HEAD` on this file is 2 provenance lines only (verified) |
| 299-luna-review-immersed-source-extension.md | 24c46362… | - |
| forest-local-core-source-euler-20260921.md | 28381e28… | bace602c… (matches C/300) |
| check_forest_local_core_20260921.py | 804273b8… | 98397693… (matches C/300) |
| 300-luna-review-forest-local-core-source-euler.md | 5fe30b6d… | - |
| 31-local-retention-and-source-euler.md | 63a86c53… | 426f1de9… |
| 126-luna-review-t123-branch-separation.md | ee7313cd… | 6bfe38cc… |
| 262-reducible-unibranch-saturation.md | 1ad7aa72… | 0b32b041… (matches C/263) |
| 263-luna-final-reducible-unibranch-saturation.md | a3dc2088… | - |
| 201-actual-keller-source-interface.md | 6b172e8f… | 18944461… |
| 202-luna-review-actual-keller-source.md | e6c76373… | ae6dd997… |
| 275-pairwise-disjoint-union-exclusion.md / 276-luna-final… | 422f7927… / 84ff0181… | calibration only |
| 284-heavy-r1-tube-frame-repair.md / 285 review | (read §3 only) | 0b8fd3a7… / 8b660150… |
| 271-even-chain-ribbon-check.py | 5a3faf9c… | c43d29a8… (calibration replay only) |

Also read: `docs/target.md`, `docs/agent/research-workflow.md` §6,
`docs/proof-graph.yaml` lines 11736-11845 (nodes
`C_20260921_FOREST_LOCAL_CORE_SOURCE_EULER` and the composite
intersecting-union node), `docs/literature.md` rows for Chau,
`docs/literature-statements.yaml` `CHAU04-T1`.

## VERDICT

**PASS-WITH-SCOPE** for the conditional consumer chain; **no unconditional
exclusion** of any intersecting nongraph union is produced by it. Every
inequality in the chain reconstructs exactly from C/31 (1)-(2) and C/126
(L) (my identity: Δ_y = Σ_{missing z over y} r_z ≥ 0 and
Σe_i + ΣΔ_y = μ−1), the forest alignment is a literal path construction
whose set identity I replayed independently, and the immersed
residue-degree-one lemma is a correct Riemann-extension argument; the
chain's only mathematical content beyond bookkeeping is "a family of based
local groups with a common fixed sheet cannot generate a transitive
action", so its value is entirely conditional on the still-open based
joint-generation producer (section 4), and two applicability items
(A1-normalization of target components; Δ=0 at nodes in C/273) are
stated rather than derived inside the chain.

## 1. Correctness with exactly the stated hypotheses

### 1.1 Definitions reconstructed (Δ_y, weighted cost)

C/287 §2 defines `Delta_y = mu - sum_i b_(i,y)e_i - n_y`. From C/126 (L),
"the complements of the R_j are pairwise disjoint" and
`|intersection_j R_j| = sum_j d_i(j) - (b-1) mu`, which equals
μ − Σ_i b_{i,y} e_i. From C/31 (1), n_y = |Fix(ρ(G_y)) ∩ ∩_j R_j|, so
Δ_y = |∩_j R_j| − n_y. Using C/126's orbit partition (orbits ↔ points of
the normal fibre; a retained point is a singleton orbit fixed by G_y; a
missing point z has exactly one missing branch j(z)), a sheet lying in
∩_j R_j but not fixed by G_y must lie in a nonsingleton orbit O_z with z
missing and belong to R_{j(z)}; hence

    Delta_y = sum_{missing z over y} r_z,   r_z := |R_{j(z)} ∩ O_z|,

exactly the quantity C/126 says "may be positive". This makes Δ_y ≥ 0 a
consequence of the definitions, not an extra assumption, and identifies
Δ_y as "retained-but-not-fixed sheets on missing orbits". At a smooth
point Δ_y = 0 by C/31 ("no extra smooth points at which retained sheets
disappear"); at an ordinary node (intrinsic or mutual) the local group is
Z², a sheet in R_1 ∩ R_2 is fixed by both transported meridians hence by
G_y, so Δ_y = 0 - this is the compressed step behind C/273 (3.6) "exact
actual-source fibre counts 2d_i−μ, d_i+d_j−μ"; C/274 accepted it without
naming the abelian-local-group reason. It is correct.

The weighted cost of C/287 §4 is `sum_i c_i e_i + sum_(y in T) Delta_y`
with c_i = Σ_{y∈T} b_{i,y}; this is exactly Σ_{y∈T} |Ω \ A_y| because
|Ω \ A_y| = μ − n_y = Σ_i b_{i,y} e_i + Δ_y. Reconstructed; correct.

### 1.2 The ledger (B) and the common-fixed-sheet count

C/31 (2) with χ(X)=1, all C_i^ν = A1, S ⊂ D finite containing Sing(D):
χ(A²\D) = 1 − h + Σ_y (b_y − 1) (C/262-263 repair), χ(D_i^o) =
1 − Σ_y b_{i,y}. Substituting n_y = μ − Σ_i b_{i,y}e_i − Δ_y gives
1 = μ − Σ_i e_i − Σ_y Δ_y, i.e. (B). I replayed this symbolically with
generic branch counts (Part A of my checker); the C/273 nodal special
case (3.7)-(3.8) is the sub-case Δ ≡ 0. The common-fixed-sheet count is
then, in one sheet frame with aligned E_i = Ω \ R_i:

    |∩_i R_i| ≥ μ − Σ_i e_i = 1 + Σ_y Δ_y ≥ 1            (C/273 (3.13))
    |∩_{y∈T} A_y| ≥ μ − Σ_{y∈T} |Ω\A_y|                    (C/287 (2)-(3))
    |∩_{y∈T} A_y| ≥ 1 + Σ_{z∈S\T} Δ_z                      (C/300 (F))

all three being union bounds; (F) needs the E_i to be the SAME sets at
every occurrence (forest alignment), C/287's version does not and instead
pays e_i once per branch occurrence. All signs and directions check.

### 1.3 Hypotheses actually used, exceptional cases

* μ > 1, D ≠ ∅ complete reduced nonproper divisor, X = Y \ M with no
  isolated omissions (C/201-202), full-SNC boundary with H₁(Z;Q)=0
  feeding C/126 (L). Every packet states these by reference.
* All C_i^ν ≅ A1: stated as hypothesis in C/273 §3, C/287 §2, C/300 §2
  (see 2.2 for its discharge). A line component is A1 and immersed and
  causes no exception; a component with two places at infinity would
  break χ(D_i^o) = 1 − Σ_y b_{i,y}, but is excluded by the hypothesis.
* h = 1 is allowed everywhere (C/262 with h=1 is C/251); e_i = μ (fully
  missing component) is consistent with (B) only if h = 1, so for h ≥ 2
  (B) forces every d_i ≥ 1 and h ≤ μ − 1; no packet uses this but none
  contradicts it.
* Node between two different components vs intrinsic node: C/273 (3.6)
  distinguishes them correctly (b_{i,y}=b_{j,y}=1 vs b_{i,y}=2); C/287
  charges an intrinsic node 2e_i in c_i, and C/300 forbids selecting it
  ((CS)); a mutual node is component-simple and enters the forest as the
  path i - y - j. Consistent across the three packets.
* C/287 §4 needs T ⊂ S; S may be enlarged by smooth points at zero cost.
  C/300 requires the same. Neither packet says what happens if T contains
  a point outside S; harmless since S is "any finite set containing…".
* "Generation" is subgroup generation of the actual permutation image
  ⟨ρ(K_y)⟩ ∋ transitive; normal generation is explicitly rejected (C/273
  §4, C/287 §4, C/300 §4). The contradiction is: a common fixed sheet of
  all K_y is fixed by ⟨ρ(K_y)⟩, which is transitive on μ > 1 sheets. Valid.

### 1.4 Forest basing (C/300): is the forest condition needed, is it used consistently?

The lemma of forest §3 is a literal path construction: root each tree at
a component, η_i: b → v_i ∈ P_i; for a child point y, τ_y = η_i γ_iy
λ_iy^{-1}; for a child component j of y, η_j = τ_y λ_jy. The claim that
every occurrence of C_i at a selected point pulls back to ONE set R_i uses
only (a) that τ_y λ_iy = η_i γ_iy with γ_iy inside the normal tube P_i,
and (b) the C/284 §3 transport lemma ("Parallel transport of the complement
cover along any path in `P` sends the retained set … bijectively onto the
retained set", reviewed PASS in C/285). I checked (b)'s proof applies to a
component of a union: it needs only that f^{-1}(C_i^o) → C_i^o is finite
étale of degree d_i, which C/31 gives for each connected component of
D_reg, and C_i^o = C_i \ Sing(D) is connected (A1 minus finitely many
points). A unibranch singular branch at a selected point is fine: v_iy is
taken on the branch minus its centre. Then the set identity (1)
Ω \ A_y = (⊔_{i∈I_y} E_i) ⊔ V_y with |V_y| = Δ_y needs (CS) (b_{i,y} ≤ 1)
and C/126 disjointness transported by the common τ_y; correct. The union
bound counts each E_i once, giving (F). Replayed exhaustively (Part B).

Consistency with C/287: both use "same connector for K_y and A_y";
C/287's theorem never needs alignment between different points (it sums
|Ω\A_y| and pays repeats), C/300's needs it and buys it with the forest.
C/300 §2 correctly says it consumes C/287 §§2-4.1 only. The two are
consistent, and C/273 is the special case T = {one smooth point per
component}, incidence graph = h disjoint edges.

Is the forest really needed? For the PROOF METHOD, yes: with a cycle the
last edge's two paths differ by a loop g and the two occurrences of E_i
differ by ρ(g). C/300 §5's S5 control (E_{1,0}={1,2}, E_{2,0}={3,4},
K_0=⟨(12),(34)⟩, A_0={5}; E_{1,1}={2,3}, E_{2,1}={4,5}, K_1=⟨(23),(45)⟩,
A_1={1}; ledger 2+2=4=μ−1, ⟨K_0,K_1⟩=S5, A_0∩A_1=∅) is verified by hand
and in my checker (M2), together with a random search producing further
cycle-holonomy instances with empty common set. C/300 correctly states the
forest is sufficient, not necessary, and that the control is a
permutation/retention control, not a Keller source. I found no packet
claiming necessity; nothing to refute.

### 1.5 Immersed components, residue degree one (C/287 §5 → C/289 → C/291-292, immersed-source-extension → C/299)

C/289's objection is right: C/287 §5 jumped from C/126 (L) to the model
(u,v) ↦ (u^e,v). The C/291 repair proves it: (Q) π₁(U)/⟨⟨D'-meridians⟩⟩ =
π₁(B\β) = Z (transversality argument, valid for arbitrary contact and
singular D' branches since their singular locus is the deleted centre);
the orbit action factors through Z, so the connected orbit cover over
B\β is u ↦ u^e; then w := pullback of u satisfies w^e = f^*x, |w| =
|f^*x|^{1/e} is locally bounded on the normal germ Z, Riemann extension
gives Φ = (w, f^*y): Z → K finite birational onto the normal K, hence an
isomorphism. I checked each step; the properness argument (Φ^{-1}(C)
closed in the compact f^{-1}(image C)) is correct. The e = 1 case is
handled (missing prime of index one is still missing). "No retained prime
over β" is correctly restricted to the selected orbit component. Global
consequence: M_j smooth, M_j → C_i^ν finite étale (local iso by (K)),
C_i^ν = A1 simply connected ⇒ degree 1, M_j ≅ A1. The pointwise partition
μ = n_y + Σ_i b_{i,y} Σ_{j∈J_i} r_j uses: one point of M_j over EACH
normalization point of C_i above y (iso), distinct M_j disjoint (C/126),
missing orbit length = r_j (constant along the prime). Correct; hence
Δ_y = 0 for all-immersed D, consistent with my formula Δ_y = Σ r_z since
in the model (u^e,v) no sheet of a missing orbit is both fixed by the
β-meridian and retained.

Where completeness enters: (i) D ⊇ nonproper set so that U → A²\D is a
degree-μ finite cover and M lies over D (C/31 setup, C/201); (ii) D ⊆
nonproper set so that every component is A1-normalized and e_i ≥ 1
(C/288 §1 flags e_i > 0 as "legitimate only because D is the complete
nonproper divisor"). Residue degree one itself needs only (i) and
smoothness of the target branches; e_i > 0 is used only to make J_i
nonempty in (6)/(2). The canonical-class consumer of the immersed packet
§4 (K_Y = Σ(a_j−1)M_j in the free boundary basis; torsion ⇒ all a_j = 1 ⇒
purity ⇒ étale ⇒ μ = 1) is valid but strictly conditional on torsion of
K_Y, which nothing in the chain supplies; it adds no unconditional
exclusion and is outside the union-budget consumer proper.

### 1.6 Silent A1-normalization or other silent assumptions

None silent: every packet states "each C_i has normalization A1". What is
NOT written anywhere in the chain is why the actual complete nonproper
divisor satisfies it (see 2.2). No packet assumes a line component is
special; a line is A1 and immersed. No packet assumes components meet
transversally except C/273 (stated as hypothesis, removed by C/287).

## 2. Applicability to the actual Keller source

2.1 The interfaces consumed are exactly those C/201-202 supply (finite
normal Y, X = A² open, no isolated omissions, full SNC boundary with
H₁(Z;Q)=0, missing branches in E). C/126 (L) is proved at that scope
(reviewed PASS) and is the sole source of "pairwise disjoint missing
sets", which is load-bearing in every count above. Read at scope: yes.

2.2 A1-normalization of the target components. C/126 proves the missing
primes have normalization A1 ("removing its one point over infinity gives
the affine normalization of M_j as A1"), not that C_i^ν = A1. The
one-line discharge is: M_j → C_i is finite dominant, so M_j^ν = A1 → C_i^ν
is a finite surjective morphism of smooth affine curves; its extension
P¹ → (C_i^ν)̄ is surjective with (C_i^ν)̄ ≅ P¹ by Lüroth, and the only
point that can map to the boundary is ∞, so C_i^ν has one place at
infinity, i.e. C_i^ν ≅ A1. Alternatively `CHAU04-T1` (QUOTED-CHECKED,
polynomial parametrization ξ ↦ (Aξ^{md}+…, Bξ^{me}+…) of every component
of A_f, in the deg = deg_y frame) gives the same. Neither derivation is
recorded in C/273/287/300; C/201-202 do not state it either (grep for
"A1"/"Chau" returns nothing). Applicability holds; the record should
carry the one-line lemma or the CHAU04-T1 pointer.

2.3 Δ = 0 at nodes (C/273 (3.6)): valid for the actual source by the
abelian-local-group argument of 1.1, or by C/291 §4 for all-immersed D;
C/273 does not say which. Not a gap, a missing sentence.

2.4 The pure-power producer C/287 §4.1 is the only place in the chain that
produces generation, and only for the template (P) (common a, one
normalization point per component over the fibre). I checked its
generation claim: with basepoint in a generic vertical fibre and
connectors chosen inside that punctured fibre, the punctured-fibre group
is generated by the subdisk groups (van Kampen on the fibre minus disjoint
subdisks), each subdisk group lies in the ball group with the SAME
connector, and Zariski-van Kampen for a y-monic equation makes the fibre
group surject. Correct at its scope; it is not a producer for unions
outside (P).

2.5 For the actual (3,5) root-of-unity control all singularities are
nodes, so Δ ≡ 0, d_1 + d_2 = μ + 1; the chain excludes it iff two based
positive meridians (or any component-simple forest core) generate the
actual sheet action in the forest frame. That producer is not in the
files reviewed here (the proof graph points to a separate certified
root-unity ZvK packet, not audited by me).

## 3. Checkable computation

3.1 Replay of the C/300 checker (unchanged, SHA-256 98397693…):

    cd research/frontier-global-20260920/C && python3 check_forest_local_core_20260921.py
    PASS: 6562 exact finite-set instances (2<=mu<=5, 1<=h<=3)
    PASS: repeated-cost strict improvement, cycle, holonomy, rewhiskering
    PASS: intrinsic-multibranch mutation rejected
    SCOPE: combinatorial controls only; geometric theorem needs review
    EXIT=0

Specification-to-code map inspected: `exhaustive_set_oracle` fixes ONE
bitmask E_i per component (this encodes forest alignment; it does not test
it), requires disjointness only for co-incident components, enumerates
defect sets V_y inside the retained intersection with Σ|V| ≤ μ−1−Σe, and
checks |common| ≥ 1 + reserve by membership. It matches C/300 §4 (1)-(F)
and is independent of the union-bound proof. Incidence shape is a single
chain+leaf family, so branch data are less general than the theorem. The
controls section replays the S5 four-cycle and the b=2 collapse.

3.2 Replay of the C/271 checker (calibration only, not consumed by the
chain): `python3 271-even-chain-ribbon-check.py` → 5 PASS lines, EXIT=0.

3.3 My deliberate mutation of THEIR checker (scratchpad copy, not
committed): loosen the ledger from μ−1 to μ in `defects_with_budget` and
`reserve` (two substitutions, lines 87 and 89 of the copy). Result:
`AssertionError` at `assert len(common) >= 1 + reserve`, EXIT=1. The
oracle is sensitive to the exact ledger.

3.4 My own checker `check_xmr_union_budget_20260921.py` (SHA-256
5e126065…, git blob 30101faa…; receipt SHA-256 3a96a065…, blob
3f08f625…). Independent representation (frozensets from branch lists, a
sympy replay of (B) with symbolic branch counts, three incidence shapes
chain/star/leaves, general unselected reserve). Command and output:

    cd research/final-assembly-20260921 && python3 -u check_xmr_union_budget_20260921.py
    A PASS: sum e_i + sum Delta_y = mu-1 is equivalent to chi(X)=1; nodal counts 2d_i-mu and d_i+d_j-mu reproduced
    B PASS: 196098 exact aligned-forest instances (2<=mu<=6, h<=3, mu=6 only h<=2, chain/star/leaves, unselected reserve 0..)
    M1 PASS (mutation detected): ledger = mu instead of mu-1 -> empty common sheet set exists
    M2 PASS (mutation detected): S5 four-cycle control replayed; 719 random cycle-holonomy instances with empty common set
    M3 PASS (mutation detected): intrinsic node collapsed to one component vertex gives a false shared-sheet claim (0 < 3)
    SCOPE: finite-set/symbolic controls only; geometric tube transport, C126 (L) and actual generation are not certified here
    EXIT=0

What no computation certifies: C/126 (L) for the actual source, the
C/284 tube-transport lemma, the Kummer/Riemann-extension lemma, and any
generation statement. These are proofs, reviewed on paper only.

## 4. First unresolved ancestor and the exact open producer

4.1 First unresolved ancestor. Within the chain there is none: C/31
(AUTHOR-PROOF header but consumed via reviewed C/201-202/C/126/C/263 at
the exact formulas (1)-(2)), C/126 (PASS), C/262-263 (PASS), C/284-285
(PASS) are all reviewed at the scopes used. The two unrecorded
applicability sentences (2.2 A1-normalization of C_i; 2.3 Δ=0 at nodes)
are one-line and I supplied them; they should be written into the graph
node text, not left in a review.

4.2 The open producer, stated so a future author can target it.

**Required theorem (based multi-local joint generation for intersecting
nongraph unions).** Let F be a Keller map with complete reduced nonproper
divisor D = ∪ C_i (all C_i^ν = A1, arbitrary finite singularities, at
least two components meeting in A²). Produce:

  (P1) a finite set T of component-simple points of D (b_{i,y} ≤ 1 for
       all i, y ∈ T), whose component-point incidence graph is a forest
       (else fall back to C/287 (3): Σ_i (c_i−1)e_i ≤ Σ_{S\T} Δ_z, with
       c_i the branch occurrences, which for nodal/immersed D means
       c_i = 1 for every component because Δ ≡ 0);
  (P2) the forest connectors of C/300 §3: a global basepoint b, normal
       tubes P_i over C_i \ Sing(D), paths η_i, γ_iy, λ_iy, τ_y exactly as
       displayed, all inside A² \ D (any other connector choice voids (F)
       and must instead satisfy (3) of C/287);
  (P3) a proof, by explicit Zariski-van Kampen / contact-tree words in
       THIS frame, that ⟨ρ(K_y) : y ∈ T⟩ acts transitively on the μ sheets
       (equivalently, that ⟨K_y⟩ contains a set of elements whose images
       generate the actual monodromy image; ⟨K_y⟩ = π₁(A²\D, b) suffices
       but is stronger than needed);
  (P4) a statement of which finite singularities/infinity contacts the
       word calculation covers, since C/186-187 shows finite ordinary
       geometry does not freeze the infinity contact tree.

Then C/300 (F) (or C/287 (3)) yields a sheet fixed by ⟨ρ(K_y)⟩,
contradicting (P3) for μ > 1, and D is excluded. What does NOT suffice:
normal generation by component meridians (C/273 (5.3)); an unbased
contact/dual graph; the finite permutation image alone (C/278-279);
generation with independently re-whiskered local groups (C/300 §5);
generation of the local group at a single point of a reducible D (C/273
§2 abelianization). What the chain already supplies once (P1)-(P4) exist:
the ledger (B), the shared-sheet count, the exceptional-case handling,
and, for immersed D, Δ ≡ 0 and residue degree one of every missing prime.

4.3 Downstream dependents. Proof-graph composite node (lines 11800-11841)
correctly lists this producer as "the sole live reducible producer". The
(3,5) root-of-unity control and every intersecting nongraph union remain
excluded only conditionally on (P1)-(P4); C/275-276 (pairwise disjoint)
does not use this chain and is unaffected.

## Exact scope boundary

Certified here (PASS-WITH-SCOPE): C/273 §3 theorem; C/287 §§2-4.1 (ledger
(B), component-simple saturation, weighted core theorem, pure-power
producer); C/291 §§1-4 and immersed-source-extension §§1-3 (Kummer lemma,
residue degree one, all-immersed smoothness, Δ ≡ 0); immersed §4
canonical-class consumer as a conditional statement; forest packet §§3-4
lemma and theorem with (CS) and forest hypotheses. All at the actual
source scope of C/201-202 + C/126, with all C_i^ν = A1 and D complete.
Not certified: any unconditional exclusion of an intersecting union; the
(3,5) control; C/305, C/293, C/295 or the root-unity ZvK packet (not
read); C/287 §6 local model (read, not load-bearing); novelty of any
statement; formal/Lean status.

## Reopening condition

Reopen if: (a) C/126 (L) or C/201-202's H₁(Z;Q)=0 / no-isolated-omission
interface is retracted; (b) a consumer selects a point with b_{i,y} ≥ 2 as
one component vertex, uses different connectors for K_y and A_y, uses
non-tube paths between occurrences of one component, or replaces subgroup
generation by normal generation; (c) a consumer applies the chain to a D
that is not the complete reduced nonproper divisor or has a component not
normalized by A1 (the A1 discharge in 2.2 must then be re-examined); (d)
the C/284 §3 transport lemma is found to need more than "f^{-1}(C_i^o) →
C_i^o finite étale"; (e) a committed revision of any file in the table
above changes its blob id.
