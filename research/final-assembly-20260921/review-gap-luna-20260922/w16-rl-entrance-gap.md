# W16/RL entrance: source-to-chart gap audit

Scratch review only.  No authoritative status, plan, proof graph, author
packet, or route ledger was edited.

## Frozen scope

This audit is pinned to `main@39274b472d3259abee7afa698358932d9a0c4ce3`.
The relevant blobs at that checkout are:

| input | blob |
|---|---|
| `research/final-assembly-20260921/06-coverage-refresh-20260922.md` | `86f5393c6c6949c649669cebe0a205bcbcf38f32` |
| `research/unblock-round-20260920/torsion/workers-20260921/CHART-nonconstant-leading/02-result.md` | `3bf77c81c030d8e32e0a8ea8a58c8958698c56cf` |
| `research/unblock-round-20260920/torsion/workers-20260921/CHART-nonconstant-leading/review-luna-20260922/followup-review.md` | `c9ea69a5bfae59fff1f1c6381b38311920753937` |
| `research/route-A-20260921/CI-37e70a97-astra/review-ci-20260921/review.md` | `a8d7c4a4fc06d6f6eb8332f089d30dcffb613e4d` |
| `research/unblock-round-20260920/torsion/workers-20260921/ONE-PRIME-monomial-jacobian/02-result.md` | `12fc5597268885cc9070730fbdb919d8e7b84d46` |
| `research/unblock-round-20260920/torsion/workers-20260921/R1-embedding-E-in-Y/02-result.md` | `573706a21bfc5f6e89ec652bebf0b94db2ff3a23` |
| `research/literature/bgv-2026-endomorphisms-dossier.md` | `acc3674bdce721b40bf807d64652a43c1327c39b` |
| `docs/proof-graph.yaml` | `fd3fcbecff4ac5273ad325399552d4e730a44ca7` |
| `PLAN.md` | `22d56c584cace7ded442b098f1b18ca4a0016639` |

The checkout had unrelated working-tree changes and an untracked sibling
review directory.  Neither is used here.

## Verdict

**FAIL WITH SCOPE for source application; PASS-WITH-SCOPE for the algebraic
consumer.**

The reviewed arbitrary-leading packet proves the following conditional fact:

```text
literal polynomial W16 chart
  + positive c-degrees (a,b)
  + gcd(a,b)=1 (or the separately reviewed (3,N)/(N,3) descent)
  + J(A,B) in C[u]\{0}
      ==> u integral over C[A,B]
      ==> the reviewed RL contradiction.
```

It does not prove that an actual surviving Keller source supplies that chart,
nor that the chart degrees lie in the consumed degree classes.  The final
assembly file is explicit that (E0)--(E4) are still author-level at the
entrance and that the chart mechanism closes no leaf.  The CI review likewise
records the first remaining implication as W16 source-global coverage, not
another resultant or leading-coefficient calculation.

## Frontier packet

**Terminal application claim.**  From an actual Keller source in one of the
surviving cells R1--R7, choose a missing prime `M_j`, form
`Y_j = X union M_j`, and obtain the literal chart

```text
theta(c,u)=(u^(-q), u^(q+e)(c-beta(1/u)))
A=P o theta,  B=Q o theta in C[c,u],
J_(c,u)(A,B)=-q*kappa*u^(e-1),
```

with a positive coprime chart bidegree (or a reviewed legal descent), so that
the arbitrary-leading theorem and RL apply.

**Established.**

* The current arbitrary-leading review passes the valuation reduction and the
  integrality transfer for all positive coprime polynomial `c`-degrees with
  arbitrary polynomial leading factor.  It also passes the stated positive
  `(3,N)/(N,3)` descent.  Its nonclaims explicitly include chart production,
  multiple primes and singular normalizers.
* The RL contradiction is source-faithful once the literal substitution is
  supplied: integrality of `u` over the literal `C[A,B]` makes `u^q=1/x`
  integral over the normal source ring `C[x,y]`.
* The actual-source interface supplies the finite normalization, the open
  `A^2` immersion, divisorial complement and full source boundary.  It does
  not supply a retained-prime W16 chart or a converse reconstruction.
* BGV Lemma 11.1, Theorem 11.2 and Corollary 11.4 are recorded in the dossier
  at their quoted scopes.  The route's own adapter from those results to the
  literal W16 chart remains unreviewed/author-level; the proposed literature
  registry is not itself a promotion.

**First unsupported bridge.**  After the source cell gives the listed
  predicates, the first load-bearing source-to-polynomial implication is

```text
BGV sphere-like A^1-fibration on Y_j
  ==> a global source-coordinate chart theta on the same Y_j,
      with beta polynomial, P o theta,Q o theta in C[c,u],
      and the exact monomial chart Jacobian.
```

Equivalently, this is the unreviewed W14 A.2--A.4 adapter hidden behind E4.
BGV Theorem 11.2(1) gives an `A^1`-fibration and identifies the open source
with the fibre over `A^1`; it does not, in the quoted statement alone, give
the polynomial source-coordinate trivialization, the global `mu_q` chart,
the torsor normal form with `beta`, or the global pullback identities used by
W16/RL.  The elementary fact that an `A^1`-torsor over `A^1_C` is trivial is
not the whole adapter: the extension across the selected boundary, the
normalization/quotient at `u=0`, and the global polynomiality of the pulled
back target coordinates still have to be written in the same carrier.

There is a second, independent bridge after this one:

```text
actual source cell + E0--E4
  ==> a=deg_y(P), b=deg_y(Q) are positive and gcd(a,b)=1,
      or a reviewed legal descent reaches that class.
```

No such implication is in the current graph.  The coprime finite degrees
`(r,s)` of a parametrization of the target divisor are not the source-chart
degrees `(a,b) = (deg_y P,deg_y Q)`.  W14 A.7 only gives
`P_a^b = const Q_b^a`; it does not force `gcd(a,b)=1`.  Even residue degree
one only says that the boundary map `c |-> (P(c,0),Q(c,0))` is birational.
For example, the elementary boundary pair
`(c^2,c^4+c)` is birational onto its image because
`c=(c^4+c)-(c^2)^2`, while its displayed degrees have gcd two.  This is not
an actual Keller control; it is a direct falsifier of the inference
`residue-one => coprime chart degrees`.

Thus repairing E4/W14 would make the algebra available conditionally, but
would not by itself apply the current arbitrary-leading theorem to an entire
source cell.

## Predicate-by-predicate dependency audit

The meanings below are the literal meanings in section 7 of the frozen final
assembly file, not strengthened replacements.

| predicate | exact dependency and what the actual source gives | current scope / first issue |
|---|---|---|
| **E0** `Y_j` affine | The actual-source interface gives normal affine `Y` and no isolated omitted points. BGV Corollary 11.4(2), applied to `X union M_j`, is the quoted affine-open input. `Y_j` is connected because it contains `X`. | This is available for a selected prime at the quoted BGV scope, including several-prime and reducible support. The frozen section labels E0 as “BGV Cor. 11.8”; the dossier's direct affine statement is C11.4(2), while C11.8(4) is the disjoint-line statement for the canonical cover. That citation/identification must be reconciled before treating E0 as a promoted import. |
| **E1** `Y_j` smooth along `M_j` | `Y` smooth implies it immediately. For a partial `Y_j`, all points outside `M_j` lie in the smooth open `X`; hence a singularity of `Y_j` can only lie on the selected `M_j`. | R1/R2 and any explicitly smooth selected prime satisfy it. R5 does not supply it on a singular selected normalizer. The ADM admission theorem describes the possible quotient point but does not remove it. R3/R4/R6/R7 contain both possibilities and need a selected-prime hypothesis. |
| **E2** `M_j` reduced and isomorphic to `A^1` | R1/R2 put this in the source cell. The BGV Corollary 11.4(1) quotation is a possible general producer, but the current final assembly deliberately records the `M_j=A1` adapter as author-level and notes that the C/126 one-end statement alone gives only `M_j^nu=A1`. | Do not silently use the quoted BGV proposal to erase R5. Under the current status, R5 may fail E2; if BGV C11.4(1) is later integrated, that is a separate literature/applicability promotion. |
| **E3** `M_j -> C_j` residue degree one | It is explicit in R1/R2 and in the smooth one-prime Bridge-B contract. It is not supplied for R3, R5, R6 or R7. In R4 the selected prime is deliberately `f_j>=2`, so E3 fails for that prime. | E3 is a real boundary of the *current W14 entrance*, not a consequence of smoothness. The chart Jacobian calculation in the author `CHART-gcd2` packet appears not to use `f=1`, but that possible E3-free weakening is author-level and unreviewed; it cannot be used to close R4. |
| **E4** source coordinates and fibration | BGV Lemma 11.1 says source projections extend and are constant on each missing component; Theorem 11.2 gives an abstract `A^1`-fibration with the source as the finite fibre. Passing from this to a polynomial coordinate of the original `C[x,y]`, then to the `theta(c,u)` normal form and its quotient/separatedness data, is the W14 adapter. | This is the first unproved source-to-chart bridge. It is not repaired by knowing labels, pole orders, or the abstract fibration. The proof must preserve the actual source coordinates and the same partial normalization. |

Once E0--E4 are admitted, W14 A.2--A.4 still has to establish globally (not just formally near `u=0`) that `A,B` are in `C[c,u]`, that `n=q+e`, and that `J` is a nonzero element of `C[u]`. Those are exactly the polynomial hypotheses consumed by the reviewed arbitrary-leading theorem.

## Which RED cells could consume the mechanism?

The phrase “per missing prime” matters.  A chart contradiction for one
selected prime contradicts the whole Keller map; a simultaneous multi-prime
cap is not needed by RL.  Conversely, the existence of several primes does
not itself produce a chart for any one of them.

| RED cell | could consume after a source adapter? | what blocks class-level use now |
|---|---|---|
| **R1** one prime, smooth `Y`, `f=1`, `M=A1`, `I>=2` | **Yes, directly.** E0--E3 are the cell/quoted-source inputs; one selected prime is the whole boundary. It still needs W14/E4 and a chart-degree producer. | The missing cap in the Stein route is irrelevant to RL, but no current theorem supplies the W16 chart or `gcd(a,b)=1`/descent. |
| **R2** two primes, both smooth residue-one | **Yes, in principle per prime.** Choose either prime and apply a one-prime chart; no two-prime cap is required. | The current R2 cell does not state the adapted chart degrees, and the W14 adapter has not been reviewed simultaneously with the actual source. Do not replace this by a componentwise Stein-cap argument. |
| **R3** at least three primes | **Only a subcell.** It can consume if one prime has E1--E4 (in particular a smooth residue-one selected prime) and the degree condition. | `hM>=3` alone supplies none of E1/E3 for a chosen prime. If every selected prime is singular or higher-residue, current W16/RL cannot enter. Several primes are not a logical obstruction to RL, but they prevent a class-wide application without a selection theorem. |
| **R4** some residue degree `>=2` | **Not for the selected higher-residue prime under the literal E3 contract.** A different residue-one prime, if present, belongs to a different subcell and could be selected. | The S1 smooth-higher-residue survivors still fail the stated E3. An E3-free polynomial-chart theorem is a possible new route, but `CHART-gcd2`'s applicability paragraph is author-level and does not close R4. |
| **R5** singular `Y` or non-`A1` selected component | **Only a smooth selected-prime subcell.** A singularity on another omitted component is absent from `Y_j`, so full `Y` singularity alone is not a proof that every partial chart fails. | If the selected `Y_j` is singular on `M_j`, E1 fails and the smooth W14 chart is unavailable. If `M_j` is not known to be an actual `A1`, E2 fails under the current contract. The ADM S2 quotient chart is an admission, not a smooth-chart replacement. |
| **R6** special/nonprimitive infinity | **Yes for its smooth one-prime residue-one subbranch**, if E4 and the degree condition are supplied; the local RL algebra does not require the ordinary-infinity cap. | The R6 class includes nonprimitive and source/marked-end cases with no selected chart entrance. The special-infinity cap and cable issues are separate; do not infer E4 from a cap or from target labels. |
| **R7** intersecting reducible unions | **Potentially, per selected prime**, if its partial `Y_j` is smooth, `M_j=A1`, satisfies E3/E4, and has a consumed chart degree. | Reducibility/intersections do not by themselves imply or deny the partial entrance. The current union data do not select a smooth residue-one prime, and “componentwise one-prime” Stein reasoning is explicitly forbidden. A chart theorem, if admitted for one literal partial normalizer, would nevertheless contradict the global Keller source. |

Therefore the mechanism is genuinely cross-cutting, but it is not a
coverage theorem.  The cells that are *intrinsically* outside the current
entrance are selected higher-residue R4 primes and selected singular/non-
`A1` R5 primes.  R3, R6 and R7 are mixed cells: only a source theorem that
selects an admissible prime can apply the chart consumer.

## Candidate repair theorem (not proved here)

A precise repair target for the first bridge is:

> **W16 source-admission theorem.**  Let
> `F=(P,Q):A^2_C -> A^2_C` be an actual Keller map with finite
> normalization `pi:Y->A^2`, and let `M` be a missing prime.  Put
> `Y_M=X union M`.  Assume: (i) `Y_M` is connected affine normal and
> `Y_M\X=M`; (ii) `Y_M` is smooth along `M`; (iii) `M` is a reduced
> `A^1`; (iv) `M->pi(M)` has residue degree one and normal index `e`; and
> (v) the BGV sphere-like fibration is taken on this same open embedding.
> Then there are polynomial source coordinates `(x,y)` on the original
> `X=A^2`, an integer `q=-v_M(x)>=1`, an integer `n=q+e`, and
> `beta in w C[w]` (with the separatedness condition when `q>1`) such
> that
>
> ```text
> theta(c,u)=(u^(-q),u^n(c-beta(1/u))),
> P o theta,Q o theta in C[c,u],
> Jac_(c,u)(P o theta,Q o theta)=-q*kappa*u^(e-1), kappa in C^*.
> ```

This target must be proved with the actual finite normalization and source
coordinates, not by replacing `Y_M` with an abstract sphere-like model.  A
valid proof would have to make explicit:

1. trivialization of the BGV `A^1`-torsor over the original source `A^1`
   and why its base coordinate is a polynomial coordinate of `C[x,y]`;
2. the global boundary chart/normalization construction, including the
   `mu_q` action, the polynomial `beta`, and separatedness;
3. regularity of the actual `P,Q` pullbacks on the entire chart plane, not
   only their formal expansions near `u=0`;
4. the canonical/different calculation giving `n=q+e` and the exact
   monomial Jacobian; and
5. the map direction and ring inclusion needed by RL.

The theorem as stated is deliberately one-prime.  It does not assert a
simultaneous cap, an ordinary-infinity normal form, or any conclusion for a
singular selected `Y_M`.

A useful weakening, also unproved, would drop residue degree one from the
polynomiality/Jacobian part and retain it only for the birational boundary
interpretation.  The author `CHART-gcd2` applicability paragraph suggests
this because RL only sees `A,B`, `J in C[u]\{0}`, and the retained reciprocal;
it is not an independent review and must not be used as an R4 closure.

## Hostile controls and forbidden shortcuts

* The `ONE-PRIME-monomial-jacobian` controls `F_e` have regular components on
  the same type of one-prime surface but an interior factor in the chart
  Jacobian.  Thus sphere-like geometry and regularity of `P,Q` do not imply
  the Keller monomial-Jacobian hypothesis.
* The graph-complement/`Y_k` controls realize the affine one-prime torsor
  geometry but use a non-Keller map.  They cannot be promoted to an actual
  source or used to prove W16 admission.
* The exact boundary pair `(c^2,c^4+c)` is birational but has displayed
  degree gcd two.  Hence residue-one/birational boundary data do not imply
  coprime source-chart degrees.
* The `(4,6)` chart packet gives an explicit nonzero-Jacobian gcd-two class
  and identifies the vanishing top-face resultant.  It is an author-level
  chart result, but it is a direct control against silently applying the
  coprime leading-factor theorem to `gcd>=2`.
* The ADM singular-residue review leaves S1 (smooth higher residue), S2
  (singular quotient chart) and S3 (several-prime/reducible) as admissions.
  Its quotient chart is not a smooth W16 chart, and its finite oracle is not
  a source realization.

The following inferences remain forbidden:

```text
smooth M                 => smooth Y_j without checking the surface;
f=1                      => gcd(deg_y P,deg_y Q)=1;
coprime target degrees   => coprime source-chart degrees;
BGV A^1-fibration       => the W14 polynomial theta chart without the adapter;
one partial prime chart  => a simultaneous multi-prime cap (not needed by RL);
local quotient admission => a smooth global chart or a Keller source.
```

## Review record

```text
MODE / RESULT: REVIEW / FAIL WITH SCOPE for source application;
               PASS-WITH-SCOPE for the reviewed algebraic consumer
CLAIM AND SCOPE: literal W16/RL entrance from an actual surviving source cell
EVIDENCE: frozen final-assembly predicates, actual-source interface, BGV dossier,
          W16/RL reviews, ADM admission review, and hostile degree controls
FIRST GAP: BGV sphere-like fibration -> actual global polynomial W16 chart
SECOND GAP: actual chart -> positive coprime/descent c-bidegree
SURVIVING CONDITIONAL SUFFIX: once those inputs are supplied, arbitrary-leading
          integrality and RL contradiction apply at their reviewed scope
NON-CLAIMS: no source cell is excluded; no E0--E4 adapter or degree theorem is
          promoted; R4/R5 remain outside the literal entrance when their
          selected prime fails E3/E1/E2
NEXT DISTINCT ACTION: independently review the quantified W16 source-admission
          theorem, then separately seek a source invariant forcing a consumed
          c-bidegree class (or extend the chart theorem to gcd>=2).
```
