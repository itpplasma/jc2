# Bridge-B author freeze and execution

22 September 2026. **AUTHOR-PROOF; review pending.** Only this new directory
was written. No authoritative file was edited and no commit or push was
made by this worker.

## Frozen candidate

Base commit: `30808f8615ca57143d7bc2371072a64bf546c833`.
The proof and checker are new, uncommitted files over that base.

| File | SHA-256 |
|---|---|
| `proof.md` | `41a1668098eb7b2bde38d7d0f14bcdf80aa0b0726c830da3f53f3de9a78a3aab` |
| `check_peripheral.py` | `b33e6c8a19082041644553cec824125aa9de72e62ca2b8d8a66bce4c938951ba` |

Combined new-file binary patch SHA-256:
`fc5df0b93cdbc11144aec6c653d8fb156f769702a7de87f1a9f9f28a0c5e078e`.
This is the concatenation, in the order above, of `git diff --no-index
--binary -- /dev/null PATH` for each file, run from the repository root with
the relative path prefix
`research/unblock-round-20260920/torsion/workers-20260921/SI-stein-trace/bridge-b-astra/`.
This freeze/receipt file is excluded from its own digest.

## Consumed source pins

The proof/review bytes below were unchanged between the initial revision
`afd6f2146d985ba9c6fb4920e09d6a4e1cd5cb1b` and the base above. Current
author headers can lag their scoped reviews; this packet uses the promoted
identity and direct framed adapter at their exact marked-cap scope.

| Dependency | SHA-256 |
|---|---|
| `SI-stein-trace/02-result.md` | `8eb3a383a13c2b2e1001e33c2fc229a3369bc13fc0217a8a0b336ba3a69c8ac2` |
| `SI-stein-trace/framed-pair-adapter-astra/proof.md` | `20f7b893e485cd565d7a44cfe386acfaab8ffca409c458fe59c8ebce4998285f` |
| its `review-luna-20260922/followup.md` | `5763fef515bb46e50283bc8c3febd9cdba7e9a9d73b2b02429214ae63b37bf2e` |
| `R1-TUBE/rank-zero-source-ee44446a-astra/proof.md` | `703b90756dd90dfa718a2f7ad096c441b067ca6c404c4460eea745f105bd1a27` |
| its `review-stein-trace-20260921/review.md` | `74680e4f0f5ecb8987e30e621898117dd4b8bbd9cd1ee25310f805bb76b9c887` |
| `R1-TUBE/slack-one-445e31a3-astra/03-marked-collar-repair.md` | `90bee388ce6c7a95a3ffcd58817a8684f3647855c33e4059068765d9bc1b48aa` |

The two-pair target cable identification remains an explicit input; this
packet does not independently promote the SI packet's general cabling
recognition import. The two target JSJ pieces are never replaced by a
single Seifert piece. The primary Klaff--Shalen Sections 2.1--2.2, printed
p.1105, were read for the cable-space fibration; slope signs are derived
in the proof. Novelty was not assessed.

## Real execution

Command from `/Users/ert/proj/jc2`:

```sh
python3 research/unblock-round-20260920/torsion/workers-20260921/SI-stein-trace/bridge-b-astra/check_peripheral.py
```

Exit status `0`; Python `3.14.6`; standard library only. Exact arithmetic
over `Q`, integer Laurent exponents, no numerical root approximation.

Result: 36,720 bounded rows passed: 20,448 with `B<0`, 768 with `B=0`, and
15,504 with `B>0`. Four named outputs `(c_inf,B,N_*,A_*)` were

```text
actual deepest target, e=7:   (6, 0, 1, 0)
degree-ten target, e=3:       (16, 2, 3, 2)
generic (4,6) end, e=6:       (14, 8, 3, 4)
negative-B Laurent end, e=3:  (4, -2, 3, -2)
```

The chosen `e` in these rows is an arithmetic input, not a realized source
index. Four deliberate controls were rejected: an unresolved gcd-two end,
one-sided reversal of the cap's meridian coefficient, omission of the
diagonal target-parallel term, and importing fibre degree one into a cable
block with nontrivial fibre permutation. The actual target's first
non-even Laurent coefficient was also checked over `Q`.

New-file `git diff --no-index --check` emitted no whitespace diagnostics
for either file; its exit `1` records the new-file difference. The checker
is authored with the proof and is not independent verification of its
specification. No topology/source adapter, full repository gate, Lean run
or independent review is certified by this execution.

## Review boundary and first gap

Audit the signed cap image first, then the actual boundary lattice and
centrality restricted to one cable orbit, retained longitude cycles, the
orbifold count, the complete covering-star argument, the fibre-filling
free product, and the retained-core linking equation. A source application
must supply the actual marked cap and actual target cable recognition.

`B=0` is demonstrated on an existing polynomial **target curve**, not on
a Keller source/cap configuration. It prevents a universal non-fibre
shortcut; it does not refute Bridge B or establish a surviving source.

First open implication: constrain the same-action companion-cover edge
maps enough to determine `A_*n-N_*`, or the equivalent actual retained-core
linking sum. In the fibre case use the simultaneous companion fillings of
Section 5. No resulting contradiction with the transverse bound is proved.
