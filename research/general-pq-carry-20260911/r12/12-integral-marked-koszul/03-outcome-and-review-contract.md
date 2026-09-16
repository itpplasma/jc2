# R12-12 outcome and independent review contract

Base main: `4e547206fa4cb54efb3dbe521851959da1bd8575`.
Branch: `worker/r12-12-integral-marked-koszul-20260916`.
Date: 2026-09-16. Status: **AUTHOR PROOF for the stated structural theorems;
terminal nonvanishing OPEN**.

## Delivered mathematics

1. A supported-power splitting of the complete bounded Jacobian complex over
   arbitrary coefficient Q-algebras with a smoothness certificate and a unit
   full mixed rectangle corner. Kernel and cokernel formation then commute with
   arbitrary base change. This strengthens the fibrewise statement of R10-11/07
   at this precise scope, using an explicit triangular retraction and a
   maximal-minor Bézout left inverse, not geometric constant rank alone.
2. Exact scheme and Koszul elimination of all nonkernel Q coefficients while
   retaining the small power-mode variables, affine marks and every nonlinear
   incidence row. The graph contraction is written explicitly and preserves
   nilpotent residuals such as (a^2).
3. A finite denominator-bounded marked vertical complex, its signed nonlinear
   Koszul totalization, and explicit proofs of all differential-square identities.
4. An explicit chain-level source-boundary theorem: the natural total source
   becomes dU after imposing its full universal primitive incidence. This rules
   out that particular automatic-source-survival inference, not other possible
   secondary invariants and not H9/H10.

5. A positive all-degree source-separation theorem for P=x+mu*x^a*y^b,
   a>=2,b>=1, mu a unit, over arbitrary Q-algebras and their nonreduced base
   changes. The explicit functional pairs to kappa and kills every derivative.
   This is a calibration family, not a reduction of arbitrary terminal states.

## Executed checks

`python3 check_integral_marked_koszul.py` passed **729 exact assertions** under
Python/SymPy 1.14.0. The direct derivative oracle is independent of the
coefficient formula compiler. The unbounded structural proofs are written in
notes 01-02; finite checks do not establish unrestricted H9/H10.

Controls include a polynomial translation family, its dual-number base change,
the full raw target and affine marks, both-chart/deck transport, the quadratic
source term of the actual R10 nilpotent contact calibration, nonlinear graph
elimination, and a nilpotent nonunit-corner Keller deformation showing why the
splitting scope cannot be silently enlarged.

## Terminal result honestly distinguished

The requested universal nonzero marked-source class has **not** been proved.
The concrete remaining condition is note 01 equation (11) being kappa-saturated
unit ideal for every actual record (with the unreduced full complex retained
outside its split scope). Equivalently, note 02 equation (28) requires a literal
polynomial certificate for every record. No such universal family of
certificates has been constructed here. H9, H10 and unrestricted JC2 remain OPEN.

The natural total source was tested as a candidate. It fails as a terminal
invariant because its explicit universal primitive supplies the nullhomotopy
(26), not because of a general claim that cohomological methods cannot work.
The replacement pursued is exact nonlinear compression; its terminal source
order-ideal/nonlinear residual separation remains the first unproved implication.

## Independent review checklist

Check the field-kernel input and its exact characteristic-zero scope; verify
that the full mixed corner is genuinely a prescribed unit on any record to which
the splitting is applied. Then check the matrix identities RC=1 and iW+CR=1,
the maximal-minor unit-ideal proof and adjugate formula, the nonlinear generator
shear, the graph contraction over the correct base ring, and the signs in the
vertical source lift and nullhomotopy. In particular distinguish a canonical
unmarked kappa class from the affine marked source. Do not delete nonlinear
conditions on the remaining power modes. The Koszul elimination
is relative over the coefficient algebra already satisfying its P-only
smoothness identities; it is not a claimed coherent lift to an arbitrary
prequotient derived coefficient base.

No independent reviewer was available in this run. The full repository gate
and freeze/promotion workflow were **not run**: the assigned worker's exact
checker was run locally, while GitHub reads/writes used the connector. The
controller must review and run its integration gate before promoting these
claims. The evidence manifest records local file digests and does not label
itself a repository freeze certificate. Main and other worker branches were
not modified.

## Sources actually used

Pinned to the base SHA unless otherwise stated:

- AGENTS.md; PLAN.md; docs/proof-graph.yaml; docs/r11-integration-20260916.md.
- research/general-pq-carry-20260911/r10/05-global-source-class/
  01-global-objects-and-exact-sequence.md and 05-saturated-marked-source-complex.md.
- research/general-pq-carry-20260911/r10/11-integral-marked-source-complex/
  notes 01, 02, 03, 04, 06 and 07.
- research/general-pq-carry-20260911/r10/01-h9-global-defect/
  003-canonical-source-of-global-defect.md,
  004-finite-marked-defect-consumer.md,
  005-base-change-and-nilpotent-source-audit.md.
- Stacks Project HTML tags 0621, 07Z6, 00NX, 09K9 (checked 2026-09-16),
  solely for standard Koszul, splitting and total-complex conventions.

No unrelated branch theorem or unverified literature claim of JC2 was used.
