# R14-X2 status

Terminal objective: OPEN. No native polynomial plane Keller counterexample.
External owner: R14-X2, GPT-6 Astra Pro; only branch
`worker/r14-x2-plane-construction-20260916` is written.

Current claims (AUTHOR-PROOF pending independent review):
- The 3D seed passes exact determinant, factorization, and collision checks.
- Affine target-fibre exclusion is AS/DC2-FE REPLAY, not new progress.
- For every polynomial H and every lambda, the source fibre
  f2+H(f3)=lambda is not A2. The proof retains repeated discriminant roots.
- A degree-three rational plane model has J=2/3 and three generic rational
  colliding points; both polar axes remain. A legal two-sided modification
  makes it polynomial but changes J to a nonconstant polynomial.

First gap: removal of the rational plane poles while retaining constant J,
three-sheet degree, native A2, and the chosen collisions.
Active next calculation: all translated-monomial source/monomial target
modifications, followed by the two-critical-point rational primitive test.
Falsifier: a member of either stated excluded class with a fully polynomial
constant-J pair. No universal coverage of these classes is asserted.
Changed downstream implication: excludes the full nonlinear shear family
k=v2+H(v3) for this seed; supplies a degree-three rational control plus a
polynomial-but-ramified failure, neither a JC2 solution nor a new involution.

Checks: 31 seed identities; 28 construction identities; four exact candidate
classifications. Python 3.13.5 / SymPy 1.14.0, commands exit 0.
Checkpoint 1: 24b28cbd85589cc7ae31f0901f1b82f6fe9f10fe (pushed).
Pins re-read unchanged: main 4e547206fa4cb54efb3dbe521851959da1bd8575;
R13 a6cede08440a6866ac2bd4dc5ed11027ed151336.
Retrieval and pushes use the authorized GitHub connector after DNS failure of
Git (exit 128). Local files are a partial packet, not a runnable full checkout
or worktree. Focused checks ran; repository gate and Lean build did NOT run.
No promotion, proof-graph, global PLAN, main/max, or sibling-branch changes.
