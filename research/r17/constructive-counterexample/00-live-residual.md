# R17 constructive counterexample worker

Base: CURRENT main fetched at startup, `8176093bf1f9687b69b1d4e2d674e2fcad58d0c3` (17 September 2026). Work branch: `worker/r17-constructive-counterexample-20260917`. No deleted worker refs were searched. Main and sibling branches are not modified.

## Terminal contract

Construct an actual characteristic-zero polynomial plane Keller pair with an independently checked noninvertibility certificate. A symbolic exclusion is recorded only at its proved scope. Terminal status at startup: OPEN.

## Selection

Attack the Poisson first-root residual first. It has eight unbounded polynomial-function equations at weights -5 through 2, while both endpoint expansions and actual decomposability are already built in. RNS is the fallback; no dense coefficient rectangle is launched.

Pinned inputs read on main:

- `PLAN.md`, `docs/proof-graph.yaml`, and `AGENTS.md` (the explicit user instruction to write only this worker branch overrides legacy main-status instructions).
- `research/r16-x3-minimal-poisson-20260916/02-endpoint-images-and-first-root.md`, `03-first-root-system.md`, and `verify_x3.py`.
- `research/r16-hc3-coprime-pluecker-20260916/02-residual-and-certificate.md`: the (4,5) residual is not live after the integrated coprime-bottom exclusion.
- `research/marked-ramification-20260916/03-squarefree-closure.md`: top root R is square-free; the two-root Chebyshev stratum survives. The >=3-root theorem does not exclude B2.
- `research/general-pq-carry-20260911/r16/u5-positive-weight-cancellation/09-unequal-weight-face-certificate.md` and `05-terminal-descent.md`.

The exact RNS support is the CLOSED componentwise rectangle with the northeast corner removed, not strict inequalities in both coordinates. Boundary rows are retained.

## Working packet and prediction

TERMINAL CLAIM: one actual bracket-one pair decodes to a plane counterexample; one actual RNS solution is also terminal.
ESTABLISHED: the first-root packet has h=T*z^4, T=w(w-1), z=2w-1, F[-4]=t*h^2, G[-6]=u*h^3, F[-3]=h*T*c, F[-2]=T*b, F[-1]=T*p, with t*u nonzero.
FIRST GAP: the eight remaining rows are unsolved.
PREDICTION: solving the next two negative rows exactly exposes a square divided by h, then a product divisibility at z=0. These conditions must retain zero-coefficient/repeated-root strata rather than divide by c(1/2).
FALSIFIER: polynomial choices with c(1/2)=0 may evade a generic-unit valuation argument.
FORBIDDEN INFERENCES: a bracket span is not a decomposable pair; a rational coefficient is not a surface element; finite rows are not the full source equation.
CHECK: symbolic coefficient identities first; literal polynomial escape controls second; all remaining rows explicitly retained.

## Execution boundary

GitHub reads/writes use the connected API; shell git transport is unavailable in this environment (DNS failure). Exact algebra runs locally with Python/SymPy. A full repository gate or independent review is not claimed; this worker delivers candidate mathematics and replayable checks for controller review.
