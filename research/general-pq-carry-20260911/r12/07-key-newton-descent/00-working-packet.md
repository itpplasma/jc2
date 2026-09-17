# R12-07: dynamic key/Newton descent working packet

Date: 2026-09-16. Branch: `worker/r12-07-key-newton-descent-20260916`.
Base: `4e547206fa4cb54efb3dbe521851959da1bd8575` (main, fetched through GitHub).
Author: GPT-6 Astra Pro. Independent mathematical review: pending.

## Terminal claim

For EVERY hypothetical terminal nonautomorphism, construct an actual legal
marked Keller state transformation that decreases a well-founded invariant,
preserves the COMPLETE source equations and marks, and eventually reaches an
impossible base case. Both the pure-edge and exceptional sectors are included.
This is A-DESC, not merely termination of a formal Newton algorithm.

## Established inputs and their scope

Read the pinned AGENTS, PLAN, proof graph and R11 integration note; core notes
01 and 02; Astra-B note 01 (including its iteration, correction and anchoring
sections); Fable notes 05, 09 and 14, including the full strategy/fallback text.
The relevant R10 full-source directory was inspected for provenance. This is
not a claim that every file in these directories was independently reviewed.

* Core: original polynomial key K=A/c-y, A=(m P Q_x-n Q P_x)/kappa;
  V=B d_x-A d_y, div(V)=m+n, V(P)=mP, V(Q)=nQ.
* Terminal chart: x=A0(t)+z t^R, y=t^(-H), R-H=(m+n)D,
  c=H/D>0, maxdeg_t F=mD, maxdeg_t G=nD, maxdeg_t K<-H.
* Key top: d=alpha ell-1. Pure edge is proved in the source notes only when
  alpha>1 OR g_active>1. Do NOT silently include alpha=g_active=1.
* Astra-B: fixed-V correction has exact growing x degree; the leading radial
  inequality is automatic; the corrected successor bound is
  ell*(beta-alpha)+1 <= (m+n)*dT*(beta-alpha).
* Fable's monomial escape exclusion is usable at its actual scope. Its
  R11-09 Theorem 2.1's standalone row-leading calculation is REFUTED by
  note 01 here, not an established input. No counterexample to the complete
  hypothetical Keller/escape system is claimed.

## Results of this run, without promotion

1. A uniform counterexample family to the claimed first escape Newton step,
   and a corrected highest-weight-face theorem with a full coefficient decoder.
2. A genuine dynamic target-centering theorem: exact translation covariance,
   necessary and sufficient degree-lowering tests, and at most two strict
   degree drops on the general leading-key interface, including non-pure edges.
   Note 04 extends it to ALL low-weight shears Q -> Q+h(P), deg h<=floor(n/m),
   proves the entire finite affine key orbit and an exhaustive lowering test,
   and bounds strict descent by floor(n/m)+2 steps.
3. A direct full-Keller contradiction when the terminal key has x degree <=0.
4. Exact reasons that the centering theorem does not close A-DESC: nonresonant
   terminal degrees outside note 04's pivot set have no degree-lowering
   transformation in the entire low-weight target group; additional
   fixed-U1 re-marking must not be assumed; elementary source/target degree
   reduction and invariant different-length proposals do not fill the gap.

The universal A-DESC producer, H9, H10 and unrestricted JC2 remain OPEN.
No control in this packet is a polynomial Keller counterexample.

## First remaining gap

Starting at a low-weight-target-reduced key with d>=1 and
ell outside {n*dT} union {j*m*dT : 1<=j<=floor(n/m)+1}, construct a
DIFFERENT actual marked transformation
with a strictly decreasing measure, or exclude that state with the full
Keller equations. The pivot theorem includes the exceptional non-pure-edge sector; its nonresonant states remain open as well.
The fixed raw U1 moment/endpoint labels must be rebuilt and verified rather
than declared unchanged under target translation.

## Falsifiers and forbidden inferences

* A coefficient below the maximal Newton weight cannot be reconstructed from
  row-leading coefficients alone. The all-H family in 01 defeats that claim.
* Finite key support does not bound the support after transformations.
* Passing to a new Laurent coordinate ring is not original-plane descent.
* An isomorphism-invariant different or conductor cannot strictly decrease
  under an isomorphism of the complete objects.
* A legal transformation of the pair is not automatically an endomorphism of
  a fixed, numerically marked U1 fibre.
* AUTHOR PROOF is not PROVED HERE; finite regression is not universal proof.

## Check predictions before the packet run

The initial single exploratory control was already checked using SymPy before
this packet was written. The new checker will independently replay an all-H
sample, the repaired top-face formula, exact Laurent coefficient decoding,
target-centering covariance and pivot selection, a two-step control, the
x-independent base coefficient identity, illegal key substitutions, and
ordinary degree growth under elementary source/target shears. Sparse integer
Laurent arithmetic supplies an oracle separate from SymPy substitution.
The low-weight extension additionally tests the explicit triangular inverse,
complete key/form covariance and actual shear descent on Keller automorphisms
which deliberately fail the terminal radial hypothesis. All 496 checks passed.
All checks are regression checks for the written proofs, not terminal closure.

GitHub reads and writes use the connector. Only the assigned worker branch is
written. The complete repository integration/freeze gate is NOT claimed run;
this environment has the packet, not a full checkout. The packet checker and
SHA256 manifest are supplied for independent review and controller integration.
