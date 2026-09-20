# V-INV-A-topology-2-replication — adversarial verification of packet `P-INV-A-topology-2`

Independent verifier, lens **replication and scope**, 20 September 2026. Target:
`P-INV-A-topology-2.md` (idea `INV-A-topology-2`), claimed status PARTIAL.
`/home/ert/proj/jc2` read-only; new artefacts in `VREP/`.

## 0. Verdict — **CONFIRMED-WITH-SCOPE**
Theorem (GB) `r·Σ_i m'_i κ_i ≥ μ−1` is correct **as stated**, i.e. modulo the two
imports the packet declares (affine Zariski–van Kampen surjection, `CHAU04-T1`).
Lemma (GEN) is unconditionally true and I re-proved it exhaustively by a second
method. All three scripts replicate **byte-identically**, every pasted output is the
literal script output, and an independent recount by a different code path reproduces
all 39 published rows.

Scope repairs (§4): the **novelty claim is overstated** — the mechanism
(connected-graph `μ−1` edge count on inertia cycles, plus "the missing producer is the
*generation* statement") is already in the repository at
`docs/paper-frontier-checkpoint.md:40–52`, missed by the packet's §8.2 sweep; and §2.2
silently assumes Chau's parametrisation is **birational** onto `h_i`.

## 1. Replication log
`sympy 1.14.0`; cwd `…/scratchpad/unblock`. All three scripts rerun (exit 0 each):
`P-INV-A-topology-2-lemma.py`, `…-geomcontrol.py`, `…-passports.py`. `diff` of each
rerun against the stored `.out` is **empty**; the regenerated
`P-INV-A-topology-2-exclusions.tsv` is `cmp`-identical to the stored copy. The three
` ```text ` blocks of the packet compare `True` (`strip()`-equality) against those
`.out` files, so **every number quoted is the literal output of the script named**.
No claimed run is fabricated. One cosmetic discrepancy: §4.4.

## 2. Independent checks by different methods
**V1 — Lemma (GEN), exhaustive instead of random** (`VREP/v1_lemma_exhaustive.py`).
Different method: **no sampling**; all ordered generator tuples enumerated, `κ` read
off `sympy.combinatorics.Permutation.cycle_structure` (not the packet's own cycle
routine), transitivity from an independent BFS orbit count.

Families `μ∈{2,3,4}×n∈{1,2,3}` and `μ=5×n∈{1,2}` (3 of the 11 output lines):
```text
  mu=4 n=3: tuples=13824 transitive=12858 VIOLATIONS=0 equality=330 nontrans_with_sum<mu-1=160
  mu=5 n=2: tuples=14400 transitive=11064 VIOLATIONS=0 equality=1008 nontrans_with_sum<mu-1=991
[V1] TOTAL VIOLATIONS over all exhaustive families: 0 (must be 0)
```
Cross-check: for `n=1` the equality counts `1,2,6,24` (`μ=2..5`) are exactly `(μ−1)!`,
the number of `μ`-cycles — the only transitive one-generator case. Hand case `μ=2`: a
transitive subgroup of `Sym(2)` contains `(12)`, so `κ = 1 = μ−1`, equality. ✓

**V2 — passport enumeration by a disjoint code path** (`VREP/v2_passports_dp.py`).
Method changes: (a) realizable `(m,F)` classes from a **hand proof**, not from
enumerating ramification multisets — for `1 ≤ F ≤ m`, `{(m−F+1,1)} ∪ (F−1)×{(1,1)}` has
`Σ ef = m, Σ f = F`; conversely `F = Σ f_j ≤ Σ e_j f_j = m`, `F ≥ 1`, so `[R1]` is
**PROVED**, not sampled; (b) multisets via `combinations_with_replacement` over a
differently-sorted triple list; (c) exclusions from the full **distribution of Θ** per
`μ` via `Θ < ⌈(μ−1)/r⌉`, never the row test `r·Θ < μ−1`.

```text
[V2] TOTAL admissible : 759036 (packet 759036)  excluded: 310165 (310165)  surviving: 448871 (448871)
[V2] Corollary A stratum (r=1, all m'=1): passports 6485 excluded 6485 -> all excluded: True
[V2] (mu,r) strata with no survivor: [(2, 1), (2, 2), (2, 3)]
[V2] per-(mu,r) rows compared: 39  mismatches: []
```
Corollary C's closed form `r·Θ < μ−1 ⟺ Θ ≤ ⌈(μ−1)/r⌉−1` I verified by hand in both
cases `r | μ−1` and `r ∤ μ−1`. ✓

**V3 — audit of the 310 165-row certificate** (`VREP/v3_tsv_check.py`):
```text
[V3] rows read: 310165  internal-consistency failures: 0   duplicate rows: 0
[V3] expected exclusion set size: 310165
[V3] file == expected exclusion set: True
```
Every column re-derived (`κ_i`, `Θ`, `r·Θ`, `μ−1`, the (E2) budget, the ranges, the
violation): consistent, no duplicate, no missing or extra row — a genuine replayable
certificate for its stated range.

**V4 — control G1 exactly, not numerically** (`VREP/v4_g1_exact.py`). The packet
computes G1 by `numpy.roots` tracking; I redid it **symbolically**:

```text
[V4] branch values on the line u=1: [-2*sqrt(3)*I/9, 2*sqrt(3)*I/9]   count = 2
     v = -2*sqrt(3)*I/9  root multiplicities: {2*sqrt(3)*I/3: 1, -sqrt(3)*I/3: 2} -> cycle type (2, 1)
     v = 2*sqrt(3)*I/9   root multiplicities: {-2*sqrt(3)*I/3: 1, sqrt(3)*I/3: 2} -> cycle type (2, 1)
[V4] parametrisation t->(-3t^2,-2t^3) lies on D: True  deg_u = 2  deg_v = 3
[V4] y^3+cy-v irreducible over Q(v) (=> cover connected, monodromy transitive): True
[V4] sum kappa = 1+1 = 2 ; mu-1 = 2 ; EQUALITY, bound holds
```
Same cycle types, same `Σκ = 2 = μ−1`, no floating point: G1 confirmed. Record: in G1
the curve `D` is the **discriminant** of a finite map, not a Jelonek nonproper set, so
it tests the ZvK-generation + Lemma (GEN) chain, not the nonproper geometry; the packet
labels G1–G4 non-Keller controls, so this is consistent, but `deg_u D ↔ rM` is an
analogy only.

## 3. Mathematical audit of the proof chain
Each step of the packet's §3 checked independently; no invalid bridge.

* (i) `F` proper over `T∖S_F` (definition of the Jelonek set) and étale (`J=const≠0`),
  so finite flat of degree `μ=[L:K]`; `A^2∖curve` connected ⇒ `ρ` transitive. ✓
* (ii) Properness of `P|_D` is **correctly** characterised as "no branch of `D` at
  infinity along which `u` stays bounded", not by `[0:1:0] ∉ D̄`. This matters:
  Chau's parametrisation does send `h_i` through `[0:1:0]` when `s>r`, yet `P|_{h_i}`
  is proper because `u(ξ)=Aξ^{m'_i r}+…→∞`. A verifier using the naive infinity
  criterion would wrongly refute here (control: `v=u^2` passes through `[0:1:0]` and
  `p|_D` is still a degree-1 proper map).
* (ii) The ZvK sketch in §2.3 is correct as written: `L_b ∖ D` is `C` minus finitely
  many points, hence **connected**, so `ker(π_1(E')↠π_1(E))` is normally generated by
  one `δ_b` per `b∈B`; killing them in the split extension leaves `im π_1(L_c∖D)`.
  Genuinely classical; the packet's flag is the honest status.
* (iii)–(iv) The local type `(1^{d_i}, e_j^{f_j})` is correct (over a generic point of
  `h_i`, `Y` has `f_j` points on each `E_j` with ramification `e_j`, plus `d_i = μ−m_i`
  unramified points in `X`), so `κ = μ−c(σ) = m_i−F_i`; Lemma (GEN) then applies to
  `rM` generators, `m'_i r` of type `κ_i`. Corollaries A, A', B, C re-derived by hand;
  the subtraction in A is valid. ✓
* **No refuted or unreviewed repository claim is consumed as established.**
  `CHAU04-T1/C1/C2` are `QUOTED-CHECKED`; (E2) is `INDEPENDENT-PASS` and used only in
  §4, declared conditional on it (its own further condition on the note02/note04
  boundary classification is not repeated — minor); `HEIT90-T223` is cited and
  explicitly unused; `HEIT90-T225` and its REFUTED blocked inference are avoided. The
  five blocked inferences listed exist at `docs/proof-graph.yaml:8811+`, none
  violated. Sanity check that (GB) is not accidentally a proof of JC2: 448 871
  survivors remain and `S_(2e)` saturates it. ✓

## 4. Scope repairs (why not plain CONFIRMED)
**4.1 The novelty claim is overstated — prior art inside the repository.**
`docs/paper-frontier-checkpoint.md`, **"Global sheet connectivity"** (lines 40–52;
superseded-checkpoint record, `e77cc1a9`, 14 Sep 2026) already contains, verbatim:

> "The `k` generic inertia cycles of length `e` use `k(e−1)` edges … the proposed total
> is `sum_j [(e_j−1)f_j+(f_j−1)] + B = mu−1−N`. **A connected graph on all `mu` sheets
> needs at least `mu−1` edges. Thus the actual missing producer is a proof that the
> global monodromy can be generated with these counted local edges. This generation
> statement has NOT been proved.** Arbitrary based conjugating paths and transport at
> infinity are not accounted for by the local count."

So the repository already owns (a) Lemma (GEN)'s mechanism in exactly this
application — inertia cycles as graph edges, `μ−1` from connectivity — and (b) the
diagnosis that *generation* (not normal generation) is the missing producer, with the
named obstacle. The packet's §0 item 1 and §8.2 instead say the repository "had only
*normally* generate"; that sweep missed this file (`grep -c` → 0).

**Repair.** Restate the novelty as: *the repository's already-recorded missing
producer — generation by the counted local edges — is supplied here for the `P`-pencil
via `CHAU04-T1` properness plus the affine ZvK surjection, at the cost of multiplicity
`r·m'_i` per component.* That multiplicity is exactly why (GB) does **not** deliver the
contradiction the checkpoint was reaching for: the checkpoint counts one edge-set per
boundary divisor (total `μ−1−N < μ−1`), whereas ZvK supplies `m'_i r` conjugate
meridians per component, leaving only `r Σ m'_i κ_i ≥ μ−1`. Say this explicitly, or a
reader of both documents will mistake (GB) for the closure of that gap. (GB) *does*
answer the checkpoint's obstacle "arbitrary based conjugating paths": `κ` is a
conjugacy invariant, so based paths cost nothing.

**4.2 Silent birationality assumption in §2.2** (harmless in the claimed direction).
§2.2 passes from "`P|_{h_i^ν}` has degree `m'_i r`" to "`deg(P|_{h_i}) = m'_i r`",
valid only if Chau's parametrisation is **birational** onto `h_i`.
`docs/literature-statements.yaml` carries a caveat on exactly this point for a
neighbouring statement ("uses that Chau's parameterization is the proper one … must
be written out"); `CHAU04-T1`'s record does not assert it. If it were `δ_i`-to-one,
the generic line meets `h_i` in `m'_i r/δ_i` points and the true bound
`r Σ_i (m'_i/δ_i) κ_i ≥ μ−1` is **stronger**, so (GB) as printed still follows — a
gap in the derivation, not the conclusion. **Repair:** remark that `δ_i ≥ 1` only
strengthens the bound, or import birationality.

**4.3 Range of the exclusion table.** The range (`μ≤14, k≤3, r≤3, m'_i≤4`) is stated honestly and Heitmann indeed cuts
nothing from it. But `HEIT90-T223` forces `K ≥ 16` and the repository's own
(sector-restricted) note reads "the next possible selected index is `e ≥ 5` and
`mu ≥ 10`" (`docs/proof-graph.yaml:2320`). The 310 165 exclusions are a
**demonstration of the filter**, not a frontier advance; demote "New finite exclusion
set" in §0. The theorem, not the table, is the result.

**4.4 Cosmetic.** The §5.3 TSV excerpt is labelled "the head of the `μ ≤ 4` block"
but is a *selection* — file line 5 is `3 2 1 (1,1,1)…`, the packet shows
`3 1 2 (1,1,1),(1,1,1)…` (file line 41) — and its header reads `Theta` where the file
has `Theta=sum m'_i kappa_i`. All five rows shown do occur in the file. Relabel as
"five sampled rows" and quote the actual header.

## 5. Novelty note
* **Lemma (GEN):** not new, and the packet says so; also in the repository at
  `docs/paper-frontier-checkpoint.md:44–48` in this very application.
* **Theorem (GB):** the inequality `r Σ m'_i κ_i ≥ μ−1` is, as far as I can check,
  nowhere in `docs/` or `research/` (greps: `normally generate[d]`, `meridian`,
  `van Kampen`, `(e_j−1)f_j`). The repository's monodromy nodes
  (`proof-graph.yaml:2111, :5585, :6253`; `route-ledger.md:234, 236, 261, 3393`) are
  uniformly phrased with **normal** generation, so the upgrade is a materially new
  hypothesis, not new terminology. External priority **UNRESOLVED**: "generic-fibre
  meridians generate the complement, hence `Σ(n−c(σ)) ≥ n−1`" is standard
  braid-monodromy material, and no `docs/literature*` record covers the affine ZvK
  theorem at all — the packet's own "UNRESOLVED" is correct.
* **Corollary A** (`r=1`, all `m'_i=1`, any `k`) genuinely strengthens the idea
  packet's `(r,k,m'_1)=(1,1,1)`, **conditional on (E2) and (ZVK)**; not in the
  repository, and `multiplier_one_cubic_collapse_note_20_permutation` is respected.

## 6. First bad step
**No invalid mathematical step.** First inaccurate statement: §0 "What is new" item 1,
repeated in §8.2 — *"The repository monodromy layer had only 'generic branch meridians
normally generate the sheet monodromy'"* — refuted by
`docs/paper-frontier-checkpoint.md:40–52` (§4.1). Second: §2.2's
`deg(P|_{h_i^ν}) = m'_i r ⇒ deg(P|_{h_i}) = m'_i r` assumes birationality of Chau's
parametrisation; harmless in the claimed direction (§4.2), but unstated.

**Files.** `VREP/{v1_lemma_exhaustive,v2_passports_dp,v3_tsv_check,v4_g1_exact}.py`
and the logs `VREP/{lemma,pass,geom}.rerun`. `/home/ert/proj/jc2` read only.
