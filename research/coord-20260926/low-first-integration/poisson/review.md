# Independent Poisson integration audit

## Freeze

- Base: `8d79d4c75b1371c08145689836c485408e20c8ab`
- Tracked worktree patch SHA-256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` (empty)
- The 15 report SHA-256 values and combined input digest are in `report-sha256.txt` and `freeze.txt` in this directory.
- Scope: the 7 polynomial-decoder reports, 7 noninvertibility-design reports, and the composite witness-scope-audit report (which records seven sub-audits). No candidate/shared-state files were edited.

## Verdict

**PASS, WITH SCOPE LIMITS; no first invalid bridge found.** The reports consistently distinguish the native surface map `(F,G)` from the decoded plane map `(F∘φ₂/2,G∘φ₂)`. None supplies a native mate. Nothing in these reports proves a JC2 counterexample or promotes a generic search template. The independent whole-family native-mate no-go is outside this packet and remains a separate premise/review.

## Independent symbolic oracle

Used exact SymPy polynomial identities over `Q[x,y]`; control mutation changed the second point from `(-1,0)` to `(-1,1)` for `N=(x²,xy)`.

- With `D=1+x²y`, `q=xD`, `w=D²`, `r=2y+x²y²`, the reduced surface identity `q²r-w(w-1)` is exactly zero.
- The computed Jacobian minors are `J(q,w)=2q²`, `J(q,r)=2(2w-1)`, and `J(w,r)=4qr`, matching twice the stipulated Poisson brackets. Thus the chain rule gives `J(F∘φ₂,G∘φ₂)=2{F,G}∘φ₂`; dividing the first component by 2 gives `J(P,Q)={F,G}∘φ₂`, with no residual factor.
- At `x=0`, the `(q,r)` minor is `2`; on `D=0` it is `-2`. Since `q=0` forces either `x=0,D=1` (so `w=1`) or `D=0` (so `w=0`), these charts cover the exceptional fiber. The first minor is nonzero on `q≠0`. The surface is smooth, so this verifies full rank/étaleness everywhere.
- Both specified points map exactly to `(1,1,0)`. The source points are distinct. Hence every decoded pair built from any fixed native `F,G` collides there; the factor `1/2` does not change equality. This proves decoded-map noninjectivity and failure of a polynomial inverse, not native-map noninjectivity.
- The image description in the reports is correct over `C`: for `w≠0,q≠0`, choose `D²=w`, `x=q/D`, `y=(D-1)D²/q²`; the relation recovers `r`. For `q=0,w=1`, take `x=0,y=r/2`. For `q=0,w=0,r≠0`, take `x²=-1/r,y=-1/x²`. The omitted points are exactly `(q,0,0)` for all `q`. In particular φ₂ is not surjective.
- The field-degree-two claim for φ₂ is consistent: in the function fields, `D²=w`, `x=q/D`, and `y=(D-1)D²/q²`. The Jacobian minor makes `q,w` algebraically independent; valuation at `w=0` shows `w` is not a square in `C(q,w)`. This is only the degree of φ₂, not of an arbitrary candidate map.
- Mutated negative control returned image difference `(0,-1)`, so the altered pair is correctly rejected as a collision certificate.

## Per-job integration dispositions

`DONE AT SCOPE` means the assigned limited obligation is supported. `NARROWED` and `BLOCKED` preserve the reports' explicit limits.

- `polynomial-decoder/affine-denominators`: **DONE AT SCOPE** for the displayed F and the distinct rational control; mate divisibility remains uncomputed because no mate is supplied.
- `polynomial-decoder/all-chart-membership`: **DONE AT SCOPE** for F; no conclusion about mate membership.
- `polynomial-decoder/decoder-controls`: **DONE AT SCOPE** for the pullback and separate pole control; control is not a mate.
- `polynomial-decoder/exceptional-decoder`: **DONE AT SCOPE** for decoder charts, image, and F membership; no mate behavior.
- `polynomial-decoder/jacobian-transfer`: **DONE AT SCOPE** for normalization/transfer identity; conditional on G, not a Keller pair.
- `polynomial-decoder/ring-injection`: **DONE AT SCOPE** by transfer of the prior B₂ injection; it is not fresh evidence for a different decoder and does not establish a mate.
- `polynomial-decoder/source-domain`: **DONE AT SCOPE** for the first coordinate P being polynomial; no second coordinate is supplied.
- `noninvertibility-design/algebraic-points`: **DONE AT SCOPE** for the exact rational decoded collision; no native-pair claim.
- `noninvertibility-design/certificate-compatibility`: **DONE AT SCOPE, CONDITIONAL** on any fixed native F,G; correctly notes the capsule itself did not derive the decoder/evaluations or supply a bracket-one pair.
- `noninvertibility-design/collision-design`: **DONE AT SCOPE** for the decoder-fiber witness; native collision remains a separate obligation.
- `noninvertibility-design/field-degree-design`: **DONE AT SCOPE** for φ₂'s degree and candidate-specific method; no degree for arbitrary F,G.
- `noninvertibility-design/inverse-obstruction`: **DONE AT SCOPE** for decoded-map inverse obstruction; no native noninvertibility or JC2 conclusion.
- `noninvertibility-design/negative-controls`: **DONE AT SCOPE** for the exact witness checker and its mutated control; no general Keller-map decision procedure.
- `noninvertibility-design/nonproperness-design`: **DONE AT SCOPE** for decoded noninjectivity; correctly makes no nonproperness claim.
The composite `witness-scope-audit/poisson-gate` report contains seven distinct sub-jobs:

- `source-integrity`: **DONE AT SCOPE** for the supplied P; whole-plane polynomial identity is direct.
- `plane-dimension`: **DONE AT SCOPE** for A²/B₂ and decoder rank/image; a second coordinate is absent.
- `characteristic-zero`: **DONE AT SCOPE** for the supplied C-coefficients and P.
- `family-novelty-scope`: **NARROWED** to recorded sparse-profile transformations; arbitrary `Aut(B₂)` equivalence and all exclusions are unresolved.
- `poisson-gate`: **BLOCKED ON MATE AND EXCLUSION SURVIVAL**; no native G with `{F,G}=1` is supplied.
- `nonzero-constant`: **PENDING G**; normalization is correct conditionally, but no bracket-one pair exists in the packet.
- `full-jacobian`: **PENDING G** for the two-coordinate map; exact chain-rule reduction to `{F,G}=1` is valid.

## Exact nonclaims / reopening input

No report proves existence of a bracket-one native mate, admits the asymmetric family, proves native `(F,G)` noninvertible, or proves nonproperness. The decoder collision cannot supply those claims because the two plane points represent the same native point. To reopen the blocked Poisson gate requires a concrete native `G` with a check of membership and `{F,G}=1`, or an exact candidate-specific obstruction; full admission also needs the remaining exclusion/orbit checks. Points outside this reviewed packet remain open.
