# R10-05: global source class — research delivery

Branch: `worker/r10-05-global-source-class-20260915`.
Base main: `2eee20e8262c66033c8242ba76061f175d71436d`.
Date: 2026-09-15. Final research choice: FOLLOW THROUGH with the marked
primitive and complete-boundary invariants, not ordinary source cohomology.

**Unrestricted JC2, universal H9 and universal H10 are NOT proved by this
packet.** The ordinary/source-character model has precise falsifiers and
an all-face exactness theorem. A faithful marked replacement and a second
complete-boundary invariant are developed, with exact proofs, three
calibrations, a standalone replay and explicit terminal consumers.
All new mathematical statements remain AUTHOR PROOF pending independent
review. No repository proof-graph node or formal theorem was promoted.

## Main results

### 1. A universal face-source exactness theorem

Whenever the exact H6 auxiliary equation is

    W R E' - a R' E = -h R,

the normalized cyclic cover v^W=R satisfies

    d(E/v^a)=-(h/W) du/v^a.

Both sides have the SAME deck character. Thus this source differential is
already exact in its source character, not only after averaging. The first
defect coefficient C=-kappa R^(mn-m-n) E has the corresponding exact
integrating-factor primitive. This holds uniformly at the stated auxiliary
face scope and is not an extrapolation from H5. See 09.

It rules out identifying a nonzero ordinary de Rham class with that literal
face-source differential. It does NOT rule out a stronger class retaining
all original-plane marks and the permitted divisor of the primitive.

### 2. The correct geometric replacement retains the primitive image

For an effective infinity divisor D and an allowed homogeneous primitive
space W0 subset L(D), define

    E(D,W0)=H^0(Omega^1(D+S))/dW0.

There is an exact sequence

    0 -> L(D)/(W0+k) -> E(D,W0) -> E(D) -> 0,

and E(D) injects into the ordinary affine de Rham group. Exact source forms
can therefore carry an obstruction in the LEFT term, reflecting forbidden
primitive/descent modes even though their ordinary cohomology class is zero.
Affine shifts and the integral coefficient lattice must be retained. See 01.

### 3. The complete raw source has an exact saturated Rees criterion

Write all marks and all Jacobian rows as T g=b. For a verified diagonal
monomial homogenization H,b_R over A[X,Y],

    b in im(T)
      iff (XY)^N b_R in im(H) for some N.

Thus the faithful source class is in coker(H) modulo its XY-power torsion.
Neither an unsaturated initial class nor generic saturation proves source
survival on every coefficient fibre. Exact countercontrols are supplied,
including failure of saturation to commute with specialization. An affine
mark block also need not give a source class purely proportional to kappa.
See 05. Late R10-04 inspection found overlapping saturation work; it is
acknowledged as overlap, not double-counted progress.

### 4. A complete-boundary invariant with a proved JC2 consumer

For Q on the smooth projective P-generic fibre, let d be its degree, r the
number of poles, and sum over EVERY finite-value boundary point:

    B_fin(Q)=sum_(s at infinity, Q(s) finite) (e_s(Q)-1).

Then

    B_fin(Q)=2g-2+d+r.

The packet proves that C(P) is relatively algebraically closed in C(x,y)
and the generic fibre is geometrically integral, eliminating a possible
component/constant-field gap. Consequently

    B_fin(Q)=0  iff the Keller pair is a polynomial automorphism.

The forward direction passes through d=1 and an explicit elementary
coprime-pullback proof of polynomial inverse descent; all four inverse
identities are recovered. This is an exact universal criterion, NOT a proof
that B_fin vanishes. See 06a and 06b. Finite-value unramified boundary points
are not incorrectly deleted from the geometry.

### 5. A proved local-nilpotence consumer

If D=J(P,-)/kappa is locally nilpotent, finite slice/Taylor sums construct
the inverse. The proof identifies ker D=C[P] rather than assuming it, and
recovers all four terminal identities. The local-nilpotence hypothesis is
not proved from the source class. See 06.

## Calibration outcomes

| System | Exact outcome | What is not inferred |
|---|---|---|
| Corrected H5 | The dual a3-h3*a0=-kappa/9 kills the shared homogeneous vector (1,h3); it has a literal marked residue representation. The cyclic source form is exact; family A's source cover has genus one. | No claim that this is a nonzero ordinary H^1(O) class; full polar-image coverage remains at the R9-04 scope. |
| Bottom affine moment | M'=h*kappa*tau^q; five actual polynomial automorphisms realize its nonzero slope. The base is u, not the P-fibre. | Polynomiality does not imply M'=0; automorphism controls are not nontrivial-corner counterexamples. |
| B16, m0=0 | The Pell/norm conversion is exact but must retain the square equation and EVEN root descent. The class [1+4y] becomes a square on z^2=1+4y with the wrong root character. | No B16 emptiness result, no coverage of m0!=0, and no identification of its source b with kappa. |

A related all-M pole-budget theorem proves that an M-jet selector of one
of the two B16 sheets, with its only pole at infinity, has degree at least
2M-1. The explicit integrated Hermite polynomial attains the bound. The
selector's artificial pole cost is NOT imposed on Q without proof. See 03a.

## Exact replay

Run from any directory with Python 3 and SymPy installed:

    python check_calibrations.py

Observed outcome: **47 exact checks PASS**, with additional exact selector
degree assertions; SymPy 1.14.0, exit status 0. The execution log and scope
are in 07. No repository-wide gate, Lean check or independent referee run
was performed by this lane.

## Files

- 00-working-packet.md — starting hypothesis, predictions and falsifiers.
- 01-global-objects-and-exact-sequence.md — generic fibre, principal parts,
  marked primitive quotient and residue duals.
- 02-h5-calibration.md — source dual, residue formula and elliptic control.
- 03-bottom-moment-calibration.md — exact slope, base distinction and controls.
- 03a-sheet-selector-pole-budget.md — universal selector bounds and sharpness.
- 04-b16-calibration-and-character-descent.md — Pell identities and descent.
- 05-saturated-marked-source-complex.md — complete source and saturation.
- 06-implication-and-local-nilpotence.md — exact H9/H10 and inverse consumers.
- 06a-boundary-ramification-budget.md — global budget and birational bridge.
- 06b-generic-fibre-constant-field.md — discharges 06/06a's component caveat.
- 07-exact-test-results.md and check_calibrations.py — executable evidence.
- 08-literature-and-source-ledger.md — primary verification, overlap and
  source-access limits, including unresolved standalone passport fetches.
- 09-universal-face-character-exactness.md — all-face source exactness.

## The exact next universal obligation

The marked route must produce a separating dual of the COMPLETE permitted
primitive/source image in every relevant fibre, after legal torus
saturation, or a nonlinear character/descent exclusion for every surviving
linear fibre. The H5 covector is a scoped instance, not that universal dual.

The geometric route must identify every finite-value boundary ramification
place with the actual globally marked H9 contact data and force
B_fin(Q)=0. The generic-fibre component input is now proved in 06b; the
all-place contact identification and vanishing are not.

The stronger fully marked global-invariant hypothesis remains unresolved.
No statement in this packet turns a relaxed control, a formal primitive,
a source diagnostic, or a defining cokernel into a completed JC2 proof.
