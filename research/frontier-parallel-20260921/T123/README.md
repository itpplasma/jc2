# Independent T1/T2/T3 lane

21 September 2026. User-assigned independent research lane.

**Universal T1/T2/T3 exclusion: OPEN.** The work here consists of author
proofs of stronger necessary conditions and exact synthetic controls.
Neither the proofs nor their code have received a fresh independent review
in this lane. No JC2, source-realization, or Lean completion is claimed.

## Mathematical output

* `01-seifert-embedding-obstruction.md`: Theorem S, a complete intrinsic
  S^3-embedding criterion for an orientable Seifert piece with orientable
  base and nonempty boundary. Besides genus zero and at most two cones,
  two exceptional pairs (A,beta_1),(B,beta_2) must satisfy

      B beta_1 + A beta_2 = +/-1 (mod A B).

  The proof uses Fox REEMBEDDING to pass to the existence of some S^3
  Dehn filling. It does not claim the actual missing attachments are solid
  tori or that their slopes equal target zero framing.
* `02-cover-invariants-and-exact-controls.md`: the lifted invariant formula

      alpha'=p/l,  beta'=(beta+k alpha')/N,

  derived from the actual oriented cone/fibre presentation. A degree-10
  cover with three meridian-fixed sheets passes the old capped-base test
  and has fibre degree one, but fails the new twisting test. A uniform
  degree-13N family gives further strict controls; N=1 leaves an embeddable
  degree-13 exterior as a necessary negative control.
* `04-deck-symmetry-and-joint-boundary-obstruction.md`: exact source Euler
  forces the retained-label-preserving deck group D_R to be trivial, since
  |D_R| divides chi(X). For a whole Seifert exterior with the stated actual
  surjectivity and peripheral hypotheses, this kills regular-fibre
  monodromy. Separately, an actual torus decomposition of a connected
  source boundary yields simultaneous free-product quotients and the bound

      chi(W)-1 >= b_1(Lambda)+2 sum_v g_v
                              + sum_v max(k_(v,ell)-1,0)

  for every prime ell, under pi_1(W)=1. The compact-core argument handles
  integral torsion and proves the Euler-to-contractibility implication
  without first assuming an affine/Stein 2-complex theorem.

These results are independent of the ordinary B_n support classification.
They still consume the explicitly stated actual-source counting and
boundary-piece interfaces. Novelty is unresolved; Fox, duality, and the
other classical inputs are attributed at theorem level in the packets.

## Executed verification

The two checkers use only the Python standard library:

```sh
python3 research/frontier-parallel-20260921/T123/check_t123_seifert.py
python3 research/frontier-parallel-20260921/T123/check_t123_deck.py
python3 -m py_compile research/frontier-parallel-20260921/T123/check_t123_seifert.py research/frontier-parallel-20260921/T123/check_t123_deck.py
```

Recorded output is in the corresponding `.log` files. The structured
receipt `03-verification-receipt.json` records actual commands, Python
version, SHA-256 digests, and remote Git blob checks. The controls include
729 determinant/section cases, 24 prime-field rank cases, 21 fibre degrees,
five retained-deck family cases, degree-one acceptance, and deliberate bad
input/sign tests. They check arithmetic and finite actions, not topological
source realization. The repository-wide gate and Lean were not run.
A coset-enumeration timeout would not be a nontriviality certificate; these
checkers are not claimed to decide the three tests on arbitrary records.

## Source synchronization and commits

Initial research head: `d85e402c2bf4bb8b7769b086d217ddb50799092f`.
Refreshed checkpoints included `c2436404`, `3409b347`, `f5c95cbe`, and
`f4b23676`; changed dependencies were compared before integration. The
other controllers' E6/geometry, PLAN, and proof-graph edits were preserved.
The main controller explicitly recorded this lane in AGENTS.md.

Author/checkpoint commits on remote main:

| Commit | Output |
| --- | --- |
| `d6f7f986` | Intrinsic Seifert embedding theorem |
| `e0ff3d47` | Lifted invariants and exact strict controls |
| `7f58e000` | Seifert checker |
| `35e19bf6` | Retained deck theorem and joint boundary/Euler bounds |
| `652cb012` | Seifert checker output |
| `f4d4a4a6` | Retained-deck checker |
| `92b59ba7` | Retained-deck checker output |
| `aa84d0fe` | Verification receipt and remote-byte checks |

Writes used the GitHub contents API, directly committing each checkpoint
to remote main. No local Git push or whole-repository checkout is claimed.

## Exact remaining theorem, not a promotion of the partial results

The universal goal is still:

    every admissible actual marked record of degree mu>1
        -> not (T1 and T2 and T3).

The new obstructions do not establish that implication. They leave the
case of trivial retained deck symmetry, N=1 where the global Seifert
argument applies, planar tree-like boundary data, pairwise-coprime cone
orders, and permitted two-cone twisting residues. The degree-13 exterior
shows that these exterior-level constraints alone do not force mu=1.
It is NOT a counterexample satisfying all three source tests.

The decisive next source-forcing implication must exclude that surviving
case using the actual retained/missing incidence and gluing, or supply a
different universal obstruction. Proving that every piece embeds somewhere
in S^3 does not prove that the source's actual assembly is S^3. Conversely,
assigning arbitrary longitude slopes to missing components is invalid.
No statement here transfers source Euler or T1 to an unproved quotient.

## Independent review handoff

Review Theorem S at its exact orientable-base/nonempty-boundary scope,
including all fibre and non-fibre filling cases. Then audit the target
Seifert convention, lifted beta formula, and degree-10 control. Separately
review the local-single-sheet premise behind deck divisibility, the
whole-exterior centrality/peripheral premise behind N=1, and the actual
disjoint torus decomposition behind the joint bound. Review the code against
those frozen statements, not only against its own expected values.

This is an evidence handoff, not a second authoritative strategy queue.
The main coordinator owns any eventual PLAN/graph promotion after review.
