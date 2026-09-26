# W16 mechanism in the complete proof path

2026-09-26. Bounded Astra author audit; consumer **W16_INTEGRALITY only**.
No graph promotion, new worker, Git mutation, or shared-state edit.
VERIFIED below means the live graph records independent passage at its exact
scope; AUTHOR means a frozen candidate still requiring fresh Luna review;
DISCOVERY means an actual mathematical implication has not been supplied.

## Critical chain and the first remaining gaps

Start with ONE actual polynomial Keller pair P,Q and its actual admitted
chart. Universal chart construction does not mean that this chart has the
selected q_chart=1,n=3,beta=s parameters. Conditional on that selected
carrier, the path is:

1. **VERIFIED:** retain the same-field intersection
   `I=C[s,t]∩C[u,z]`, `u=1/s,z=s³t+s`, and exact nonzero source J.
   `W16_GENERAL_N_EXACT_J_REDUCTION` gives the lawful leading-form/shear
   reduction; `W16_MOSKOWICZ_SOURCE_DEGREE_FILTER` removes its covered
   source-degree cases, leaving G≥3. Neither admits a different chart.
2. **VERIFIED:** on the delta=1 branch,
   `W16_STRICT_DELTA_ONE_EXACT_SYSTEM` and
   `W16_STRICT_DELTA_ONE_ODE_SHAPES` retain the full common-power,
   every Jacobian, and every membership row of the SAME finite P,Q.
   The ODE classification selects candidate root profiles, not source pairs.
3. **AUTHOR:** for square resonance, the complete power cancellation gives
   the source Euler field V(P)=hP,V(Q)=kQ and affine first component
   `U=A(s)t+b(s)`, with A constant or proportional to `(s−a)^4,(s−a)^6`.
   The imported constant and nested quartic proofs exclude those two
   profiles; their fresh review remains separate from the sextic argument.
4. **AUTHOR:** `euler-jumpstart.md` uses BOTH field membership tests AND
   V(z) membership, all five equilibrium strata, and all nonzero conditions
   to reduce the sextic case to weights {2,3} and one explicit field family.
   The legal linear normalization keeps a,e in the ORIGINAL chart; it
   does not identify that chart with a new standard one.
5. **AUTHOR:** `fisher-eigenfield-audit.md` embeds a stable polynomial
   subfield K=C(r,q) in L=C(x,t), with [L:K]=2, and writes
   `D=E+δ`, `E=2r∂r+3q∂q`, `δ=q∂r+6r²∂q`.
   Its uniform kernel/image proof gives K^D=C, hence L^V=C.
6. **AUTHOR conditional conclusion:** the actual ratio P³/Q² is V-constant
   and nonconstant when J(P,Q)≠0. This contradicts step 5. Therefore the
   selected sextic source profile is impossible if steps 3–5 pass review.
   Together with the separate constant/quartic results this would remove
   square resonance, not every delta=1 profile or every admitted W16 chart.

The first actionable gap on THIS chain is **review**, not another coefficient
search. The next branch-cover gaps are **assembly and new theorems**.
Removing this selected profile is progress toward W16_INTEGRALITY; it is
not a proof of literal reciprocal integrality or of that consumer as a whole.

The live route is explicitly
`W16: INVERSE_THEOREM requires ALL(W16_INTEGRALITY,W16_SCOPE_ASSEMBLY)`.
Both nodes remain OPEN. Scope assembly still must connect all actual charts
to a valid producer: uniform incompatibility, lawful descent, or the literal
u-integrality conclusion whose retained-reciprocal contradiction is reviewed.
Membership in the chart intersection alone does not produce that conclusion.

## A precise transferable lemma, with its proof boundary

**AUTHOR lemma: graded constant-field obstruction.** Let
`A=C[z1,…,zn]` have positive integer weights w_i, E its weighted Euler
derivation, and δ an EXACT homogeneous polynomial derivation of degree e.
Assume `0<e<min(w_i)`, and a homogeneous H of positive weight ν satisfies

    ker δ=C[H],       im δ ∩ C[H]={0}.                (G)

Then the only nonzero polynomial eigenfunctions of D=E+δ are cH^j,
of eigenvalue jν, j≥0; every polynomial Darboux cofactor is constant;
`Frac(A)^D=C`. This remains true for the constant field of every finite
algebraic extension on which D extends, since the constants C are closed.

Proof: D raises weighted degree by at most e. A polynomial Darboux cofactor
therefore has degree at most e, hence is constant. For an eigenpolynomial
with top weight d, the top equation makes its top part cH^j, d=jν.
The weight-d equation is `δf_(d−e)=(λ−d)cH^j`; (G) forces λ=d.
Subtract cH^j and repeat on the smaller top weight to prove uniqueness.
For a rational first integral in lowest terms, numerator and denominator
are polynomial Darboux factors with equal cofactor, hence proportional.
For a constant in a finite field extension, differentiating its monic
minimal polynomial makes all coefficients constants, so the element is in C.
This is the same proof mechanism as Fisher, with every generalization
hypothesis explicit; it is not a classification of other source profiles.

**Exact source-transfer gate.** In any proposed new application exhibit
the field tower `K0=Frac(A)⊂Lcover`, `[Lcover:K0]<∞`, and the inclusion
of the ORIGINAL source field in Lcover. Extend its actual Euler derivation
V and exhibit a nonzero rational c such that `D=cV` preserves K0 and
has precisely the graded form above. The source ratio P^k/Q^h is still
D-constant, so (G) gives the same contradiction. A rational time rescaling
is legitimate for this CONSTANT-FIELD argument; it does not transport
constant eigenvalues, divergence, or equilibrium spectra unchanged.

This gate can handle a finite q>1 cover without pretending that its native
ring is C[x,y]. It still requires the actual field tower and derivation,
not an unrelated rational surface or a synthesized collection of controls.
No such adapter for another admitted profile is proved by this note.

**Sharp scoped no-go for weakening the degree hypothesis.** Set
weights(r,q)=(2,3), δ=r²∂r, and D=(2r+r²)∂r+3q∂q.
Here ker δ=C[q] and im δ∩C[q]=0, but e=2=min weights. The polynomial
r has NONconstant cofactor 2+r, and
`q²(r+2)³/r³` is a nonconstant rational first integral. Direct exact
differentiation verified this single discriminator. Thus (G) without
the strict shift bound is insufficient. A leading graded approximation,
multiple unaccounted graded pieces, or a non-UFD native chart likewise
cannot silently replace the exact polynomial model in the lemma.

## Ownership and what remains after the square-profile reviews

| Gap type | Exact missing implication | Existing capsule owner |
|---|---|---|
| Review | Constant and nested quartic exclusions, each at its actual full-source scope | `W16/delta-one-survivor-lifts/square-resonance` |
| Review | Exhaustive source-field reduction, including degree-two and absent-equilibrium cases | `W16/sextic-global-euler/field-classification-review` |
| Review | Kernel/image lemma, rational constants and finite-extension source contradiction | `W16/sextic-global-euler/normalized-polynomial-eigenpair` |
| Assembly | Combine only passed profile scopes with the complete selected R/J/H system and both endpoints | `W16/delta-one-survivor-lifts/square-resonance`; exact-array companion `W16_REFILL/d1-obstruction-operator/membership-end-row-rank` |
| Review | Other imported uniform candidates, rather than rediscovering their row calculations | `W16/delta-one-survivor-lifts/simple-root`, `quintic-root`, `quintic-simple`, `two-cubic-roots` |
| Repair | Corrected nonzero-epsilon [4,1,1] first layer must extend to all same-pair rows | `W16/delta-one-survivor-lifts/quartic-two-simple` |
| New theorem | Remaining nonzero-c2 [3,1] full-pair branch beyond the reviewed one-bottom-zero exclusion | `W16/strict-delta-one/strict-membership` |
| New theorem | Delta≥2: exactness/resonance controls to uniform finite polynomial termination with nonzero J | `W16/strict-delayed/delay-bound`, `strict-tail-control`; `W16_REFILL/delayed-cohomology-return/row-return-semigroup` |
| Assembly / new theorem; external handoff | Actual q>1 field/source adapter and full-source exclusion, retaining complete beta support | `W16_REFILL/boundary-prime-count/leading-form-bounds-at-r1` under **W16_SCOPE_ASSEMBLY**, not this controller |
| Assembly / new theorem; external handoff | Universal coverage and literal-ring reciprocal endpoint, beyond any selected-chart exclusion | `W16_SCOPE_ASSEMBLY`; existing `W16/chart-coverage` and `W16/uniform-chart-exact-j` packages |

These are different gaps. Reviewed simple-root/nonresonant-line and
one-bottom-zero exclusions already stand in the graph at their stated
scopes; they do not eliminate the remaining rows by analogy. q>1 native
degrees cannot be substituted for source degrees. The reviewed common
frame/Kummer construction is available and should not be rebuilt.

## Last high-value path check and bounded next action

The useful broader path is **source first integral versus graded
nonintegrability**, not another weight-six eigenspace census. It removes
the need to construct source eigenfunctions once a faithful field model is
derived. For other q=1 profiles, attach that adapter test to their existing
profile owner only after reviewing any existing exclusion. For delta≥2,
deriving an exact one-shift model is itself a new theorem; top-row resemblance
does not supply it. For q>1, hand the precise field-transfer gate to the
existing scope owner with every field/prime mark retained.

No new capsule is needed now. The generic lemma can be reviewed as the
explicit reusable statement behind `normalized-polynomial-eigenpair`;
actual new-profile adapters remain owned by the existing capsules above.
No extra bank expansion, generic cluster spectrum survey, or finite-prefix
extension has a new information target on the completed Fisher mechanism.

**First falsifier:** attack the first source-field inclusion or derivation
identity before testing (G); then try to exhibit a missed homogeneous kernel
element, an image in C[H], or a nonconstant Darboux cofactor. Include the
e=min(weights) control above. A fixed-degree eigenspace search cannot pass
the universal gate.
**Stop rule:** one exact failed adapter plus one substantive repair decides
that proposed transfer. If both fail, record the specific no-go and preserve
the conditional lemma. If the existing square/Fisher reviews pass, integrate
those exact branches once and stop their discovery jobs. Continue only at
a named unproved implication in the table; do not infer near-complete JC2.

Sources: live `proof_context.py status` and the named public job capsules;
`docs/proof-graph.yaml` W16 route and scoped statuses; lead-synthesis rules;
the frozen `replenishment/euler-jumpstart.md` and
`replenishment/fisher-eigenfield-audit.md` packets. All proposed transfers
and the generalized lemma above remain author evidence, not graph facts.
