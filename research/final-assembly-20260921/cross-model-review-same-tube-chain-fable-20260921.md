# Cross-model review (Claude/Fable side): the same-normal-tube consumer chain

Date: 2026-09-21. Reviewer: Fable/Claude, fresh context, hostile. Role:
`cross_model_review:` candidate for the reviewed chain C/284--285 and its
dependency closure. This is a review, not a promotion; Codex integrates.

## Frozen inputs

HEAD at start `de646b58cb9eb8169fb73809d2ef7e67a30221fb`; the shared
checkout advanced to `04ba2bb11782e916c9bb4a82451fcfc62c5bf6e0` during the
review (five unrelated commits). `git diff --stat de646b58 04ba2bb1` on every
file below is empty, so all inputs are byte-identical at both HEADs.

Git blob hashes (`git hash-object`), all under
`research/frontier-global-20260920/C/` unless stated:

| file | blob | note |
|---|---|---|
| 284-heavy-r1-tube-frame-repair.md | `5b6ef6cfd829196cf6b0be27109cab67eb2967c1` | sha256 `0b8fd3a76e5f10bb5c67e5be6bcb7afd6270934c3f7b97477d3bfcddeadef2b7` (matches C/285 freeze) |
| 285-luna-review-heavy-r1-tube-frame-repair.md | `3a7fc90f2db6bde6ed054361d7d7de2bfe991e02` | review, INDEPENDENT-PASS-WITH-SCOPE |
| check_heavy_r1_tube_frame.py | `087c3894a440f38af1ba8e8904ab168fd4c8b040` | sha256 `e30a0a1c…163d2aa` (matches C/285) |
| 31-local-retention-and-source-euler.md | `63a86c532c783ea0722164d5e3111b27cf0403f5` | sha256 `426f1de9…6e5f0` (matches C/284 §6) |
| 126-luna-review-t123-branch-separation.md | `ee7313cd1d7a4da094d91d0278128519ec0edad7` | sha256 `6bfe38cc…9065` (matches) |
| 201-actual-keller-source-interface.md | `6b172e8fac3217a752b022708681d8a88e5a352f` | sha256 `18944461…09be` (matches) |
| 202-luna-review-actual-keller-source.md | `e6c763738a67c59bb47d75887cf32fa24b9e2dea` | |
| 251-unibranch-local-saturation-euler.md | `5f07ad10b490aa8f1f89288e69751ba2904ca7d9` | |
| 252-luna-review-unibranch-local-saturation.md | `104880861cb17facce59e1bc72abace149bca6ab` | |
| 267-luna-review-one-fibre-r2-source-exclusion.md | `721a66a19e4136996b14c0d12f7315cc60c3e074` | §1 only |
| 295-universal-local-core-control.md | `3ba4fa73a42279f9e3b3f43ea5e2accc613d7151` | §§1,5,6 |
| 296-luna-review-universal-local-core-control.md | `8b35f8c380f384b78824efeb5f50b0a66b847153` | verdict |
| same-tube-normal-closure-countercontrol-20260921.md | `b85521e67d2de86fd24616183b07ad1d1d4b582b` | Codex author countercontrol |
| same-tube-stable-letter-boundary-obstruction-20260921.md | `6c3d69155d3667ace53a9a3c701732a997aac2c5` | §1 only, not load-bearing here |
| ../../unblock-round-20260920/boundary-torsion/06-retained-peripheral-orbit-theorem.md | `1ecc21643713ec5c492addfe23b4a559f8375087` | C3P Lemma 2.1 |
| docs/proof-graph.yaml | `3e3615ab122d149439a78f584d5b723646995b31` | node C_20260921_HEAVY_R1_TUBE_FRAME_OBSTRUCTION |
| PLAN.md | `d60425df65bc6caf1f1193fd0e249b16b7b15721` | §A lines 152--175 |

Verdict lines
of C/62 (`REPAIR`) and C/67 (`PASS (conditional scope)`) were read for the
C/31 status only; their bodies were not audited here.

Own artifacts: `check_xmr_same_tube_20260921.py` (blob
`0313cf229b2e0740d93694384ad2d701bd0b004d`) and its `.receipt.txt`.

Proof-graph node: `C_20260921_HEAVY_R1_TUBE_FRAME_OBSTRUCTION`, status
INDEPENDENT-PASS-WITH-SCOPE, depends_on
`UNBLOCK_20260920_RETAINED_PERIPHERAL_ORBIT_C3`,
`C_20260920_LOCAL_RETENTION_EULER`, `C_20260921_MISSING_BRANCH_SEPARATION`,
`C_20260921_ACTUAL_KELLER_SOURCE_INTERFACE` (all INDEPENDENT-PASS-WITH-SCOPE
per `scripts/proof_context.py`). The node id named in the task
(`…FRAME_GENERATION`) does not exist; the obstruction node above is the one
that lists C/284--285. C/251--252 are not in this node's depends_on; the
chain does not need them (see §1.6).

## VERDICT

**PASS-WITH-SCOPE** for the consumer chain exactly as stated in C/284 §§2--4
and C/285's "conditional suffix"; **the chain proves nothing about any
curve until the open producer (§4) is supplied.** Every step reconstructs
with its stated hypotheses, the fixed sheet is an actual source sheet, and
my independent permutation oracle plus four countercontrols confirm that the
theorem is sharp: each of the single-tube, A1-normalization, ordinary-node
and C/126-(L) hypotheses is individually load-bearing.

## 1. Step-by-step reconstruction with exact hypotheses

Setting (C/284 §2): `F:A2->A2` Keller, `D=C` complete reduced nonproper
divisor, irreducible, normalization `A1`, singularities `N` ordinary nodes
and `k>=1` unibranch points `y_i`. `C^o=C\Sing C`, `V=A2\C`,
`G=pi_1(V,b_0)`, `rho:G->Sym(Omega)`, `|Omega|=mu`.

### 1.1 Definitions as I reconstruct them

* **Normal tube** `P`: an oriented circle bundle over `C^o` embedded in
  `V`, fibre over `c` = circle of radius `eps(c)>0` in a normal disc to
  `C` at `c`, with `eps` continuous and "sufficiently small" (below).
  `P` is over `C^o` only: the fibre radius must tend to zero at every
  node preimage, since the other branch is in `C`. `P` is connected
  (irreducible curve minus finitely many points, connected fibres).
* **Retained set at a point `b` of `P`** over `c`: the sheets `s` in the
  fibre of the cover `U=X\F^{-1}(C) -> V` over `b` whose lift of the
  radial segment `b -> c` converges (in the finite normalization `Y`) to
  a point of `X`. `R := R(b_0)`. Quoted definition, C/284 §2: "The
  retained subset `R subset Omega` is the set of sheets whose radial
  limits belong to `X`; its size is `d`."
* **Sheet transported along the tube**: for a path `gamma` in `P`,
  transport is unique path lifting in the cover `U -> V`; it is a
  bijection `Omega(gamma(0)) -> Omega(gamma(1))`, depending only on the
  homotopy class of `gamma` rel endpoints **in `V`**.
* **Connector** `tau_i`: a path in `P` from `b_0` to a point `b_i` on the
  `P`-fibre over a smooth point `z_i` of the unique branch inside the
  local ball `B_i` at `y_i`. `K_i := tau_i . im(pi_1(B_i\C,b_i)) . tau_i^{-1}
  <= G`.

"Sufficiently small": for each retained point `x` over `c` there is a
neighbourhood `W_x` on which `F` is an isomorphism onto a ball about `c`;
`eps(c)` must be below the minimum over the `d` retained points of that
ball's radius. The threshold is positive and locally bounded below on
`C^o`, so a continuous positive `eps` below it exists globally; the packet
instead restricts to a compact neighbourhood of finitely many projected
paths (C/284 §2, "it suffices to take a tube over a compact neighborhood of
their projections"). Either suffices; there is no gap.

### 1.2 Transport lemma (C/284 §3) -- reconstructed and correct

Let `s in R(b)` with source point `x` over `c=pi(b)`, and `gamma` a path in
`P` from `b` to `b'`. Lift `pi(gamma)` in the finite etale curve cover
`F^{-1}(C^o) -> C^o` (C/31, "Smooth points produce no additional
exceptional strata") from `x` to `x(t)`; each `x(t)` has an iso
neighbourhood `W_t`; because `eps` is below the thresholds, `gamma(t)` lies
in `F(W_t)`, so the local lifts of `gamma` inside the `W_t` patch (uniqueness
of lifting in `U -> V`) and the lift of `gamma` from `s` ends in `W_1`, whose
radial limit is `x(1) in X`. Hence `gamma . R(b) subset R(b')`; the reverse
path gives equality. **Path independence is not claimed and not true**:
two connectors with the same endpoints differ by a loop in `P`, whose image
`Gamma=rho(pi_1(P,b_0))` preserves `R` as a set but may permute it (C/284 §3,
"A loop in `P` may permute individual elements of `R`; it preserves `R` as
a set. This is sufficient."). Correct: only the set `R` enters (3.1).

The fixed-sheet argument never needs an identification of `Gamma` with a
centralizer or with a ZvK peripheral subgroup. I confirm C/285 §1.

### 1.3 Node passage (asked explicitly)

The tube never "passes through" a node: nodes are deleted from `C^o`, so a
path in `P` near a node approaches one branch's puncture and must return
along `C^o`; a "node detour" is a loop around that puncture, lifted to `P`,
hence in `Gamma`, hence `R`-preserving. This is the only correct reading.
**A connector that crosses from the branch-1 circle to the branch-2 circle
through the node complement `B_node\C` is not a tube path and does not
carry retained sets correctly**: inside `B_node\C ~ D*xD*` the transport
is the identity on local orbit labels, so it sends `R_1` to `R_1`, while
the branch-2 retained set is `R_2` with `|R_1 cap R_2| = 2d-mu < d` when
`d<mu` (control D in §3). The packet's restriction of `P` to `C^o` is
therefore necessary, not a convenience; C/285 §2 states this correctly.

### 1.4 Equality (3.1) `n_i = |R cap Fix(rho(K_i))|`

C/31 formula (1) at a unibranch point has a single branch test `R_b`:
`#F^{-1}(y_i) = |Fix(rho(G_{y_i})) cap R_b|`, all objects at the local
basepoint `b_i`. Its proof needs (i) `Y` normal and finite (C/201 item 1),
(ii) no isolated omissions so that a fixed sheet's degree-one component
`~= B_i` loses the point over `y_i` only through a missing *divisor*
branch (C/201 item 2), (iii) unibranch at `y_i` so that a missing divisor
branch in the sheet is the whole branch and the retention test at one
smooth point `z_i` decides it. Transporting along `tau_i` conjugates the
local group to `K_i` and, by §1.2, carries `R(b_i)` to `R`. So (3.1) holds
with the single set `R` for every `i`. Where used: irreducibility gives a
connected `C^o`, hence one constant `d` and one `R`; unibranch gives one
branch test; nothing else.

### 1.5 Node term and source Euler

Ordinary node: `pi_1(B\C)=Z^2=<m_1,m_2>`; `m_j` fixes `R_j` pointwise (C3P
Lemma 2.1), so `Fix(L_node) cap R_1 cap R_2 = R_1 cap R_2` and by C/126 (L)
(complements of `R_1,R_2` disjoint) `n_node = 2d-mu` exactly. This needs
"ordinary": for a non-ordinary two-branch point the local group is not
generated by two branch meridians and `n_node` can be smaller than
`|R_1 cap R_2|`. Euler: `chi(C^o)=1-2N-k`, `chi(V)=1-chi(C)=N` use
normalization `A1` (one place at infinity, genus 0). C/31 (2) with
`chi(X)=1` gives `sum n_i=(k-1)d+1`; the Bonferroni bound on subsets of
`R` gives `|cap T_i| >= 1`. All verified by hand and by oracle A.

### 1.6 The fixed sheet is a source sheet

`s in R` means the radial lift from `b_0` converges to an actual point
`x_0 in F^{-1}(c_0) subset X`; `s in Fix(rho(K_i))` plus §1.2 means its
`tau_i`-transport is a retained sheet fixed by the local group at `b_i`,
i.e. by C/31's converse the degree-one local component of an actual point
of `F^{-1}(y_i)`. So `s` is not a label: it is the sheet of `x_0`, and the
`d`-sheeted source curve through `x_0` passes over every `y_i`. C/251--252
(every unibranch value has an actual source point) is *implied* by (4.2)
for `k=1` and is not a premise of the chain; the proof-graph is right not
to list it.

## 2. Does the actual polynomial Keller source satisfy the hypotheses?

C/201 (blob `6b172e8f…`) supplies, for any polynomial `F` with constant
nonzero Jacobian and `D` its complete reduced nonproper set: (1) normal
finite `pi:Y->A2` with open immersion `X=A2 -> Y`; (2) `Y\X` a union of
prime divisors, "with no isolated omitted points"; (3) a full reduced SNC
boundary whose plumbing boundary is `S3`; (4) the finite-normalization
resolution unchanged on `X`. C/202 (verdict line 3: "PASS (scoped
actual-source applicability; no converse or filling …)") confirms these and
adds, lines 100--106: "Over `A^2\D`, the restriction is proper and etale;
proper quasi-finite maps are finite. Its source is a nonempty Zariski open
of the irreducible plane, hence connected, and its degree is the generic
field degree `mu`."

Mapping to the chain's needs: C/31 (1) needs (1)+(2); C/31's constant
retained degree `d` on `C^o` needs (2) and affineness of `X`; C/126 (L) needs
(1)--(3) ("normal finite `Y`, smooth `X` with `pi|X` etale, no isolated
omitted points, the full SNC inverse image boundary, connected `Z`, and
`H_1(Z;Q)=0`", C/126 "Scope condition"); transitivity of `rho(G)` (used
only in the final "contradiction for `mu>1`") needs the connected cover.
All are supplied. Two hypotheses are **not** supplied by C/201--202 and are
genuine restrictions of the chain's scope: `D` irreducible with normalization
`A1`, and the singularity profile "ordinary nodes + unibranch". These are
the stated scope of C/284 §2, not hidden premises. `d<mu` (C/267 §1) is not
needed for the theorem but explains why the producer is nontrivial.

Source reading: the chain is read at exactly C/201--202's scope; no
abstract cover, guessed filling, or passport substitution enters. Applies.

## 3. Computations

### 3.1 Replay of the packet checker

`python3 research/frontier-global-20260920/C/check_heavy_r1_tube_frame.py`
(sha256 `e30a0a1c…`) exit 0, prints the two PASS lines quoted in C/285 §4.
Two mutations on scratchpad copies (count `1->2`; aligned order `2->6`)
both exit 1. The checker's finite-set oracle enumerates *membership
patterns* only; it does not test the permutation-level statement.

### 3.2 Own oracle (`check_xmr_same_tube_20260921.py`, receipt in
`check_xmr_same_tube_20260921.receipt.txt`)

**A. Permutation-level oracle.** For `mu in {2,3,4}`, `k in {1,2,3}`, all
`k`-tuples of *subgroups* of `S_mu` (all 2, 6, 30 subgroups; for `mu=4,k=3`
the 28 of order `<=8`) and all `R subset Omega`: whenever
`sum_i |R cap Fix(K_i)| = (k-1)|R|+1`, the sets `R cap Fix(K_i)` have a
common element and `<K_1..K_k>` is intransitive. 368232 configurations,
2358 satisfying the count, zero failures. The census
`56+2064+480+14400+28^3*16 = 368232` is reproduced by hand.

**B. Distinct-`R` control (packet's S3 example, reproduced).**
`K_1=<(01)>, S_1={2}`, `K_2=<(12)>, S_2={0}` satisfy the count with
`d=1` and generate `S_3`; but with ONE common `R` no subset of `{0,1,2}`
satisfies `sum n_i = d+1`. The hypothesis that rules it out is the single
tube: §1.2 forces one `R` at `b_0` for both local groups. This is the
exact reason arbitrary ZvK connectors are forbidden (C/285 §4).

**C. Node-excess control (my construction).** `mu=3, N=1, k=2, d=2`,
`R={0,2}`, `K_1=<(01)>`, `K_2=<(12)>`, node meridians trivial, node branch
sets `R_1=R_2=R`. The full source-Euler identity
`1 = mu N + d(1-2N-k) + n_node + sum n_i` holds with `n_node=2`; the joint
image is `S_3`, transitive, with no common fixed retained sheet. Ruled out
by C/126 (L): `R_1 cup R_2 != Omega`, i.e. sheet 1 is missing along both
node branches in one degree-one local component, which is two missing
branches through one finite point of `Y` -- exactly what C/126 "Separation
of finite missing branches" forbids via the tree dual graph, ultimately
C/201's `S3` boundary. **So the exact node cancellation `n_node=2d-mu`
is load-bearing; any excess `n_node-(2d-mu)>0` at any node destroys the
union bound** (C/295 §5 makes the same point for the all-singular-points
variant: lower estimate `1-N(mu-d)`).

**D. Node-shortcut control.** With (L) satisfied, `R_1={0,1}`,
`R_2={1,2}`, `mu=3,d=2`: transport through `B_node\C` sends `R_1` to
`R_1 != R_2`. A connector crossing a node complement therefore does not
pull back the branch-2 retained set to `R`; only paths over `C^o` lifted
into `P` do. Confirms §1.3.

**E. Genus/places control.** Brute-force over small parameters verifies
`sum n_i = 1+(k-1)d-(mu-d)(2g+p-1)` for normalization of genus `g` with
`p` places at infinity. For `(g,p)=(0,2)`, `mu=3,d=2,k=2`, the S3 pair with
`R={0,2}` satisfies the count, generates `S_3`, and has no common fixed
sheet. Hence the `A1` normalization (`2g+p-1=0`) is exactly the borderline
where the bound gives `>=1`; the chain does not extend to any other
normalization type without new input.

All five are finite permutation controls; none constructs a curve or a
source. They certify sharpness of the theorem's hypotheses, not geometry.

## 4. First unresolved ancestor and the exact open producer

**No unresolved ancestor inside the consumer.** Every dependency of the
node is INDEPENDENT-PASS-WITH-SCOPE and I reconstructed the load-bearing
parts of C/31 (1)--(2), C/126 (L) and separation, C/201 items 1--4, and
C3P Lemma 2.1 directly. I did not audit the bodies of C/62/C/67 (reviews
of C/31); their verdict lines match the graph. The first open implication
is exactly the one C/284 §6 and C/285 declare, and it is a *producer*, not
an ancestor.

**Exact statement a future author must prove (per intended curve `C`).**
Let `C` be complete, irreducible, `A1`-normalized, with `N` ordinary nodes
and `k>=1` unibranch points `y_1..y_k`. Then there exist a normal tube
`P subset A2\C` over `C^o` (radius below the §1.1 threshold), a basepoint
`b_0 in P`, points `b_i in P` on the fibre over a smooth point `z_i` of the
branch inside a small ball `B_i` at `y_i`, and paths `tau_i` **whose
homotopy classes rel endpoints in `V=A2\C` are represented by paths in
`P`**, such that

    H := < tau_i . im(pi_1(B_i\C, b_i)) . tau_i^{-1} : i=1..k >

is not contained in any proper finite-index subgroup of `G=pi_1(V,b_0)`.
(Generation `H=G` suffices; transitivity in every finite transitive
quotient is what is used.) Only the unibranch local groups may be used:
adding node groups is not consumed by (4.1) (C/295 §5).

Quantifier discipline: C/284's theorem is "for EVERY tube connector
system a common fixed retained sheet exists", so the producer needs only
"there EXISTS one tube connector system with transitive joint image"
(C/295's `(BAD)`), not `(ALL)` -- which C/295--296 refute for the
`z^5+z^2` discriminant. For `k=1`, whisker choice is irrelevant (a
subgroup being all of `G` is conjugation-invariant), which is why C/251's
totally ramified corollary needs no tube; for `k>=2` the relative
whiskering of `K_1,...,K_k` is the whole difficulty.

**What a generation proof must supply to be consumed:**

1. A based presentation of `G=pi_1(A2\C,b_0)` with `b_0` an explicit point
   of an explicit normal circle over an explicit smooth point `c_0`.
2. For each `i`, explicit generators of the local group at `b_i` (e.g. the
   torus-knot/quasi-homogeneous generators in a vertical or normal disc
   inside `B_i`) and their words in (1) after conjugation by `tau_i`.
3. A proof that each `tau_i` is homotopic rel endpoints in `V` to a path
   in `P` -- i.e. the ZvK connector is a *tube* connector. A word that is
   merely conjugate to a tube word is insufficient (control B). Paths
   through node complements are not tube paths (control D).
4. A proof that the subgroup `H` in (2) is `G`, or is not contained in any
   proper finite-index subgroup, by an argument that does not use `rho`
   (the Keller map is hypothetical; only `C` is given).
5. The curve-level hypotheses: completeness as nonproper divisor is not
   the producer's job, but irreducibility, `A1` normalization, and the
   node+unibranch profile must be certified for the intended `C`.

Codex's `same-tube-normal-closure-countercontrol` (author, unreviewed)
shows that replacing (4) by normal-closure/commutator conditions does not
suffice even when C1--C4, C3P and the C/284 count all hold; I did not
audit its group computation, but its logical role (a refutation of a weaker
substitute, not of the producer) is consistent with what the chain needs.

## Exact scope boundary

Proved and consumable (conditional only on C/201--202's actual-source
interface): for every complete irreducible `A1`-normalized nonproper divisor
of a polynomial Keller map with only ordinary nodes and unibranch finite
singularities, and every normal-tube connector system, the tube-whiskered
unibranch local groups share an actual source sheet; hence they cannot
have transitive joint image when `mu>1`.

Not proved, not implied: joint generation for any curve; anything for a
non-`A1` normalization (control E), a non-ordinary multibranch point
(§1.5), reducible `D`, connectors not homotopic into `P` (controls B, D),
or any failure of exact node cancellation (control C). No JC2 statement.

## Reopening condition

Reopen this review if: a consumer feeds C/284 (4.1) with a connector
system not shown to be homotopic rel endpoints into one tube over `C^o`;
a node is not ordinary or `n_node` is not taken as exactly `2d-mu`; the
curve's normalization is not `A1` or `C` is reducible; C/201--202, C/31
(1)--(2) or C/126 (L) are retracted or rescoped; or the producer is claimed
with node local groups added to the generating family.

Standard `review:` remains C/285; this file is the Claude-side
`cross_model_review:` candidate for the consumer chain only.
