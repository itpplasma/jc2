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

For squarefree fixed R, the relation `U | V^2-R` defines a divisor class on
`y^2=R(t)`. Picard rigidity and source symmetry exclude genus-bounded nonzero
residue classes. For linear spectral remainders `R=c*t^beta+c0`, Cantor/Mumford
reduction leaves only finite cyclic beta-torsion classes.

The complete beta=5,s=12,degR=5 squarefree branch is now CLOSED:

- Cantor e=1: closed with all zero strata audited;
- Cantor e=2: closed by the full resultant certificate in
  `primitive-zero-lambda-beta5-s12-r5-e2.md` and
  `check_beta5_s12_r5_e2_certificate.py`.

A uniform low-order bracket lemma for any finite Cantor class

    R-V^2=lambda t^e U,  1<=e<beta

proves

    v0^2=c0,
    v1=...=v_(e-1)=0,
    v_e!=0,
    U(0)!=0.

Use this before any division or saturation.

### Cheapest live case

The next exact discriminator is now

    beta=5, s=12, deg R=10,
    R=t^5(c10*t^5+c5), c10*c5!=0,
    normalized Cantor e=0.

The normalization of the singular spectral curve and reduction to e=0/e=1 are
already proved in
`primitive-zero-lambda-beta5-r10-singular-normalization.md`.
Do not reopen the closed degree-five torsion classes.

After e=0, attack e=1 and the two perfect-square overlaps

    R=c10*t^10,
    R=c*(t^5-tau)^2.

## Two simultaneous research frontiers

### Cheap discriminator

Attack the least expensive exact case that separates live mechanisms or closes
the immediate first gap. Currently: beta=5,s=12,r=10 zero-root normalized e=0.

### Terminal leverage

Continuously seek universal statements that delete whole families:

1. an all-beta torsion/scalar-bracket obstruction (the low-order bracket lemma is
   the first uniform piece);
2. a uniform normalization/generalized-Jacobian treatment of singular
   `R in C[t^beta]`;
3. a terminal scalar-R descent/lift theorem;
4. mechanisms for primitive `lambda!=0` and nonprimitive perfect-power
   endpoints;
5. the arbitrary-p,q tail-to-digit-defect producer.

A cheap case should be preferred when it tests, falsifies, or generates one of
these mechanisms. Cost ordering must never redefine the terminal mission.

## Permanent diagnostic guardrails

The corrected p=6,q=9 carry calculations remain useful controls but are not the
current first gap. Never:

- restore the beta=9 `R3` `s-1` degree drop;
- set sixth/seventh or later post-scalar polynomial parts to zero;
- infer `r0 in C` from `rho in C`;
- infer Laurent order from leading D-degree;
- discard zero strata by saturation;
- identify coefficient/source-root/Keller-sheet covers;
- apply smooth Picard rigidity directly to a singular spectral curve.

Lower-degree Keller descent is not terminal until the minimality/lift argument
is proved.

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
