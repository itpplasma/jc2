# R8-8 handoff: a complete fixed sector is now excluded

AUTHOR PROOF, independent review required. Intended branch:
worker/r8-alpha1-completion-gpt-6-astra-pro-20260916.
Verified remote head on delivery: baf3e30e653c0c375f4a720ac0b9713d06a3de61.
No new remote commit was made in this continuation: available connector
operations expose reads but no create/update/commit action. No shell GitHub
access was attempted. Main and max were not modified.

## New theorem

Every unmarked R4 completion at (b,P,Q,K,L,m,n)=(8,5,1,3,8,5,13) is
impossible for chi*sigma!=0 in J(F,G)=chi(r+sigma*v+tau)^6, for ALL tau,
all nonzero epsilon, every profile root and all zero coefficient strata.
This is a fixed-Q theorem, NOT the requested all-K/all-Q theorem.

The exact profile algebra retains all 15 normalized roots. A new uniform
sourced polynomial-primitive construction reduces every graded linear step
to at most two columns, with all complementary rows preserved. At this
label, the full calculation through weight 43 leaves seven kernel
parameters and five compatibility rows. Four of those rows imply the
following necessary equations after explicit unit and polynomial coordinate
changes (no nuisance parameter is assumed zero):

    f0=S^2 H-h0 S T^2,
    f1=P0 H^3+S^2 T,
    f2=H W+S^3,
    f3=T W+alpha S P0 H^2+beta T^2 P0 H,

    h0=19426628/461681,
    alpha=-230463618/20622277,
    beta=353727426360/3504200761,
    delta=1+alpha+beta/h0=-200375112761/25766741947.

An explicit two-line cofactor identity proves S^8 in (f0,f1,f2,f3).
No inverse of T,H,P0,W occurs. In particular tau=0 is not removed by
localization. The coefficient inverses involving profiles are checked as
units in the ENTIRE finite etale profile algebra, not at a selected root.

## Exact target paths for the new checkpoint

research/general-pq-carry-20260911/r8-alpha1-sourced-lifting-b8-q1-gpt-6-astra-pro-20260916.md
research/general-pq-carry-20260911/checks/check_r8_alpha1_b8_q1.py
research/general-pq-carry-20260911/checks/r8_alpha1_exact_arithmetic.py
research/general-pq-carry-20260911/checks/data/r8-alpha1-b8-q1-exact-certificate.json
research/general-pq-carry-20260911/controller-uniform/handoffs/r8-alpha1-b8-q1-exclusion-handoff-20260916.md

The checker is self-contained with its arithmetic helper; it does NOT
require the previous, unpushed quadratic-module followup. The cumulative
patch nevertheless preserves that four-file delivery verbatim so it is
not lost. Its generic rank-stratified gap was subsequently strengthened
by the already-remote centralizer-rank theorem; neither result alone
was a nonexistence proof.

Command from repository root:

    python3 research/general-pq-carry-20260911/checks/check_r8_alpha1_b8_q1.py

Observed: PASS, 978 exact checks in 16.629 seconds; no Groebner bases.
The oracle differentiates each reconstructed rational lift from definitions,
verifies every discarded coefficient lies in the retained row ideal, then
checks the complete four equations and the sigma^8 cofactor identity.
--write-certificate PATH regenerates the complete JSON evidence.
No repository-wide gate or independent referee pass is claimed.

## Uniform mission: exact remaining gap

The b=4 K=3 type, b=8 Q>1, and K>=4 remain open in this delivery.
A Q=3 finite-field experiment has the same polynomially regrouped
four-equation mechanism, but no characteristic-zero or all-Q conclusion
was drawn. The next useful target is a proof that the full lifted rows
uniformly produce that obstruction (or another nonzero-source obstruction),
not a new raw-variable CI count or a generic-rank argument.

The main new useful fact is the tiny nonlinear obstruction after all
compensators are retained: a positive result stronger than another
presentation or tangent theorem. The source translation need not be
assumed nonzero; the polynomial certificate covers it automatically.

## Prediction and failure record

Naive full-row exact elimination and naive rational coefficient arithmetic
exceeded their bounded run caps. An input string coercion error was fixed.
The final pure-Python shared-denominator backend avoids these costs.
A proposed Q=3 early-kernel exclusion failed: the supposed new rows were
multiples of an existing equation. That inference is explicitly discarded.
No final stated checker prediction failed.

Directly executed controls: automorphism, Jacobian-zero composition,
Abhyankar, and a translated-core full-source control that fails the tops.
Archived f+alpha*w, finite-row, (32,48), and extreme-row coefficient lists
were not replayed; they remain explicitly distinguished hypothesis audits.

Suggested new-checkpoint integration commit message:

    R8-8: exclude the full b8 Q1 completion by an all-profile sigma^8 certificate

    Claude-Session: https://claude.ai/code/session_01VfzLkUZF391YGr3T9pj2VD
