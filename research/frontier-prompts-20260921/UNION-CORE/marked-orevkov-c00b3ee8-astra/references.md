# Frozen sources, applicability, and novelty

Date: 21 September 2026. Initial read `c00b3ee87ca731c3283ab6dac544fc3e75a7a97d`;
subsequent dependency comparisons through `87a96fd95c2a6d3109ae80341e45f2f2d1cc4f1b`.
No intervening comparison changed the four logical proof/review files below.

## Exact logical repository inputs

Paths below start at `research/frontier-global-20260920/C/`.

| File | Git blob | Exact use |
|---|---|---|
| `126-luna-review-t123-branch-separation.md` | `ee7313cd1d7a4da094d91d0278128519ec0edad7` | Whole-local-orbit correspondence and distinguished ANALYTIC branch; other branch normal closures are trivial on that orbit. All full-boundary, normality and no-isolated-omission hypotheses retained. |
| `202-luna-review-actual-keller-source.md` | `e6c763738a67c59bb47d75887cf32fa24b9e2dea` | Actual source supplies the finite normalization, open immersion, connected covering, full SNC source boundary, and no isolated omissions. No converse reconstruction. |
| `287-intersecting-union-source-core-budget.md` | `0cdd83ccdd375743d361b5ec4d14ff4182b9513d` | Sections 2--4 only: actual complete-A1-normalized-divisor Euler ledger; generic e_i and nonnegative defects. |
| `288-luna-review-intersecting-union-source-core-budget.md` | `db6f86eafde5aef79f1e3ad05f3a415339578f3e` | Independently reviewed scope of the preceding ledger, same-frame finite-set consumer, and monic common-fibre argument. |

The definitions of s_i and active B do not assume the author's maximal-etale
source theorem. Their only inputs are retained inverse charts and deletion of
meridians ALREADY known to have identity image. No new use of unreviewed
ramification-core, radial-corridor, contact-transport or R1 hypotheses occurs.

The actual-source normalization assumptions and all four inverse identities are
those of `docs/target.md`. AGENTS/workflow ownership is preserved. PLAN and the
proof graph still leave H_C universal coverage open. The CYCLE-LEAKAGE and Fable
RED-overlap-credit directories are not touched or implicitly claimed.

## Primary external source and the precise import

Walter D. Neumann and Paul Norbury, *The Orevkov invariant of an affine plane
curve*, arXiv:math/0110286v1, dated 26 October 2001.
Primary manuscript: https://arxiv.org/html/math/0110286
Read depth: Definitions 1 and 2; Theorem 1; its complete Section 3 proof; the
polynomial-parametrization discussion immediately after Theorem 1. Other
sections were inspected for orientation but are NOT logical inputs.

Imported claim: under a local-component-preserving deformation, with proper
isotopy on the exterior, the quotient of the complement group by the normal
closure of every finite local commutator subgroup is invariant. The local
quotient used in its proof is free abelian on the analytic components in the
singular ball after the LCP deformation.

Application supplied by this packet: the explicit polynomial family (7), all-
parameter finite birationality, proper tail isotopy, local-component preservation,
and the marked boundary pushout. The latter preserves positive COMPONENT
meridian conjugacy classes; the original source representation factors through
this quotient only after the separate local source lemma is proved.

Does NOT give: a whole-complement-group isomorphism, arbitrary source-cover
transport, global abelianness, marked endpoint disk isotopy from equal labels,
connectedness of an arbitrary coefficient/moduli stratum, a condition forced by
all Keller sources, or a universal JC2 conclusion.

## Novelty and registry proposal

Orevkov quotient, its LCP invariance, positive meridians, van Kampen, polynomial
parts, formal inverse expansions, support union bounds and polynomial inverse
descent are classical ingredients. No new invariant or new general invariance
theorem is claimed. This packet supplies an explicit coefficient-uniform path,
a source-image factorization, their marked h-meridian composition and exact
failure controls. Novelty of that composition is UNRESOLVED.

Current repository code search returned no Orevkov matches, but the index is not
an absence or novelty certificate. The earlier author's contact-transport packet
already discussed the same Neumann--Norbury paper at a different scope. It must
not be counted as a first discovery of that literature here.

The coordinator should reconcile the following exact literature entry with any
existing NN01 record rather than duplicate it:

    ID proposal: NN01-LCP-OREVKOV
    class: PRIMARY_THEOREM_RECHECKED / APPLICABILITY_AUTHOR_PENDING
    statement: Definition-2 LCP plus proper exterior isotopy preserves O(C).
    read_scope: Definition 1, Definition 2, Theorem 1, Section 3.
    source: arXiv:math/0110286v1.
    application: marked-orevkov-c00b3ee8-astra/proof.md, sections 4--6.
    exclusions: no whole-group, arbitrary moduli, or universal source claim.

This is a lane integration proposal, not an edit of the coordinator's normative
literature, novelty, PLAN or proof-graph registries.

## Incoming real-endpoint dependency for the separate appendix ONLY

Read at `663c97d4ea4dd23cf8ffb4f0befede356b5a90ad`:
`research/frontier-prompts-20260921/UNION-CORE/ordered-multicore-c00b3ee8-astra/proof.md`,
Git blob `86d7694651d961b9034c60a689ea7a2d0659a20d`.

Its author-level geometric Theorem A is consumed only at k=1, r>=2 and strictly
positive real centres in `complex-ordered-transfer.md`. Its sections 3--5 were
read for the actual relative-inner-disk rule, prefix connectors, ordinary
subgroup induction and full-fibre surjection. No independent review of that
packet is claimed. It is not a dependency of the primary `proof.md` theorem.
The appendix offers a complementary quotient continuation, not a duplicate of
that author's queued complex source-capacity work.
