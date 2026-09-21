# Framed-pair repair: frozen author handoff

22 September 2026. Owner: Astra author worker assigned by the coordinator.
Only this directory was written. No commits, pushes, or authoritative edits.

```text
MODE: REPAIR
BASE: b5fa1b0a858a4ee63ffeeafbbfd7fbed67a96b32
CLAIM: proof.md, Claim F
STATUS: AUTHOR-PROOF, awaiting independent review
CONSUMER: C_20260922_SI_CHART_TRACE_IDENTITY
```

## Candidate freeze

```text
proof.md SHA-256:
eaa0cdc36daca28bc60d5849ace6a368e432c19ae87fe3aba66395050a3f5ca3

SHA-256 of the complete added-proof patch, generated from repository root by
git diff --no-index --binary -- /dev/null \
  research/unblock-round-20260920/torsion/workers-20260921/SI-stein-trace/framed-pair-adapter-astra/proof.md

a96b8fa58605155f58d1379ec9e2449eafb38cae0192ef62ecb9246c15fda4c5
```

The patch digest covers `proof.md` only. This handoff file records that
digest and is not part of its own hash. All mathematical content is in the
frozen proof. The source base contains every named input below, unchanged
in the worktree at the author check.

## Source pins

Paths below are relative to `research/`.

| Input | SHA-256 |
|---|---|
| `frontier-prompts-20260921/R1-TUBE/rank-zero-source-ee44446a-astra/proof.md` | `703b90756dd90dfa718a2f7ad096c441b067ca6c404c4460eea745f105bd1a27` |
| `frontier-prompts-20260921/R1-TUBE/rank-zero-source-ee44446a-astra/review-stein-trace-20260921/review.md` | `74680e4f0f5ecb8987e30e621898117dd4b8bbd9cd1ee25310f805bb76b9c887` |
| `frontier-prompts-20260921/R1-TUBE/slack-one-445e31a3-astra/03-marked-collar-repair.md` | `90bee388ce6c7a95a3ffcd58817a8684f3647855c33e4059068765d9bc1b48aa` |
| `unblock-round-20260920/torsion/workers-20260921/SI-stein-trace/02-result.md` | `8eb3a383a13c2b2e1001e33c2fc229a3369bc13fc0217a8a0b336ba3a69c8ac2` |
| `unblock-round-20260920/torsion/workers-20260921/SI-stein-trace/review-luna-20260922/literature-adapter-review.md` | `709a5a2eb8a8247d86f280ba060112b86e171e9c39ecf77e90b47a9b0d43cf4a` |
| `unblock-round-20260920/torsion/workers-20260921/R1-embedding-E-in-Y/02-result.md` | `20d9249730f411112a5afefe917acf1edb8ee282520618ef781d75acbdf5250f` |
| `unblock-round-20260920/torsion/workers-20260921/R1-embedding-E-in-Y/review-fable-chart-normal-form-20260921.md` | `c183897f10964d0481623c5cf1ed694ddf8aaf9772ffbb0f108d3b7ddcb40afd` |

Also read: the current AGENTS/PLAN/workflow, C/201--202, all five files in
the SI `review-luna-20260922` directory, the marked-cap review, and the
actual original cap file at
`frontier-prompts-20260921/R1-TUBE/source-equality-04b870fa-astra/one-smooth-prime-cap.md`.
Some graph/history pointers insert `boundary-retained-f08caaf8` before
that filename; that longer path is absent. The existing literal file and
the reviewed 03 repair, not the broken pointer, were used.

## What changed and what still requires proof

The former unsupported arrow was an unlabelled link-at-infinity citation
being used to transport an ordered normal pair and its framing. The proposed
replacement uses a common compactification of the SAME source, the two
exact logarithmic exhaustions of its FULL boundary, and one explicit
compactly supported level-set flow. Over the whole marked finite disk it
fixes `c` and `arg u`; every other infinity place of both algebraic curves
is included and transported. The two ends entering the cap are then a
specified ordered sublink.

The independently checkable failure control is the actual affine extension
`Y={ad=b(b-1)}`: the complete curves `x^2y+x=1,2` have a four-component
link at infinity. An argument identifying their entire link with just two
normal fibres loses two actual ends. The proposed construction retains them.

Fresh review should focus on the permitted marked plumbing representative,
the positive-coefficient pullbacks on the common resolution, the uniform
compact annulus and entire-zero-set flow, and preservation of the thickened
normal strip. No topology verifier is claimed. Source hashes and an added-file
whitespace check were run; no full gate, Lean, independent review, execution
receipt for a mathematical checker, or status promotion is claimed.

The supplied compactification/cap is an explicit hypothesis of this repair.
It is present in Theorem S at its reviewed scope. This handoff does not
derive it for an arbitrary special-infinity, singular, higher-residue or
several-prime source. Bridge B's end-side integer `n+e` and universal source
coverage remain open even if Claim F passes.
