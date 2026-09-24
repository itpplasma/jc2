# Research stalls in the Stafford and Navier repositories

24 September 2026. Reader: the JC2 coordinator choosing the next theorem-sized task.

The clearest documented escapes came from changing the mathematical construction while retaining its exact consumer: Global Stafford replaced an unrepairable supplied source; Stafford38 replaced broad geometric machinery with a suitable chart and proved a canonical consequence directly. Lean then exposed concrete representation and interface defects. More model calls or larger searches were not the decisive changes in these episodes.

There is an essential qualification. Stafford38 and Global Stafford have repository records of terminal kernel verification. Symplectic Stafford's all-dimensional paper candidate subsequently failed an audit at its filtered-to-local-length bridge; its formal status remains partial. Navier still records both its unforced whole-space theorem and counterexample as open. Its productive pivots produced local results and exact obstructions, not a solution of Navier–Stokes. No theorem from these projects is asserted to transfer to JC2.

This is a read-only documentary comparison, not a new mathematical audit or verifier replay. I read local instructions, plans, selected proofs/reviews, escalation records, and Git history. I did not modify or build the compared repositories. Existing unrelated edits in Stafford38 and Symplectic Stafford were preserved. The one uncommitted Stafford38 review was not used as evidence below.

## Ranked practices

### 1. Change the witness when a precise no-go rules out repairing it

**Documented blockage.** Global Stafford needed one global identity `1=dR+FdS` while retaining the original divisor `d`. The fixed-input example in `b69399e8bcdd0512a3e05577a3deeafdd44c4347` showed that every univariate scalar pole clearer of one successful local source destroyed generation. The example nevertheless had a different, explicit global source. Increasing the clearing exponent could never repair the chosen local witness.

**Change.** The proof at `47f4dcba4b90e50dbf7546a93862bee988f4d382` rebuilt the source on each chart as

```text
F_N = B + f^(N-l-M) T_N,     ord(T_N) <= M.
```

The central parameter construction fixed `M`, `l`, the local certificate, and all old cofactor orders before choosing `N`. Thus coefficient precision could grow while the correction order stayed bounded. Explicit finite cofactors preserved every already solved chart. This avoided the earlier demand to repair an arbitrary supplied source.

**Evidence of closure.** The review at `9a096dc9f6c990bdfb3e8a24110989648c70b3f3` found three presentation gaps, repaired them, and checked the ordered identities. The current formal dossier records isolated terminal verification at `b21883a5b3d8f46922713049c3b060523ea3a771`, standard foundational axioms only, and acceptance by both NanoDa and Lean's kernel. This is stronger evidence than the 984 finite PBW regression assertions, whose scope is explicitly limited.

**JC2 use, by analogy.** After a no-go for transporting a prescribed chart, root frame, or local witness, ask whether the next theorem genuinely needs that witness. A replacement must still be constructed from the same original polynomial Keller pair and must preserve the marked data used downstream. Global Stafford's source-changing theorem supplies no such JC2 adapter.

Sources: [fixed-source obstruction](/home/ert/proj/global-stafford/notes/scalar-clearing-nontermination-2026-09-07.md), [construction](/home/ert/proj/global-stafford/notes/source-changing-descent-2026-09-07.md), [review](/home/ert/proj/global-stafford/notes/source-descent-adversarial-review-2026-09-07.md), [formal verification](/home/ert/proj/global-stafford-formal/docs/verification.md).

### 2. Prove the exact consequence consumed by the proof

**Documented blockage.** Stafford38 needed canonical noncharacteristic support avoidance. A tempting shortcut, ordinary coordinate surjectivity implying graded surjectivity, failed on `A1/A1(x∂+1)`. The paper could cite a general noncharacteristic inverse-image theorem, but fully formalizing that general theorem was a larger task than the terminal proof required.

**Change.** Commit `1585e4c70132ff27908b4ec85ac0c347efe082e2` closed the canonical case through actual kernel/cokernel pages, their tangential actions, localization comparisons, and a length contradiction. The proof used the canonical PBW-monic structure. It did not promise the general inverse-image theorem.

**Evidence of closure.** The independent composition review froze base `c8f24182` plus four file digests, checked that both length inequalities concerned the same modules, and found no unsupported bridge. Its endpoint left no page, finiteness, strictness, or residual-nonvanishing assumption to the caller beyond the stated canonical hypotheses. Commit `598948be1d41fb1e4e2caf5c10e7222f1d1737ed` records the full replay.

**JC2 use, by analogy.** Start from the literal next source application. For example, an exact marked relation or source-qualified exclusion can be useful even if a universal theorem about every completion or complement would be harder. The narrower result must discharge an existing assumption; another conditional consumer does not do that.

Sources: [failed filtered shortcut](/home/ert/proj/stafford38/notes/reviews/review-noncharacteristic-source-and-strictness-2026-09-02.md), [canonical composition review](/home/ert/proj/stafford38/notes/reviews/review-canonical-length-closure-2026-09-05.md).

### 3. Rechoose the geometric representation before building missing machinery

**Documented blockage.** Stafford38 lane C needed a visible divisor frame with a precise residue-field property. The controller initially regarded projectivity as irreducible and considered a much larger formal geometry obligation. An earlier survey also confused generation in the generic function field with generation by the actual residues.

**Change.** A valuation ring with the selected coordinate in its maximal ideal determines a suitable chart. Normalize that chart ring and take a height-one prime containing the coordinate. The needed valuation and integral-closure facts already existed in Mathlib. The construction retained the residue condition because its generators were the chart coordinates and the vanishing coordinate. The earlier exceptional-divisor objection addressed a divisor this construction did not choose.

**Evidence of closure.** The exact visible-frame producer was proved in `a348d73f221b10cd93117f996ecbbd3ed5150123` and its lane marked complete at `b742d7e62241f5bcefc72c3acf20dd7f479f7f1e`. The claim note identifies the actual Mathlib declarations and records both the rejected controller arguments and the stage interfaces. Its historical unfinished paragraphs must be read under the later completion header.

**JC2 use, by analogy.** Before accepting a large compactification or deformation prerequisite, ask whether a different legal representation of the same source makes the required property elementary. Verify the residue, marking, and polynomiality data after the change; generic-field agreement alone is insufficient.

Sources: [construction record](/home/ert/proj/stafford38/notes/claims/claim-lane-c-divisorial-place-construction.md); the four-lane survey is preserved in `stafford38@87089e8b5344a932f45ab0057684c4594459e464`, [decision log](/home/ert/proj/stafford38/notes/history/decision-log.md).

### 4. Diagnose the actual formal object, then simplify its representation

**Documented blockage and repair.** Six Stafford38 attempts at one scalar-linearity obligation failed because `SMul k Gp` and `Module k Gp` resolved through different instances. A single `#synth` diagnostic exposed the mismatch. Commit `c1e56367d4b1069134f3fb42e315ae224bae9e41` repaired the proof through the actual `Module.compHom` action. This was an implementation stall, not a new mathematical obstacle.

Global Stafford WP-14 is a mathematical representation example. The stalled plan requested a substantial symbol calculus. The repair used `MvPolynomial` itself as the coefficient carrier, an injective operator-realization map `opOf`, and the submodule of terms below a degree bound. Peeling a derivation on the right avoided a circular left-composition argument. Polynomial degree multiplicativity then gave the domain theorem without constructing a separate top-symbol function. The exact endpoint and its oracle landed at `a74bf27bcffb23e9e96129e61848aefb99ceaeaa`.

**JC2 use, by analogy.** For a repeated Lean failure, inspect elaborated types and instances before another proof attempt. For a repeated mathematical failure, identify the exact carrier and map whose property is missing. A new wrapper around the missing existence assertion is not a repair. These lessons concern verification efficiency; they do not suggest that coding alone supplies JC2's missing source theorem.

Sources: [Stafford diagnostic](/home/ert/proj/stafford38/notes/history/decision-log.md:14845), [WP-14 failure and resolution](/home/ert/proj/global-stafford-formal/docs/escalations/wp14-symbol-multiplicativity.md:300).

### 5. Pair a new representation with its nearest adverse example immediately

**Navier episode.** Commit `7425786324179a88dd83f5bff9f5da3f438b38e3` retired a stalled primary route while preserving its valid conditional results. Replacing normalized velocity by a velocity increment in a moving-mean frame stopped spatial constants from swallowing the compactness limit. The same commit supplied an exact viscous mixing family whose normalized limit is a nonconstant stationary Euler shear. It satisfies many tempting rigidity hypotheses, including both diverging backward times and vanishing normalized initial seminorm. The remaining distinction is fixed whole-space input, fixed viscosity, and finite terminal time. These were author proofs awaiting independent audit, and Navier remains open.

**Symplectic episode.** The all-dimensional candidate at `502b65a1dea53cac52220a08e321bfba525bc72e` looked like closure. Formal audit instead isolated the first unsupported bridge: finite Rees generation did not imply strict survival of every localized filtered quotient, and homogeneous-symbol localization was being compared with ordinary prime localization without the needed theorem. The Laurent example `R=k[t,t^-1]`, `W=(t-1)R` has a nonzero quotient whose induced associated graded vanishes. A kernel-checked boundary oracle landed at `6e845b15cf1529f3516aa956d93f4961de174398`; the end-to-end audit at `33c74276c6e88f558b4624f0c236759e1d3f22b9` preserved the conditional suffix and refused terminal promotion. This resolved a misleading closure claim, not the mathematical target.

**JC2 use, by analogy.** Any new compactification, local model, or abstract cover should be accompanied by the nearest model satisfying its stated inputs. Record the exact original-source fact the control lacks. Failure of a proposed implication is useful; failure to prove it is not a refutation.

Sources: [Navier extraction](/home/ert/proj/navier/research/evidence/2026-09-06-intrinsic-record-tangents.md), [mixing control](/home/ert/proj/navier/research/evidence/2026-09-06-viscous-mixing-falsifier.md), [Symplectic audit](/home/ert/proj/symplectic-stafford-formal/docs/audits/end-to-end-proof-audit-2026-09-09.md).

### 6. Let computation nominate a certificate, and verify the certificate independently

Stafford38's random-operator study at `d2c56ff9d3615ba64822878fa4d6a549649df211` found that commutator-orbit generators reduced a finite search window. A degree-three negative disappeared when the window grew from `(q,x,y) <= (4,5,2)` to `(5,6,3)`. The purported new orbit lemma also turned out to be weaker than an existing Lean theorem; modulo the original divisor, the proposed reduction was the same ideal problem. The computational conditioning improvement survived, but no universal reduction did.

Navier gives a complementary positive use. The HF19 audit replaced a numerics-dependent obstruction family with an unconditional construction and withdrew three unreproducible numerical magnitudes. The repairs were committed at `ef5345d845bd761948a6d305661983f0305f9c4e`. Later exact SymPy checks differentiated an explicit Gaussian solenoidal datum to support a full-PDE normalized-work obstruction; that paper argument still carries its independent-audit-pending label.

**JC2 use, by analogy.** A finite cover or polynomial search should return an exact object plus an independent membership, Jacobian, or noninvertibility check. A negative search result says only that the stated window failed. Search the registry before promoting a computationally useful reformulation into a new theorem.

Sources: [orbit study and priority correction](/home/ert/proj/stafford38/notes/claims/claim-ad-orbit-criterion.md), [HF19 repairs](/home/ert/proj/navier/research/evidence/hf19-second-order-falsifier.md), [full-PDE work obstruction](/home/ert/proj/navier/research/evidence/2026-09-08-normalized-work-falsification.md), [bounded symbolic checker](/home/ert/proj/navier/research/check_smooth_inverse_and_work.py).

### 7. Parallelize concrete obligations and verify the statement actually loaded

Global Stafford's WP-11 handoff preserved the working localization formula, named its missing order-membership theorem, and recorded the attempted route. The resolver observed that the set of scalars whose commutator has bounded order is closed under products and inverses. That reduced several planned substeps to one base-ring calculation. Commit `326c030f4ec253b4793d287abd7b1b383e0454ae` completed the interface with its concrete oracle. WP-14 proceeded separately with an exact endpoint; the controller handled root imports and status.

Verification itself needed a repair: the formal source-resolution record shows generic module names `Challenge` and `Solution` resolving to the upstream Stafford38 dependency. Unique Global Stafford module names, byte comparisons with the frozen files, and a source-resolution gate fixed that ambiguity. The replay record was published at `439f7bb89d3d518481708369c09d9a64f912b37a`.

**JC2 use, by analogy.** Assign independent producers or an author/reviewer pair, each with a frozen input and explicit consumer. Escalate a named failing claim with its attempted proof, not a whole topic. Match the actual original-plane theorem and dependencies before treating a green Lean endpoint as relevant. The historical model names are provenance, not a proposed change to JC2's current model policy.

Sources: [WP-11 resolution](/home/ert/proj/global-stafford-formal/docs/escalations/wp11-extend-order-membership.md:275), [source-resolution evidence](/home/ert/proj/global-stafford-formal/docs/verification/module-resolution-b21883a.json). The contrasting semantic-only `rfl` endpoint is documented in the [Symplectic global audit](/home/ert/proj/symplectic-stafford-formal/docs/audits/independent-global-audit-2026-09-09.md).

## Tools supported by the inspected evidence

| Tool | Useful role demonstrated | Scope boundary |
| --- | --- | --- |
| Lean, `#synth`, `pp.all`, `#print axioms` | Diagnose carriers/instances; verify literal producers and their dependencies | A compiling consumer may assume the whole missing theorem |
| Rational Laurent/PBW arithmetic | Check ordered cofactor and conjugation identities; 984 Global Stafford regression assertions | Finite regression is not the universal descent argument |
| SymPy and bounded numerical probes | Check exact constants, signs, derivatives; suggest an adverse family | Preserve scripts and parameters; replace decisive numerical claims with proof or certified bounds |
| Comparator, NanoDa, isolated replay, source-resolution gates | Check the advertised formal endpoint in the intended environment | Statement faithfulness and mathematical applicability remain separate |

The targeted corpus search found Monte Carlo checks of pointwise constants in Navier, but no documented MCMC or cluster-compute episode that broke a terminal stall. I would not recommend either on the strength of this comparison. No remote host was contacted.

## JC2 experiment and queue policy

The current JC2 index already enforces many of these rules. A useful additional experiment is one short round testing whether a single queued row-8c implication distinguishes original polynomial sources from its controls. It should reuse existing evidence rather than launch another family census.

1. Freeze the candidate's exact implication and its consumer. For every hypothesis, identify where the full original polynomial pair supplies it. Keep entire-polynomial widths distinct from widths of finite GI representatives.
2. Form a three-row comparison using an actual polynomial automorphism as positive calibration, the reviewed rational full-J negative-valuation family, and the three-dimensional normalization control. State which clauses apply, fail, or remain unproved; do not silently specialize a three-dimensional control into a plane source. The rational control already has the full Jacobian identity and fails original-plane polynomiality and missing-curve disjointness, so a proof using only its satisfied clauses cannot supply the proposed exclusion.
3. Spend at most two `timeout 120` exact calculations on any newly proposed discriminating identity. Require exact residuals in the original coordinates. Hand the first purported discriminating implication to a fresh reviewer before extending the proof. This experiment is an admission test for an idea, not a finite proof of JC2.

Suggested queue rule: each packet ends in one of four concrete products—an original-source producer, an exact control, a repaired existing implication, or a named unproved bridge. After an initial attempt and one targeted repair return to the same supplied-data assumption, require a changed construction or retire only the failed implication. Allocate parallel slots only when their missing producers differ. Reuse unchanged scoped reviews and stop expanding an already valid conditional suffix.

This is a process recommendation, not an additional mathematical task claim. The current whole-polynomial polar floor already rules out the older compatible integer ledger; that ledger must not be recycled as a live control. The remaining negative sector and the requisite global width/support bounds are still open. Basis: [current JC2 strategy](/home/ert/proj/jc2/docs/strategy-review-20260924-coordinator.md:73), [frontier](/home/ert/proj/jc2/docs/frontier-index.md:22), [results registry](/home/ert/proj/jc2/docs/results-registry.md:197), inspected at `0993a6938316401812e1a04fd3f74966e276080c`.

## Repeated failure patterns

- Preserving a convenient supplied witness after a no-go has ruled out its repair.
- Moving a residue or original-ring problem to a generic field or completion without constructing the return map.
- Counting conditional wrappers, empty base cases, or a semantic comparator endpoint as progress on a producer.
- Treating repeated finite-window negatives as impossibility or rederiving a banked theorem without searching its exact carrier.
- Calling a fresh route successful before testing its limit objects against the original source contract.
- Launching another broad survey when the next action is a specific instance diagnostic, source check, or bounded reconstruction.

## Inspected snapshots

Paths are under `/home/ert/proj/`. These are the local HEADs inspected; individual historical episodes above have their own exact commits.

| Repository | HEAD |
| --- | --- |
| `stafford38` | `1c49c8d0b4621dae1835a3db77ab1f02cd5e52df` |
| `stafford38-formal` | `213ae2073030c8a897087152a616b8f8c1292df2` |
| `global-stafford` (user's “stafford-global”) | `6688d6d7f6670ff5d8b0bbd176cc4e90ad9fea97` |
| `global-stafford-formal` | `e676caed1253e5d09fc6699d5dc683febbabf7bb` |
| `symplectic-stafford` | `e75e04cf2eb927a6abbb13911d03e5447a251d31` |
| `symplectic-stafford-formal` | `4e15efb8f1e9628af80c101cde11e55873aac27c` |
| `navier` | `1fc5f5b1f1e6cf2ca52ae4bdbd71c8d7b7a07352` |
| `navier-formal` | `5a39b03d32601f125600c776ce54b5ace7804620` |
| `navier-paper` (historical archive) | `d6ac1a09b91538a4d0236fb18b031e489c193424` |

The Navier manuscript archive records the same 6 September pivot and a hold on new manuscript promotions; it supplies chronology, not an independent proof. The formal repository records a conditional route over literature interfaces and separate forced-result imports; neither establishes the original unforced target.
