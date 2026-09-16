# R11 Gordian-knot universal working packet (fable lane)

Evidence status: OPEN WORKING PACKET. Nothing in this lane is promoted; every
result written here is at most AUTHOR PROOF and is labelled per file.

Branch: `worker/r11-gordian-knot-universal-20260916-fable` (the unsuffixed
name and `-astra-b` were already occupied by other runs; they are not
modified). Main is never written.

## CURRENT MAIN SHA

`a193e0c5d630d84994d939c7e5daba4eb4915003` (fetched 16 Sep 2026, identical to
the mission snapshot).

## CHUNK MODE

FOLLOW THROUGH (first chunk: read, then derive the global Lie system).

## TERMINAL CLAIM

For every `P,Q in C[x,y]` with `J(P,Q)=P_x Q_y-P_y Q_x=kappa in C^*`, there
exist `g1,g2 in C[r,s]` with `g1(P,Q)=x`, `g2(P,Q)=y`, `P(g1,g2)=r`,
`Q(g1,g2)=s`. No degree, genericity, properness, Galois, one-place or
squarefreeness hypothesis may survive.

Relative to the audited assembly (`docs/jc2-assembly.md`, AUTHOR PROOF) it
suffices to close the two open arrows:

- H9 (A7): every point of every complete translated marked system
  `U_tr(c;m,n)` satisfies the universal adapted-collapse alternative; after
  the reviewed radial routing (R10-03/R10-08) this is exactly: no complete
  globally marked positive contact satisfies the entire constant-Jacobian
  coefficient system with `kappa != 0`.
- H10 (A8): under that alternative no complete marked residual system has
  `kappa != 0`; equivalently `b_source notin image(T)` on every admissible
  fibre (collision, rank-drop, nonreduced strata included).

Preferred stronger target: one theorem killing both, e.g. vanishing of the
generic-fibre different `Diff(P,Q)` or a finite full-rank `partial_Q`-stable
`C(P)[Q]`-lattice, followed by the mu=1 producer.

## ESTABLISHED INPUTS (each at its recorded evidence scope)

- Reviewed/quoted front end, H6 marked Laurent atlas (`x=z w^(rho-1)`,
  `y=w^(-h)`, `J_(z,w)(F,G)=-h kappa w^(rho-h-2)`), translated bridge, U1
  complete two-projection normal form with full residual window
  `-a-1 <= j <= S-2`.
- Radial boundary routing R10-03, independently re-proved by R10-08 (PASS at
  supplied H6-input scope, not yet frozen): unentered sectors route to the
  positive-contact interface with strict `E W` decrease. Routes to contact,
  does not exclude contact.
- R10-07 (AUTHOR PROOF, to be reconstructed before use): at a terminal
  positive contact `A=(mPQ_x-nQP_x)/kappa = c(y+K)`, `c=H/D>0`, `K in C[x,y]`,
  `K != 0`, `deg_x K >= 1`, `K` strictly below `y` in the radial chart;
  `V_chart=(t/D)d/dt+N`, `V+c` invertible on graded pieces below `-H`.
- R10-04 (scoped AUTHOR PROOF): raw `G` lattice, bounded Jacobian kernel
  `span{1,P,...,P^floor(n/m)}` by Cheng-McKay-Wang, maximal-rank minor cover.
- R10-09 (scoped AUTHOR PROOF): collapsed residual moments `I_1'=-kappa C_0`,
  `I_2'=-kappa/M^2`, `I_j'=0 (j>=3)`.
- R10-05 (scoped AUTHOR PROOF): stable-lattice criterion and
  `Diff(P,Q)=0 <=> JC2`; orbit-growth criterion.
- Elementary (reproved in 01): `partial_P=-J(Q,-)/kappa`,
  `partial_Q=J(P,-)/kappa` form a free commuting frame of `Der_C C[x,y]`
  dual to `(dP,dQ)`; `V=mP partial_P+nQ partial_Q=B d/dx-A d/dy` satisfies
  `V(P)=mP`, `V(Q)=nQ`, `[V,partial_P]=-m partial_P`,
  `[V,partial_Q]=-n partial_Q`, `V(P^n Q^(-m))=0`.

## NEW SYNTHESIS (to be tested, not assumed)

1. `V` is the etale lift of the target Euler field `E=mp d/dp+nq d/dq`; its
   zeros are exactly `F^(-1)(0,0)`, each nondegenerate with eigenvalues
   `(m,n)`. Hence NO nonzero polynomial is a `V`-eigenfunction of negative
   weight when `F^(-1)(0,0)` is nonempty (Taylor expansion at a zero of `V`
   in the local coordinates `P,Q` has weights `am+bn >= 0`).
2. Route C reformulation (to be reproved from definitions): on the generic
   fibre `P=p`, `dQ|_(P=p) = kappa * omega_p`, `omega_p=dy/P_x=-dx/P_y` the
   Gelfand-Leray form, regular and nowhere zero on the affine fibre; Q is
   ramified at a finite-value place at infinity iff `omega_p` vanishes there.
   Riemann-Hurwitz forces total finite ramification `>= mu-1+2g` for a
   nonautomorphism. So the terminal target is: `omega_p` has no zero at any
   place at infinity of the generic fibre.
3. Conjectured bridge: the H9 terminal contact is a `V`-invariant boundary
   curve `Gamma` (both `P,Q` regular along it, image inside a `C^*`-orbit
   closure `q^m = C p^n`), the ramification index `e` along `Gamma` equals
   the multiplicity of `Gamma` in the level set of the first integral
   `Q^m/P^n`, and the H9 key `K` measures the failure of `y` to be a
   `V`-eigenfunction. Route A/B/C then become the same statement: the
   negative-weight formal eigenfunction produced by `(V+c)^(-1)` cannot be
   consistent with the global polynomial frame.

## FIRST GAP

No theorem upgrades the unique formal radial correction of `y` (solving
`(V+c)y_corr=0` below `y`) to a global contradiction; no proved identity
links the last H10 moment `I_1` to `K` or to `Diff(P,Q)`.

## FALSIFIERS

Every mechanism must survive: genuine automorphisms (`P=x+y^n, Q=y+P^k`);
the R9-02 descended non-Keller positive-contact control; the rational-mate
and zero-source composition controls of R10-05; repeated-root and
coefficient-zero strata; nonreduced coefficient rings; the Abhyankar
weight-(1,0) control `C=x^2y(y+1)^3, D=xy(y+1)`; the R10-02 projected-image
counterexample; the completion control `f+alpha w`; max's finite-row family;
the (32,48) near-Keller control.

## FORBIDDEN INFERENCES

Support/contact/defect-only H9 exclusion; projected image before incidence;
generic rank to all fibres; Laurent regularity implies descent; formal mode
implies polynomial; bottom moment alone; ordinary de Rham class; one finite
additive `C[P]`-module; fixed `(m,n)` implies universal; existential root
switch implies no finite ramification; Riemann-Hurwitz alone; one-place
inference from H9; any "perfect power" step not visibly using
`J=-kappa w`, top forms and `gcd(m,n)=1`.

## PRIMARY ROUTE

Route A+C fused: derive the complete differential system of `K` under
`partial_P, partial_Q, V`; identify the formal negative-weight eigenfunction
with the local structure of `Diff(P,Q)` at the contact place; obtain a
strict well-founded descent or a direct impossibility.

## FALLBACK A

Route B: `V` as lift of the Euler action; foliation `P^n/Q^m=const`;
holomorphic/meromorphic structure of `V` along boundary curves of a
compactification; index theorems.

## FALLBACK B

Route C proper: construct the `partial_Q`-stable lattice from the R10-04 raw
module plus H9 denominator removal; local different lengths are nonnegative.

## NEXT EXECUTABLE STEP

Finish the mandatory reading (five summaries in flight), then commit
`01-global-lie-algebra.md` with full proofs of the frame/commutator
identities and `check_r11_lie_algebra.py` (exact SymPy oracle on independent
fixtures), then `02-key-polynomial-differential-system.md`.
