# Package lifecycle and queue control

Read this file when a theorem package reaches a checkpoint, a controller must
update the queue, or the queue may need replenishment.

## 1. Worker/controller boundary

A Luna lead walks **inside one assigned package**. It may choose and coordinate
different approaches to that package, but it does not silently switch to a new
root research direction when the package finishes.

The controller walks **between packages** and owns live queue state,
reprioritization, promotion, route pivots, and authoritative edits to PLAN and
the idea ledger.

## 2. Required package disposition

Every frozen package returns exactly one disposition after its work:

1. **PROVED** — the stated checkpoint is established at its exact scope.
2. **REFUTED / NO-GO** — the exact proposed implication/consumer is retired.
   Preserve every valid conditional suffix and state the reopening condition.
3. **NARROWED** — the package remains live, but the first unsupported bridge
   has become strictly more precise with genuine information gain.
4. **BLOCKED** — no theorem/no-go/narrowing was obtained. Return the materially
   different approaches tried, targeted repair if attempted, closest controls,
   and exact missing information.

A NARROWED handoff must also report:

```text
sharpness_before: L0-L5
sharpness_after:  L0-L5
information_removed:
equivalence_wall: no | approaching | reached
next_terminal_test:
```

Use `docs/agent/blocker-sharpness.md` for the definitions. A smaller sentence
or more detailed sublemma is not automatically a higher sharpness level.

## 3. Independent review and transition

Freeze one coherent proof/refutation/narrowing packet and send it to a fresh
independent reviewer. Then the controller updates the queue:

- **PROVED:** consume the theorem in every affected package; close this package
  if the named checkpoint is discharged.
- **REFUTED / NO-GO:** retire only the exact implication; keep valid suffixes
  and record a precise reopening condition.
- **NARROWED:** rewrite the *same package* around the new residual rather than
  adding a near-duplicate.
- **BLOCKED:** allow one targeted repair. After two materially different
  failures including that repair, the package is eligible for frontier-model
  escalation.

Whenever a result changes more than one root, consume it globally before
launching replacement work.

## 4. Queue shape

Keep roughly **3--5 genuinely runnable root packages** when the mathematics
supports them. A reserve package becomes active only when its printed
prerequisites are actually satisfied.

Do not manufacture work to maintain a numeric target. A queue of two strong,
orthogonal packages is better than five duplicates.

## 5. Automatic replenishment triggers

A queue refill is due when any of these holds:

- fewer than 3 root packages are genuinely runnable;
- fewer than 2 reserve packages have satisfied prerequisites;
- at least 2 live packages have reached frontier-escalation condition;
- a full substantive batch (at least one reviewed outcome from every live
  package) leaves the mathematical root-blocker set unchanged;
- several live packages are at L4/L5 and further Luna work is only
  reformulating the same freedom (see blocker-sharpness protocol);
- the user/root controller explicitly says **"replenish the queue"**.

The explicit command overrides all thresholds and requires no clarification.
Execute `docs/agent/queue-replenishment.md`.

Routine theorem leads report a refill trigger upward; they do not conduct a
broad strategy refill on their own.

## 6. Frontier escalation versus ordinary continuation

Continue ordinary Luna work when a package is still producing genuine
information gain: source classes removed, mechanisms retired, a quantitative
identity obtained, a continuous family made finite, or a failure profile
rigidified.

Escalate/replenish when the package hits an equivalence wall, two substantive
approaches plus repair have failed, or the whole queue has stopped changing
mathematically despite continued output.
