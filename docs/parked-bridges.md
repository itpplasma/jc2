# Refuted or parked bridges

Moved verbatim from `PLAN.md` Section 3 on 12 December 2026. New entries go into the proof graph and their packets.


None of these excludes a Keller profile; each records why an argument cannot be
completed from the stated input alone. Reopen only with a changed premise.

| Bridge | Outcome | Status | Source |
|---|---|---|---|
| Stafford certificates as a surjectivity producer | exist inside the image algebra B of every Keller pair; refuted | author-only (direct identity) | [Stafford intake §1](docs/generalized-stafford-intake-20261021.md) |
| Cyclicity of the vacuum defect M_t | holonomic, so cyclic for every mu; cannot separate mu=1 | author-only | [Stafford intake §1](docs/generalized-stafford-intake-20261021.md) |
| Generalized-Stafford fixed-anchor gluing via cancellation-parameter compatibility | the proposed falsifier has no common-frame target: no source automorphism makes both coordinates regular at a missing prime; v(X-F(Y))=v(X)<0 in a mixed frame | author-only; parked | [Stafford intake §3](docs/generalized-stafford-intake-20261021.md), [pole-ratio test](research/experiments/source-first/pole-ratio-compatibility-20261021/result.md) |
| Polar identity G_X H_Y=kappa mod G_Y plus nonsingularity | realized by a non-Keller degree-eight pair with a mixed-sign index-one missing prime | reviewed | [polar unit realizability](research/experiments/cross-library/polar-unit-realizability-20261007/result.md) |
| Second grading on the polar quotient | natural Hamiltonians do not act, even for two-shear automorphisms | reviewed | [second-grading screen](research/experiments/source-first/polar-second-grading-screen-20261007/result.md) |
| Unsigned off-fibre critical budget | refuted on non-Keller hosts | reviewed (packet review.md; no graph node) | [off-fibre budget](research/experiments/cross-library/off-fibre-critical-budget-20261005/result.md) |
| Positive Hamiltonian degree alone removes affine poles | negative-sum resonant pole survives | reviewed | [frontier](research/experiments/source-first/balanced-missing-prime-exclusion-20261007/frontier.md) |
| Degree-frontier casework beyond 125 | no literature list, finite-only method; not a route to JC2 | parked (work decision) | [degree packet](research/experiments/source-first/degree-72-108-attack-20261021/result.md), [Helali transfer](research/experiments/cross-library/helali-72-108-intake-20261021/transfer.md) |
| Gaussian energy, moments, compactness, density; frame/Rees commutators | detectors without a source producer | parked | [early rejection](docs/early-rejection-20261005.md) |
| Blind B1-B4 (resultant branch ODE, \(h=0\) weighted top, generic-fiber Hurwitz, \(L^{2D}\) dyadic area) | B1 realized to all finite orders by §4 controls (`W16_RESULTANT_DIRECT_MONICITY_NOGO`); B2 \(h=0\) forces \(y\mid J\), \(h\ne0\) is `C2`/§4; B3 duplicate of `F10`/`G1-G3`; B4 slice area \(\asymp T^{-2-2e/m}\) is a pure detector (`early-rejection`) | author-only; parked | [Blind B1-B4](docs/lane-20261212-blind-B1-B4.md) |
| Blind2 B1-B3 (twisted quotient \(A[t]/(1-tD)\), boundary-tree numerics for dicriticals, constant chord direction) | B1: \(\ker(E|_M)=0\) for every Keller pair, cokernel equivalent to \(b_1\)(generic \(P\)-fibre)=0. B2 refuted: Orevkov's \(\mu=21\) immersion has a dicritical and meets every numerical and pencil condition. B3: constant direction forces emptiness (dimension-free lemma), and \((x^2,y/(2x))\) on \(x\ne0\) has every local property used | author-only | [lane](docs/lane-20261212-blind2-B1-B3.md) |
| Idea reservoirs: 36 live-bank formulations and 202 archived (168 BP23/external proposals, 19 ledger, 15 U21; 47 groups) | zero admissions | author-only screens | [live rescreen](research/experiments/source-first/idea-reservoir-rescreen-20261021/result.md), [archived rescreen](research/experiments/source-first/archived-idea-banks-rescreen-20261021/result.md) |

Lesson (21 Oct): the archived September library holds reviewed restrictions
missing from this dashboard (Theorem B rediscovered R30_NATIVE_TR_KELLER_UNIT_COORDINATE_RESTRICTION).
Before any new exclusion is claimed, search the archived graph at c63b7036
(`git show c63b7036:docs/proof-graph.yaml`) as well as the live one.

Unconditional realization ([Theorem A](research/experiments/source-first/unconditional-realization-20261021/result.md),
author-only): actual non-Keller maps realize every mixed pair (-M,a), including
gcd(M,a)>1, every e>=max(1,a-M+2), line image, f=1, any finite Keller order.
So finite-data arguments at those profiles are refuted unconditionally; the
gap e=a-M+1 with gcd>1, f>1, non-line images, several primes and W remain open.

Reciprocity ledger ([packet](research/experiments/source-first/reciprocity-ledger-20261021/result.md),
author-only): in one plane pencil, `chi(C)=2-(d-1)(d-2)+2Delta_inf-r=mu-R_aff-B`
holds exactly; plane adjunction fails for the three-variable map, so this is
plane-specific, but it gives no new restriction. The slack is the infinity
compensation `Theta=2Delta_inf-r`: singularity deltas and branches of the
level curves at infinity. This is the same object that the earlier
Camacho-Sad relation ([obstructions](docs/obstructions.md), "missing datum")
needed: the resolved boundary of the source plane at infinity.

Final round (21 Oct, author-only):
- [Parshin/foliation ledger](research/experiments/source-first/parshin-infinity-ledger-20261021/result.md):
  parked. Marked logarithmic residues reduce to principal-divisor identities;
  at a mixed E they give `M E^2 = sum of v_D(x) over adjacent D`, and that
  adjacent pole sum is uncontrolled. Coupled Camacho-Sad differences take both
  signs even on a genuine automorphism. Theta on controls: G0 9, polar 6,
  automorphisms 5 and 11; no new bound.
- [Residue-curve function field](research/experiments/source-first/residue-curve-function-field-20261021/result.md):
  non-Keller cusp families realize every sharp profile e=a-M+1 with a>M,
  including gcd(M,a)>1, to any finite order. Claimed restriction for any
  polynomial map with J(E)=kappa: at the sharp layer with gcd(M,a)>1 and a>M the
  boundary image is singular at a source-determined point (so line images are
  excluded); now independently reconstructed and merged as PR #38 (row in
  section 2). Hypothesis: with the archived Orevkov 5.2 adapter (ell=e gives a
  smooth image branch) the local fibre length over gamma(0) must differ from e.

Log BMY ([packet](research/experiments/source-first/adjacent-pole-sum-bmy-20261021/result.md),
author-only; primary PDFs moved to `literature/`): unweighted logarithmic BMY is
proportional on the actual cover (K+B pulls back exactly; square and Euler
number both scale by mu), so it bounds neither the adjacent pole sum nor Theta.
Parked. Open: fractional-boundary (orbifold) versions, where retained sheets
over S_F, which the meridian fixes, break proportionality.

Orbifold BMY ([packet](research/experiments/source-first/orbifold-bmy-retained-sheets-20261021/result.md),
author-only): crepant fractional pullback is still proportional; raising
missing coefficients to one gives a nonproportional inequality with
retained-sheet and marked-intersection corrections, but every affine-lc
standard weight leaves positive slack for all sheet counts allowed by the
plane Euler relation. No profile excluded. It also found that archived
`w4r2/proof.md:57` wrongly asserts cubic T_(2/3) effectivity (a nef divisor
has intersection -1 there); that packet's local fold identity stands.

Marked branch ([packet](research/experiments/source-first/marked-singularity-fibre-length-20261021/result.md),
author-only, review pending): strengthens PR #38 from the curve to the selected
branch: the branch through gamma(0) is singular, the normalizer germ there is
A_(d-1) (zs=t^d), and the local fibre length satisfies ell>=e*k+1>e. Removes
for example (M,a,e)=(2,6,5) with a marked node. The case (a-M)/d=1 was already
archived (R30_Y2_MAXIMAL_CYCLIC_INDEX_BOUND) and is credited.

No-go kill audit ([classification](research/experiments/source-first/nogo-kill-classification-20261021/result.md),
author-only, 350 exact checks): of 107 items (PLAN rows, 36 live formulations,
47 archived groups covering 202 IDs, early-rejection and Stafford entries), the
local-realization no-go kills NO additional idea: 67 were already dead for
recorded reasons and 40 use exact or global input (exact germs or mates,
literal-ring descent, degree bounds, infinity data, coupled places) that the
section-5 families do not reach. All reviewed theorems pass the consistency gate.
The repository's open ideas are therefore not finite-local; the gap is the
global input itself.

### Discriminant of the forced coordinate · 11 December

Parked. The discriminant of the C23 forced coordinate over ℂ(P,Q) reproduces
the genus formula and leaves the collision term free. Its by-product, that
output degrees on every affine line are k_L (r,s) with r:s = deg P : deg Q,
follows from the Jacobian identity alone and holds for automorphisms, so it
removes no source. [Proof and automorphism test](research/experiments/cross-library/line-degree-ratio-20261211/result.md)
