# JC2 — R23 canonical frontier

17 September 2026. **OPEN.** Work directly on main; no new worker branch.

## Terminal contract

For arbitrary P,Q in C[x,y] with J(P,Q)=kappa!=0, either prove a polynomial
inverse A,B with all four identities A(P,Q)=x, B(P,Q)=y, P(A,B)=U, Q(A,B)=V,
or give an explicit polynomial Keller counterexample with independently
checkable noninvertibility. No reduction, finite computation or author proof
is terminal success.

## Read first

- `research/r23-frontier/00-branch-ingest-review.md`: complete live-branch audit,
  mathematical reconciliation, two coupled-proof repairs, Chau adapter and
  Faber scope guard. This supersedes inconsistent older frontier prose.
- `docs/proof-graph.yaml`: retained full historical graph, now including the
  low-Faber branch delta. `docs/proof-graph-r23.yaml` supplies the R23 review
  statuses and additional scoped nodes; consume both until mechanically flattened.
- `docs/route-ledger.md`: active targets and parked mechanisms.

The five live workers were all audited. Split and zero-root were already
ancestors of main. The unique coupled and low-Faber packets are integrated
selectively. Referee checkpoints 18/19 were read; checkpoint 19 is preserved
under `research/r23-frontier/ingested/referee-19/`, with the review's corrections.
The old PLAN is archived, not used to overwrite newer mathematical state.

## Established frontier

The exact terminal residual is

    H=x^u y^v, u,v>0, u!=v, 1<r<s, gcd(r,s)=1,
    P=H^r+U, Q=beta H^s+V,
    H^(r-1) J(H,rV-beta*s*H^(s-r)*U)+J(U,V)=kappa,

with literal native RNS rectangles. This is not a finite bounded problem.

**Closed:** the first shared signed face has a nonzero root. Do not reopen
its old zero-root gap. C can still also have a zero root or repeated roots.

**Closed:** every normalized split subbranch above a nonzero root has finite
Q-limit. In x=tau^A X,y=tau^(-B), set d=Bv-Au>0. The exact polar/contact bound
is q>=d/mu>B-A and ord_sigma Q'=e(q+A-B)-1>=0. Do not redo finiteness.

**Reviewed Chau adapter:** the monic source shear S(X,Y)=(X+Y,Y) satisfies
Chau's degree hypotheses without changing A_f or r,s. Factoring a nonproper
parameterization through normalization preserves degree multiples of (r,s).
For a simple root, the sole survivor has r index-one source branches whose
finite target values form a single degree-r algebraic orbit.

**Reviewed coupled gain:** for (r,s)=(2,3), B-A=1, a simple nonzero root and
homogeneous rows 1/2, p1(alpha)=p1'(alpha)=0. Retain the d=1 homogeneous
row-1 mode. The original Liouville derivation assumed p1(alpha)!=0; the R23
cluster-trace proof repairs its use on the degenerate stratum.

**Universal associated-graded Faber filter:** h=(u+v)/gcd(u,v), c=s*min(u,v).
The degree-m top form fits the rectangle iff m<=c or h|m. This is symbolic,
not limited to g=16. The dimension bound is c+1+s*(u+v)/h-floor(c/h).
It is not yet coefficientwise vanishing in a full sum: higher modes have lower
homogeneous terms. Do not substitute unproved c_m=0 into target-limit formulas.

## Immediate terminal attack

1. Start with mu=1. For M_p(T)=product_i(T-q_i(p)), derive a restriction that
   excludes an irreducible degree-r orbit using simultaneous original-plane
   polynomiality. Merely recovering the Chau/Kummer curve shape is not progress.
2. Couple source index one and individual Liouville residues to the polynomial
   native rows. Seek a genuinely increased vanishing order; stop at duplicate
   half-divisibility. Distinguish simple nonzero roots from all roots of C.
3. Prove a triangular lower-layer Faber support statement. Test whether forbidden
   individual coefficients really vanish, rather than assuming an associated-
   graded statement implies it. Intersect opposite orientations only if a
   strict, proved shrinkage results.
4. Compose only an actual orbit-degree drop, a legal strictly decreasing
   polynomial move, a polynomial-ring contradiction, or an exact polynomial
   Keller counterexample. A formal chart solution is not a counterexample.

## Controls and execution

Kummer rational controls realize q^r=p^s, including a polynomial-Q/rational-P
variant. They must remain alive until simultaneous polynomiality is used.
Preserve identity, shear automorphisms, P=x+y^d,Q=y, corrected-pole controls,
carry falsifier, repeated split, composite approximate root, and r=1 boundary.
No raw branch counting, high-channel vanishing, unrestricted Tschirnhausen
move, or conductor-only reformulation is a primary lane.

Actual R23 replays: coupled 22/22; split 4741/4741 and independent 79/79;
Faber 26 direct equalities plus 28 census and 28 oracle rows; independent
ingestion regression 474/474. The separate low-digit 86 suite was not replayed.
Full repository fast gate and formal build were not run because a complete
checkout could not be obtained. No full-gate frozen PASS is asserted.

Before every publication refresh main, preserve concurrent advances, run the
relevant scoped checks, and use a non-forced main update. New mathematical
claims remain AUTHOR-PROOF until independent review. Terminal verdict: OPEN.
