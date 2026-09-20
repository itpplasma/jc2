# JC2 live strategy — source-forcing after the 20 September unblock round

20 September 2026. **JC2 remains OPEN.** The full-scope contract is
`docs/target.md`: either construct the polynomial inverse with all four
composition identities or an exact characteristic-zero polynomial Keller
counterexample. This file is the sole live task queue.

Current strategy pin: rebased after the unblock round and the independent
period review. Presence on main, Opus referee reports, exact scripts, or an
AUTHOR-PROOF packet are not evidence promotion. Luna/independent scope review
remains the gate for load-bearing use.

## 1. What changed

The programme now has several actual-source mechanisms, not merely cleaner
detectors:

- B0/29 is independently reviewed: on every special-cancellation component,
  residue degree f_i>1 forces genuine finite ramification over the actual
  nonproper set and
      R_fin,i >= f_i-1.
- The fibre class `[x dy]` is independently reviewed as a genuine necessary
  condition for every polynomial Jacobian mate. It contains 2g projective
  period coordinates beyond the R17 puncture residues. The superelliptic
  calculation passes at scope.
- The universal C0 trace-image theorem and all-strata E finite-source lifting
  are independently reviewed at scope.
- The unblock round produced useful scoped constraints: the fibre/escape
  identities, line-component rigidity, abelian-complement theorem, monodromy
  generation bound, and the mu-degree inequality now have Luna
  `INDEPENDENT-PASS-WITH-SCOPE` records. The nonabelian C1--C5 packet and the
  integral torsion filter remain AUTHOR-PROOF pending review. The elementary
  monodromy conditions C1/C2/C4/C5 are now separately reviewed; the C3
  pushed-off-orbit adapter and compact-boundary homology formula remain open.
  The affine-boundary discrepancy row is also independently reviewed: it
  removes one decorated-tree coordinate but gives no source-degree bound. The
  integral torsion packet now passes with scope for its affine-plane homology,
  support/rank filters, generated-meridian lemma, and finite computation; its
  cycle-rank conjecture remains open. The B0 equilibrium route is now also
  independently closed as an exact reparameterization of the raw escape count.
- The unconditional escape-defect review now passes with scope: the exact
  fibrewise/Keller escape identities, normalization-count correction, global
  budget, and Kaliman bound `E(c) >= mu` are promoted. Pointwise excess
  nonnegativity at multibranch points, the old `nu_i` seed inequality at
  singular/special values, and all passport consequences remain open.
- E/C0 interpolation is no longer a promising closer: the reviewed localized
  control and the single-multiplier calculation show that broad all-fibre,
  finite-free, Euler-ledger, and higher-order differential-access hypotheses
  can coexist with a nonzero weighted moment outside the polynomial plane.

The implication is a change of priority, not a proof-status promotion.

## 2. Review gate before more breadth

Do not start another mass idea round while these results are still unreviewed.
Review only claims that will be consumed.

Priority reviews:

1. **FIB/ESC core:** independently reviewed with scope. The corrected
   affine-ramification term `R_aff`, the all-c value degree sum, the
   normalization-count correction, and the Kaliman bound `E(c) >= mu` are
   recorded; pointwise multibranch excess and singular/special-value source
   adapters remain open.
2. **Line-component rigidity:** independently reviewed with scope. An A1 fibre
   component has degree-one Q-restriction and carries no finite-valued escape,
   subject to the named Abhyankar--Moh--Suzuki and Chau inputs.
3. **Topology:** the abelian-complement theorem and monodromy-generation
   bound are independently reviewed with scope. C1/C2/C4/C5 are now a
   separate scoped record. The next open bridge is
   `UNBLOCK_20260920_MONODROMY_BOUNDARY_HOMOLOGY_BRIDGE`, which must supply
   C3 and the integral compact-boundary calculation before a nonabelian
   contradiction can consume them. Opus confirmations are supporting
   evidence, not the final gate.
4. **Degree arithmetic:** `UNBLOCK_20260920_MU_DEGREE_INEQUALITY` now passes
   with scope. It is a necessary numerical ceiling only; it does not exclude
   a degree shape and does not use ESC/FIB.
5. **Affine discrepancy:** `UNBLOCK_20260920_AFFINE_BOUNDARY_DISCREPANCY_ROW`
   now passes with scope. Its affine different row is not an R25 degree-budget
   closure; keep the separate R25 source-infinity inequality under review.
6. **Integral torsion:** `UNBLOCK_20260920_INTEGRAL_TORSION_FILTER` now passes
   with scope for N0--N2, Lemma C, and its finite Fox/SNF computation. Do not
   consume the packet's conjectural cycle-rank inequality E.
7. **B0 equilibrium:** `UNBLOCK_20260920_B0_EQUILIBRIUM_ROUTE_CLOSED` now passes
   with scope and is closed as a restatement of the fibre/escape deficiency.
   Only a new raw Puiseux infinity bound could reopen it.
8. **Period:** the core period theorem has now passed with scope. Do NOT consume
   the packet's claimed universal genus-one/genus-two one-place exclusion:
   Luna explicitly found that proof missing.

No review is needed merely because main advanced in an unrelated lane.

## 3. APPROACH A — B0 finite cusp contact (PRIMARY)

### Reviewed input

For the generic-centred literal RNS pair let

    C_beta : V^r-beta^r U^s = 0,
    T = Q^r-beta^r P^s = product_i T_i.

The reviewed B0/29 theorem gives finite maps

    z : Cbar_i -> P1,        deg z = f_i,
    sum_i f_i = mu,

with no affine ramification and

    R_fin,i = 2g_i-2+f_i+n_inf,i >= f_i-1.

Every finite ramification point maps to an actual finite point of
`A_F cap C_beta`.

### A1. Local ramification-to-contact theorem

Prove the exact local comparison between a boundary ramification point of
`z|Cbar_i` and the intersection multiplicity of the actual nonproper set
with `C_beta`. The desired usable form is an inequality such as

    sum_(b over p) (e_b-1) <= I_p(A_F, C_beta)

with all residue-degree/multiple-branch factors written explicitly. Do not
assume this inequality by notation.

### A2. Compute the FINITE contact capacity

Use Chau's actual parametrization of each component of `A_F`, whose coordinate
degrees have the same r:s ratio, to compute

    I_fin(A_F,C_beta)
      = I_projective(A_F,C_beta) - I_infinity(A_F,C_beta).

The entire point is the subtraction of the large common contact at the common
point at infinity. Raw Bezout is not useful.

The target contradiction is

    I_fin(A_F,C_beta) < mu - #(irreducible components of T).

If the strict inequality is false, characterize the equality/survivor
configurations exactly; that information is still progress.

### A3. All-f_i=1 branch

Treat separately the branch where every component has f_i=1. Then T has mu
components at the residue-field level and each normalized component maps
isomorphically to P1_z. Use the actual RNS support, component count, puncture/
unit data, and pairwise intersection structure to exclude it or reduce it to
a smaller explicit class. Do not infer an f_i>1 component merely from mu>1.

**Success condition for Approach A:** either close the special-cancellation RNS
survivor or reduce it to a strictly smaller, explicitly described all-f_i=1
class. This is currently the most concrete reviewed source-forcing route.

## 4. APPROACH B — fibre periods, redirected to MULTI-PLACE fibres

### Reviewed input

For every smooth irreducible component C of every P- or Q-fibre,

    Ob(C) = [x dy] = 0 in H^1_dR(C).

R17 uses only the n_C-1 residue coordinates. The additional 2g_C projective
period coordinates are genuine extra constraints. The squarefree
superelliptic computation passes at scope.

### What NOT to investigate

The unblock packet did NOT prove its advertised universal genus-one/genus-two
one-place theorem. Moreover modern accounts explicitly attribute to
Abhyankar--Moh theory the classical sufficient condition that a complex
Keller map is injective when a coordinate fibre has one place at infinity.
Verify the exact primary theorem chain before formal import, but do not spend
frontier effort reproving a weaker one-place exclusion.

### B1. Multi-place classification

Analyze the first genuinely new case:

    smooth positive-genus affine plane curve,
    at least two places at infinity,
    [x dy]=0.

Use the exact polynomial criterion

    J(g,G) = y G_y mod (G)

(or its equivalent x dy form), not numerical period approximations.

Start with the smallest passport-compatible cases: two places at infinity and
positive genus, then increase the number of punctures only if needed. Produce
one of:

- a theorem excluding an infinite geometric class;
- an exact smooth positive-genus multi-place counter-curve with Ob=0, which
  sharply limits the route;
- a semigroup/dual-graph criterion that couples Ob=0 to the escape data.

### B2. Couple periods to escape only after B1 survives

Once a multi-place period restriction is proved, combine it with reviewed
FIB/ESC data. Do not use the one-place period conjecture as a hidden parent.

**Success condition for Approach B:** a new infinite family of fibre types
excluded by the 2g period coordinates, beyond R17 and beyond the classical
one-place criterion.

## 5. APPROACH C — actual nonabelian complement monodromy

The topological route is universal in principle but still author-level at its
newest steps.

The abelian-complement case is independently reviewed and closed: any
hypothetical counterexample must have a **nonabelian** complement group.

The reviewed basic conditions are:

    C1 transitive cover monodromy;
    C2 retained fixed sheets for meridians;
    C4 normal generation by retained meridian lifts;
    C5 torsion-free abelianization;

The C3 Betti/component identity and compact-boundary rank/torsion bridge are
still open; do not consume them as if they followed from affine-plane
Alexander duality alone.

plus the proposed generation inequality

    r * sum_i m'_i * kappa_i >= mu-1,
    kappa_i = sum_j (e_j-1) f_j.

Consume the reviewed abelian-complement theorem immediately as a filter.
The quasi-homogeneous/cusp cases are calibration or prior art, not live
targets.

### C1. No more blind passport enumeration

The K=16 enumeration found no exclusion in its tested box. Do not scale the
same arithmetic search without a new theorem.

### C2. First uniform nonabelian class

Use an actual Zariski--van Kampen/plumbing presentation and prove that C1--C5
cannot all hold for a genuine **two-component common-slope nonproper set**, or
derive a comparably broad nonabelian class theorem. Group-level filling is
load-bearing; abelianization alone is a filter.

A finite permutation survivor is not a polynomial candidate.

**Success condition for Approach C:** exclude a topological class containing
infinitely many admissible nonproper curves, not one fixed cusp/degree.

## 6. C0 trace-image route — SECONDARY

The reviewed source-global trace identity retains residue degrees,
unramified missing factors, self-identifications and finite branch defects.
The first real downstream gap is:

    closed trace-zero polynomial lift
        OR
    multiplicative closure strong enough to force such a lift.

Do not compute another additive trace identity. A new attempt must use a
separate whole-plane source theorem. The two-sided P-fibre/Q-fibre comparison
from the K1 packet is the only bounded experiment worth retaining here.

## 7. E weighted-moment route — PARKED unless plane-specific

Finite all-strata lifting, bounded cohomology, and differential interpolation
are useful interfaces. They are no longer the primary research direction.

The reviewed localized survivor shows that smooth/irreducible localized
fibres, finite-free saturation and Euler number one do not force the complete
weighted moment to vanish. Resume E only with a theorem that genuinely uses a
feature missing from those controls, for example:

- constant unit group of the polynomial plane;
- retained-sheet/source-boundary incidence;
- a whole-plane class-group or intersection constraint.

Do not reopen higher-order interpolation, raw stability, Euler-ledger or
generic localized arguments unchanged.

## 8. D0 counterexample construction — one protected slot

Keep one exact constructor alive. Use the reviewed decoder/collision contract,
the intermediate-branch filters and the puncture/unit dictionary once reviewed.
Test source-faithful passport constraints before large coefficient searches.

Do not reopen excluded curved/monic/two-layer families unchanged. A genuinely
new constructor is more valuable than another no-go on a covered ansatz.

## 9. Execution policy

Machine 1: live-main integration, Astra depth/invention, heterogeneous proposal
triage, Luna reconstruction and review selection.

Machine 2: independent review, strengthening and finalization of frozen claims.

Local/free models are idea/object/test generators, not referees. One executor
per distinct mechanism is enough until review capacity catches up.

At every substantive checkpoint:
- refresh main;
- compare the exact dependency slice;
- cancel superseded assignments;
- commit coherent current-parent packets;
- never force-push;
- do not promote from filenames, author confidence, or Opus-only review.

Forecasts are not proof metrics.
