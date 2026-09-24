# Blocker sharpness and equivalence-wall protocol

Read this file whenever a package reports **NARROWED**, repeatedly produces
smaller residuals, or the controller must decide whether to continue
sharpening versus change representation.

The purpose is to prevent fake progress by task decomposition.

## 1. What counts as real sharpening

A narrowing is mathematically substantive only if it does at least one of:

1. removes a nonempty source class or hypothesis sector;
2. retires a proof mechanism with an exact no-go/full-premise control;
3. reduces an infinite/continuous family to finitely many explicit cases;
4. replaces a qualitative existence problem by an explicit equation,
   inequality, divisor identity, permutation condition, multiplicity sequence,
   dual graph, normal form, or finite combinatorial datum;
5. identifies the exact previously unsupported map/adapter rather than a vague
   need for "global information";
6. characterizes the complete surviving failure profile; or
7. merges two or more root blockers into one stronger terminal statement.

Merely splitting a hard theorem into smaller lemmas, adding notation, or
restating the same missing source information does **not** count.

## 2. Sharpness scale

Use this scale in every NARROWED handoff:

- **L0 — broad programme:** "use topology/infinity/source geometry".
- **L1 — exact source sector:** named carrier/source class and exact surviving
  hypotheses.
- **L2 — exact missing mechanism:** one specific map, adapter, sign theorem,
  generation statement, or source-global relation is missing.
- **L3 — quantitative residual:** explicit identity/inequality/contact/order/
  cycle/divisor condition with a named consumer.
- **L4 — finite or highly rigid failure profile:** finite cases, rigid dual
  graphs/multiplicity sequences, explicit orbit types, unique/effectively
  finite normal forms, or one exact source-marked action/table.
- **L5 — terminal lemma / equivalence wall:** one explicit theorem would close
  the route, or proving the proposed intermediate is essentially the original
  surviving JC2 sector.

Half-steps may be used for scheduling, but they are heuristic. Status/evidence
does not follow from the number.

## 3. Desired direction

A healthy package tends to move

```text
broad programme
  -> exact source sector
  -> exact missing mechanism
  -> quantitative residual
  -> finite/highly rigid failure profile
  -> terminal lemma
```

Not every route visits every level. A theorem can jump several levels or close
the package directly.

An L4 blocker should not generate an endless chain of "L4.1/L4.2/L4.3" tasks
unless each step removes genuine mathematical freedom.

## 4. Equivalence-wall test

Before another narrowing step, ask:

> If this new intermediate statement were proved, is it materially easier than
> the current root problem, and does it expose information not already
> equivalent to the desired conclusion?

Mark **equivalence_wall: approaching/reached** when the missing claim has
become essentially one of:

- reconstruct the complete arbitrary Keller source/boundary;
- determine the full arbitrary source monodromy/complement action;
- classify every possible nonproper component in the surviving sector;
- prove the terminal inverse statement on the whole surviving sector; or
- a differently worded condition already known to be equivalent to that
  sector's contradiction.

A theorem can be difficult without being at the wall. The wall concerns
*equivalence of information*, not difficulty.

## 5. What to do at the wall

When the wall is reached:

1. stop producing smaller reformulations of the same statement;
2. preserve the exact terminal statement and closest controls;
3. attempt the terminal lemma directly or construct a full-premise
   countercontrol;
4. search for a **representation-changing mechanism**: change the object being
   transported, source, invariant, quotient, dual formulation, or protected
   structure;
5. mark the package eligible for frontier strategy/queue replenishment under
   `docs/agent/queue-lifecycle.md`.

A frontier refill should explicitly search for one new theorem/representation
that consumes multiple L4/L5 roots rather than creating many adjacent L2
tasks.

## 6. Historical calibration

Useful repo patterns:

- row-8c sharpened from broad source/topology attempts to actual marked primes,
  then to based full-complement actions, then to affordability inequalities and
  explicit connector-action obligations;
- the third-component route sharpened from "some extra active component" to a
  common Chau degree ray, then an exact contact/intersection formula, then the
  precise missing source-to-normalization divisor bridge / m=9 endpoint;
- G14 sharpened from degree/profile hope to exact source admission, then a
  component-level hostile control showing full-J/source data are indispensable;
- UFC sharpened from a vague sign choice to fixed valuation inequalities,
  gradient-ideal order, and finally a rigid Le--Weber boundary profile;
- older connection/genus-drop work reached a no-slack point where the proposed
  intermediate became essentially the terminal contradiction. That is the
  archetypal equivalence wall.

Use history as calibration, not as theorem evidence.
