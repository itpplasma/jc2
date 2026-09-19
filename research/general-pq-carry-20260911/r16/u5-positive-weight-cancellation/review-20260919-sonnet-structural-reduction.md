Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

# Cross-model review: R16_U5_STRUCTURAL_REDUCTION

Date: 19 September 2026. Reviewer: Claude Sonnet 5, cross-model independent
review per PLAN.md "Review policy". This supplements, and does not replace,
the Luna Max review in `research/general-pq-carry-20260911/r16/c0-terminal-referee/terminal-status.md`
(read at authoring commit `ddb63071eacdfc62be91e781262de0c373500e26`, checkpoint 7;
the file has since moved on to checkpoint 21 content).

## Frozen inputs

- Worktree: rebased onto `origin/main` at `8cdff2e071...` (branch
  `task/review-rns-reductions-sonnet-20260919`).
- Node statement/result (docs/proof-graph.yaml): "...positive faces glue to
  one polynomial boundary root, the full nonlinear defect is retained, the
  ordinary leading form has at most two lines with unequal multiplicities in
  the two-line case, and every guarded unequal nonmonomial face admits a
  legal degree-lowering source shear... exact surviving minimal form is
  P=H^r+U, Q=beta H^s+V with H=x^u*y^v, u,v>0 unequal, coprime r,s>1."
- `01-positive-newton-fan.md` sha256 `80830fff...855b23e8`
- `02-common-power-to-divisibility.md` sha256 `83bd3d44...16b9888b03`
- `03-first-lower-jacobian-row.md` sha256 `ff1e1709...5566b6`
- `05-terminal-descent.md` sha256 `eeefb8c0...53fc6b376485`
- `07-radial-resonance-certificate.md` sha256 `bf2ac131...53f215a26f3e`
  (NOT in node `files:`; see Finding 1)
- `09-unequal-weight-face-certificate.md` sha256 `7d789873...5f258f9`
  (NOT in node `files:`; see Finding 1)
- `check_u5.py` sha256 `a8aab553...605ee874756d`,
  `check_weighted_faces.py` sha256 `00a42cfe...b47358b2a6a85`
- `../jc2-formal` HEAD `91c53b7985ce2ff4a60aee9c08f51af09d7b68c8`;
  `rns_hard_core` node in `docs/proof-graph.yaml` there.

## 1. Where I agree with the Luna review, and where I looked separately

Luna's checkpoint-7 entry independently reconstructed all four listed
structural claims (equivalence with degree divisibility, coherent boundary
root, radial leading-line restriction, guarded source shear) and 41 exact
SymPy assertions of its own, plus the supplementary square-free (2,3)
exclusion. I agree with INDEPENDENT-PASS for each of the four claims at
their stated scope. I did not repeat Luna's residue/valuation replay of
notes 03/07; instead I checked:

- the bilinear residual identity directly by symbolic expansion on fresh
  concrete instances, including non-coprime `(r,s)` (Luna's review does not
  say whether the identity itself needs coprimality -- it does not, see
  below);
- the claim `deg H = gcd(deg P, deg Q)` explicitly, including a check of
  what breaks if the "rectangle minus corner" hypothesis is violated (not
  discussed in the Luna review);
- the minimality notion used in note 09 against the workflow's bridge-lemma
  rule, and against the exact wording used downstream in `../jc2-formal`
  (Luna's review does not compare formal wording -- this is new).

## 2. Checker replay

`check_u5.py`: **PASS**, exit 0, 518 assertions, digest matches the frozen
`verification.json`. `check_weighted_faces.py`: **PASS**, exit 0, digest
matches `weighted-face-verification.json`. Both replayed with `timeout 300`,
no modification needed.

## 3. Independent derivation

Script: `review_20260919_sonnet_u5.py` (this folder). Summary:

(a) **Residual Jacobian identity.** For `H=x^u y^v`, random `U,V` respecting
the rectangle-minus-corner support and random `beta`, I expanded
`J(H^r+U, beta H^s+V)` directly and compared it, term by term after full
`sympy.expand`, against
`H^(r-1) J(H, r V - beta s H^(s-r) U) + J(U,V)`.
They agree exactly for `(u,v,r,s) in {(2,3),(1,4)} x {(2,3),(3,5),(2,4),(3,6)}`
-- including the last two pairs, which are **not coprime**. This confirms
the identity is pure bilinearity of the Jacobian and does not secretly use
`gcd(r,s)=1`; coprimality is used elsewhere (the UFD argument constructing
`H` in note 01), not in this identity.

(b) **`deg H = gcd(deg P, deg Q)`.** With `u=2,v=3,r=2,s=3` and `U,V` inside
their rectangles minus the corner, `deg P=10=r(u+v)`, `deg Q=15=s(u+v)`,
`gcd(10,15)=5=u+v=deg H`, exactly as claimed. Putting a term *at* the
excluded corner shows why the exclusion is load-bearing: `H^r` plus
`-x^(ru) y^(rv)` (the corner monomial with the opposite sign) collapses
identically to `0`, i.e. the corner exclusion is exactly what prevents the
degree-`r(u+v)` leading term of `P` from being cancelled by `U`. No omitted
degenerate case here.

(c) **Two-line leading-form claim (note 07).** I generated several genuine
tame polynomial automorphisms independently of Luna's and the author's
regression and factored each component's ordinary leading form. All
examples produced a single-line (monomial or perfect-power) leading form,
which is consistent with, but not a strong stress test of, "at most two
lines with unequal multiplicities": I did not find a quick tame construction
with a genuine two-distinct-root leading form to exercise the harder branch
of note 07's dichotomy. This is a scope limitation of my check, not a
finding against the theorem; note 07's own argument for the two-line case
is a residue/degree calculation independent of automorphism examples, and
Luna's review already re-derived it.

(d) **Guarded source shear.** For `b=3,n=2,u=5` (`D=11`), building
`P = x^5(y-x^3)^2 + x + y` and applying `S(x,y)=(x,y+x^3)`, `deg P` drops
from 11 to 7 exactly as note 09 predicts, confirming the mechanism (the
weight-preserving substitution collapses the two-line top form to a
monomial of strictly smaller ordinary degree) on a fresh instance.

## 4. Findings

**Finding 1 (files-list / provenance gap, moderate severity, same class as
U3 Finding 1).** The node's `files:` omits `07-radial-resonance-certificate.md`
and `09-unequal-weight-face-certificate.md`. These are the actual sources of
two of the four claims in the node's own `statement:` -- "the ordinary
leading form has at most two lines with unequal multiplicities" (note 07)
and "every guarded unequal nonmonomial face admits a legal degree-lowering
source shear" (note 09), which note 09 also uses to assemble the final
"exact surviving minimal form" that the node's `result:` field states
verbatim. Luna's checkpoint-7 review *did* read and audit both notes (its
"radial first coefficient" and "unequal positive faces" sections match them
exactly), so the mathematics was reviewed; only the graph's `files:`
bookkeeping is incomplete. I recommend adding both files to `files:`.

**Finding 2 (minimality-notion / formal-scope mismatch, the most
significant issue found in this review).** `../jc2-formal/docs/proof-graph.yaml`
states `rns_hard_core` as: "A **degree-gcd-minimal** nontriangular
nondivisible survivor has P=H^r+U, Q=beta H^s+V...". I traced
"degree-gcd-minimal" in the formal repository: it is an imported literature
term from GGV (2017), used in the unrelated older Corner/Atlas B16 route
(`JC2Formal/Atlas/CornerNormalChart.lean:526`, `JC2Formal/Corner/BridgeB16.lean:277`,
`JC2Formal/Atlas/FaithfulCoverage.lean:310`), citing "GGV 4.7/5.20/5.21" for
a *different* minimality notion (minimal `gcd(deg P, deg Q)`) in a
*different* formal module. It does not appear anywhere in this research
repository (`grep` of `docs/proof-graph.yaml` and the whole `r16/` tree
returns no hits). The actual minimality notion R16_U5 establishes and uses
is **ordinary degree-SUM minimality** under the specific list of proved
source/target moves: U3's Theorem PW is stated and proved for the quantity
`deg(P)+deg(Q)` (`03-legal-descent.md`, Theorem PW and its exact statement
"`deg(Q-cP^m)<deg(Q)`" driving a strictly decreasing `deg(P)+deg(Q)`); note
09 explicitly selects "a hypothetical polynomial Keller nonautomorphism with
minimal **ordinary degree sum** in its orbit" and derives `r,s>1` coprime
from that minimality (no available move exists precisely because every move
in the note's list is proved to strictly lower the degree sum). These two
notions are not obviously equivalent: minimizing `g=gcd(d,e)` does not by
itself force exhaustion of the source-shear and target-cancellation moves
that note 09's proof actually needs (e.g. `d=100,e=101` already has `g=1`,
the smallest possible value, yet nothing about minimizing `g` per se
guarantees no legal shear remains available on some other representative
with the same or larger `g`). `docs/agent/research-workflow.md`'s algebraic
scope safeguard is explicit: "Do not identify different minimality notions
without a proved bridge lemma." No such bridge appears in either repository.
I checked whether this leaks into a Lean hypothesis: it does not --
`JC2Formal/R27/RNSCarrier.lean`'s `RNSResidualCarrier` structure takes
`H,r,s,u,v,U,V,beta,kappa` as raw data with no minimality field at all
(`rns_hard_core.formal_module: null`, `formal_status: open_plumbing`), so
the mismatch is confined to the natural-language `statement:` field and is
not yet load-bearing for any kernel-checked theorem. I recommend the formal
node's `statement:` be corrected to "ordinary-degree-sum-minimal in the
source/target orbit of note 09" before `rns_hard_core` is formalized, to
avoid importing the unrelated GGV notion by name collision.

**Finding 3 (no other omitted case found).** `u=v` is excluded, not merely
assumed: note 07's derivation forces `A'(alpha)=d/(d-2m)` hence `m!=d/2`,
which (after raising to the `r`-th power) is exactly `u!=v`. `r` or `s=1`,
non-coprime `r,s`, and zero-coefficient/monomial-face strata are all handled
explicitly (the "genuine no-cancellation case" is defined to have `r,s>1`
by construction of `g=gcd(d,e)`; a root of `h` at zero gives a monomial
face with no nonmonomial case to consider). No illegal division found
(`H^{s-r}` is always a nonnegative power because `s>r` is fixed early and
`r!=s` follows from coprimality with both `>1`).

## 5. Formal-scope comparison (beyond Finding 2)

Apart from the minimality-notion wording, `rns_hard_core`'s statement
("P=H^r+U, Q=beta H^s+V with H=x^u y^v, coprime r,s>1, literal rectangular
remainders, and the complete native residual Jacobian equation") matches
the research `result:` field faithfully; `u,v>0, u!=v` is carried as an
explicit Lean hypothesis (`hu,hv,huv`) even though the one-line formal
`statement:` paraphrase omits it. `RNSResidualCarrier.residual` matches
identity (5)/(6) of note 01 exactly, which I independently verified above.

## Verdict

**PASS**, with a scoped wording repair recommended for the formal side
(Finding 2) and a graph bookkeeping repair recommended on the research side
(Finding 1). The mathematics in the four listed structural claims replays
under independent methods; I found no invalid step, no illegal division,
and no omitted case in the RNS reduction chain itself.
