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

For the full monic approximate-root state

    A=D^p+sum_(h=0)^(p-2) C_h D^h,   deg C_h<beta,

the repository has author proofs for the finite D-adic block calculus,
differential/mixed ladders, Euclidean/Hankel recursions, actual-Laurent order
bounds, and the canonical forced tail

    R_1=...=R_(p-1)=0,
    R_p=sigma*t+rho,   rho in C,

with no claim that later `R_k` vanish.

At proper-power endpoints the p-root digits compress to gcd-root digits. For
the 2:3 branch this gives explicit two-ended square-convolution defects. If all
of those defects vanished globally the nonzero scalar Jacobian would be
contradicted. The universal producer still missing is a theorem forcing defect
vanishing or strict degree loss from the canonical pre-scalar equations.

## Current direct frontier: primitive 2:3, lambda=0

For `p=2d,q=3d` the primitive endpoint splits into `lambda!=0`, `lambda=0`, and
nonprimitive `G=J^e` branches. In the `lambda=0` branch

    A=H^2+N,
    N^2=H Q+R,
    [N,Q]-2[H,R]=(8/3)J !=0.

The first intermediate band has `R in C[t^beta]`, strong degree collapse, a
square-resultant invariant, beta-step integral identities, and a spectral/Picard
reduction.

The complete beta=5,s=12,degR=5 squarefree branch is CLOSED. The beta=5,s=12,
degR=10 zero-root non-square family

    R=t^5(c10*t^5+c5), c10*c5!=0

is also CLOSED: normalized Cantor e=0 and e=1 are both excluded by exact
characteristic-zero augmented-minor gcd certificates.

### Cheapest live case

Only the perfect-square overlaps remain in beta=5,s=12,r=10:

    R=c10*t^10,
    R=c*(t^5-tau)^2.

`primitive-zero-lambda-perfect-square-split.md` rewrites either case with R=S^2
as

    Q=Q_-Q_+,
    N-S=AQ_-,
    N+S=BQ_+,
    H=AB,
    BQ_+-AQ_-=2S.

Up to sign exchange only split degrees e=deg Q_- in {0,1,2} remain. The e=0
systems are the cheapest exact discriminators. Prefer low-degree identities,
source-character arguments or descent over blind large Groebner searches.

### Scalar-R terminal leverage

The old statement “lower-degree Keller descent still needs minimality/lift” is
now sharpened.

- **SCALAR-DESCENT:** `scalar-remainder-lift-pde.md` proves that once the lower
  pair `(N,Q)` is an original-plane polynomial coordinate pair, the lift is
  impossible automatically: `H=h(N,Q)` satisfies `h h_N+2N h_Q=0`, so h is
  constant. The only missing part is original-plane polynomial descent /
  coordinate recognition.
- **SCALAR-DEGREE:** `scalar-remainder-quartic-field.md` proves every scalar-R
  branch has an exact quartic intermediate field
  `C(N,Q)=C(A,B,H)` and forces `4 | mu`. This can be attacked independently by
  the finite-normalization/boundary route.

Do not treat a coefficient-field lower Keller pair or a source-root invariant
pair as an original-plane polynomial pair.

## Two simultaneous research frontiers

### Cheap discriminator

Attack the least expensive exact case that separates live mechanisms. Currently:
`beta=5,s=12,r=10` perfect-square split e=0, then e=1,e=2. Closed normalized
e=0/e=1 Cantor classes are regression controls only.

### Terminal leverage

Continuously seek universal statements that delete whole families:

1. an all-beta torsion/scalar-bracket obstruction;
2. a uniform normalization/generalized-Jacobian treatment of singular
   `R in C[t^beta]`;
3. SCALAR-DESCENT or SCALAR-DEGREE closure;
4. mechanisms for primitive `lambda!=0` and nonprimitive perfect-power
   endpoints;
5. the arbitrary-p,q tail-to-digit-defect producer.

A cheap case should be preferred when it tests, falsifies, or generates one of
these mechanisms. Cost ordering must never redefine the terminal mission.

## Permanent diagnostic guardrails

The corrected p=6,q=9 carry calculations remain useful controls. Never:

- restore the beta=9 `R3` `s-1` degree drop;
- set sixth/seventh or later post-scalar polynomial parts to zero;
- infer `r0 in C` from `rho in C`;
- infer Laurent order from leading D-degree;
- discard zero strata by saturation;
- identify coefficient/source-root/Keller-sheet covers;
- infer global square-convolution from endpoint square-convolution;
- apply smooth Picard rigidity directly to a singular spectral curve;
- promote coefficient-field descent to plane polynomial descent.

The finite-normalization/boundary route remains an independent second line. The
original-coefficient radical certificate remains a terminal consumer without a
proved general producer.

## Integration and executable-game rules

One controller owns authoritative edits and promotion. Workers/cluster jobs
return evidence only. Persist only durable mathematical deltas: theorem,
counterexample, reusable lemma, route-changing obstruction, verified premise or
exact restart-relevant decision.

`research/game/` is an executable projection, not a second proof graph and not
mathematical certification. Start every cycle with

    python3 research/game/run.py status
    python3 research/game/run.py fast
    python3 research/game/run.py priorities

Candidate mechanisms make falsifiable predictions before computation. Replay
against frozen controls. If two mechanisms survive, prefer the cheapest exact
case on which they disagree while keeping the terminal-leverage lane live.
Passing finite replay never promotes a theorem.

**Mandatory diversification:** after two serious cycles on the same mechanism
ending in `NO_DELTA`, `RETURNS_TO_HARD_CORE`, or the same uncontrolled premise,
stop extending it; generate at least three genuinely different mechanisms and
choose by an exact discriminator.

**Persistent mission loop:** every theorem, obstruction, experiment, commit or
push is a checkpoint. After each genuine mathematical delta: integrate, check,
commit/push, recompute the first unresolved dependency from the terminal JC2
mission, and continue. Stop only at a fully integrated proof of original JC2, a
verified genuine Keller counterexample, or a precisely identified unavailable
external input leaving no executable route.
