# R14-X2 status

Terminal JC2 objective: OPEN. No native polynomial plane counterexample and no
unrestricted positive proof have been produced.

Owner: R14-X2, GPT-6 Astra Pro; external-worker branch
`worker/r14-x2-plane-construction-20260916`. Only this branch is written.

Current claim: seed identities and collision verified exactly; all affine-linear
target fibres independently excluded as A2. The latter is a REPLAY of the
catalogued AS/DC2-FE obstruction, not a new theorem contribution.

Proved inputs: determinant -2, exact factorization, rational-chart inverse and
volume identities, exact root-divisor restrictions (31 checks, exit 0).
Geometric proof: AUTHOR-PROOF; no independent review or promotion.

First gap: a collision-preserving A2 fibre for a nonlinear target coordinate,
or a native polynomial realization after legal birational modifications.

Active next calculation: arbitrary nonlinear shears k=f2+H(f3); then the
rational symplectic chart on f2=0, retaining three generic colliding points.

Falsifier: an explicit polynomial parametrization and polynomial inverse of one
of the excluded whole fibres, contradicting the unit/Euler/reducibility ledger.
Changed downstream implication: none; affine-section exclusion was already
recorded. Dimension-free arguments remain falsified by the checked 3D seed.

Pins: main 4e547206fa4cb54efb3dbe521851959da1bd8575;
R13 a6cede08440a6866ac2bd4dc5ed11027ed151336. Both matched supplied baselines.
Retrieval: authorized GitHub connector after git DNS failure (exit 128).
Local environment: partial packet, not a full checkout/worktree. Focused SymPy
checks were run; repository gate and Lean build were NOT run. No graph,
main PLAN, main/max branch, or another worker's branch was modified.
