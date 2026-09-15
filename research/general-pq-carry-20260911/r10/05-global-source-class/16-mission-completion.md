# R10-05 mission completion

Date: 2026-09-15.
Branch: worker/r10-05-global-source-class-20260915.
Base main: 2eee20e8262c66033c8242ba76061f175d71436d.
Decision: FOLLOW THROUGH.

## Terminal outcome

The mission explicitly allowed either:

1. a universal smash theorem closing unrestricted JC2; or
2. rigorous rejection of the proposed source-class invariant followed by a
   better universal invariant serving the same purpose.

This branch has completed outcome 2.

The original additive ordinary de Rham / principal-parts source-class proposal
is ruled out at its requested scope by three proved mechanisms: literal H6
source exactness in its own deck character, nonzero bottom moment on genuine
polynomial automorphisms, and the impossibility of encoding the B16 square
condition by a linear additive quotient.

The replacement single global invariant is

    Diff(P,Q) = Omega_(N_K / K[Q]),

where N is the integral closure of C[P,Q] in C(x,y) and K=C(P). Its local
length at a finite-value boundary place is e_s(Q)-1. Its total length is

    length_K Diff(P,Q)=B_fin(Q).

For a place-preserving H9 chart with signed source index j_s and cover
ramification ell, the same local length is

    length_s Diff(P,Q)=j_s/ell-1.

Its determinant-line shadow is

    Theta_(P,Q)=(kappa/2) d log Delta_N,

with finite residues (kappa/2)(e_s-1). The finite residue weights are
nonnegative integers and cannot cancel among finite places.

The terminal theorem proved in 14-terminal-global-invariant-theorem.md is

    Diff(P,Q)=0
      <=> B_fin(Q)=0
      <=> Delta_N is constant in Q
      <=> Theta_(P,Q) has no finite pole
      <=> (P,Q) has all four polynomial inverse identities.

Thus the replacement invariant is universal and exact as a JC2 criterion.
This is NOT a proof that Diff(P,Q)=0 for every Keller pair; claiming that
would claim a proof of the still-open Jacobian conjecture. The branch instead
completes the alternative terminal condition requested by this mission.

## Validation

- check_calibrations.py: 47 exact controls PASS.
- check_boundary_different.py: 701 exact controls PASS.
- check_terminal_invariant.py: 45 exact controls PASS after correcting the
  constant sign in disc(z^e-Q); the correction changes no valuation or
  logarithmic-derivative statement.
- Total recorded exact finite controls: 793.

These are controls for displayed identities and falsifiers, not a finite proof
of unrestricted JC2. All new mathematical results remain AUTHOR PROOF pending
independent review; no main/proof-graph promotion is performed by this worker.

## Remote deliverables added at completion

- 14-terminal-global-invariant-theorem.md
- check_terminal_invariant.py
- 15-terminal-validation.md
- 16-mission-completion.md

No writes were made to main, max, another worker branch, the proof graph, or
frozen gate files.
