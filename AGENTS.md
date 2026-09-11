# JC2 project map and research rules

The immutable target is original unrestricted JC2 over C, with all four
polynomial inverse identities, or an exact genuine plane Keller counterexample.
The target remains OPEN. `PLAN.md` is the sole live dashboard.

Every new paper argument is an AUTHOR PROOF until an explicitly independent
review says otherwise. A finite calculation, formal/localized inverse,
conditional criterion or normalized-tail certificate is not terminal progress.

## Authority and working rules

1. Read `PLAN.md`, `docs/target.md`, and the relevant node in
   `docs/proof-graph.yaml` before extending a route. Record the first unsupported
   implication when a route fails.
2. Refresh remote `main` before every write; preserve concurrent work; use only
   ordinary fast-forward writes; never force-push.
3. Keep PROVED HERE, QUOTED/CHECKED, CONDITIONAL, REFUTED, AUTHOR PROOF and OPEN
   separate. Symbolic replay is not independent mathematical review.
4. Do not claim historical novelty beyond the scoped comparison in
   `research/general-pq-carry-20260911/LITERATURE.md` and `PROVENANCE.md`.
5. Retain every Magnus constant and zero-coefficient stratum unless a proved
   equation removes it. Keep source-root, coefficient and Keller-sheet covers
   distinct.
6. Original polynomial descent must be explicit. Finite normalization over a
   fraction field is not pole regularity over an integral base.
7. External papers/repositories may be read and cited, but unlicensed prose,
   code, tests or figures must not be copied. Follow
   `docs/external-source-and-copyright-policy.md`.
8. Do not start formalization/Palomar work before a paper-level unrestricted
   producer exists and has been independently reviewed.

## Current universal p,q toolkit

Reader map: `research/general-pq-carry-20260911/README.md`.

For the full monic approximate-root state

    A=D^p+sum_(h=0)^(p-2) C_h D^h,   deg C_h<beta,

the repository has author proofs for the finite D-adic block calculus,
differential chain, mixed ladder, Euclidean/Hankel recursions, actual-Laurent
order lower bounds, and the canonical forced tail

    R_1=...=R_(p-1)=0,
    R_p=sigma*t+rho,   rho in C,

with no claim that later `R_k` vanish.

At proper-power endpoints the p-root digits compress to gcd-root digits. For
the 2:3 branch this gives explicit two-ended square-convolution defects. If all
of those defects vanished globally then the nonzero scalar Jacobian would be
contradicted. The universal producer still missing is a theorem forcing defect
vanishing or strict degree loss from the canonical pre-scalar equations.

## Current direct frontier: primitive 2:3, lambda=0

For `p=2d,q=3d` the primitive endpoint splits into `lambda!=0`, `lambda=0`, and
nonprimitive `G=J^e` branches. In the `lambda=0` branch

    A=H^2+N,
    N^2=H Q+R,
    [N,Q]-2[H,R]=(8/3)J !=0.

The first intermediate band has `R in C[t^beta]`, strong degree collapse, a
square-resultant invariant, and beta-step integral identities.

The current winning abstraction is spectral/Picard rigidity. For squarefree
fixed `R`, the relation `U | V^2-R` defines a divisor class on `y^2=R(t)`.
Picard rigidity and source symmetry exclude genus-bounded nonzero residue
classes. For linear spectral remainders `R=c*t^beta+c0`, Cantor/Mumford
reduction leaves only a finite cyclic beta-torsion set.

The cheapest live case is

    beta=5, s=12, deg R=5, Cantor e=1.

Write `V=v2*t^2+v1*t+v0`. The scalar bracket forces `v1!=0`, and the complete
`v2=0` stratum is now excluded without saturation. Any surviving e=1 branch
therefore has

    v1*v2 != 0

and the next exact coordinates are

    X=v2/v1^2,   Y=u/v1^2,   Z=v1^5.

Do not reopen `v1=0` or `v2=0`; they are frozen controls.

## Two simultaneous research frontiers

The game and human workflow must distinguish:

### Cheap discriminator

Attack the least expensive exact case that separates live mechanisms or closes
the immediate first gap. Currently this is the surviving weighted-normalized
beta=5 e=1 stratum above.

### Terminal leverage

Continuously seek the universal statements that delete whole families:

1. an all-beta torsion/scalar-bracket obstruction;
2. a uniform normalization/generalized-Jacobian treatment of singular
   `R in C[t^beta]`;
3. a terminal scalar-R descent/lift theorem;
4. mechanisms for primitive `lambda!=0` and nonprimitive perfect-power
   endpoints;
5. the arbitrary-p,q tail-to-digit-defect producer.

A cheap case should be preferred when it tests, falsifies, or generates one of
these mechanisms. Cost ordering must never redefine the terminal mission.

## Retained diagnostic/independent routes

The corrected p=6,q=9 carry calculations remain useful controls and sources of
universal identities, but they are not the current first gap. Permanent
corrections include:

- never restore the beta=9 `R3` `s-1` degree-drop claim;
- never set sixth/seventh or later post-scalar polynomial parts to zero;
- `rho in C` does not by itself imply the coefficient-field scalar carry `r0`
  is constant.

The finite-normalization/boundary route remains an independent second line. Its
open issue is simultaneous control of the actual retained boundary; coefficient
cover cyclicity is not Keller-sheet monodromy.

The original-coefficient radical certificate remains a valid terminal consumer
without a proved general producer. Closed CX/property-mining,
resultant-squeeze and vacuous Hilbert lanes should not be reopened without a new
theorem or exact falsifier.

## Integration rule

One controller owns claim promotion and the dashboard. Workers and cluster jobs
return evidence only. Preserve marked data, endpoints, boundary components and
residue degrees. If a proposed next lemma merely restates global properness or
normalization regularity, record that and stop instead of calling it technical.

Persist only durable mathematical deltas: theorem, counterexample, reusable
lemma, route-changing obstruction, verified external premise, or exact
restart-relevant decision. Keep routine probes and ordinary failed attempts out
of the authoritative state.

## Executable math-frontier game

`research/game/` is an executable backend for the existing research workflow.
It is not a second proof graph, a replacement for `PLAN.md`, or mathematical
certification.

Its composition intentionally matches
`krystophny/prompts:skills/math-frontier/SKILL.md` and the associated research
program rules:

- project-local state owns the mission;
- DISCOVER / FALSIFY / REPAIR / REVIEW / INTEGRATE are the research modes;
- one controller owns authoritative edits and promotion;
- parallel workers attack genuinely different mechanisms;
- review and computation are evidence classes, not automatic promotion;
- after a durable integration, recompute the first gap from the terminal claim.

The narrower "Scheme" game layer supplies structured mechanism predictions,
frozen controls, replay/falsification, and cheap discriminating cases. It does
not choose truth or promote claims.

Start every executable cycle with:

    python3 research/game/run.py status
    python3 research/game/run.py fast
    python3 research/game/run.py priorities

Candidate mechanisms should make falsifiable predictions before new
computation. Replay them against every applicable frozen control. If two
mechanisms survive, prefer the cheapest exact case on which they disagree over
a generic parameter sweep. Simultaneously keep the terminal-leverage lane live.
A passing finite replay never upgrades evidence to a universal theorem.

Retracted claims are permanent negative controls. In particular never restore:

- the beta=9 `R3` `s-1` degree-drop claim;
- zero post-scalar polynomial parts;
- the immediate top-endpoint linear transversality detector corrected in
  `primitive-endpoint-tail-transversality.md`;
- any saturation that silently discards coefficient-zero strata.

Current routes are priorities, not a whitelist. New mechanisms from any
mathematical area are encouraged if they attack a load-bearing gap, preserve the
unrestricted terminal quantifiers and original descent data, avoid recorded
forbidden inferences, and survive applicable controls.

**Mandatory diversification:** after two serious cycles on the same mechanism
ending in `NO_DELTA`, `RETURNS_TO_HARD_CORE`, or the same uncontrolled premise,
stop extending it. Generate at least three genuinely different mechanisms or
abstractions, state discriminating consequences, and use the cheapest exact
test or theorem check to choose among them. Reopen the incumbent only when a
new prerequisite directly addresses its recorded obstruction.

**Persistent mission loop:** a theorem, scoped obstruction, counterexample to
one route, successful experiment, commit, or push is a checkpoint, not a stop.
After every genuine mathematical delta: integrate it, run applicable checks,
commit/push, recompute the first unresolved dependency from the terminal JC2
mission, and continue. Stop only at a fully integrated proof of original JC2,
a verified genuine Keller counterexample, or a precisely identified external
input that is unavailable and leaves no executable mathematical route.
