# Independent compact-orbit review

22 September 2026. Fresh Astra Low review; proof-audit skill.

VERDICT: PASS WITH SCOPE (INDEPENDENT-PASS-WITH-SCOPE).

REVIEWED SCOPE: On R=C[x,y,y^-1], the full actual reduced pole marking of
v=x gives M=C[u]/y for u=y²-x³, generating the source unit ideal. Every
affine fibre is connected, H=R/δR is torsion-free, and the nonzero compact
class e=[1/y] has literal orbit N≅C[u,u^-1]e. N is not finite and has zero
u-adic completion and zero image in the completion of H, whereas the
completion of H is nonzero. This refutes only the displayed implication
in the enlarged smooth affine category.

FIRST BAD BRIDGE: none.

## Provenance

Frozen base ac175fcebcbc6fe3acb0aca6195b57890360f42a.
Proof SHA256 43ecfb58de4ecf88152552396feb917dd2b428efafa318d2adbdeda00e2cc171.
Patch SHA256 4ec1cfaa185d705f169ebe7ffd7d3983429fbc53d1e04a7969fac07ca3c7082e.
All four packet hashes and all four dependency hashes in freeze.json were
independently checked and match. Shared checkout status and origin were
refreshed; no author file, authoritative state, index, commit or push changed.
Read current PLAN/frontier, the frozen proof and executable, the torsion
dictionary scoped review, and the principal-parts checkpoint. The example
has a self-contained proof; these contextual dependencies add no missing
hypothesis. Hash validation is provenance only.

## Reconstruction

The commuting derivations are the dual frame to du,dv; Ω=-2y dx∧dy is
invertible on this source. Thus ε descends and satisfies the connection
Leibniz rule. The generic cubic is smooth geometrically integral and genus
one. Its sole x-pole is infinity. Riemann–Roch gives one dimension for
ω(infinity), spanned by the holomorphic nonzero dx/y. The three omitted
finite branch points are not x-poles: they are not silently included in D.
Consequently W=K/y is the entire marked space, not a chosen line in a
larger D-marked space.

Every fibre is nonzero and integral: for c≠0, x³+c is nonsquare; for c=0,
the localized cusp is C[t,t^-1], x=t²,y=t³. Reducing a reduced rational
function of u at any denominator root proves K∩R=B, including the zero
fibre. Multiplication by the source unit y then proves the exact full
intersection M=B/y. The source ideal is R because y(1/y)=1.

On each fibre δx=1, so its rational constants are C in characteristic
zero. If (u-c)f=δg, reduction forces g to be a scalar modulo u-c, and
cancellation makes f exact. This proves literal torsion-freeness without
using a connection-finiteness theorem. The generic holomorphic differential
dx/y is not rationally exact: every pole of a primitive would create a
pole of its derivative, and a pole-free function on the proper curve is
constant. This proves e≠0, and that it comes from compact cohomology.

The initial global exact identity has the stated negative primitive sign.
Applying ε^n gives the all-n recurrence by Leibniz and commutation, with
coefficient n+1/6. All its constants are nonzero. Torsion-freeness embeds
H in H⊗K, where e is nonzero, so the orbit is literally the Laurent module
B[u^-1]e inside H. This is stronger than a generic equality and proves
nonfiniteness by unbounded negative u-exponents. It also proves uN=N,
N⊂u^kH for every k, and both claimed completion vanishings.

For b=x²/y² on the zero fibre, b dv=2dt/t. The cokernel identifies with
Laurent differentials modulo exact differentials because δ=(2t)^-1 d/dt.
A Laurent derivative has no t^-1 coefficient. Thus [b]≠0 in H/uH, and
the compatible reductions of this single element give a nonzero point
of the completion of H. There is no invalid assertion that completion
preserves an inclusion or that H is separated.

## Independent behavioral evidence

The author checker was replayed successfully; output is author-replay.json.
The separate oracle.py passed; output is oracle-results.json. Its main
oracle uses u=s^6, x=s²X, y=s³Y. The family becomes Y²=X³+1 and dx/y
becomes s^-1 dX/Y, so differentiation with respect to u gives -1/(6u).
This reconstructs the connection weight without copying the author's
exact-primitive recurrence. The scaling lift and fixed-x lift differ by
a fibre-tangent field, hence act equally on de Rham cohomology (their Lie
derivatives differ by an exact differential on a curve). The oracle also
checks the special Laurent residue 2 and rejects opposite signs and 1/5.
These exact Q computations are bounded evidence; the all-n and full-module
claims are proved algebraically above, not extrapolated from samples.

REPLACEMENT ARGUMENT: none needed.

CONDITIONAL SUFFIX THAT SURVIVES: The actual Keller finite-submodule
consumer remains intact. An actual-source producer must still establish
finiteness, rather than substitute vanishing completion and connectedness.

UNNECESSARY DEPENDENCIES: No general torsion dictionary, regular-singular
connection theorem, literature transfer, numerical computation or finite
search completeness is needed for this concrete control.

NON-CLAIMS: This carrier is not A²; y is a nonconstant source unit, and
the volume multiplier -2y is nonconstant. No actual plane Keller source
counterexample, whole-H formal triviality, arbitrary local formal condition,
full-source-puncture marking claim, inverse identity, universal orbit bound,
novelty or formal verification is established. The three-dimensional control
is not purportedly inverted or excluded.

REOPENING CONDITION: A changed carrier, marking, decisive recurrence, or
stronger formal condition requires a fresh adapter and review. The missing
original-plane and constant-volume hypotheses cannot be restored by this
control alone.

## Executable-only refresh

The author checker now defaults to a compact PASS line; --json exactly
reproduces the unchanged frozen results.json. Its refreshed SHA256 is
bb300494922ee144284cc0bc5e4d699c904374e939a5a6eb85b2e2896130795d.
All refreshed packet hashes match. The independent oracle likewise now
defaults to one line, while --json byte-reproduces its unchanged evidence.
Both default runs and both JSON runs passed. Proof and mathematical scope
are unchanged; this refresh does not constitute a new theorem review.
