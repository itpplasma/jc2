# R16-G1 handoff and executed evidence

Date: 2026-09-16. Assigned branch: worker/r16-g1-finite-end-ramification-20260916.
Repository: itpplasma/jc2. This is a worker handoff, not a replacement for PLAN.md.

## Terminal verdict: OPEN

FE has not been proved. No polynomial Keller counterexample is constructed.
The delivered outcome is the prompt's falsifier mode: exact original-plane
ramified controls, the precise failed global gluing, and polynomial approximants
that preserve ramification through arbitrary prescribed finite base thickenings.
The FE-to-four-inverse consumer is complete but expressly conditional on FE.
All new proofs are AUTHOR-PROOF; independent mathematical review is pending.

## Results and dependency boundaries

01-original-plane-ramified-gluing.md gives P=x+x^(e+1)y for every e>=1,
its exact rational slice, true original uniformizer z=1/x, actual end index e,
local different/trace dual, and a two-open cover of the entire ORIGINAL A2
with exact regular primitives whose difference is 1/(e P^e). The explicit
component coefficient is (1/e,0), and the unit class has annihilator (P^e).
For e>1 a valuation argument excludes polynomializing the rational pair by
any dominant rational source substitution. At e=1 that last obstruction
vanishes and the displayed rational inverse supplies the sharp control.

02-polynomial-jets-with-ramified-ends.md supplies literal Hermite-CRT
polynomials with J(P,Q_N)=1 modulo P^N, coherent in N, while the original
generic fibre retains a finite Q_N-valued end of exact index e. It extends
to ANY nonconstant b(P), simultaneously prescribing all of its fibre jets.
The completed primitive along P=0 is exact but does not algebraize to A.
No same global polynomial satisfies the constant Jacobian identity.

03-arbitrary-end-and-complete-fe-consumer.md derives the native equation
Q_t=kappa*a*t^(-a-1)Y_p at an arbitrary true completed uniformizer, including
the exact first transverse coefficient. It then proves geometric generic
integrality, the defect identity, the FE-to-degree-one implication, UFD
denominator cancellation, and all four inverse identities separately.
Finite holes are removed ONLY after polynomial inverse assembly, not merely
from Riemann-Hurwitz.

The general component-principal-part/torsion theorem, finite-jet invisibility
of torsion, and the e=1 rational control are already present in the read
packets. They are not counted as new general theorems. Nor is an equality
between end ramification and affine pole order claimed universally; the
prior arbitrary-genus controls already prohibit that inference.

## The actual next global condition

For a polynomial submersion admitting a rational slice, prove that an e>1
finite missing end forces a NONDIAGONAL affine polar coefficient at some
finite P-value. The general descent criterion is already available. What is
missing is production of that nonzero coefficient for arbitrary P, not its
interpretation once found. Here the coefficient is produced explicitly only
for the all-e control family. For a genuine polynomial Keller Q the affine
polar class is zero to begin with; asserting it is nonzero would assume the
target theorem. Additional finite jet checks cannot establish the implication.

## Startup and read provenance

Current refs were fetched through the authorized GitHub connector. The named
worker branch was initially absent and was created from main. Main was read
and then refreshed before mathematical publication; both observations gave
9da00616268507be84b6c548bdf1ef222c43dde5. Main, max, sibling refs, the dashboard,
and the terminal proof graph were not written or promoted.

Read from main: AGENTS.md, PLAN.md, docs/proof-graph.yaml,
docs/r15-integration-20260916.md.

Mathematical packet reads at pinned heads:

- R15-P1 b91484183ef88ad999f395a528b1a02dda18b2c6:
  00-working-packet; 01-original-source-local-cancellation;
  02-individual-transverse-residue-image; 03-higher-moments-and-pole-ladders;
  04-original-field-eigenfunction-guard; 05-degree-one-and-four-inverse-assembly;
  STATUS.md.
- R15-P2 2fd3e4eb3de015eceb3ce58624512eb6134c6e3a:
  01-fixed-model; 02-divisor-and-puncture-theorem; 03-index-and-exit-balance;
  04-forced-minimal-resolution-control;
  05-finite-image-pivot-and-terminal-consumer; STATUS.md.
- U2 continuation 041f533d5d13027f2395a35e04ce250125de9e8d:
  all seven mathematical notes 00-frontier through
  06-arbitrary-repeated-block-critical-theorem, including the global
  extension, mixed-subring, square-face and all-power one-row theorems.
- One-shot boundary/cokernel 22d4f70d076d5e85e0618c957a982adfb118cffd:
  02-actual-finite-end-order; 03-torsion-classification;
  04-universal-plane-torsion-module; 04-arbitrary-genus-rational-controls;
  04-exact-rational-saturation, under research/oneshot-continuation-20260916.

These are mathematical reads, not claims to have replayed upstream scripts.
The unrelated one-shot Pluecker separator files were not used for G1.
The external curve theorem was verified in the primary Stacks Project HTML:
Section 53.12, tag 0C1B; Lemma 53.12.2, tag 0C1D. No unverified PDF theorem
or new literature classification is imported into these G1 proofs.

## Executed checks

From this directory, with SymPy 1.14.0 installed:

    python scripts/check_finite_end.py > results.json

Actual result: exit 0, 1546 exact assertions PASS, Python 3.13.5 / SymPy 1.14.0.
The output separates native identities, original-fibre substitutions,
component values, different/trace duals, good-fibre and bad-fibre jets,
arbitrary-base CRT, Riemann-Hurwitz arithmetic, rational-pullback valuations,
and 60 Jacobian/four-inverse checks on composed-shear controls.

Independent implementation oracles include integer binomial convolution,
rational coefficient recurrence, multiplication-matrix traces, and native
Jacobian differentiation versus the derived univariate differential operator.
Finite ranges are regression evidence, not proofs of all-index statements.
No full repository checkout/gate, Lean build, independent referee review,
Gate-F promotion, or unrestricted JC2 claim is made.

Executed script SHA256:
d26cc85ecf2f1046d39152d07db520189d9061defb61255c111a037b656af7db

The fetched GitHub blob SHA equals the locally computed git-blob SHA:
ed197c5a3e8b3f297450ab4757e65552578af00d

All three locally retained proof notes also match the fetched GitHub blobs:
01: 090d53739b5679d469a36caec21629c72223e4ba
02: a32cd493628527fde33179a449ea25be25aeb5c7
03: fc62e7fc9bccd54b616822bb42174c4a1a3061bf

The initial prediction was committed in 00-working-packet before computation.
The stronger Hermite-CRT prediction was additionally recorded locally before
its first exact execution; it is included as NEW-PREDICTION.md in the artifact
archive. No earlier remote commit of that extra prediction is claimed.

## Pushed checkpoints before this handoff

77df743d38165f0c477c46dfddce446df287be78 -- initial working packet and predictions
357517d5f19ddf26f4510bb3b83c8d662a12907f -- exact ramified gluing and annihilator
a517ce77c5ac5cb5eced9559470d812ed62d38dd -- polynomial jets and formal primitive
e5c40a5cc15d5e17e62c2b2d34e0e78a99192134 -- arbitrary end and full FE consumer
3d7cbf14092879262c69d29b1c2bec3ed126b0e6 -- exact checker
55f033020937e29c31b046cbd2ef50b683f7a927 -- executed results

These are actual commits written to the assigned remote branch through the
connector, not unpushed local commits. No force update or main integration
was performed. This handoff is itself committed as the final checkpoint.
