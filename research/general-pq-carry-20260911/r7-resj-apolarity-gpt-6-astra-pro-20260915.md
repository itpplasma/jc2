# R7 residual apolarity: quadratic transfer and exact inverse modules

Status: **OPEN**, working checkpoint; no promotion.
Branch: `worker/r7-resj-apolarity-gpt-6-astra-pro-20260915`.

    TERMINAL CLAIM: construct the exact graded Macaulay inverse module
      of the miner's complete residual ideal, preserving both roots;
      determine cyclicity and finite generation at the stated scopes.
    ESTABLISHED: R5 miner Sections 1-3 and 8; T9 residual-module note;
      active finite-colength worker 09237c9 and Hilbert worker's packet
      at base 6227898. The former retains the exceptional d=3 c-axis.
    FIRST GAP: finite inverse generators at variable d>=4 are not known.
    FALSIFIER: a residual row fails to annihilate a proposed dual;
      a dimension mismatch; a polynomial seed lifts to an infinite series.
    FORBIDDEN INFERENCES: top Hilbert coefficient as full socle type;
      two Cauchy seeds as two module generators; finite data as induction;
      a finite dual module at the exceptional d=3 root;
      modular rank deficiency as characteristic-zero rank deficiency.
    CHECK: exact contraction against original-square residual rows;
      independent coefficient reconstruction; no Groebner bases over Q.

## Coordination

Read AGENTS.md, current PLAN H2 and T9, packets/preamble.md, the R5
presentation and T9 notes, and both active R7 finite-colength and
Hilbert/Betti branches. The Hilbert worker owns full resolution and
multiplication reconnaissance. This branch owns explicit inverse
polynomials and the quadratic companion's contragredient construction;
low-degree dimensions are checks of the dual description, not new
finite-colength work. No existing dashboard, note or checker is edited.

## Predictions frozen before computation

P1. For d>=4 write R_(2d)/eta=c^2+ell*c+h and the other rows modulo
this monic equation as sigma_e+rho_e*c. The dual is determined exactly
by two divided-power polynomials U,V in the q-duals, with
F_0=U, F_1=V, F_(k+2)=-ell(D)F_(k+1)-h(D)F_k, and
sigma_e(D)U+rho_e(D)V=0,
-h(D)rho_e(D)U+(sigma_e-ell*rho_e)(D)V=0.
Positive weights should make every polynomial seed pair lift finitely.
This is a recurrence in the dual c-index, not an asserted recurrence in d.
P2. At d=3, lambda=-1/4, the exact coordinate z=c+(59/1375)q1^3
should turn the complete residual ideal into
(q1^7,q1^3*z,q1^2*z^2). Verify BOTH ideal containments by identities.
Its inverse module should consist of two finite cyclic summands and
one infinite divided-power family. This does not contradict b-rigidity.
P3. A single dual generator is not expected at d=4 or d=5; explicitly
reconstruct the necessary multiple generators. Do not infer levelness
from the highest nonzero weight. Do not duplicate the Hilbert worker's
all-degree resolution search.

## First gap

The predictions and the general transfer construction still require
proof and independent checks. Finite generation uniformly for d>=4 is
not asserted. There is no all-d finite-colength or JC2 conclusion.
