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

For the monic approximate-root state

    A=D^p+sum_(h=0)^(p-2) C_h D^h,   deg C_h<beta,

the repository has finite D-adic block calculus, differential/mixed ladders,
Euclidean/Hankel recursions, actual-Laurent bounds and the canonical tail

    R_1=...=R_(p-1)=0,
    R_p=sigma*t+rho,   rho in C,

with no claim that later `R_k` vanish.

At proper-power endpoints the p-root digits compress to gcd-root digits. For
the 2:3 branch this gives explicit two-ended square-convolution defects. Global
vanishing of all defects would force A=G^2 and contradict the nonzero scalar
Jacobian. The universal producer still missing is a theorem forcing defect
vanishing or strict degree loss from the canonical pre-scalar equations.

## Current direct frontier: primitive 2:3, lambda=0

For `p=2d,q=3d` the primitive endpoint splits into `lambda!=0`, `lambda=0`, and
nonprimitive `G=J^e` branches. In the lambda=0 branch

    A=H^2+N,
    N^2=H Q+R,
    [N,Q]-2[H,R]=(8/3)J !=0.

The first intermediate band has `R in C[t^beta]`, degree collapse,
square-resultant parity, beta-step integrals and spectral/Picard compression.

Closed at the two cheapest genuine tuples:

- `(4,5,8,12)`: beta=5,s=12,degR=5 squarefree branch; beta=5,s=12,degR=10
  squarefree/zero-root nonsquare/perfect-square branch, hence the entire r10
  branch;
- `(5,7,6,9)`: beta=7,s=13,degR=7 squarefree branch (Cantor e=2 and e=3 are
  both closed); beta=7 degree-14 squarefree and perfect-square subbranches.

### Perfect-square structural theorem

For every primitive 2:3 lambda=0 branch with d>=3 and
`R=gamma^2(t^beta-tau)^2`, the signed-strip first normal order obeys

    d*Delta < ord_x(Nhat) <= ((4*d-2)/3)*Delta,
    Delta=beta-alpha.

The interval is empty at `(4,5,8,12)` and `(5,7,6,9)`. At the other six
recorded tuples it leaves only finite endpoint-order sets. Do not generalize the
empty-window conclusion beyond the tuple where the integer interval is empty.

### Finite-torsion determinant mechanism

For beta=7,s=13,r=7 the finite spectral classes e=2 and e=3 are both empty.
The reusable pattern is:

1. use the universal low-order bracket to prove safe nonvanishing;
2. solve the monic high square-root rows;
3. use the forbidden t^12 row plus four homogeneous beta-step rows;
4. pass to source-invariant coordinates so the rows become linear in a short
   list of auxiliary monomials such as `(Y,Y*p14,Y^4)`;
5. take augmented determinants without dividing a rank minor;
6. two parameter-free invariant polynomials have gcd one, forcing the
   invariants constant and contradicting a nontrivial source character.

This mechanism should be tested for uniform all-beta finite-torsion closure,
not merely repeated as casework.

### Cheapest live case

The next exact discriminator is

    beta=7,d=3,g=21,s=13,deg R=14,
    R=t^7(c14*t^7+c7), c14*c7!=0,

at `(alpha,beta,p,q)=(5,7,6,9)`. Its squarefree part is closed by the smooth
spectral obstruction and its perfect-square part by the valuation window, so
this is the remaining zero-root nonsquare singular branch. Normalize the
spectral curve first; do not apply smooth Picard rigidity to the singular model.

### Scalar-R terminal leverage

- **SCALAR-DESCENT:** once `(N,Q)` is an original-plane polynomial coordinate
  pair, `scalar-remainder-lift-pde.md` forces `H=h(N,Q)` constant via
  `h h_N+2N h_Q=0`. Only original-plane polynomial descent/coordinate
  recognition remains.
- **SCALAR-DEGREE:** every scalar-R branch has exact quartic intermediate field
  `C(N,Q)=C(A,B,H)` and forces `4 | mu`. Attack this independently with the
  normalization/boundary route.

Do not treat a coefficient-field lower Keller pair or a source-root invariant
pair as an original-plane polynomial pair.

## Two simultaneous research frontiers

### Cheap discriminator

1. beta=7,s=13,r=14 zero-root nonsquare singular branch;
2. beta=5,s=13,r=15 singular branches;
3. beta=5,s=13,r=5 torsion classes;
4. beta=5,s=13,r=10.

Closed beta5,s12 and beta7,s13,r7 cases are regression controls only.

### Terminal leverage

Continuously seek universal statements that delete whole families:

1. all-beta finite-torsion augmented-determinant obstruction;
2. uniform normalization/generalized-Jacobian treatment of singular
   `R in C[t^beta]`;
3. SCALAR-DESCENT or SCALAR-DEGREE closure;
4. primitive `lambda!=0` and nonprimitive perfect-power endpoint closure;
5. arbitrary-p,q tail-to-digit-defect divisibility/degree loss;
6. marked-factor/opposite-end closure of the finite perfect-square order sets at
   the other six tuples.

A cheap case should be preferred when it tests, falsifies, or generates one of
these mechanisms. Cost ordering must never redefine the terminal mission.

## Permanent diagnostic guardrails

Never:

- restore the beta=9 `R3` `s-1` degree drop;
- set sixth/seventh or later post-scalar polynomial parts to zero;
- infer `r0 in C` from `rho in C`;
- infer Laurent order from leading D-degree;
- discard zero strata by saturation;
- identify coefficient/source-root/Keller-sheet covers;
- infer global square-convolution from endpoint square-convolution;
- apply smooth Picard rigidity directly to a singular spectral curve;
- promote coefficient-field descent to plane polynomial descent;
- treat a tuple-specific empty perfect-square order window as universal.

The finite-normalization/boundary route remains an independent second line. The
original-coefficient radical certificate remains a terminal consumer without a
proved general producer.

## Integration and executable-game rules

One controller owns authoritative edits and promotion. Persist only durable
mathematical deltas: theorem, counterexample, reusable lemma, route-changing
obstruction, verified premise or exact restart-relevant decision.

`research/game/` is an executable projection, not a second proof graph and not
mathematical certification. Start every cycle with

    python3 research/game/run.py status
    python3 research/game/run.py fast
    python3 research/game/run.py priorities

Candidate mechanisms make falsifiable predictions before computation. Passing
finite replay never promotes mathematical evidence.

**Mandatory diversification:** after two serious cycles on the same mechanism
ending in `NO_DELTA`, `RETURNS_TO_HARD_CORE`, or the same uncontrolled premise,
stop extending it; generate at least three genuinely different mechanisms and
choose by an exact discriminator.

**Persistent mission loop:** every theorem, obstruction, experiment, commit or
push is a checkpoint. After each genuine mathematical delta: integrate, check,
commit/push, recompute the first unresolved dependency from terminal JC2, and
continue. Stop only at a fully integrated proof of original JC2, a verified
genuine Keller counterexample, or a precisely identified unavailable external
input leaving no executable route.
