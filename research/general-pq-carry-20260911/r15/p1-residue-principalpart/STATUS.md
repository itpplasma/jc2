# R15-P1 checkpoint: actual residue image and falsified local closers

2026-09-16. Owner: GPT-6 Astra Pro.
Assigned branch: `worker/r15-p1-residue-principalpart-20260916`.
Live dashboard: `PLAN.md`; this file is the requested local handoff, not a
replacement project dashboard.

## Terminal verdict

**The requested unrestricted original-degree-one theorem is NOT proved.**
No actual prepared opposite-endpoint/source contradiction has been obtained.
No polynomial Keller counterexample is constructed. The four-inverse
assembly is proved with its degree-one input explicitly conditional;
all four identities are unconditional on the stated composed-shear controls.

## Delivered mathematical results

- **LC, AUTHOR-PROOF:** on the actual individual missing-place module,
  the cokernel of d:PP(s)->PP_Omega(s) is exactly the one-dimensional
  ordinary residue. Higher principal-part coefficients cannot replace
  a zero residue as unrestricted native-column annihilators. At finite-Q
  punctures the source differential dQ is regular.
- **TS/DI/RI/BV, AUTHOR-PROOF:** the literal native identity
  `f=D_P(P_x integral_x f)+D_Q(Q_x integral_x f)` makes the transverse
  derivative surjective on EACH original E-valued residue image. That
  image equals the complete derivative saturation Gamma^P of the
  normalization of E over C[P]. The normalization is C[z_v], and both
  boundary values P_v(z_v),Q_v(z_v) are polynomial. A hypothetical finite-P
  pole of Q_v gives an explicit nonzero integral-character Laurent
  coefficient from powers of an actual polynomial simple-pole
  representative, while the native primitive identity forces it to zero.
  This is a produced placewise contradiction at that exact scope.
- **HM, AUTHOR-PROOF / NEGATIVE CONTROL:** all higher moments satisfy
  `M_l(D_Q f)=-l M_(l-1)(f)`,
  `M_l(D_P f)=D M_l(f)+l(D q_v)M_(l-1)(f)`, and
  `M_l(Q f)=q_v M_l(f)+M_(l+1)(f)`.
  These identities retain the lower term that cancels the apparent
  transverse obstruction. Actual polynomial iterates produce unbounded
  higher jets. If deg(P_v)=d_v>1 the finite-P residue-lattice growth is
  exactly r(d_v-1); finite many punctures does not prove coherence.
- **Eigenfunction guard, NEGATIVE CONTROL:** P=x,Q=y with
  h=z^2+1,k=z^3+(3/2)z, x=tau^-2 h,y=tau^-3 k has an exact normalized
  auxiliary Euler eigenfunction tau, but it is not in the original
  C(x,y). The reviewed R12-05 theorem is retained at original-field,
  same-pair scope; no stronger target-descent condition is imposed.
- **Four-inverse assembly, CONDITIONAL:** elementary coprime-pullback
  denominator cancellation constructs polynomial A,B from field degree
  one and proves all four identities separately. This is not counted as
  production of that missing hypothesis.

No novelty priority is asserted for polynomial parametrizability of
boundary curves. All new proofs require independent review before
promotion. No coefficient scheme is reduced; field-valued results are
stated on specified actual field fibres only. No claim covers nilpotent
coefficient schemes by an unproved base-change argument.

## Files and exact evidence

`00-working-packet.md` records pins and startup scope.
`01-original-source-local-cancellation.md` gives the exact generic fibre,
individual-place module, native map and cancellation theorem.
`02-individual-transverse-residue-image.md` gives the original-source
transverse preimage, exact residue image and polynomial-boundary proof.
`03-higher-moments-and-pole-ladders.md` gives the all-depth moment action
and the precise failed pole-bounding mechanism.
`04-original-field-eigenfunction-guard.md` gives the same-pair control.
`05-degree-one-and-four-inverse-assembly.md` contains the conditional
assembly and its explicit unconditional inverse family.

Commands, all exit 0 under Python 3.13.5 / SymPy 1.14.0:

    python check_local.py > local-results.json              # 2495
    python check_transverse.py > transverse-results.json    # 6558
    python check_eigen_inverse.py > eigen-inverse-results.json # 221

Total: **9274 exact assertions PASS**. Hashes and scope are in
`evidence.json`. Independent symbolic/arithmetical oracles and deliberate
failed-inference controls are included; no finite test range is promoted
to an unbounded proof. No full repository gate, Lean build, independent
review, frozen registry registration or Gate-F promotion is claimed.

## Pushed checkpoints and reconciliation

- `2a7d449a1490759ecbffe709405ad92c6b3c442f`: pinned working packet.
- `4fe5b2462a9d766400a5f3d0e77877c318ced342`: local cancellation and controls.
- `02904ef72f325c1abf6949a2e0dc3e0ef99e64c5`: exact individual residue image
  and the finite-P boundary pole contradiction.
- `b8a46cfb3f7c4b8918cb82e14d3c49e6cb6c2d6f`: complete higher-moment action
  and unbounded native jet production.

The final evidence/guard checkpoint additionally preserves observed main
`8a158d04581df2afe0de7ee6451f6f9118399422` as a merge parent. Its only
changes from main `2918f53dd669cb0c0dabb99a2375e3bd8958d2f0` are five PLAN
status lines for X1; they are preserved verbatim. The entire inherited C0
PLAN text is retained byte-for-byte (Git blob
`9195f16526b63a7582828e54432e1a7705fd1e99`). Only the assigned remote ref
is advanced, without force. Main and sibling refs are untouched.

## Integration restriction

The positive result excludes finite-P poles of boundary value functions;
it does not exclude a puncture with a ramified polynomial P-projection.
The new residue-image and moment equations have not been connected to a
noncancellable coefficient of the complete prepared opposite endpoint.
That is an actual unproved step, not a theorem being imported under a new
name. The terminal graph must not be closed from this packet.
