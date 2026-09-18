# Critical review, 18 September 2026 (master review)

Written by the controller after reading the dashboard, the ledger, the proof
graphs, the R26 packets, the 17 September review and a compressed history of
all 3,119 commits. Every claim is either elementary and derived here or marked
as a check to perform. JC2 is OPEN. The goal is unrestricted JC2, not a
fixed-degree result.

## 0. Verdict in one paragraph

The repository is not on a good way. Since the 17 September review it has
executed exactly the two things that review marked as futile - a fixed-degree
grind and unreviewed structure production - while leaving its two best
recommendations (the non-proper set as primary object, the approximate-root
finite question) unstaffed. R26 is a fixed-degree `(75,125)` exclusion attempt,
conditional on an external reduction, that by the project's own uniformity
filter cannot contribute to JC2 and that duplicates two public projects. It was
built in one night at about 120 commits and seven dashboard retargets in seven
hours, with no independent review of anything since R22. The mathematics that
actually moved the project - the residue mechanism - is the only mechanism that
ever closed a sector, and it is not on the dashboard at all.

## 1. Evidence audit

| Fact | Source |
|---|---|
| `PROVED HERE` nodes in the canonical graph: 0 of 92 | `docs/proof-graph.yaml` |
| `AUTHOR-PROOF` nodes: 31; `OPEN`: 23; independent passes: 18 | same |
| Last independent review: R22 (17 Sep) | `research/general-pq-carry-20260911/chris-wave-independent-reviews-20260913.md` |
| Commits on 17-18 Sep after that review: about 440, all unreviewed | `git log` |
| Canonical graph frozen at `r17-consolidated`; 11 sibling graph files | `docs/proof-graph*.yaml` |
| Dashboard retargeted seven times on 18 Sep between 01:45 and 07:22 | `git log --since=2026-09-18` |
| `docs/history/prompts/continue-frontier.md` (was `prompts/`) describes the retired boundary route | file header |

The `AGENTS.md` model policy forbids unsupervised agent loops that write
proofs. The 18 September log is indistinguishable from one. Whatever produced
it, the status labels it emitted are worth less than their names say, because
no reviewer other than the author has looked at R23-R26.

## 2. Why R26 cannot be primary

1. **Uniformity.** `AGENTS.md` states the filter: a mechanism must take
   different values on two instances with the same weights. R26 works one
   weight class `(3,5)`, one degree pair `(75,125)`, one family F2. Its
   success is, by construction, one more fixed-degree exclusion, conditional
   on GGHV exhaustiveness. GGHV themselves are running the decision procedure
   the filter warns about; joining them adds one instance.
2. **Crowding.** Two public repositories already work `(72,108)` and
   `(75,125)` with exact certificates and independent audits (packet
   `research/r26-degree125-frontier/00-72-108-external-audit-and-reset.md`).
   Our marginal contribution there is zero even on its own terms.
3. **Review debt.** The K1-K7, Q12-Q18, deflation, passport and S211 chain is
   twenty-two packets of AUTHOR-PROOF produced in six hours. The ledger's own
   history says such chains fail at a rate near one in three on hostile
   review (R11 refuted its own top route; R24 target membership fell the same
   day it was built). Promoting nothing from it is the correct default.

R26 is not worthless. Packet 23 extracts a universal statement (the endpoint
ODE `d c A' + c' A = K` and the `(d,e)=(2,2)` residue obstruction) that is a
residue argument in the R17 sense and is reusable as a control lemma once its
chart hypotheses are proved for a literal RNS sector. And F2 is the smallest
admissible parameter cell for a counterexample, so the same system is the
honest place to attempt a construction. R26 is therefore demoted, not deleted:
it becomes the bounded construction and oracle lane.

## 3. What actually worked, and what that says

Two sector closures exist, both residue arguments:

- slope one: `Q dP + kappa x dy = dR` is exact, so `Res(x dy)=0` on every
  fibre branch at infinity, while the face data force `Res(x dy) = -kappa e
  alpha != 0` (R17, independent pass; same mechanism as GGV Cor. 1.6);
- packet 23: the endpoint ODE at `(d,e)=(2,2)` has a nonzero Laurent residue on
  the right side of an exact derivative.

The pattern is: one global fact (exactness of a polynomial form, with `kappa`
inside) becomes one local scalar per branch at infinity, and the scalar is
sometimes forced nonzero by weight data alone. The boundary of the method is
recorded (`R17_RESIDUE_METHOD_BOUNDARY`): off slope one the scalar is a later
coefficient the first face does not fix. So the method yields one equation per
branch, and its equations couple `kappa` into the system at a depth set by the
branch, not by the endpoint row. That is the only non-weight-homogeneous
handle the project has found, and it has been applied to fibres of `P` only.

Everything else on the ledger is weight-homogeneous algebra (edges, rows,
Hermite layers, passports), local classification (germs, budgets, node models)
or abstract topology (monodromy, support), each refuted or closed-compatible by
a control that keeps the relevant weight data and changes the instance.

## 4. What changes now

**Primary lane R27-A, trace-residue bridge.** Extend the residue mechanism from
fibres of `P` to the trace of `F`. For `f` in `C[x,y]` and generic `c`, the
residue theorem on the compactified normalized fibre `P=c` gives

    Tr(f)(c,d) = -sum_{gamma: Q->inf} Res_gamma(f dQ/(Q-d))
                 -sum_{gamma: Q->b_gamma} Res_gamma(f dQ/(Q-d)),

where the first sum is a polynomial in `d` and the second is a sum of principal
parts at the escape values `b_gamma(c)`, every coefficient a Laurent coefficient
of a branch expansion. The left side is a rational function on the target with
poles only along `A_f`, whose components Chau parametrizes with coordinate
degrees `(m r, m s)` and one point at infinity. Both sides are instance-varying;
the left side is global. This is the same exactness input as R17 with the
target geometry attached. See `docs/unorthodox-ideas.md`, entry K1, for the
falsifiers and the first decidable step.

**Secondary lane R27-B, residue method beyond slope one.** The coupled `A<B`
relation `Delta = p_1 C'' - p_1' C' = 0` with survivor family `p_1 = lambda C'`
(pre-R23 item 2) is fed into the all-row recurrence with the endpoint. This is
the direct continuation of the mechanism that works.

**Tertiary lane R27-C, approximate-root low digits.** The scalar-Faber frame
(`R19_APPROXIMATE_ROOT_FRAME`, `R20`/`R21`) with the one finite question the
pre-R23 dashboard called the only algebraic route: the first low digit on
which the literal RNS rectangle imposes a restriction.

**Bounded lane R27-D, F2 construction and oracle.** R26's F2 system, worked
as a construction attempt with exact tools, and as an oracle for any proposed
universal identity. Exclusion results stay `EXACT-COMPUTATION-SCOPED`.

**Cheap scoping R27-E, `A_f` minimal model.** Entry K2 of the idea pool: test
whether Chau's constraints on `A_f` are equivariant under target automorphisms
or give new conditions for each one. One packet, then rank or retire.

## 5. Process changes, effective immediately

1. Author proofs are the working currency. Build on AUTHOR-PROOF nodes and
   review in a later pass; the `review:` field records whether that pass has
   happened (bookkeeping only, not a gate on progress).
2. At most two dashboard retargets per day. A retarget without a REFUTED or
   PROVED node in between is a diary entry and goes to a packet instead.
3. One canonical graph. The sibling graphs go to `docs/history/`.
4. The controller (this session) owns mathematics, strategy and tactics. Worker
   runs are bounded computations with exact checkers, never route changes.
5. The stale continuation prompt is archived; the dashboard is the prompt.

## 6. Calibration, at the resolution of the next decidable step

| Step | P(success) | Horizon | Note |
|---|---|---|---|
| K1 identity proved and checked on three controls | 0.9 | 2 days | elementary residue theorem |
| K1 yields one new universal constraint not implied by R17 fibre residues | 0.35 | 1 week | the honest crux |
| K1 constraint plus Chau data excludes a sector beyond slope one | 0.15 | 2 weeks | |
| R27-B closes a second slope sector | 0.2 | 2 weeks | |
| F2 exclusion completed with checkers (fixed degree) | 0.5 | 1 week | contributes 0 to JC2 |
| F2 construction finds a Keller pair | 0.01 | - | would be terminal |
| Unrestricted JC2 from these lanes | 0.02 | 1 month | requires a mechanism with unboundedly many independent constraints or a strictly decreasing polynomial invariant; none has that shape yet |

These numbers move when the mathematics moves. The 17 September review's
section 0 remains the correct quantitative picture: any survivor has
`g = u+v >= 16`, composite, and max degree at least 125.
