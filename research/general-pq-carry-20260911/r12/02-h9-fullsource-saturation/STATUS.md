# R12-02 STATUS — universal H9 remains open

Date: 2026-09-16.
Repository: `itpplasma/jc2`.
Worker: `worker/r12-02-h9-fullsource-saturation-20260916`.
Base main: `4e547206fa4cb54efb3dbe521851959da1bd8575` (exact requested commit;
re-fetched unchanged before the result commit).
Prediction/working-packet commit: `f6e2116a1f0a2513feb9c930e651257240e80959`.

**Terminal mission NOT completed. H9_FULL_SOURCE is OPEN.**
This packet does not supply UniversalCollapse or an unrestricted inverse
theorem. No genuine nonzero pole-centre H9 branch is newly claimed closed.

## Exactly what is proved in this packet

All new mathematical results are AUTHOR PROOF, independent review pending.
The finite calculations below regress the written proofs; they are not
proof by testing of an all-parameter assertion.

| Scope | Exact result | Evidence and boundary |
|---|---|---|
| Every normalized contact with monic h,k, p=mE>=2, q=nE, and unit full Wronskian C | Explicit inverse of the full square contact tangent matrix; det(M)det(B)=C^(p+q-1) | Note 001, Theorem 1; all commutative Q-algebras, including nonreduced base changes. This is NOT a full-source emptiness certificate. |
| Entire normalized contact coefficient algebra over Q[C,C^-1] | Finite etale, proved using the explicit Jacobian inverse and a faithfully flat Kummer scaling | Note 001, Theorem 2. The full lower-source/descent algebra need not be reduced or etale. |
| Complete polynomial-source incidences with centre exponents <=R and both input upper degrees <R | kappa belongs to the incidence ideal, with explicit cofactors; saturation exponent 1 | Note 002, Theorem 3. Includes all positive H9 indices when this centre condition holds. In the standard routed chart this does not cover a genuine nonzero higher centre. |
| Any full centre, with no specialization or rank-drop deletion | kappa=U+sum a_ell*Psi_ell, U in I, for all centre exponents ell>R | Note 002, Theorem 4. Gives an exact open cover after kappa inversion, not emptiness of that cover. |
| Any specified stratum on which the Nth power of the higher-centre ideal lies in I plus the stratum equations | kappa^N lies in the same ideal, with explicit power-lift certificate | Note 002, Theorem 5. Includes finite nilpotent centre thickenings. Nilpotence is NOT assumed for genuine nonzero centre strata. |

The canonical routing already records present nonconstant centre exponents
above R. Accordingly the wider ambient centre theorem and its nilpotent
lift must not be advertised as exclusion of all actual routed contacts.
The centre-zero case has prior regular-centre coverage in R10-02/005; this
packet supplies a different complete coefficient certificate and the
explicit higher-centre-ideal/nilpotent lift.

## Remaining strata, without a genericity loophole

For every genuine higher-centre open D(kappa*a_ell), the requested complete
incidence saturation is still unproved in this packet. This includes all
remaining original endpoint/support equations, nonreduced lower-completion
fibres, and rank-drop strata of the SOURCE matrices. Invertibility of the
CONTACT matrix does not remove those source strata.

The exact missing deliverable is an all-label producer of certificates for
these opens, followed by the already available exact closed/open gluing.
Note 003 records the failed implications and explicit controls; no weaker
projection, Laurent descent, nilpotent deletion, or generic calculation is
substituted for that producer.

## Executed verification

Command from the packet directory:

    python3 check_r12_02.py --json full-check-results.json

Actual result: **PASS: 770 exact assertions. Universal H9 remains OPEN.**
Runtime package observed: SymPy 1.14.0. The compact result record contains
the checker and full-local-report hashes. No floating point or remote CAS
was used.

The checker covers symbolic translated contact coefficients, all columns
of complete contact matrices, multiple degree ratios, both R9 quadratic
roots, dual numbers, complete source columns, zero/subcritical/pole centres,
coordinate scales, explicit higher-centre cofactors, nilpotent powers, and
full native Jacobian/defect controls. One source monomial demonstrates the
exact +2/-2 cancellation lost by truncating low rows. A rational Keller
control with constant Jacobian 3 fails exactly polynomial descent.

Independent review: **NOT RUN**.
Full repository gate / proof-map build: **NOT RUN; no PASS claimed**.
Gate schema preflight: **FAIL reproduced (exit 1)** on the SHA-verified
pinned graph. `scripts/gate.py` blob
`4ab66bc9e7f01868e0dbd5d167b3799531eb5ac5` iterates `nodes` as a list,
whereas graph blob `af8b1e0f89d2bb395d554a907426a6b20a31f2bd` stores a
mapping; its first `node.get` raises `AttributeError`. The standalone
`check_gate_schema.py` reproduces that exact failing operation, not the
entire gate. The gate itself is not modified by this mathematical packet.

The worker proof-graph and PLAN updates leave H9/H10 OPEN and the inverse
and full-Lean theorem BLOCKED. No theorem is promoted to independently
reviewed status, no frozen-check PASS is fabricated, and main is not written.

## Files

`001-contact-jacobian-and-finite-etale-algebra.md`: universal contact proof.
`002-centre-ideal-saturation.md`: full-source centre certificates.
`003-universal-attempt-and-remaining-strata.md`: pivots, witnesses, exact gap.
`check_r12_02.py`: independently differentiated finite arithmetic regressions.
`check-results-summary.json`: actual execution scope and hashes.
`check_gate_schema.py`, `gate-preflight.log`: gate compatibility preflight.
`input-pins.json`: exact source provenance and reading scope.
