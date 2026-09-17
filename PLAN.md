# JC2 — R26 audited degree-125 frontier

18 September 2026. **OPEN.** Work directly on `main`. No polynomial inverse and no genuine plane Keller counterexample has been obtained.

This dashboard supersedes the R25 `g=36` source-passport plan. The reason is a newly audited external development: both Laurent/Newton systems left by GGHV for degree pair `(72,108)` now have exact characteristic-zero exclusion certificates, and an independent public audit has replayed the certificates and checked the main loss mechanisms. This is strong external evidence, but it is **not** `PROVED HERE`; the reduction still depends on correctness/exhaustiveness of GGHV Proposition 4.3.

## Terminal contract

For arbitrary `P,Q in C[x,y]` with `J(P,Q)=kappa in C*`, either produce polynomial `A,B` with

```text
A(P,Q)=x, B(P,Q)=y, P(A,B)=U, Q(A,B)=V,
```

or produce an explicit characteristic-zero polynomial Keller counterexample with an independently checkable noninvertibility certificate.

Everything else is progress on an OPEN problem.

## Evidence boundary

Keep these classes separate:

- `PROVED HERE`: repository proof + frozen checker/oracle + independent review;
- `QUOTED-CHECKED`: imported primary-source theorem statement;
- `EXTERNAL-EXACT-INDEPENDENTLY-AUDITED`: exact outside artifact with a separate outside replay/audit;
- `AUTHOR-PROOF`: new repository mathematics awaiting hostile review;
- `CONDITIONAL`: implication whose named hypothesis has not been promoted;
- `OPEN`: unresolved producer.

No fixed-degree certificate is an unrestricted proof of JC2. No normalized carrier witness may replace an actual source-support theorem.

## Canonical chain now

```text
minimal counterexample
 -> literal RNS / complete-chain constraints
 -> published sub-125 census
 -> (72,108) final sub-125 row
 -> two GGHV Proposition 4.3 Laurent/Newton systems
 -> 2026 exact external exclusions                    [EXTERNAL, AUDITED]
 -> conditional max degree >=125
 -> first degree-125 F2 row (75,125), ratio (3,5)
 -> ACTUAL STANDARD PAIR -> LITERAL SOURCE/CARRIER ATTACHMENT   [PRIMARY OPEN]
 -> exact source-band / K5-K7 obstruction or exact refusal theorem
 -> degree-one descent OR constructive exact survivor
```

Primary graph: `docs/proof-graph-r26.yaml`.
Primary note: `research/r26-degree125-frontier/00-72-108-external-audit-and-reset.md`.
Arithmetic regression: `research/r26-degree125-frontier/check_frontier_reset.py`.

## What changed: `(72,108)` is no longer the best live target

The old import `GGHV22-125` recorded only:

```text
max(deg P,deg Q) <125
 => all pairs excluded except (72,108) and reversal.
```

The primary GGHV paper is more specific. Its two degree-108 rows are the `(8,28)` and `(9,27)` standard-pair cases; it discards `(9,27)` and Proposition 4.3 reduces the remaining `(8,28)` case to exactly two Laurent/Newton configurations.

A 2026 exact-certificate artifact excludes both transcribed systems. A separate public adjudication reports a different-platform full replay, independent reconstruction of the first block, independent direct replay of the hard and unit certificates, a transcription check against GGHV, and explicit checks of normalization/case/division/layer loss modes.

Repository status of this implication:

```text
GGHV Prop. 4.3 exhaustiveness                 QUOTED-CHECKED / external dependency
both transcribed systems impossible          EXTERNAL-EXACT-INDEPENDENTLY-AUDITED
therefore degree (72,108) impossible          CONDITIONAL on the GGHV reduction
```

Do not call this `PROVED HERE`. But do not spend the primary frontier budget rebuilding `g=36` source trees while this much stronger exact exclusion exists.

## Consequence inside the standing R25 `(r,s)=(2,3)` sector

There

```text
deg P=2g, deg Q=3g, g=u+v.
```

So `g=36` is precisely `(72,108)`. Under the audited external chain, all five old R25 packets

```text
(8,28), (10,26), (12,24), (14,22), (16,20)
```

are retired as the first live target. R25 notes 23-24 remain source-degree controls.

The next `(2,3)` gcd is `g=42`, with exact packets

| `(u,v)` | `e=2v-u-1` | `mu` range |
|---|---:|---:|
| `(10,32)` | 53 | `106..116` |
| `(12,30)` | 47 | `94..116` |
| `(14,28)` | 41 | `82..116` |
| `(16,26)` | 35 | `70..116` |
| `(18,24)` | 29 | `58..116` |
| `(20,22)` | 23 | `46..116` |

For `(10,32,53)`, `mu=114,115,116` forces exactly one other multiplier-one cubic and `A_inf=117`. At `mu=116` the unique generic-infinity packet is

```text
(e_inf,f_inf,a_inf,k_inf)=(116,1,117,118).
```

This is the **sector-specific fallback**, not the globally first fixed-degree frontier.

## Global first fixed-degree frontier: `(75,125)` Family F2

Conditional on the published complete-chain classification and the audited `(72,108)` closure, the first maximum-degree-125 row is

```text
(deg P,deg Q)=(75,125),
gcd=25,
(r,s)=(3,5),
Family F2, j=1,
A0=(5,20),
```

up to pair/order conventions.

Current public work does **not** exclude this case. Its most important boundary is exactly the type of theorem this repository has been developing: an actual standardized F2 pair has not been connected by a proved coefficient/support map to the normalized carrier model used by the strongest local root-jet obstructions.

A separate source-band calculation reports that the literal `(75,125)` bracket already reproduces the common-power staircase through the first resonance and that later polynomial-source bands remove some K5 strata. The surviving problem is not a raw 198-variable solve; it is a typed source/support attachment plus a finite Hermite/cokernel continuation.

## Primary producer: actual F2 source attachment

### Exact next action

Build one frozen source packet for the degree-`(75,125)` F2 row directly from the primary complete-chain source. It must contain:

1. every coordinate change from the actual Keller pair to the F2 standard pair;
2. exact Newton supports and coefficient guards at `A0=(5,20)`;
3. the literal toric/source variable and the first five bracket rows;
4. the first resonance kernel/quotient, without selecting a noncanonical shear coordinate;
5. an explicit dictionary to RNS/common-prefix notation only where proved.

Then compare that packet with R23/R24:

```text
pre-parameter nonsplitting
 + global common-prefix divisibility
 + original-ring polynomial/native support
```

and with the exact F2 source-band K5/K7 conditions.

### Success criterion

A useful result is one of:

- a proved coefficient/support attachment, allowing an existing exact F2 obstruction to consume an **actual** standardized Keller survivor;
- a typed refusal theorem locating the first missing source coefficient/support condition and turning it into a new global constraint;
- a consistent full source reconstruction, which becomes an exact constructive counterexample lane.

A carrier-only contradiction is not success.

## Banked repository assets to reuse

R23/R24 already provide the methodological core needed for this adapter:

- distinguish local Newton common prefixes from legal polynomial source moves;
- globalize rootwise divisibility using literal native support;
- retain resonant kernels instead of normalizing them away;
- keep original-ring polynomiality separate from Laurent/formal solvability;
- use exact finite row identities only at the scope their leading-form bound justifies.

R17 supplies the native compiler, mixed-row equations, sparse controls, and exact left-kernel certificates. Reuse those only after the F2 source packet determines the relevant support.

R25 source-degree, collision, conductor, monodromy and infinity packets remain useful controls, especially for the `(2,3)` fallback; they are not automatically transferable to `(3,5)`.

## Branch audit

Current remote refs have no new mathematical work to merge:

- all four R22 worker tips are strict ancestors of `main`;
- `worker/r16-c0-terminal-referee-20260916` has one old checkpoint commit diverged from a pre-R24 base and is more than one hundred commits behind current `main`; its mathematical evidence was already consumed, while its dashboard files are stale.

Do not manufacture a merge commit for those refs.

## Controlled or dead routes not to repeat

- `g=36` decorated source trees as primary work, unless specifically auditing the external `(72,108)` exclusion;
- the old `g=9` and `mu=6` live-survivor stories;
- pair-only `(a,k)` source trees;
- target-only node/Bezout/conductor counting;
- local finite-flat rank surplus;
- finite isolated-node unit jets;
- pure permutation closure;
- selected-component Kummer-root extraction;
- unsupported generation of an infinite-cyclic kernel by a few deck conjugates;
- Heitmann 2.25 as a proved theorem;
- raw high-memory Gröbner or full `St(75,125)` before the F2 reduction/source adapter;
- importing any normalized F2 carrier statement as if its actual-pair attachment were already proved.

## Ranked tactics

1. **Primary:** reconstruct and type-check the F2 `j=1` actual-source packet and first-resonance crosswalk.
2. **Then:** consume the exact K5/K7 source-band obstruction only on attached strata; recompile the finite surviving Hermite conditions.
3. **Parallel hostile review:** audit the GGHV Proposition 4.3 exhaustiveness / external `(72,108)` certificate chain sufficiently to decide whether the conditional degree-125 reset can be promoted inside this repository.
4. **Fallback:** continue the `(2,3)`, `g=42`, `(10,32,53)` packet from its exact `mu=116` infinity passport if the F2 attachment stalls.
5. **Constructive symmetry:** every surviving exact packet is reconstructed rather than dismissed; exact success is tested both for Keller identity and noninvertibility.

## Stop condition

Stop only for:

```text
PROOF:
A(P,Q)=x, B(P,Q)=y, P(A,B)=U, Q(A,B)=V
with A,B polynomial and every implication justified;

COUNTEREXAMPLE:
explicit P,Q over characteristic zero,
J(P,Q)=constant nonzero exactly,
and rigorous independently checkable noninvertibility.
```
