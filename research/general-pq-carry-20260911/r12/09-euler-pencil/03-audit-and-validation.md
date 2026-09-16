# R12-09. Source audit, validation, and integration limitations

Date: 2026-09-16. Pinned main: `4e547206fa4cb54efb3dbe521851959da1bd8575`.
Worker branch: `worker/r12-09-euler-pencil-20260916`.
This is the author's audit, NOT an independent reviewer report. All new
universal proofs remain AUTHOR PROOF. The unrestricted mission is not closed.

## Source reading and corrections

Read `AGENTS.md`, `PLAN.md`, `docs/target.md`, `docs/proof-graph.yaml`, and
`docs/r11-integration-20260916.md` at the pinned SHA. Within
`research/general-pq-carry-20260911/r11/gordian-knot-universal-fable/`, the
load-bearing reading was 18, 19, 20 and 21, the Euler/pencil fallback sections
of 14, and the relevant divisor/place/escape sections of 03, 04 and 08.
These were not accepted as reviewed foundations. Notes 01 and 02 reconstruct
the identities from the original map and checked primary literature.

Fable 18 Theorem 2b.1: its sum over whole nonproperness components misses
intersections. Correct replacement: note 01 (1)-(4). The correction can have
either sign before it is converted to the contact invariant zeta.

Fable 18 sections 2/2c: the ordinary radial total survives, but its individual
terms require the infinity contribution e_infinity rather than e_infinity-1.
Note 01 (13)-(14) computes the sign and all scalar correction terms. No
general weighted-pencil result is promoted by this ordinary-pencil proof.

Fable 18/14: noncompositeness of the ordinary pencil through a point outside
S is supplied by its affine base-point sections. This does not make every
special member irreducible or make the generic member rational.

Fable 19 Corollary 2.4: genus/r formulas cannot be applied to a disconnected
special curve without summing components. The corrected universal necessary
condition is no A1 component, and in particular (17) in note 01. The level-zero
restriction is unnecessary: arbitrary affine lines and target translations
are allowed. Theorem 7.1 is stronger than its whole-A1-fibre consumer.

Fable 14 G3: REFUTED as a statement about polynomial submersions, by
`f=x+x^2*y^2`, with a unit gradient certificate and independent affine/Milnor
oracles. This does not give an all-fibres-connected example and does not
refute any Keller-specific theorem.

Fable 21: the avoiding-line IMPLICATION remains usable, but its projective
characterization by a unique infinity place is not generally correct. The
hyperbola xy=1 has two infinity places and is avoided by x=0. The exact
criterion is total degree intersection concentrated on the infinity point of
the chosen line, not the claimed number of places of the whole curve.

There is a stronger warning at the exact Keller nonproperness scope. A
nonlinear polynomially parametrized plane curve intersects EVERY affine line:
substituting its parametrization into the line equation gives a nonconstant
polynomial, which has a complex root. If that polynomial were constant, the
curve would itself be contained in an affine line. By [CH, Theorem 4] in note
01, no component of a Keller nonproperness set is an affine line. Therefore,
if S is nonempty, this every-line-intersects property already follows from
the checked nonproperness structure. Rationality/polynomial parametrization
cannot produce the missing line; a theorem producing one would have to force
S empty. This does not refute the conditional LINE consumer or claim a Keller
nonautomorphism exists. It identifies a circular use of the structure theorem.

Fable 04 place-separation and different assertions, and the R11 weighted
chart/deck degrees, are not used as foundations for this packet. The argument
works with the original affine-plane map and the ordinary pencil, so it does
not silently identify chart-cover degrees with Keller-sheet indices.

The Fable directory tree at the pinned SHA lists no files named
`check_r11_euler_criterion.py`, `check_r11_one_variable.py`, or
`check_r11_missing_line.py`, although notes 18-21 refer to those names. This
packet supplies its own actual checker; it does not claim those absent
checkers were run.

## Predictions and executed checks

Before execution, the notes and checker specified: the submersion control
has chi_generic=-1 and infinity jump 2; crossing components need the signed
vertex correction; the parabola radial correction is 3, including one missing
infinity point; local (e,k) characters have dimension e(k-1), trace (26), and
polynomial (28); the automorphism control satisfies all four inverse identities.

Executed from the local package root:

    python3 research/general-pq-carry-20260911/r12/09-euler-pencil/check_euler_pencil.py

Result: PASS, 337 exact assertions. Breakdown: inverse 6; submersion 9;
strata 7; pencil 10; monodromy 295; compactification 8; non-Keller control 2.
`check-results.json` records the actual stdout. The finite matrix ranges are
regression controls only; the general character proof is the fixed-locus
calculation of note 02. No computation searches for or proves JC2.

YAML parsing and graph dependency resolution passed (22 total nodes, including
four new R12 nodes). An initial diagnostic used the incorrect expected node
count 24 and stopped on that bookkeeping assertion; recounting gave 22 and
the corrected validation passed. No mathematical prediction was changed.

## Repository-wide gate caveat: NOT PASSED / NOT CLAIMED

At the pinned main, `scripts/gate.py` lines 43-58 use

    for n in data.get("nodes", []):
        ... n.get("execution", "") ...

but `docs/proof-graph.yaml` has a dictionary of nodes. Thus the loader iterates
strings and raises `AttributeError: 'str' object has no attribute 'get'`.
A local probe reproducing that exact iteration/get assumption gave this
exception. This is a schema probe, not a successful full repository gate run.
The full gate, proof-map rebuild and controller freeze have NOT been certified
by this worker. They remain integration requirements. The worker does not
rewrite shared gate infrastructure as part of the mathematical claim, and does
not label this packet PROVED HERE or register a fictitious PASS freeze.

## Remote scope and formalization handoff

Only the assigned worker branch is to be advanced. PLAN gets one worker
checkpoint, and the graph adds four exact-scope candidates without promoting
H9, H10 or INVERSE_THEOREM. No change to `jc2-formal` is made by this lane.

After independent paper review, useful formal targets are constructible
Euler integration, the normalized defect identity, the generic-line formula,
the local multiplicity inequality, section-to-Stein-degree-one, and the
integral cyclic-matrix character identity. The quoted topological/embedding
theorems must be explicit accepted interfaces, not mislabeled kernel proofs.
The still-OPEN global pencil-exclusion node must NOT become a hidden axiom of
an unrestricted JC2 theorem.
