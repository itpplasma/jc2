# R17 arbitrary-rank original-fibre / last-row worker

Base: current main fetched at startup, `8176093bf1f9687b69b1d4e2d674e2fcad58d0c3` (17 September 2026). Work branch: `worker/r17-arbitrary-rank-last-row-20260917`. No historical worker branch was searched. All upstream mathematical inputs were read from this pinned main. Main and sibling refs were not written.

Terminal contract: unrestricted JC2 over C with four polynomial inverse identities, or an exact polynomial Keller counterexample. Final verdict: OPEN. Scoped new results require independent review.

## Final mathematical result and remaining implication

`02-cluster-coupling.md` proves the new AUTHOR-PROOF theorem MC: for arbitrary nonconstant F and L with L(0)!=0, and arbitrary D(x), the polynomial `P=y F(y L(xy))+D(x)` has no polynomial Keller mate. Nonconstant D forces an affine critical point by a norm over the complete residual critical algebra. Constant D is handled by an actual source-line/lowest-weight argument, not a false criticality claim. Any number of repeated F-roots, all multiplicities, zero roots and missing intermediate coefficients are retained. U2 RB is the special case F=(h-1)^r.

`01-last-row-invariant.md` gives the whole-mate determinant transport and norm-index identity in the actual original field. It also proves `C(x,y)=C(P,x,Q)` without mistaking this for `C(x,y)=C(P,Q)`. An explicit rational J=1 pair of field degree two passes the determinant identities and retains its nonpolynomial denominator.

`05-terminal-proof-or-obstruction.md` records the exact failure of the next attempted extension. Replacing D(x) by arbitrary nonconstant R(x,xy) need not produce a critical point: the legal shear of `P0=xy^3-y^2-y` gives an exact submersion control. That control itself reduces to an excluded family, but a universal legal reduction for arbitrary mixed remainders is not proved. BP's literal divisibility conditions are not automatically supplied; no RNS closure is claimed. The original field-degree-one input to the four-inverse consumer remains absent.

## Mathematical inputs

Authoritative dashboard and graph: `PLAN.md`, `docs/proof-graph.yaml`. U2 connection: `research/general-pq-carry-20260911/r15/u2-arbitrary-degree-fibre/01-generic-fibre-connection.md`. Nonmonic cubic: same directory, `10-nonmonic-cubic-last-row.md`. Continuation: `05-all-power-one-unsaturated-row.md` (BP) and `06-arbitrary-repeated-block-critical-theorem.md` (RB). These are AUTHOR-PROOF inputs, not a new independent promotion. U1 quadratic and U2 monic cubic proofs, P1 individual-place principal parts and inverse consumer, and the secondary U5 RNS interface were also read at their recorded scope. Fixed-degree classifications were not redone.

## Recorded experiments, before execution

The following E1-E3 text was committed in the initial checkpoint before the experiments. The later E4/E3b hypotheses, also recorded before local execution, are in `experiment-log.md`.

E1 — Whole-mate characteristic determinant. For monic `f=P(x,Y)-p`, let `R(x,p,z)=Norm(z-Q)` in the original rank-d algebra. Predict an exact determinant transport identity from `dQ/dx=-kappa/P_y`; compare the power-basis index/discriminant with the norm of `R_x`. Success produces a single object retaining all channels, not degree one by itself. Test polynomial automorphisms and rational primitives, and explicitly check whether a nonunit index can be eliminated rather than assumed absent.

E2 — Trace cancellation at repeated clusters. For a parameter-affine monic model `F(t,W)-p H(t)` with several repeated roots at `t=0`, individual `Q*theta_j` may have poles in rank >3. Test the SUM over every conjugate branch, rather than assuming each summand integral. Start with an arbitrary-multiplicity binomial cluster and then allow independent clusters and lower t-deformations. A positive calculation must be promoted by a symbolic local proof and must retain the polynomial-in-p condition; rational/formal primitives do not certify global polynomial origin.

E3 — Isolated-row bridge. Compare any surviving cluster obstruction literally with BP's divisibility hypotheses. A multi-row Newton initial polynomial is not a binomial unless proved so; repeated roots are not to be discarded. If the new invariant leaves coupled channels, record exactly which ones instead of invoking BP without its guards.

## Evidence

`verify.py` passed 657 exact assertions under Python 3.13.5 / SymPy 1.14.0. `verification.json` contains all seven critical-norm outputs, category counts and the executed script SHA256 `aff8906c63036e8e889ba97beaf8cf3547c304b341a1bfca73950bb98a6a593f`. Tests calibrate the written proofs, not replace their all-degree arguments. No full repository gate, upstream replay, independent review or Lean build was performed.

OPEN
